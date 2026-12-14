# -*- coding: utf-8 -*-
"""Part-3 figures: laboratory safety culture (选做题1)."""
import math
from figlib import *


def fig_3_1():
    c = Canvas(16.2, 9.2)
    rows = [
        ('理念层\n（内隐、不可见）', '安全愿景：让每一次点火都“可预期、可控制、可追溯”\n安全价值观：人的生命高于试验数据，隐患即事故\n行为准则：不培训不上岗、不确认不操作、不闭环不放过',
         '《安全手册》开篇、安全教育第一课、\n安全宣誓与承诺签名', '#7F1D1D', '#FBE3E4'),
        ('制度层\n（成文、刚性）', '分级分类与风险分级管控、项目风险评估、作业许可、\n变更管理、检查与考核、奖惩与举报',
         '制度汇编、责任书、考核办法、\n安全风险清单', C_BLUE, C_BLUE_L),
        ('行为层\n（可见、可练）', '班前会“三查三讲”、双人确认与口令复诵、隐患随手拍、\n演练与复盘、师徒帮带',
         '检查表、隐患台账、演练记录、\n视频回放', C_TEAL, C_TEAL_L),
        ('物态层\n（外显、可视化）', '安全标志与色彩系统、分区与疏散标识、PPE 与工装、\n文化长廊与警示墙、设备状态看板',
         '标识系统、文化长廊、\n安全信息牌、看板', C_ORANGE, C_ORANGE_L),
    ]
    y = 0.68
    for i, (name, content, carrier, c1, c2) in enumerate(rows):
        h = 2.00
        c.box(0.30, y, 2.55, h, name, fc=c1, ec=c1, tc='white', bold=True, fs=8.8, radius=0.06)
        c.box(2.95, y, 8.55, h, content, fc=c2, ec=c1, fs=7.4, radius=0.06, ha='left')
        c.box(11.60, y, 4.30, h, carrier, fc='white', ec=c1, fs=7.2, radius=0.06, ha='left')
        y += h + 0.08
    c.text(5.95, 0.32, '安全文化内容', fs=8.2, bold=True, color=C_GREY)
    c.text(13.75, 0.32, '主要载体与外化形式', fs=8.2, bold=True, color=C_GREY)
    c.arrow((0.13, 8.55), (0.13, 0.85), color=C_RED, lw=1.2, ms=9)
    c.text(0.04, 4.70, '由内而外', fs=7.2, color=C_RED, rot=90)
    return c.save('fig3_1.png')


def fig_3_2():
    c = Canvas(16.2, 9.0)
    # four sign types
    gx = [1.10, 5.00, 8.90, 12.80]
    cy = 1.95
    # prohibitory: red circle + slash
    c.ax.add_patch(Circle((gx[0] + 1.10, cy), 0.92, fc='white', ec=C_RED, lw=6))
    c.line([(gx[0] + 0.45, cy - 0.65), (gx[0] + 1.75, cy + 0.65)], color=C_RED, lw=6)
    c.text(gx[0] + 1.10, cy, '禁', fs=26, color='#333333', alpha=0.85)
    # warning: yellow triangle
    c.ax.add_patch(Polygon([(gx[1] + 1.10, cy - 0.95), (gx[1] + 2.10, cy + 0.80), (gx[1] + 0.10, cy + 0.80)],
                           closed=True, fc=C_YELLOW_L, ec=C_YELLOW, lw=6))
    c.text(gx[1] + 1.10, cy + 0.28, '警', fs=22, color='#333333', alpha=0.85)
    # mandatory: blue circle
    c.ax.add_patch(Circle((gx[2] + 1.10, cy), 0.92, fc=C_BLUE, ec=C_BLUE, lw=2))
    c.text(gx[2] + 1.10, cy, '令', fs=26, color='white')
    # safe condition: green square
    c.rect(gx[3] + 0.20, cy - 0.90, 1.80, 1.80, text='', fc=C_GREEN, ec=C_GREEN, radius=0.02)
    c.text(gx[3] + 1.10, cy, '提示', fs=20, color='white')

    labels = ['禁止标志（红 / 圆形加斜杠）\n禁止烟火、禁止吸烟、禁止动用明火',
              '警告标志（黄 / 正三角形）\n当心高压、当心灼伤、当心触电',
              '指令标志（蓝 / 圆形）\n必须戴护目镜、必须穿防护服',
              '提示标志（绿 / 正方形）\n安全出口、急救箱、洗眼器']
    for i, t in enumerate(labels):
        c.box(gx[i] - 0.15, 3.10, 3.55, 1.05, t, fc='white', ec=C_GREY, fs=7.0, radius=0.05)

    # color system
    c.text(0.35, 4.55, '实验室安全色彩与语义系统（依据 GB 2894-2008 的规定色）', fs=8.6, bold=True,
           color=C_GREY, ha='left')
    pal = [(C_RED, '红 #A61B29', '禁止 / 消防 / 紧急停止'),
           (C_YELLOW, '黄 #BF9000', '警告 / 注意 / 高压'),
           (C_BLUE, '蓝 #1F4E79', '指令 / 指示 / 信息'),
           (C_GREEN, '绿 #2E6B34', '安全 / 疏散 / 急救'),
           ('#7F7F7F', '灰 #7F7F7F', '辅助 / 设备本体 / 文字')]
    for i, (col, name, mean) in enumerate(pal):
        x = 0.40 + i * 3.15
        c.rect(x, 4.80, 0.50, 0.50, text='', fc=col, ec=col, radius=0.02)
        c.text(x + 0.62, 4.92, name, fs=6.6, ha='left')
        c.text(x + 0.62, 5.18, mean, fs=6.2, ha='left', color=C_GREY)
    c.box(0.35, 5.60, 15.50, 3.20,
          '设计原则\n'
          '① 一致性：同一含义在全实验室使用同一图形、同一颜色，禁止自创“花式”标识；\n'
          '② 层级性：入口处为“一级警示”（风险等级牌、安全信息牌），房间内为“二级提醒”（设备警示、操作提示），工位处为“三级确认”（开关标签、阀门编号）；\n'
          '③ 可读性：标识底边距地 1.8~2.2 m，字高 ≥ 30 mm，观察距离 3 m 内可辨；与背景对比度 ≥ 3:1；\n'
          '④ 时效性：新增危险源 3 个工作日内补充标识，变更或取消危险源时同步撤除，避免“僵尸标识”；\n'
          '⑤ 美观性：统一版式（左图形、右文字、下编号），材质统一（铝板贴膜/亚克力），与实验室整体色调协调；\n'
          '⑥ 实效性：每个标识均对应一条可执行的动作（禁止→不得进入；指令→必须佩戴；提示→由此疏散）。',
          fc='#F7FBFF', ec=C_BLUE, fs=7.4, radius=0.05, ha='left')
    return c.save('fig3_2.png')


def fig_3_3():
    c = Canvas(16.2, 10.2)
    # --- elevation strip (corridor wall)
    c.text(0.35, 0.55, '（a）疏散走廊北侧墙面文化长廊立面示意（长 12 m，高 2.8 m）', fs=8.2,
           bold=True, color=C_GREY, ha='left')
    c.rect(0.40, 0.90, 15.40, 3.30, text='', fc='#FAFAFA', ec=C_GREY, lw=1.0, radius=0.0)
    panels = [('安全愿景墙\n“零伤害·零事故”', 0.55, 2.55, '#7F1D1D', 'white'),
              ('实验室安全\n风险地图', 3.25, 2.35, C_RED_L, C_RED),
              ('操作规程\n二维码矩阵', 5.75, 2.55, C_BLUE_L, C_BLUE),
              ('事故案例\n警示墙', 8.45, 2.85, C_YELLOW_L, C_YELLOW),
              ('应急处置\n流程卡', 11.45, 2.25, C_TEAL_L, C_TEAL),
              ('安全之星\n荣誉榜', 13.85, 1.85, C_GREEN_L, C_GREEN)]
    for t, x, w, fc, ec in panels:
        c.box(x, 1.15, w, 2.70, t, fc=fc, ec=ec, fs=7.4, radius=0.04)
    # skirting / floor line
    c.line([(0.40, 4.15), (15.80, 4.15)], color=C_GREY, lw=2.0)
    c.text(0.45, 4.42, '地面', fs=6.0, color=C_GREY, ha='left')
    c.text(15.70, 4.42, '吊顶（灯具、应急照明）', fs=6.0, color=C_GREY, ha='right')

    # --- plan strip
    c.text(0.35, 5.15, '（b）标识与设施点位平面示意（A101 试验间—走廊—测控间局部）', fs=8.2,
           bold=True, color=C_GREY, ha='left')
    c.rect(0.40, 5.55, 6.30, 4.20, text='', fc='#FDF3F3', ec=C_RED, lw=1.0, radius=0.0)
    c.text(3.55, 5.85, '试验间 A101', fs=7.8, bold=True, color=C_RED)
    c.rect(7.00, 5.55, 4.30, 4.20, text='', fc='#F7FBFF', ec=C_BLUE, lw=1.0, radius=0.0)
    c.text(9.15, 5.85, '测控间 A103', fs=7.8, bold=True, color=C_BLUE)
    c.rect(11.60, 5.55, 4.20, 4.20, text='', fc='#F8FBF5', ec=C_GREEN, lw=1.0, radius=0.0)
    c.text(13.70, 5.85, '装配间 A104', fs=7.8, bold=True, color=C_GREEN)
    # symbols
    marks = [(1.30, 6.60, '▲ 当心高压', C_YELLOW), (1.30, 7.60, '▲ 当心灼伤', C_YELLOW),
             (1.30, 8.60, '⛔ 禁止烟火', C_RED), (4.20, 6.60, '● 必须戴护目镜', C_BLUE),
             (4.20, 7.60, '■ 灭火器', C_RED), (4.20, 8.60, '■ 洗眼器', C_GREEN),
             (8.00, 6.60, '■ 应急照明', C_GREEN), (8.00, 7.60, '■ 疏散指示', C_GREEN),
             (8.00, 8.60, '◎ 观察窗', C_BLUE),
             (12.20, 6.60, '■ 急救箱', C_GREEN), (12.20, 7.60, '● 必须穿防静电服', C_BLUE),
             (12.20, 8.60, '▲ 防火门常闭', C_YELLOW)]
    for x, y, t, col in marks:
        c.text(x, y, t, fs=6.4, ha='left', color=col)
    # doors and exits
    c.box(5.60, 5.55, 0.55, 0.22, '门', fc='white', ec=C_GREY, fs=5.0, radius=0.02)
    c.box(9.60, 5.55, 0.55, 0.22, '门', fc='white', ec=C_GREY, fs=5.0, radius=0.02)
    c.box(12.80, 5.55, 0.55, 0.22, '门', fc='white', ec=C_GREY, fs=5.0, radius=0.02)
    c.arrow((11.90, 5.32), (7.60, 5.32), color=C_GREEN, lw=1.6, ms=11)
    c.arrow((6.00, 5.32), (1.20, 5.32), color=C_GREEN, lw=1.6, ms=11)
    c.text(9.80, 5.12, '疏散走廊 → 安全出口', fs=6.6, color=C_GREEN)
    return c.save('fig3_3.png')


def fig_3_4():
    c = Canvas(13.8, 11.2)
    labels = ['领导力与承诺', '制度与流程', '培训与能力', '参与与沟通', '应急处置与持续改进']
    now = [3.2, 3.8, 3.4, 2.6, 3.0]
    target = [4.6, 4.4, 4.6, 4.2, 4.4]
    n = len(labels)
    cx, cy, R = 6.9, 5.35, 3.05
    ang = [math.pi / 2 - 2 * math.pi * k / n for k in range(n)]
    # rings
    for r in [1, 2, 3, 4, 5]:
        rr = R * r / 5
        pts = [(cx + rr * math.cos(a), cy - rr * math.sin(a)) for a in ang + [ang[0]]]
        c.line(pts, color='#D0D0D0', lw=0.9)
        c.text(cx + 0.12, cy - rr + 0.02, str(r), fs=6.5, color='#A6A6A6', ha='left')
    for a in ang:
        c.line([(cx, cy), (cx + R * math.cos(a), cy - R * math.sin(a))], color='#D0D0D0', lw=0.9)
    for k, lab in enumerate(labels):
        x = cx + (R + 0.65) * math.cos(ang[k])
        y = cy - (R + 0.65) * math.sin(ang[k])
        c.text(x, y, lab, fs=8.2, bold=True, color=C_BLUE)
    def poly(vals, color, ls='-', fill=None, alpha=0.25):
        pts = [(cx + R * v / 5 * math.cos(ang[k]), cy - R * v / 5 * math.sin(ang[k])) for k, v in enumerate(vals)]
        c.ax.add_patch(Polygon(pts, closed=True, fc=fill or color, ec=color, lw=1.6, ls=ls, alpha=alpha, zorder=4))
        c.ax.add_patch(Polygon(pts, closed=True, fc='none', ec=color, lw=1.6, ls=ls, zorder=5))
        for p in pts:
            c.ax.add_patch(Circle(p, 0.09, fc=color, ec='white', lw=0.8, zorder=6))
    poly(now, C_ORANGE, '-', C_ORANGE, 0.20)
    poly(target, C_GREEN, '--', C_GREEN, 0.10)
    c.text(cx, 9.60, '—— 现状（2026 年评估）      ---- 目标（一年后）', fs=8.4, color=C_GREY)
    c.text(cx, 10.15, '评分标准：1 分 = 无制度无行动；3 分 = 有制度但执行不稳定；5 分 = 制度化、可视化、可考核',
           fs=7.4, color=C_GREY)
    c.text(cx, 10.70, '五个维度各取团队 7 名成员打分的平均值（本轮平均 3.2 分，一年目标 4.4 分）',
           fs=7.4, color=C_GREY)
    return c.save('fig3_4.png')


def fig_3_5():
    c = Canvas(16.2, 6.8)
    steps = [('① 查人员', '到岗、状态、\n着装与PPE'), ('② 查设备', '气瓶、管路、\n联锁与接地'),
             ('③ 查环境', '通风、通道、\n标识与消防'),
             ('④ 讲任务', '今日试验内容、\n风险与措施'),
             ('⑤ 讲口令', '口令与应答、\n异常判据'),
             ('⑥ 讲应急', '撤离路线、\n集合点与报警')]
    x0, y, w, h, gap = 0.45, 1.55, 2.35, 1.35, 0.22
    for i, (t, d) in enumerate(steps):
        x = x0 + i * (w + gap)
        col = C_BLUE if i < 3 else C_ORANGE
        c.box(x, y, w, h, t + '\n' + d, fc='white', ec=col, fs=7.4, radius=0.08)
        if i < 5:
            c.arrow((x + w + 0.01, y + h / 2), (x + w + gap - 0.01, y + h / 2), color=C_GREY, lw=1.3, ms=9)
    c.text(8.1, 0.95, '班前会（每日 10 min）：三查三讲，由试验负责人主持、安全员记录，参加人签字确认',
           fs=8.2, bold=True, color=C_BLUE)
    c.box(0.45, 3.35, 15.30, 1.55,
          '配套机制：① 班前会记录入台账，缺席者不得参与当日试验；② “谁确认、谁签字”，签字人对所确认事项负责；'
          '③ 发现异常当场停止，形成“问题—措施—责任人—时限”四要素清单；\n'
          '④ 每周五开展 20 min“安全微课堂”（事故案例复盘或规程学习）；⑤ 每月一次“隐患随手拍”评比与“安全之星”表彰。',
          fc='#F7FBFF', ec=C_BLUE, fs=7.4, radius=0.06, ha='left')
    return c.save('fig3_5.png')


if __name__ == '__main__':
    fig_3_1(); fig_3_2(); fig_3_3(); fig_3_4(); fig_3_5()
