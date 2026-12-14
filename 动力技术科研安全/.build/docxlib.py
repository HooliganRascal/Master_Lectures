# -*- coding: utf-8 -*-
"""Minimal docx builder helpers on top of python-docx."""
import math
import os

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor, Emu

CN_BODY = '宋体'
CN_HEAD = '黑体'
EN_BODY = 'Times New Roman'

PT2CM = 2.54 / 72.0

# page geometry (A4, 2.5 cm margins)
PAGE_W, PAGE_H = 21.0, 29.7
MARGIN_TB, MARGIN_LR = 2.5, 2.5
TEXT_W = PAGE_W - 2 * MARGIN_LR          # 16.0 cm
TEXT_H = PAGE_H - 2 * MARGIN_TB - 1.0    # minus header/footer allowance


def set_run(run, size=12, bold=False, cn=CN_BODY, en=EN_BODY, color=None, italic=False,
            caps=False, spacing=None):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = en
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn('w:rFonts'))
    if rfonts is None:
        rfonts = OxmlElement('w:rFonts')
        rpr.append(rfonts)
    rfonts.set(qn('w:ascii'), en)
    rfonts.set(qn('w:hAnsi'), en)
    rfonts.set(qn('w:eastAsia'), cn)
    if color:
        run.font.color.rgb = RGBColor.from_string(color)
    if caps:
        run.font.all_caps = True
    if spacing is not None:
        sp = OxmlElement('w:spacing')
        sp.set(qn('w:val'), str(int(spacing * 20)))
        rpr.append(sp)
    return run


def set_para(p, first_line_chars=0, before=0, after=0, line=1.5, align='justify',
             keep_next=False, left_chars=0, space_rule='auto', outline=None, indent_cm=None):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    if line:
        pf.line_spacing = line
    align_map = {'justify': WD_ALIGN_PARAGRAPH.JUSTIFY, 'center': WD_ALIGN_PARAGRAPH.CENTER,
                 'left': WD_ALIGN_PARAGRAPH.LEFT, 'right': WD_ALIGN_PARAGRAPH.RIGHT,
                 'both': WD_ALIGN_PARAGRAPH.JUSTIFY, 'distribute': WD_ALIGN_PARAGRAPH.DISTRIBUTE}
    pf.alignment = align_map.get(align, WD_ALIGN_PARAGRAPH.JUSTIFY)
    pPr = p._element.get_or_add_pPr()
    ind = pPr.find(qn('w:ind'))
    if ind is None:
        ind = OxmlElement('w:ind')
        pPr.append(ind)
    if first_line_chars:
        ind.set(qn('w:firstLineChars'), str(int(first_line_chars * 100)))
        ind.set(qn('w:firstLine'), str(int(first_line_chars * 240)))
    if left_chars:
        ind.set(qn('w:leftChars'), str(int(left_chars * 100)))
        ind.set(qn('w:left'), str(int(left_chars * 240)))
    if indent_cm is not None:
        ind.set(qn('w:firstLine'), str(int(indent_cm * 567)))
        ind.set(qn('w:firstLineChars'), '0')
    if keep_next:
        pf.keep_with_next = True
    if outline is not None:
        el = OxmlElement('w:outlineLvl')
        el.set(qn('w:val'), str(outline))
        pPr.append(el)
    # remove default styles that fight with our settings
    snap = pPr.find(qn('w:snapToGrid'))
    if snap is None:
        snap = OxmlElement('w:snapToGrid')
        snap.set(qn('w:val'), '0')
        pPr.append(snap)
    return p


def shade(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def cell_margins(table, top=40, bottom=40, left=80, right=80):
    tblPr = table._tbl.tblPr
    mar = OxmlElement('w:tblCellMar')
    for k, v in (('top', top), ('left', left), ('bottom', bottom), ('right', right)):
        el = OxmlElement('w:' + k)
        el.set(qn('w:w'), str(v))
        el.set(qn('w:type'), 'dxa')
        mar.append(el)
    tblPr.append(mar)


def table_borders(table, sz=6, color='808080'):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + edge)
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:space'), '0')
        el.set(qn('w:color'), color)
        borders.append(el)
    tblPr.append(borders)


def repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader')
    el.set(qn('w:val'), 'true')
    trPr.append(el)


def keep_row_together(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:cantSplit')
    el.set(qn('w:val'), 'true')
    trPr.append(el)


def add_field(paragraph, instr, placeholder='1', size=9, color=None):
    run = paragraph.add_run()
    fld = OxmlElement('w:fldChar')
    fld.set(qn('w:fldCharType'), 'begin')
    run._r.append(fld)
    run2 = paragraph.add_run()
    it = OxmlElement('w:instrText')
    it.set(qn('xml:space'), 'preserve')
    it.text = instr
    run2._r.append(it)
    run3 = paragraph.add_run()
    fld2 = OxmlElement('w:fldChar')
    fld2.set(qn('w:fldCharType'), 'separate')
    run3._r.append(fld2)
    r4 = paragraph.add_run(placeholder)
    run5 = paragraph.add_run()
    fld3 = OxmlElement('w:fldChar')
    fld3.set(qn('w:fldCharType'), 'end')
    run5._r.append(fld3)
    for r in (run, run2, run3, r4, run5):
        set_run(r, size=size, cn=CN_BODY, en=EN_BODY, color=color)


def para_border(p, edge='bottom', sz=6, color='808080'):
    pPr = p._element.get_or_add_pPr()
    pbdr = pPr.find(qn('w:pBdr'))
    if pbdr is None:
        pbdr = OxmlElement('w:pBdr')
        pPr.append(pbdr)
    el = OxmlElement('w:' + edge)
    el.set(qn('w:val'), 'single')
    el.set(qn('w:sz'), str(sz))
    el.set(qn('w:space'), '1')
    el.set(qn('w:color'), color)
    pbdr.append(el)


def set_update_fields(doc):
    settings = doc.settings.element
    el = OxmlElement('w:updateFields')
    el.set(qn('w:val'), 'true')
    settings.append(el)


def char_units(s):
    """Approximate number of full-width character units."""
    u = 0.0
    for ch in s:
        if ord(ch) < 128:
            u += 0.52
        else:
            u += 1.0
    return u


def text_lines(s, chars_per_line):
    if not s:
        return 1
    n = char_units(s)
    return max(1, int(math.ceil(n / chars_per_line)))
