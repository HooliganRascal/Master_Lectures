# -*- coding: utf-8 -*-
"""Drawing helpers for report figures (matplotlib, CJK), with text auto-fit."""
import math
import os
import re

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Polygon, Circle, Wedge
from matplotlib.lines import Line2D

plt.rcParams['font.sans-serif'] = ['Noto Sans CJK JP', 'Droid Sans Fallback', 'DejaVu Sans']
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['axes.unicode_minus'] = False

FIGDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figs')

C_BLUE = '#1F4E79'
C_BLUE_L = '#DEEBF7'
C_TEAL = '#1F7A73'
C_TEAL_L = '#DAF0EE'
C_ORANGE = '#B45309'
C_ORANGE_L = '#FDE9D9'
C_RED = '#A61B29'
C_RED_L = '#FBE3E4'
C_GREEN = '#2E6B34'
C_GREEN_L = '#E2EFDA'
C_GREY = '#4A4A4A'
C_GREY_L = '#F2F2F2'
C_YELLOW = '#BF9000'
C_YELLOW_L = '#FFF2CC'
C_PURPLE = '#5B3F8C'
C_PURPLE_L = '#E8E0F3'

PT2CM = 2.54 / 72.0

_CJK = re.compile(r'[\u2e80-\u9fff\uff00-\uffef\u3000-\u303f]')


def _tokens(s):
    """Split text into wrap tokens: CJK chars individually, latin words kept."""
    out = []
    for m in re.finditer(r'[A-Za-z0-9]+[\.\-/:%A-Za-z0-9]*|[^\s]|\s+', s):
        out.append(m.group(0))
    return out


class Canvas:
    def __init__(self, w=16.0, h=9.0, dpi=300):
        self.w, self.h = w, h
        self.fig = plt.figure(figsize=(w / 2.54, h / 2.54), dpi=dpi)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, w)
        self.ax.set_ylim(h, 0)
        self.ax.axis('off')
        self.ax.set_aspect('equal')
        self._renderer = None
        self.geom = []

    # ---------- measurement ----------
    def renderer(self):
        if self._renderer is None:
            self.fig.canvas.draw()
            self._renderer = self.fig.canvas.get_renderer()
        return self._renderer

    def measure(self, s, fs, bold=False):
        t = self.ax.text(-50, -50, s, fontsize=fs, fontweight='bold' if bold else 'normal')
        bb = t.get_window_extent(renderer=self.renderer())
        t.remove()
        return bb.width / self.fig.dpi * 2.54

    def wrap(self, s, max_w, fs, bold=False):
        lines = []
        for para in str(s).split('\n'):
            if para == '':
                lines.append('')
                continue
            cur = ''
            for tok in _tokens(para):
                cand = cur + tok
                if self.measure(cand.strip(), fs, bold) <= max_w or not cur.strip():
                    cur = cand
                else:
                    lines.append(cur.rstrip())
                    cur = tok.strip() if tok.strip() else ''
            lines.append(cur.rstrip())
        return lines

    def fit(self, s, max_w, max_h, fs, bold=False, min_fs=5.8, ls=1.28):
        fs = float(fs)
        while True:
            lines = self.wrap(s, max_w, fs, bold)
            need = len(lines) * fs * ls * PT2CM
            if need <= max_h or fs <= min_fs:
                return lines, fs
            fs -= 0.3

    # ---------- primitives ----------
    def box(self, x, y, w, h, text='', fc='white', ec=C_GREY, lw=1.0, fs=9, tc='black',
            bold=False, radius=0.16, ls='-', alpha=1.0, va='center', ha='center', zorder=2,
            pad=0.10, linespacing=1.30, style=None, rot=0, shrink=True):
        p = FancyBboxPatch((x + pad, y + pad), max(w - 2 * pad, 0.1), max(h - 2 * pad, 0.1),
                           boxstyle=f"round,pad={pad},rounding_size={radius}",
                           fc=fc, ec=ec, lw=lw, ls=ls, alpha=alpha, zorder=zorder)
        self.ax.add_patch(p)
        if text:
            inner_w = w - 2 * pad - 0.22
            inner_h = h - 2 * pad - 0.10
            if shrink:
                lines, fs2 = self.fit(text, inner_w, inner_h, fs, bold, ls=linespacing)
                txt = '\n'.join(lines)
            else:
                fs2, txt = fs, text
            tx = x + w / 2 if ha == 'center' else x + pad + 0.14
            ty = y + h / 2 if va == 'center' else y + pad + 0.08
            self.ax.text(tx, ty, txt, ha=ha, va=va, fontsize=fs2, color=tc,
                         fontweight='bold' if bold else 'normal', zorder=zorder + 1,
                         linespacing=linespacing, rotation=rot, style=style)
        self.geom.append(('box', x, y, x + w, y + h))
        return p

    def rect(self, x, y, w, h, **kw):
        kw.setdefault('radius', 0.02)
        kw.setdefault('pad', 0.0)
        return self.box(x, y, w, h, **kw)

    def text(self, x, y, s, fs=9, ha='center', va='center', color='black', bold=False,
             rot=0, zorder=6, style=None, bbox=None, linespacing=1.30, alpha=1.0):
        return self.ax.text(x, y, s, ha=ha, va=va, fontsize=fs, color=color,
                            fontweight='bold' if bold else 'normal', rotation=rot,
                            zorder=zorder, style=style, bbox=bbox, linespacing=linespacing,
                            alpha=alpha)

    def arrow(self, p1, p2, color=C_BLUE, lw=1.4, style='-|>', rad=0.0, ls='-', shrinkA=2,
              shrinkB=2, zorder=3, ms=9):
        a = FancyArrowPatch(p1, p2, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                            connectionstyle=f"arc3,rad={rad}", ls=ls, shrinkA=shrinkA,
                            shrinkB=shrinkB, zorder=zorder)
        self.ax.add_patch(a)
        return a

    def poly_arrow(self, pts, color=C_BLUE, lw=1.4, zorder=3, ms=9):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        self.ax.add_line(Line2D(xs[:-1], ys[:-1], color=color, lw=lw, zorder=zorder,
                                solid_capstyle='round'))
        self.arrow(pts[-2], pts[-1], color=color, lw=lw, zorder=zorder, ms=ms)

    def line(self, pts, color=C_GREY, lw=1.0, ls='-', zorder=3, marker=None):
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        self.ax.plot(xs, ys, color=color, lw=lw, ls=ls, zorder=zorder, marker=marker,
                     solid_capstyle='round')

    def diamond(self, cx, cy, w, h, text='', fc=C_YELLOW_L, ec=C_YELLOW, fs=8.5, lw=1.0):
        d = Polygon([(cx, cy - h / 2), (cx + w / 2, cy), (cx, cy + h / 2), (cx - w / 2, cy)],
                    closed=True, fc=fc, ec=ec, lw=lw)
        self.ax.add_patch(d)
        lines, fs2 = self.fit(text, w * 0.62, h * 0.6, fs)
        self.ax.text(cx, cy, '\n'.join(lines), ha='center', va='center', fontsize=fs2,
                     zorder=4, linespacing=1.2)
        self.geom.append(('diamond', cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))

    def save(self, name, check=True):
        os.makedirs(FIGDIR, exist_ok=True)
        path = os.path.join(FIGDIR, name)
        if check:
            self.fig.canvas.draw()
            r = self.renderer()
            bad = []
            for t in self.ax.texts:
                bb = t.get_window_extent(renderer=r)
                x0 = bb.x0 / self.fig.dpi * 2.54
                x1 = bb.x1 / self.fig.dpi * 2.54
                y0 = (self.fig.bbox.height - bb.y1) / self.fig.dpi * 2.54
                y1 = (self.fig.bbox.height - bb.y0) / self.fig.dpi * 2.54
                if x0 < -0.15 or y0 < -0.15 or x1 > self.w + 0.15 or y1 > self.h + 0.15:
                    bad.append((t.get_text()[:24], round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)))
            for g in self.geom:
                if g[1] < -0.2 or g[2] < -0.2 or g[3] > self.w + 0.2 or g[4] > self.h + 0.2:
                    bad.append((g[0], round(g[1], 1), round(g[2], 1), round(g[3], 1), round(g[4], 1)))
            if bad:
                print('  WARN overflow in', name, bad[:6])
        self.fig.savefig(path, dpi=300, facecolor='white', bbox_inches='tight', pad_inches=0.05)
        plt.close(self.fig)
        print('saved', path)
        return path
