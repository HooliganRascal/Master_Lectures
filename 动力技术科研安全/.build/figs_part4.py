# -*- coding: utf-8 -*-
"""Part-4 figures: laboratory functional zoning and evacuation design (选做题2)."""
import math
from matplotlib.patches import Arc, Circle
from figlib import *

MW, MH = 36.0, 21.6          # building size in metres


class Plan:
    """Plan drawing on a 0.42 cm/m scale, origin at canvas (ox, oy)."""

    def __init__(self, c, ox=0.70, oy=1.10, s=0.42):
        self.c, self.ox, self.oy, self.s = c, ox, oy, s

    def X(self, m):
        return self.ox + m * self.s

    def Y(self, m):
        return self.oy + m * self.s

    def room(self, x0, y0, x1, y1, label='', fc='white', ec=C_GREY, lw=1.0, fs=7.0,
             bold=False, tc='black', sub='', subfs=5.8, alpha=1.0, zorder=2):
        x, y = self.X(x0), self.Y(y0)
        w, h = (x1 - x0) * self.s, (y1 - y0) * self.s
        self.c.rect(x, y, w, h, text='', fc=fc, ec=ec, lw=lw, radius=0.0, pad=0.0, alpha=alpha, zorder=zorder)
        if label:
            self.c.text(x + w / 2, y + h / 2 - (0.18 if sub else 0), label, fs=fs, ha='center',
                        va='center', bold=bold, color=tc, zorder=zorder + 2)
        if sub:
            self.c.text(x + w / 2, y + h / 2 + 0.34, sub, fs=subfs, ha='center', va='center',
                        color=tc, zorder=zorder + 2)
        return (x, y, w, h)

    def wall(self, x0, y0, x1, y1, lw=2.4, color=C_GREY):
        self.c.line([(self.X(x0), self.Y(y0)), (self.X(x1), self.Y(y1))], color=color, lw=lw)

    def hatch_boundary(self, lw=3.0):
        self.wall(0, 0, MW, 0, lw=lw)
        self.wall(0, MH, MW, MH, lw=lw)
        self.wall(0, 0, 0, MH, lw=lw)
        self.wall(MW, 0, MW, MH, lw=lw)

    def door(self, x, y, w=0.9, direction='up', color='white'):
        """door gap with swing arc"""
        w *= self.s
        px, py = self.X(x), self.Y(y)
        self.c.rect(px, py - 0.06, w, 0.12, text='', fc=color, ec=color, radius=0.0, pad=0.0, zorder=6)
        if direction == 'up':
            self.c.ax.add_patch(Arc((px, py - 0.06), w * 2, w * 2, theta1=270, theta2=360, color=C_GREY, lw=0.6, zorder=6))

    def exit_mark(self, x, y, side='out', label='安全出口'):
        px, py = self.X(x), self.Y(y)
        self.c.rect(px - 0.30, py - 0.16, 0.60, 0.32, text='', fc=C_GREEN, ec=C_GREEN, radius=0.02, pad=0.0, zorder=7)
        self.c.text(px, py, '出', fs=6.2, color='white', bold=True, zorder=8)

    def dim(self, p1, p2, text, off=0.0, color=C_GREY, fs=6.4, vertical=False):
        x1, y1 = self.X(p1[0]), self.Y(p1[1])
        x2, y2 = self.X(p2[0]), self.Y(p2[1])
        self.c.arrow((x1, y1), (x2, y2), color=color, lw=0.7, style='<|-|>', ms=6)
        self.c.text((x1 + x2) / 2, (y1 + y2) / 2 + (0.22 if not vertical else 0), text, fs=fs, color=color)

    def evac(self, pts_m, color=C_GREEN, lw=1.8):
        pts = [(self.X(p[0]), self.Y(p[1])) for p in pts_m]
        self.c.poly_arrow(pts, color=color, lw=lw, ms=11)


def fig_4_1():
    c = Canvas(16.6, 11.4)
    p = Plan(c, oy=1.35)
    p.hatch_boundary(3.2)
    # column grid
    for i in range(1, 5):
        x = i * 7.2
        p.c.line([(p.X(x), p.Y(0)), (p.X(x), p.Y(MH))], color='#C9C9C9', lw=0.6, ls=(0, (5, 3)))
    for j in range(1, 3):
        y = j * 7.2
        p.c.line([(p.X(0), p.Y(y)), (p.X(MW), p.Y(y))], color='#C9C9C9', lw=0.6, ls=(0, (5, 3)))
    for i in range(5):
        for j in range(4):
            c.rect(p.X(i * 7.2) - 0.10, p.Y(j * 7.2) - 0.10, 0.20, 0.20, text='', fc='#404040',
                   ec='#404040', radius=0.0, pad=0.0, zorder=5)
    # existing rooms (existing partition walls, ordinary brick)
    rooms = [(0, 0, 10.8, 8.4, '直连式试验间\n（现为砖混隔墙）', '#F2F2F2'),
             (10.8, 0, 18.0, 8.4, '自由射流试验间', '#F2F2F2'),
             (18.0, 0, 25.2, 8.4, '测控间\n（无观察窗）', '#F2F2F2'),
             (25.2, 0, 28.8, 8.4, '气瓶存放\n（未直通室外）', '#F2F2F2'),
             (28.8, 0, 32.4, 8.4, '化学品与办公\n混用', '#F2F2F2'),
             (32.4, 0, 36.0, 8.4, '杂物间', '#F2F2F2'),
             (0, 11.4, 7.2, 21.6, '装配/焊接间', '#F2F2F2'),
             (7.2, 11.4, 14.4, 21.6, '研究生学习室', '#F2F2F2'),
             (14.4, 11.4, 18.0, 21.6, '泵房/配电', '#F2F2F2'),
             (18.0, 11.4, 25.2, 21.6, '备件/器材库\n（走廊堆放）', '#F2F2F2'),
             (25.2, 11.4, 30.6, 21.6, '会议室', '#F2F2F2'),
             (30.6, 11.4, 36.0, 21.6, '门厅/值班', '#F2F2F2')]
    for x0, y0, x1, y1, lab, fc in rooms:
        p.room(x0, y0, x1, y1, lab, fc=fc, fs=6.4)
    p.room(0, 8.4, MW, 11.4, '', fc='#FFF2CC', ec=C_YELLOW)
    c.text(p.X(18), p.Y(9.9), '既有疏散走廊（净宽 3.0 m，目前堆放器材、自行车）', fs=6.6, color=C_GREY)
    # doors (openings)
    for x in (5.4, 14.4, 21.6, 27.0, 30.6, 34.2, 3.6, 10.8, 16.2, 21.6, 27.9, 33.3):
        p.door(x, 8.4 if x < 25 else 8.4, 1.2)
        p.door(x, 11.4, 1.2)
    p.exit_mark(0.2, 9.9)
    p.exit_mark(35.8, 9.9)
    # problems
    probs = [(0.4, 1.4, '① 试验间与测控间为普通砖墙，无防爆观察窗、无泄爆设计'),
             (0.4, 10.2, '② 走廊净宽被占用，实际通行宽度不足 1.2 m'),
             (25.6, 7.9, '③ 气瓶存放间未直通室外，且与化学品混放'),
             (29.2, 1.4, '④ 化学品与办公混用，无独立库房'),
             (18.4, 19.2, '⑤ 备件库与走廊堆放，影响疏散')]
    for x, y, t in probs:
        c.text(p.X(x), p.Y(y), t, fs=6.2, color=C_RED, ha='left', zorder=9)
    # dimensions
    p.dim((0, MH + 1.1), (MW, MH + 1.1), '总长 36.0 m（5×7.2 m 柱距）')
    p.dim((MW + 1.1, 0), (MW + 1.1, MH), '总宽 21.6 m', vertical=True)
    c.text(8.3, 0.40, '图例：■ 框架柱（400×400）  —— 承重/隔墙  灰色填充为现状普通砖混隔墙',
           fs=6.6, color=C_GREY)
    c.text(8.3, 0.90, '现状：单层实验楼，钢筋混凝土框架结构，建筑面积 777.6 m²，耐火等级二级',
           fs=7.2, color=C_BLUE, bold=True)
    return c.save('fig4_1.png')


def fig_4_2():
    c = Canvas(16.6, 11.6)
    p = Plan(c, oy=1.60)
    p.hatch_boundary(3.2)
    zones = [
        # test zone
        (0, 0, 10.8, 8.4, '直连式试验间 A101（防爆间）', '#FBE3E4', C_RED, '■ 火灾爆炸危险区\n■ 定员 ≤ 8 人'),
        (10.8, 0, 14.4, 8.4, '前室', '#FBE3E4', C_RED, ''),
        (14.4, 0, 21.6, 8.4, '自由射流试验间\nA102（防爆）', '#FBE3E4', C_RED, '■ 火灾爆炸危险区'),
        (21.6, 0, 25.2, 8.4, '测控间\nA103\n正压/观察窗', '#DEEBF7', C_BLUE, '■ 指挥/观察位\n■ 双出口'),
        (25.2, 0, 28.8, 8.4, '气瓶间\nA104', '#FDE9D9', C_ORANGE, '高压气瓶'),
        (28.8, 0, 32.4, 8.4, '燃料库\nA105', '#FDE9D9', C_ORANGE, '≤ 20 L'),
        (32.4, 0, 36.0, 8.4, '危废暂存\nA106', '#FDE9D9', C_ORANGE, '分类暂存'),
        (0, 11.4, 7.2, 21.6, '装配/准备间 A107', '#F8FBF5', C_GREEN, '■ 工装、装配'),
        (7.2, 11.4, 14.4, 21.6, '值班/学习室 A108', '#E2EFDA', C_GREEN, '■ 办公（与实验区分开）'),
        (14.4, 11.4, 18.0, 21.6, '冷却泵房 A109', '#DEEBF7', C_BLUE, '■ 水泵、水箱'),
        (18.0, 11.4, 21.6, 21.6, '配电间 A110', '#DEEBF7', C_BLUE, '■ 总配电、应急电源'),
        (21.6, 11.4, 25.2, 21.6, '更衣/PPE A111', '#E2EFDA', C_GREEN, '■ 更衣、PPE 柜'),
        (25.2, 11.4, 30.6, 21.6, '会议室 A112\n（安全培训）', '#E2EFDA', C_GREEN, '■ 培训、班前会'),
        (30.6, 11.4, 36.0, 21.6, '门厅/值班 A113\n（安全信息牌）', '#E2EFDA', C_GREEN, '■ 人员登记'),
    ]
    for x0, y0, x1, y1, lab, fc, ec, sub in zones:
        p.room(x0, y0, x1, y1, lab, fc=fc, ec=ec, fs=6.3, sub=sub, subfs=5.2)
    # corridor
    p.room(0, 8.4, MW, 11.4, '主疏散走廊（净宽 3.0 m，两侧 1.2 m 范围内严禁堆放）', fc='#FFF2CC', ec=C_YELLOW, fs=6.8)
    # fire compartment / explosion boundary
    c.line([(p.X(0), p.Y(8.4)), (p.X(25.2), p.Y(8.4))], color=C_RED, lw=3.2, ls=(0, (1, 0)))
    c.text(p.X(12.6), p.Y(8.75), '防爆墙（200 mm 钢筋混凝土，耐火极限 ≥ 3 h）', fs=6.2, color=C_RED)
    # venting walls
    for x0, x1 in [(0.5, 10.3), (14.9, 21.1)]:
        c.line([(p.X(x0), p.Y(0)), (p.X(x1), p.Y(0))], color='#2F5597', lw=4.2)
    c.text(p.X(5.4), p.Y(-0.55), '轻质泄爆外墙（泄压面积 ≥ 0.05 m²/m³）', fs=6.2, color='#2F5597')
    c.text(p.X(18.0), p.Y(-0.55), '轻质泄爆外墙', fs=6.2, color='#2F5597')
    # legend
    leg = [(C_RED, '#FBE3E4', 'Ⅰ 试验区（爆炸/火灾危险）'), (C_ORANGE, '#FDE9D9', 'Ⅱ 危险源储存区'),
           (C_BLUE, '#DEEBF7', 'Ⅲ 控制/公用工程区'), (C_GREEN, '#E2EFDA', 'Ⅳ 辅助与办公区'),
           (C_YELLOW, '#FFF2CC', 'Ⅴ 疏散与交通空间')]
    for i, (e, f, t) in enumerate(leg):
        x = 0.72 + (i % 3) * 5.5
        y = 10.75 + (i // 3) * 0.40
        c.rect(x, y, 0.30, 0.22, text='', fc=f, ec=e, radius=0.0, pad=0.0)
        c.text(x + 0.38, y + 0.11, t, fs=6.2, ha='left', color=C_GREY)
    c.text(8.3, 0.55, '注：分区原则为“危险源集中、人员分离、物流单向”，办公与实验人流不交叉',
           fs=6.8, color=C_GREY)
    c.text(8.3, 1.02, '功能分区与防火、防爆分区一致：试验区为独立防火分区（≤ 4000 m²），'
                      '危险源储存区靠外墙布置并直通室外', fs=6.6, color=C_BLUE)
    return c.save('fig4_2.png')


def fig_4_3():
    c = Canvas(16.6, 11.8)
    p = Plan(c, oy=1.45)
    p.hatch_boundary(3.2)
    # room outlines (light)
    rects = [(0, 0, 10.8, 8.4, 'A101 试验间'), (10.8, 0, 14.4, 8.4, '前室'),
             (14.4, 0, 21.6, 8.4, 'A102 试验间'), (21.6, 0, 25.2, 8.4, 'A103 测控'),
             (25.2, 0, 28.8, 8.4, 'A104 气瓶'), (28.8, 0, 32.4, 8.4, 'A105 燃料库'),
             (32.4, 0, 36.0, 8.4, 'A106 危废'),
             (0, 11.4, 7.2, 21.6, 'A107 装配'), (7.2, 11.4, 14.4, 21.6, 'A108 值班/学习'),
             (14.4, 11.4, 18.0, 21.6, 'A109 泵房'), (18.0, 11.4, 21.6, 21.6, 'A110 配电'),
             (21.6, 11.4, 25.2, 21.6, 'A111 更衣'), (25.2, 11.4, 30.6, 21.6, 'A112 会议室'),
             (30.6, 11.4, 36.0, 21.6, 'A113 门厅')]
    for x0, y0, x1, y1, lab in rects:
        p.room(x0, y0, x1, y1, lab, fc='#FAFAFA', fs=5.4)
    p.room(0, 8.4, MW, 11.4, '', fc='#FFF2CC', ec=C_YELLOW)
    c.text(p.X(7.0), p.Y(9.9), '主疏散走廊', fs=7.2, bold=True, color=C_GREY)
    # exits
    for x, y in [(0.45, 9.9), (35.55, 9.9)]:
        p.exit_mark(x, y)
    # additional egress: A101 north explosion door, A107 west door
    c.rect(p.X(4.8), p.Y(0) - 0.16, 0.55, 0.32, text='出', fc=C_GREEN, ec=C_GREEN, tc='white', fs=6.0, radius=0.02)
    c.rect(p.X(0) - 0.50, p.Y(17.0), 0.32, 0.55, text='出', fc=C_GREEN, ec=C_GREEN, tc='white', fs=6.0, radius=0.02)
    # evacuation routes
    r1 = [(5.4, 4.0), (5.4, 8.2), (5.4, 9.9), (0.6, 9.9)]
    r2 = [(18.0, 4.0), (18.0, 8.2), (18.0, 9.9), (35.4, 9.9)]
    r3 = [(23.4, 5.5), (23.4, 8.2), (23.4, 9.9), (21.8, 9.9)]
    r4 = [(3.6, 16.5), (3.6, 11.6), (3.6, 9.9), (0.6, 9.9)]
    r5 = [(10.8, 16.5), (10.8, 11.6), (10.8, 9.9), (0.6, 9.9)]
    r6 = [(27.9, 16.5), (27.9, 11.6), (27.9, 9.9), (35.4, 9.9)]
    r7 = [(33.3, 16.5), (33.3, 11.6), (33.3, 9.9), (35.4, 9.9)]
    r8 = [(16.2, 16.5), (16.2, 11.6), (16.2, 9.9), (0.6, 9.9)]
    r9 = [(19.8, 16.5), (19.8, 11.6), (19.8, 9.9), (35.4, 9.9)]
    for r in (r1, r2, r3, r4, r5, r6, r7, r8, r9):
        p.evac(r)
    # distance notes
    notes = [(5.4, 6.2, '最远点→西出口\n直线 16.8 m'),
             (33.0, 5.0, '最远点→东出口\n直线 12.6 m'),
             (16.2, 19.6, '南侧最远点→\n最近出口 24.3 m')]
    for x, y, t in notes:
        c.text(p.X(x), p.Y(y), t, fs=6.0, color=C_GREEN)
    # exit width note
    c.text(p.X(18.0), p.Y(10.6), '各安全出口净宽 ≥ 1.20 m，向疏散方向开启', fs=6.4, color=C_RED)
    c.text(8.3, 0.55, '疏散设计依据 GB 50016-2014（2018 年版）第 3.7 节：单层丙类厂房任一点至最近安全出口'
                      '直线距离 ≤ 80 m；安全出口 ≥ 2 个且间距 ≥ 5 m', fs=6.4, color=C_GREY)
    c.text(8.3, 0.22, '本方案最远疏散距离 24.3 m ＜ 80 m，满足要求；疏散走道净宽 3.0 m ＞ 1.40 m，满足要求',
           fs=6.4, color=C_BLUE, bold=True)
    c.text(8.3, 11.05, '图例：→ 疏散路线   ■ 安全出口   疏散指示标志设于走廊两侧距地 0.5 m 处，间距 ≤ 20 m',
           fs=6.4, color=C_GREY)
    return c.save('fig4_3.png')


def fig_4_4():
    c = Canvas(16.6, 11.4)
    p = Plan(c, oy=1.15)
    p.hatch_boundary(3.0)
    rects = [(0, 0, 10.8, 8.4, 'A101 试验间'), (10.8, 0, 14.4, 8.4, '前室'),
             (14.4, 0, 21.6, 8.4, 'A102 试验间'), (21.6, 0, 25.2, 8.4, 'A103 测控'),
             (25.2, 0, 28.8, 8.4, 'A104 气瓶'), (28.8, 0, 32.4, 8.4, 'A105 燃料库'),
             (32.4, 0, 36.0, 8.4, 'A106 危废'),
             (0, 11.4, 7.2, 21.6, 'A107 装配'), (7.2, 11.4, 14.4, 21.6, 'A108 值班'),
             (14.4, 11.4, 18.0, 21.6, 'A109 泵房'), (18.0, 11.4, 21.6, 21.6, 'A110 配电'),
             (21.6, 11.4, 25.2, 21.6, 'A111 更衣'), (25.2, 11.4, 30.6, 21.6, 'A112 会议室'),
             (30.6, 11.4, 36.0, 21.6, 'A113 门厅')]
    for x0, y0, x1, y1, lab in rects:
        p.room(x0, y0, x1, y1, lab, fc='#FAFAFA', fs=5.8)
    p.room(0, 8.4, MW, 11.4, '', fc='#FFF2CC', ec=C_YELLOW)
    # fire facilities: extinguishers
    ext = [(1.5, 1.0), (1.5, 7.0), (5.5, 1.0), (9.5, 7.0), (15.5, 1.0), (15.5, 7.0), (19.5, 1.0),
           (23.5, 7.0), (26.5, 1.2), (26.5, 7.0), (30.0, 1.2), (34.0, 7.0),
           (1.5, 12.5), (1.5, 20.0), (6.0, 20.0), (9.5, 12.5), (13.0, 20.0), (16.0, 12.5),
           (19.5, 20.0), (24.5, 12.5), (26.5, 20.0), (29.5, 12.5), (33.5, 20.0)]
    for x, y in ext:
        c.rect(p.X(x) - 0.12, p.Y(y) - 0.12, 0.24, 0.24, text='', fc=C_RED, ec='white', lw=0.6, radius=0.02, pad=0.0)
    # hydrants
    for x, y in [(0.6, 8.55), (12.0, 8.55), (23.0, 8.55), (34.4, 8.55), (0.6, 11.25), (18.0, 11.25), (30.0, 11.25)]:
        c.rect(p.X(x) - 0.16, p.Y(y) - 0.16, 0.32, 0.32, text='S', fc='#C00000', ec='white', tc='white', fs=5.6,
               radius=0.02, pad=0.0)
    # gas detectors
    for x, y in [(26.6, 2.0), (26.6, 6.0), (30.0, 2.0), (30.0, 6.0), (23.0, 2.5), (18.0, 3.5)]:
        c.text(p.X(x), p.Y(y), '◉', fs=7.5, color=C_PURPLE)
    # alarms
    for x, y in [(5.4, 8.7), (18.0, 8.7), (27.0, 8.7), (33.3, 8.7), (5.4, 11.1), (18.0, 11.1), (30.0, 11.1)]:
        c.text(p.X(x), p.Y(y), '♨', fs=7.2, color=C_ORANGE)
    # emergency lighting / exit signs
    for x in (2.0, 8.0, 14.0, 20.0, 26.0, 32.0):
        c.text(p.X(x), p.Y(9.45), '灯', fs=5.6, color=C_GREEN)
        c.text(p.X(x), p.Y(10.55), '灯', fs=5.6, color=C_GREEN)
    # eyewash, first aid, PPE
    c.text(p.X(28.0), p.Y(7.85), '▲ 洗眼器', fs=5.8, color=C_TEAL)
    c.text(p.X(13.0), p.Y(20.9), '▲ 洗眼器', fs=5.8, color=C_TEAL)
    c.text(p.X(21.9), p.Y(20.9), '＋ 急救箱/PPE', fs=5.8, color=C_TEAL)
    c.text(p.X(31.0), p.Y(20.9), '＋ 急救箱', fs=5.8, color=C_TEAL)
    # legend
    items = [('■ 手提式干粉灭火器（4 kg ABC，每处 2 具）', C_RED),
             ('S 室内消火栓（含消防软管卷盘）', '#C00000'),
             ('◉ 可燃气体/氧气浓度探测器', C_PURPLE),
             ('♨ 手动火灾报警按钮 + 声光警报器', C_ORANGE),
             ('灯 应急照明灯 / 疏散指示标志', C_GREEN),
             ('▲ 洗眼器  ＋ 急救箱与 PPE', C_TEAL)]
    for i, (t, col) in enumerate(items):
        x = 0.75 + (i % 3) * 5.35
        y = 10.55 + (i // 3) * 0.36
        c.text(x, y, t, fs=6.2, ha='left', color=col)
    c.text(8.3, 0.40, '配置原则：灭火器保护距离 ≤ 20 m（中危险级）、消火栓充实水柱 ≥ 10 m；'
                      '报警与联锁信号统一送至测控间与门厅值班室', fs=6.4, color=C_GREY)
    c.text(8.3, 0.90, '消防设施依据 GB 50016-2014（2018 年版）与 JY/T 0616-2023《高等学校实验室消防安全管理规范》配置',
           fs=6.4, color=C_BLUE)
    return c.save('fig4_4.png')


def fig_4_5():
    c = Canvas(16.6, 9.6)
    # gas cylinder room detail plan
    ox, oy, s = 0.80, 1.45, 1.05
    def X(m):
        return ox + m * s
    def Y(m):
        return oy + m * s
    c.rect(X(0), Y(0), 9.0 * s, 5.4 * s, text='', fc='#FFF9F4', ec=C_ORANGE, lw=2.0, radius=0.0, pad=0.0)
    c.text(X(4.5), Y(0.18), '气瓶间 A104（平面，单位：m）', fs=8.0, bold=True, color=C_ORANGE)
    # partitions: 可燃气体 / 助燃气体 / 惰性
    c.line([(X(3.0), Y(0.8)), (X(3.0), Y(5.2))], color=C_GREY, lw=2.0)
    c.line([(X(3.0), Y(3.0)), (X(9.0), Y(3.0))], color=C_GREY, lw=2.0)
    c.text(X(1.5), Y(4.75), '可燃气体组\n（C2H4、煤油蒸气）', fs=6.4, color=C_RED)
    c.text(X(6.0), Y(5.05), '助燃/氧化性气体组（O2、空气）', fs=6.4, color=C_BLUE)
    c.text(X(6.0), Y(4.62), '惰性气体组（N2、He）', fs=6.4, color=C_GREY)
    # cylinders (circles)
    def cyl(x, y, label, col):
        c.ax.add_patch(Circle((X(x), Y(y)), 0.13, fc=col, ec='white', lw=0.8, zorder=5))
        c.text(X(x), Y(y) + 0.26, label, fs=4.4, color=C_GREY)
    for i in range(4):
        cyl(0.6, 1.3 + i * 0.85, 'C', '#E8B4B8')
    for i in range(3):
        cyl(1.6, 1.3 + i * 0.85, 'C', '#E8B4B8')
    for i in range(4):
        cyl(4.0 + (i % 2) * 1.1, 0.9 + (i // 2) * 1.0, 'O', '#BDD7EE')
        cyl(6.9 + (i % 2) * 1.1, 0.9 + (i // 2) * 1.0, 'O', '#BDD7EE')
    for i in range(4):
        cyl(4.0 + (i % 2) * 1.1, 3.6 + (i // 2) * 1.0, 'N', '#D9D9D9')
        cyl(7.9, 3.6 + i * 0.4, 'N', '#D9D9D9')
    # wall openings / doors
    c.rect(X(3.4) - 0.06, Y(5.4) - 0.10, 1.2, 0.20, text='', fc='white', ec=C_GREY, lw=1.0, pad=0.0)
    c.text(X(4.6), Y(5.72), '门（向外开启，乙级防火门）', fs=5.8, color=C_GREY, ha='left')
    c.rect(X(3.0) - 0.12, Y(2.2), 0.24, 0.9, text='', fc='white', ec=C_GREY, lw=1.0, pad=0.0)
    c.text(X(2.9), Y(1.9), '防火墙\n（≥3 h）', fs=5.4, color=C_GREY)
    # ventilation and detection
    c.text(X(8.55), Y(1.6), '防爆\n排风扇\n12 次/h', fs=5.6, color=C_TEAL, rot=90)
    c.text(X(8.55), Y(4.0), '百叶进风\n（下侧）', fs=5.6, color=C_TEAL, rot=90)
    c.text(X(5.0), Y(2.75), '◉ 泄漏探测器（距地 0.3 m 与 2.0 m 各 1 只，报警联锁排风）', fs=5.8, color=C_PURPLE)
    c.text(X(0.25), Y(0.70), '▲ 每只气瓶设防倾倒链；瓶间距 ≥ 0.1 m；主通道 ≥ 1.2 m', fs=5.4, color=C_RED, ha='left')
    c.ax.add_patch(Circle((X(1.1), Y(0.9)), 0.28, fc='none', ec=C_RED, lw=0.8, ls=':'))
    c.text(X(1.1), Y(0.75), '总阀/汇流排', fs=5.2, color=C_RED)

    # right: safety requirements list
    c.box(10.35, 1.20, 5.95, 7.30,
          '气瓶间安全技术要求\n\n'
          '① 直通室外，独立房间，耐火等级不低于二级，地面不燃、不发火花；\n'
          '② 可燃气体与助燃气体分室（或设防火墙）存放，间距 ≥ 2 m；\n'
          '③ 空瓶、实瓶分区并有明显标识，周转量不超过 1 天用量；\n'
          '④ 强制排风 ≥ 12 次/h，排风口设于近地面（液化气）与近顶部（轻质气体）；\n'
          '⑤ 电气设备防爆等级不低于 ExdⅡBT4，照明、开关、风机均为防爆型；\n'
          '⑥ 设可燃气体与氧气浓度报警器，报警值：25% LEL / 23.5% O2 体积分数；\n'
          '⑦ 瓶体漆色与字样符合气瓶安全技术规程，严禁混装、超期未检；\n'
          '⑧ 减压器、软管、卡箍定期检查，氧气系统严禁沾油；\n'
          '⑨ 门外设“严禁烟火”标志、灭火器 2 具，室内设洗眼器与紧急冲淋（如涉及腐蚀性介质）。',
          fc='#F7FBFF', ec=C_BLUE, fs=6.8, radius=0.05, ha='left', va='top')
    return c.save('fig4_5.png')


if __name__ == '__main__':
    fig_4_1(); fig_4_2(); fig_4_3(); fig_4_4(); fig_4_5()
