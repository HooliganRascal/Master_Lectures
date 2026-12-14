# -*- coding: utf-8 -*-
"""Two-pass build: measure real page numbers from the rendered PDF and rebuild."""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LO = ('/home/mteltn/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/'
      'libreoffice-headless/libreoffice/program/soffice')
OUTDIR = os.path.join(HERE, 'out')
DOCX = os.path.abspath(os.path.join(HERE, '..', '2026200402何鑫年.docx'))
PAGES_JSON = os.path.join(HERE, 'toc_pages.json')


def norm(s):
    s = s.replace('\u3000', ' ')
    return re.sub(r'\s+', '', s)


def convert():
    os.makedirs(OUTDIR, exist_ok=True)
    prof = 'file://' + os.path.join(HERE, 'lo_profile')
    cmd = [LO, '-env:UserInstallation=' + prof, '--headless', '--norestore',
           '--convert-to', 'pdf', '--outdir', OUTDIR, DOCX]
    subprocess.run(cmd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
    pdf = os.path.join(OUTDIR, os.path.splitext(os.path.basename(DOCX))[0] + '.pdf')
    return pdf


def page_texts(pdf):
    out = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
    return [norm(p) for p in out.split('\f')]


def measure(pages, headings):
    toc_pages = [i for i, t in enumerate(pages) if '......' in t or '．．．．' in t]
    start = (max(toc_pages) + 1) if toc_pages else 1
    result = []
    cur = start
    for level, text, _ in headings:
        key = norm(text)
        found = None
        for i in range(cur, len(pages)):
            if key in pages[i]:
                found = i
                break
        if found is None:
            # fallback: search from the beginning of the body
            for i in range(start, len(pages)):
                if key in pages[i]:
                    found = i
                    break
        if found is None:
            result.append(None)
        else:
            result.append(found + 1)   # 1-based page number, continuous numbering
            cur = found
    return result, len(pages)


def main():
    sys.path.insert(0, HERE)
    import build
    pages = None
    for it in range(4):
        if pages:
            with open(PAGES_JSON, 'w') as f:
                json.dump(pages, f)
        elif os.path.exists(PAGES_JSON):
            os.remove(PAGES_JSON)
        subprocess.run([sys.executable, os.path.join(HERE, 'build.py')],
                       cwd=HERE, check=True, env=dict(os.environ, PYTHONPATH=os.path.join(HERE, 'pylibs')))
        pdf = convert()
        texts = page_texts(pdf)
        _, headings = build.estimate(build.BLOCKS)
        measured, npages = measure(texts, headings)
        missing = sum(1 for m in measured if m is None)
        print('iteration %d: pages=%d, headings=%d, missing=%d' % (it, npages, len(headings), missing))
        if missing:
            print('  missing headings:', [h[1] for h, m in zip(headings, measured) if m is None][:5])
        pages = [m if m is not None else (pages[i] if pages and i < len(pages) else 1)
                 for i, m in enumerate(measured)]
        if it >= 1:
            prev = json.load(open(PAGES_JSON)) if os.path.exists(PAGES_JSON) else None
            if prev == pages:
                print('converged at iteration', it)
                break
    print('final pages:', pages[:8], '...')


if __name__ == '__main__':
    main()
