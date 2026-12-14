# -*- coding: utf-8 -*-
"""Assemble the final Word report."""
import math
import os
import sys

from PIL import Image
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Emu

import docxlib as D
from docxlib import (CN_BODY, CN_HEAD, EN_BODY, PAGE_H, PAGE_W, PT2CM, TEXT_H, TEXT_W,
                     add_field, char_units, keep_row_together, para_border, repeat_header,
                     set_para, set_run, set_update_fields, shade, table_borders,
                     cell_margins)

import content_front as F
import content_part1a as P1A
import content_part1b as P1B
import content_part2a as P2A
import content_part2b as P2B
import content_part3 as P3
import content_part4 as P4

HERE = os.path.dirname(os.path.abspath(__file__))

_RAW = (F.PREFACE + P1A.BLOCKS + P1B.BLOCKS + P2A.BLOCKS + P2B.BLOCKS +
        P3.BLOCKS + P4.BLOCKS + F.REFERENCES)


def number_figures(blocks):
    import re as _re
    cn = {'一': 1, '二': 2, '三': 3, '四': 4}
    part = 0
    counter = {}
    out = []
    for b in blocks:
        if b[0] == 'h1':
            m = _re.match(r'第([一二三四])部分', b[1])
            if m:
                part = cn[m.group(1)]
        if b[0] == 'fig':
            counter[part] = counter.get(part, 0) + 1
            b = ('fig', b[1], b[2], '图%d-%d  %s' % (part, counter[part], b[3]))
        out.append(b)
    return out


BLOCKS = number_figures(_RAW)

BODY_LINE_CM = 12 * 1.5 * 1.32 * PT2CM      # 0.838 cm
CHARS_PER_LINE = 36.8
FIGURE_EXTRA = 0.95
TABLE_ROW_PAD = 0.16


def img_height(path, width_cm):
    full = os.path.join(HERE, path)
    w, h = Image.open(full).size
    return width_cm * h / w


def table_row_height(headers, row, widths, fs):
    cpl = [max(1.0, (w - 0.25) / (fs * PT2CM * 1.05)) for w in widths]
    lines = 1
    for j, cell in enumerate(row):
        if j < len(cpl):
            lines = max(lines, math.ceil(char_units(str(cell)) / cpl[j]))
    return lines * (fs * 1.35 * PT2CM) + TABLE_ROW_PAD


def estimate(blocks):
    """Return (total_pages, [ (level, text, page) ... ])."""
    page = 1
    y = 0.0
    headings = []
    for b in blocks:
        kind = b[0]
        if kind == 'pagebreak':
            page += 1
            y = 0.0
            continue
        h = 0.0
        if kind in ('h1', 'h2', 'h3'):
            size = {'h1': 16, 'h2': 14, 'h3': 12}[kind]
            before = {'h1': 16, 'h2': 12, 'h3': 9}[kind]
            after = {'h1': 8, 'h2': 6, 'h3': 4}[kind]
            n = max(1, math.ceil(char_units(b[1]) / (TEXT_W / (size * PT2CM))))
            h = (before + after) * PT2CM + n * size * 1.35 * PT2CM + 0.25
        elif kind in ('p', 'p0', 'li', 'quote', 'center', 'ref'):
            txt = b[1]
            size = 12 if kind != 'ref' else 10.5
            cpl = CHARS_PER_LINE if size == 12 else 44
            n = max(1, math.ceil(char_units(txt) / cpl))
            lh = BODY_LINE_CM if size == 12 else 0.62
            h = n * lh + (0.12 if kind == 'ref' else 0.0)
        elif kind == 'fig':
            h = img_height(b[1], b[2]) + FIGURE_EXTRA
        elif kind == 'tab':
            caption, headers, rows, widths, fs = b[1], b[2], b[3], b[4], b[5]
            h = 0.75
            if headers:
                h += table_row_height(headers, headers, widths, fs) + 0.1
            for r in rows:
                h += table_row_height(headers, r, widths, fs)
            h += 0.25
        elif kind == 'raw':
            opts = b[2] if len(b) > 2 else {}
            size = opts.get('size', 12)
            n = max(1, math.ceil(char_units(b[1]) / (TEXT_W / (size * PT2CM)))) if b[1] else 1
            h = n * size * 1.35 * PT2CM + opts.get('before', 0) * PT2CM + opts.get('after', 0) * PT2CM
        if y + h > TEXT_H and kind != 'pagebreak':
            page += 1
            y = 0.0
        if kind in ('h1', 'h2', 'h3'):
            headings.append((int(kind[1]), b[1], page))
        y += h
    return page, headings


# ---------------------------------------------------------------- rendering
def style_document(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(PAGE_W)
    sec.page_height = Cm(PAGE_H)
    sec.top_margin = Cm(2.5)
    sec.bottom_margin = Cm(2.5)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    sec.header_distance = Cm(1.4)
    sec.footer_distance = Cm(1.4)

    st = doc.styles['Normal']
    st.font.name = EN_BODY
    st.font.size = Pt(12)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn('w:rFonts'))
    if rf is None:
        rf = OxmlElement('w:rFonts')
        rpr.append(rf)
    rf.set(qn('w:ascii'), EN_BODY)
    rf.set(qn('w:hAnsi'), EN_BODY)
    rf.set(qn('w:eastAsia'), CN_BODY)
    st.paragraph_format.line_spacing = 1.5
    st.paragraph_format.space_before = Pt(0)
    st.paragraph_format.space_after = Pt(0)

    for name, size, before, after in (('Heading 1', 16, 16, 8), ('Heading 2', 14, 12, 6),
                                      ('Heading 3', 12, 9, 4)):
        h = doc.styles[name]
        h.font.name = EN_BODY
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0)
        rpr = h.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts')
            rpr.append(rf)
        rf.set(qn('w:ascii'), EN_BODY)
        rf.set(qn('w:hAnsi'), EN_BODY)
        rf.set(qn('w:eastAsia'), CN_HEAD)
        h.paragraph_format.space_before = Pt(before)
        h.paragraph_format.space_after = Pt(after)
        h.paragraph_format.line_spacing = 1.3
        h.paragraph_format.keep_with_next = True
        h.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
        ind = h.element.get_or_add_pPr().find(qn('w:ind'))
        if ind is not None:
            ind.set(qn('w:firstLineChars'), '0')
            ind.set(qn('w:firstLine'), '0')


def add_heading(doc, level, text):
    p = doc.add_paragraph(style='Heading %d' % level)
    r = p.add_run(text)
    set_run(r, size={1: 16, 2: 14, 3: 12}[level], bold=True, cn=CN_HEAD, en=EN_BODY)
    return p


def add_body(doc, text, indent=True, size=12, align='justify', before=0, after=0, left=0):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=2 if indent else 0, before=before, after=after,
             line=1.5, align=align, left_chars=left)
    r = p.add_run(text)
    set_run(r, size=size, cn=CN_BODY, en=EN_BODY)
    return p


def add_ref(doc, text):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.4, align='left', left_chars=2.2)
    pPr = p._element.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    ind.set(qn('w:firstLineChars'), '-220')
    ind.set(qn('w:firstLine'), '-528')
    r = p.add_run(text)
    set_run(r, size=10.5, cn=CN_BODY, en=EN_BODY)
    return p


def add_figure(doc, path, width_cm, caption):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.0, align='center', before=6, after=2, keep_next=True)
    run = p.add_run()
    run.add_picture(os.path.join(HERE, path), width=Cm(width_cm))
    cp = doc.add_paragraph()
    set_para(cp, first_line_chars=0, line=1.0, align='center', before=2, after=8)
    r = cp.add_run(caption)
    set_run(r, size=10.5, bold=False, cn=CN_BODY, en=EN_BODY)


def add_table(doc, caption, headers, rows, widths, fs=8.5):
    if caption:
        cp = doc.add_paragraph()
        set_para(cp, first_line_chars=0, line=1.0, align='center', before=8, after=2, keep_next=True)
        r = cp.add_run(caption)
        set_run(r, size=10, bold=True, cn=CN_HEAD, en=EN_BODY)
    ncols = len(widths)
    tbl = doc.add_table(rows=0, cols=ncols)
    tbl.style = 'Table Grid'
    for j in range(ncols):
        tbl.columns[j].width = Cm(widths[j])
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    table_borders(tbl, sz=6, color='7F7F7F')
    cell_margins(tbl, top=30, bottom=30, left=60, right=60)
    # table width
    tblPr = tbl._tbl.tblPr
    tw = OxmlElement('w:tblW')
    tw.set(qn('w:w'), str(int(sum(widths) / 2.54 * 1440)))
    tw.set(qn('w:type'), 'dxa')
    tblPr.append(tw)
    lay = OxmlElement('w:tblLayout')
    lay.set(qn('w:type'), 'fixed')
    tblPr.append(lay)

    def fill_row(cells, values, header=False):
        for j, val in enumerate(values):
            cell = cells[j]
            cell.width = Cm(widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            set_para(p, first_line_chars=0, line=1.05, align='center' if (header or j > 0) else 'left',
                     before=0, after=0)
            r = p.add_run(str(val))
            set_run(r, size=fs, bold=header, cn=CN_HEAD if header else CN_BODY, en=EN_BODY)
            if header:
                shade(cell, 'DEEBF7')

    if headers:
        row = tbl.add_row()
        fill_row(row.cells, headers, header=True)
        repeat_header(row)
    for values in rows:
        row = tbl.add_row()
        fill_row(row.cells, values)
        keep_row_together(row)
    # spacing paragraph after table
    sp = doc.add_paragraph()
    set_para(sp, first_line_chars=0, line=1.0, before=0, after=0)
    r = sp.add_run('')
    set_run(r, size=6)
    return tbl


def add_raw(doc, text, opts):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=opts.get('line', 1.3), align=opts.get('align', 'center'),
             before=opts.get('before', 0), after=opts.get('after', 0))
    r = p.add_run(text)
    set_run(r, size=opts.get('size', 12), bold=opts.get('bold', False),
            cn=opts.get('cn', CN_BODY), en=EN_BODY, color=opts.get('color'))
    return p


# ---------------------------------------------------------------- cover
def build_cover(doc):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.0, align='center', before=40, after=6)
    r = p.add_run('研究生课程考试答题册')
    set_run(r, size=36, bold=True, cn=CN_HEAD, en=EN_BODY)

    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.0, align='center', before=6, after=30)
    r = p.add_run('《动力技术科研安全》结课作业')
    set_run(r, size=18, cn=CN_HEAD, en=EN_BODY)

    lines = [('学    号', '2026200402'),
             ('姓    名', '何鑫年'),
             ('考试课目', '动力技术与科研安全'),
             ('考试日期', '2026.12.08')]
    for k, v in lines:
        p = doc.add_paragraph()
        set_para(p, first_line_chars=0, line=1.5, align='center', before=4, after=4)
        r = p.add_run('%s        %s' % (k, v))
        set_run(r, size=14, cn=CN_BODY, en=EN_BODY)

    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.4, align='center', before=42, after=2)
    r = p.add_run('作业题目：必做题3、4与选做题1、2')
    set_run(r, size=13, bold=True, cn=CN_HEAD, en=EN_BODY)
    for t in ('—— 实验项目安全工作流程梳理、RBCC发动机直连式试验大纲、',
              '实验室安全文化建设、实验室功能布局及安全逃生通道设计'):
        p = doc.add_paragraph()
        set_para(p, first_line_chars=0, line=1.4, align='center', before=0, after=0)
        r = p.add_run(t)
        set_run(r, size=12, cn=CN_BODY, en=EN_BODY)

    for _ in range(6):
        p = doc.add_paragraph()
        set_para(p, first_line_chars=0, line=1.0, align='center')
        r = p.add_run('')
        set_run(r, size=12)

    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.0, align='center', before=24)
    r = p.add_run('西北工业大学研究生院')
    set_run(r, size=16, bold=True, cn=CN_HEAD, en=EN_BODY)


def build_toc(doc, headings):
    p = doc.add_paragraph()
    set_para(p, first_line_chars=0, line=1.2, align='center', before=0, after=14)
    r = p.add_run('目        录')
    set_run(r, size=22, bold=True, cn=CN_HEAD, en=EN_BODY)

    # TOC field begin (result cached below so it shows without updating)
    head = doc.add_paragraph()
    set_para(head, first_line_chars=0, line=1.0, before=0, after=0)
    r1 = head.add_run()
    fc = OxmlElement('w:fldChar')
    fc.set(qn('w:fldCharType'), 'begin')
    r1._r.append(fc)
    r2 = head.add_run()
    it = OxmlElement('w:instrText')
    it.set(qn('xml:space'), 'preserve')
    it.text = ' TOC \\o "1-3" \\h \\z \\u '
    r2._r.append(it)
    r3 = head.add_run()
    fc2 = OxmlElement('w:fldChar')
    fc2.set(qn('w:fldCharType'), 'separate')
    r3._r.append(fc2)
    for r in (r1, r2, r3):
        set_run(r, size=9, cn=CN_BODY, en=EN_BODY)

    for idx, (level, text, page) in enumerate(headings):
        p = doc.add_paragraph()
        set_para(p, first_line_chars=0, line=1.12,
                 align='left', left_chars={1: 0, 2: 1.0, 3: 2.2}[level], before=0, after=0)
        pf = p.paragraph_format
        pf.tab_stops.add_tab_stop(Cm(15.6), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        r = p.add_run(text)
        set_run(r, size={1: 11.5, 2: 10.5, 3: 10}[level], bold=(level == 1),
                cn=CN_HEAD if level == 1 else CN_BODY, en=EN_BODY)
        r2 = p.add_run('\t%d' % page)
        set_run(r2, size={1: 11.5, 2: 10.5, 3: 10}[level], bold=(level == 1),
                cn=CN_BODY, en=EN_BODY)
        if idx == len(headings) - 1:
            r3 = p.add_run()
            fce = OxmlElement('w:fldChar')
            fce.set(qn('w:fldCharType'), 'end')
            r3._r.append(fce)
            set_run(r3, size=9, cn=CN_BODY, en=EN_BODY)


def add_header_footer(section, title):
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    hp = section.header.paragraphs[0]
    set_para(hp, first_line_chars=0, line=1.0, align='center', before=0, after=0)
    r = hp.add_run(title)
    set_run(r, size=9, cn=CN_BODY, en=EN_BODY, color='595959')
    para_border(hp, 'bottom', sz=4, color='A6A6A6')

    fp = section.footer.paragraphs[0]
    set_para(fp, first_line_chars=0, line=1.0, align='center', before=0, after=0)
    r = fp.add_run('第 ')
    set_run(r, size=9, cn=CN_BODY, en=EN_BODY)
    add_field(fp, ' PAGE ', '1', size=9)
    r = fp.add_run(' 页  共 ')
    set_run(r, size=9, cn=CN_BODY, en=EN_BODY)
    add_field(fp, ' NUMPAGES ', '1', size=9)
    r = fp.add_run(' 页')
    set_run(r, size=9, cn=CN_BODY, en=EN_BODY)





# ---------------------------------------------------------------- schema order fix
PPR_ORDER = ['pStyle', 'keepNext', 'keepLines', 'pageBreakBefore', 'framePr', 'widowControl',
             'numPr', 'suppressLineNumbers', 'pBdr', 'shd', 'tabs', 'suppressAutoHyphens',
             'kinsoku', 'wordWrap', 'overflowPunct', 'topLinePunct', 'autoSpaceDE',
             'autoSpaceDN', 'bidi', 'adjustRightInd', 'snapToGrid', 'spacing', 'ind',
             'contextualSpacing', 'mirrorIndents', 'suppressOverlap', 'jc', 'textDirection',
             'textAlignment', 'textboxTightWrap', 'outlineLvl', 'divId', 'cnfStyle', 'rPr',
             'sectPr', 'pPrChange']
RPR_ORDER = ['rStyle', 'rFonts', 'b', 'bCs', 'i', 'iCs', 'caps', 'smallCaps', 'strike',
             'dstrike', 'outline', 'shadow', 'emboss', 'imprint', 'noProof', 'snapToGrid',
             'vanish', 'webHidden', 'color', 'spacing', 'w', 'kern', 'position', 'sz', 'szCs',
             'highlight', 'u', 'effect', 'bdr', 'shd', 'fitText', 'vertAlign', 'rtl', 'cs',
             'em', 'lang', 'eastAsianLayout', 'specVanish', 'oMath']
TBLPR_ORDER = ['tblStyle', 'tblpPr', 'tblOverlap', 'bidiVisual', 'tblStyleRowBandSize',
               'tblStyleColBandSize', 'tblW', 'jc', 'tblCellSpacing', 'tblInd', 'tblBorders',
               'shd', 'tblLayout', 'tblCellMar', 'tblLook', 'tblCaption', 'tblDescription']
TCPR_ORDER = ['cnfStyle', 'tcW', 'gridSpan', 'hMerge', 'vMerge', 'tcBorders', 'shd', 'noWrap',
              'tcMar', 'textDirection', 'tcFitText', 'vAlign', 'hideMark']
TRPR_ORDER = ['cnfStyle', 'divId', 'gridBefore', 'gridAfter', 'wBefore', 'wAfter', 'cantSplit',
              'trHeight', 'tblHeader', 'tblCellSpacing', 'jc', 'hidden']
W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'


def _reorder(el, order):
    idx = {name: i for i, name in enumerate(order)}
    children = list(el)
    def key(c):
        tag = c.tag.split('}')[-1]
        return idx.get(tag, len(order) + 1)
    ranked = sorted(children, key=key)
    if [id(x) for x in ranked] == [id(x) for x in children]:
        return
    for c in children:
        el.remove(c)
    for c in ranked:
        el.append(c)


def normalize_document(doc):
    body = doc.element.body
    for tag, order in (('pPr', PPR_ORDER), ('rPr', RPR_ORDER), ('tblPr', TBLPR_ORDER),
                       ('tcPr', TCPR_ORDER), ('trPr', TRPR_ORDER)):
        for el in body.iter(W + tag):
            _reorder(el, order)
    # settings: put updateFields before w:compat / w:rsids
    st = doc.settings.element
    for el in list(st):
        if el.tag == W + 'updateFields':
            st.remove(el)
    el = OxmlElement('w:updateFields')
    el.set(qn('w:val'), 'true')
    anchor = None
    for tag in ('compat', 'rsids', 'mathPr', 'themeFontLang', 'clrSchemeMapping', 'shapeDefaults',
                'decimalSymbol', 'listSeparator'):
        found = st.find(W + tag)
        if found is not None:
            anchor = found
            break
    if anchor is not None:
        anchor.addprevious(el)
    else:
        st.append(el)


def main():
    import json
    total_pages, headings = estimate(BLOCKS)
    print('estimated body pages:', total_pages)
    # first guess: cover (1 page) + TOC pages before the body
    toc_pages = max(1, math.ceil(len(headings) / 50.0))
    headings = [(l, t, p + 1 + toc_pages) for l, t, p in headings]
    pj = os.path.join(HERE, 'toc_pages.json')
    if os.path.exists(pj):
        measured = json.load(open(pj))
        if len(measured) == len(headings):
            headings = [(l, t, p) for (l, t, _), p in zip(headings, measured)]
            print('using measured TOC page numbers')

    doc = Document()
    style_document(doc)
    # cover section (no header/footer)
    build_cover(doc)
    sec1 = doc.sections[0]
    sec1.footer.is_linked_to_previous = False

    # body section
    new_sec = doc.add_section(WD_SECTION.NEW_PAGE)
    new_sec.page_width = Cm(PAGE_W)
    new_sec.page_height = Cm(PAGE_H)
    new_sec.top_margin = Cm(2.5)
    new_sec.bottom_margin = Cm(2.5)
    new_sec.left_margin = Cm(2.5)
    new_sec.right_margin = Cm(2.5)
    new_sec.header_distance = Cm(1.4)
    new_sec.footer_distance = Cm(1.4)
    add_header_footer(new_sec, '《动力技术科研安全》研究生课程结课作业')

    build_toc(doc, headings)
    doc.add_page_break()

    for b in BLOCKS:
        kind = b[0]
        if kind == 'pagebreak':
            doc.add_page_break()
        elif kind == 'h1':
            add_heading(doc, 1, b[1])
        elif kind == 'h2':
            add_heading(doc, 2, b[1])
        elif kind == 'h3':
            add_heading(doc, 3, b[1])
        elif kind == 'p':
            add_body(doc, b[1])
        elif kind == 'p0':
            add_body(doc, b[1], indent=False)
        elif kind == 'ref':
            add_ref(doc, b[1])
        elif kind == 'fig':
            add_figure(doc, b[1], b[2], b[3])
        elif kind == 'tab':
            add_table(doc, b[1], b[2], b[3], b[4], b[5])
        elif kind == 'raw':
            add_raw(doc, b[1], b[2] if len(b) > 2 else {})
        else:
            raise ValueError('unknown block %r' % (kind,))

    normalize_document(doc)
    out = os.path.join(HERE, '..', '2026200402何鑫年.docx')
    out = os.path.abspath(out)
    doc.save(out)
    print('saved', out)
    chars = sum(len(b[1]) for b in BLOCKS if b[0] in ('p', 'p0', 'h1', 'h2', 'h3', 'ref'))
    nfig = sum(1 for b in BLOCKS if b[0] == 'fig')
    ntab = sum(1 for b in BLOCKS if b[0] == 'tab')
    print('chars=%d figures=%d tables=%d headings=%d' % (chars, nfig, ntab, len(headings)))


if __name__ == '__main__':
    main()
