# -*- coding: utf-8 -*-
"""Part-2 figures: RBCC direct-connect test outline (必做题4)."""
import math
from figlib import *


def fig_2_1():
    c = Canvas(16.2, 9.8)
    c.box(0.20, 0.20, 4.55, 9.40, '', fc='#F7FBFF', ec=C_BLUE, lw=0.8, radius=0.06)
    c.box(4.95, 0.20, 3.95, 9.40, '', fc='#FFFDF6', ec=C_ORANGE, lw=0.8, radius=0.06)
    c.box(9.20, 0.20, 6.80, 9.40, '', fc='#F8FBF5', ec=C_GREEN, lw=0.8, radius=0.06)
    c.text(2.48, 0.50, '介质与供气/供液系统', fs=9.0, bold=True, color=C_BLUE)
    c.text(6.92, 0.50, '发动机流道', fs=9.0, bold=True, color=C_ORANGE)
    c.text(12.60, 0.50, '测控、试验支持与安全联锁', fs=9.0, bold=True, color=C_GREEN)

    sup = [('高压气瓶组（N2，15 MPa）', '挤压、吹除'),
           ('高压气瓶组（O2，15 MPa）', '补氧、加热器'),
           ('空气压缩机 + 储气罐', '模拟来流'),
           ('煤油 / 乙烯贮箱', '主燃料'),
           ('酒精贮箱', '加热器燃料'),
           ('冷却水系统（泵、水箱）', '试验件冷却'),
           ('减压器 / 稳压罐 / 过滤器', '稳压与净化')]
    for i, (t, sub) in enumerate(sup):
        y = 0.95 + i * 1.20
        c.box(0.45, y, 4.05, 0.90, t + '\n' + sub, fc=C_BLUE_L, ec=C_BLUE, fs=7.2, radius=0.08)
    c.box(0.45, 9.02, 4.05, 0.55, '介质风险：高压、富氧、易燃、窒息；O2 系统严禁油脂',
          fc='#FFFFFF', ec=C_RED, fs=6.6, radius=0.06)

    chain = [('燃气加热器\n（酒精/氧气）', 8.05, C_ORANGE_L),
             ('混合稳压段', 6.75, C_ORANGE_L),
             ('喷管（Ma 2.0）\n来流加速', 5.45, C_ORANGE_L),
             ('隔离段 / 进气道', 4.15, C_ORANGE_L),
             ('燃烧室（凹腔 + 支板）', 2.85, '#FBE2C9'),
             ('尾喷管 + 扩压器\n（消音排气）', 1.55, C_ORANGE_L)]
    for t, y, fc in chain:
        c.box(5.20, y, 3.45, 1.00, t, fc=fc, ec=C_ORANGE, fs=7.6, radius=0.08)
    for i in range(len(chain) - 1):
        y1 = chain[i][1]
        y2 = chain[i + 1][1]
        c.arrow((6.92, y1 - 0.03), (6.92, y2 + 1.03), color=C_RED, lw=1.5, ms=10)


    # supply arrows
    c.arrow((4.52, 1.40), (5.18, 1.40), color=C_BLUE)     # N2 -> 加热器
    c.arrow((4.52, 2.60), (5.18, 2.05), color=C_BLUE)     # O2 -> 加热器
    c.arrow((4.52, 3.80), (5.18, 2.55), color=C_BLUE)     # 空气 -> 加热器
    c.arrow((4.52, 5.00), (5.18, 2.95), color=C_RED)      # 煤油 -> 燃烧室
    c.arrow((4.52, 6.20), (5.18, 2.70), color=C_BLUE)     # 酒精 -> 加热器
    c.poly_arrow([(4.52, 7.40), (4.82, 7.40), (4.82, 4.65), (5.18, 4.65)], color=C_TEAL, lw=1.1)
    c.text(4.90, 4.45, '冷却水', fs=6.4, color=C_TEAL, ha='left')
    c.arrow((4.52, 8.60), (5.18, 8.55), color=C_BLUE)     # 稳压 -> 加热器

    # right side: measurement & support
    c.box(9.45, 1.05, 3.10, 1.05, '压力/温度传感器\n（P1–P14、T1–T5）', fc=C_GREEN_L, ec=C_GREEN, fs=7.2)
    c.box(9.45, 2.35, 3.10, 1.05, '流量计（科氏/涡轮）\n与阀门开度反馈', fc=C_GREEN_L, ec=C_GREEN, fs=7.2)
    c.box(9.45, 3.65, 3.10, 1.05, '推力架 / 振动应变\n测量', fc=C_GREEN_L, ec=C_GREEN, fs=7.2)
    c.box(9.45, 4.95, 3.10, 1.05, '光学诊断：纹影、\nOH-PLIF、高速摄影', fc=C_GREEN_L, ec=C_GREEN, fs=7.2)
    c.box(9.45, 6.25, 6.30, 1.00, '数据采集系统（采样率 ≥ 100 kHz）＋ 测控间上位机 ＋ 视频监视', fc=C_GREEN_L, ec=C_GREEN, fs=7.4)
    c.box(9.45, 7.50, 3.10, 1.00, '点火控制与时序单元\n（双路钝感发火元件）', fc=C_GREEN_L, ec=C_GREEN, fs=7.0)
    c.box(12.75, 7.50, 3.00, 1.00, '紧急停车（急停）\n按钮与远程切断', fc=C_GREEN_L, ec=C_GREEN, fs=7.0)
    c.box(9.45, 8.70, 6.30, 0.80, '安全联锁：超压 / 泄漏 / 超温报警 → 自动切断气源燃料 + 声光报警',
          fc='#FDF3F3', ec=C_RED, fs=7.2)
    # signal arrows
    for yx, yy in [(1.45, 2.40), (1.45, 3.85), (1.45, 5.30)]:
        c.arrow((8.68, yx + 0.55), (9.43, yy), color=C_GREEN, lw=1.0, ls=(0, (3, 2)))
    c.arrow((9.43, 8.00), (8.68, 8.30), color=C_GREEN, lw=1.0, ls=(0, (3, 2)))

    return c.save('fig2_1.png')


def fig_2_2():
    c = Canvas(16.2, 8.8)
    x0, x1 = 1.20, 14.90
    yt, yb = 3.55, 5.35          # duct walls (top / bottom)
    cy = (yt + yb) / 2
    # walls
    c.ax.add_patch(Rectangle((x0, yt - 0.26), x1 - x0, 0.26, fc='#D9D9D9', ec=C_GREY, lw=0.8))
    c.ax.add_patch(Rectangle((x0, yb), x1 - x0, 0.26, fc='#D9D9D9', ec=C_GREY, lw=0.8))
    c.ax.add_patch(Rectangle((x0, yt), x1 - x0, yb - yt, fc='#FFFDF6', ec='none'))
    c.line([(x0, cy), (x1, cy)], color='#BFBFBF', lw=0.8, ls=(0, (6, 3, 1, 3)))
    # sections
    secs = [(1.20, 3.55, '隔离段 / 进气道'), (3.55, 8.85, '燃烧室（凹腔 + 支板喷注）'),
            (8.85, 11.30, '尾喷管'), (11.30, 14.90, '扩压段 / 排气')]
    for xa, xb, lab in secs:
        c.line([(xa, yt - 0.28), (xa, yb + 0.28)], color=C_GREY, lw=0.7, ls=(0, (4, 2)))
        c.text((xa + xb) / 2, 2.55, lab, fs=8.0, color=C_BLUE)
    c.text(1.20, 1.90, '气流方向 →', fs=7.4, color=C_RED)
    # cavity (notch below duct)
    c.rect(4.15, yb + 0.26, 1.75, 0.62, text='凹腔', fc=C_ORANGE_L, ec=C_ORANGE, fs=7.2, radius=0.02)
    c.line([(4.15, yb + 0.26), (4.15, yb), (5.90, yb), (5.90, yb + 0.26)], color=C_GREY, lw=0.8)
    # strut
    c.rect(6.45, cy - 0.30, 1.55, 0.60, text='支板', fc=C_ORANGE_L, ec=C_ORANGE, fs=7.2, radius=0.02)
    # injection
    for xx in (6.60, 7.00, 7.40, 7.80):
        c.arrow((xx, cy + 0.05), (xx, yt + 0.35), color=C_RED, lw=1.0, ms=7)
    c.text(7.95, yt + 0.45, '燃料喷注（煤油/乙烯）', fs=6.8, color=C_RED, ha='left')
    # optical windows
    c.rect(3.62, yt - 0.30, 0.62, 0.30, text='', fc='#C6E0B4', ec=C_GREEN, lw=0.9, radius=0.01)
    c.text(3.93, yt - 0.55, '石英窗口', fs=6.4, color=C_GREEN)
    c.rect(8.05, yb + 0.02, 0.62, 0.30, text='', fc='#C6E0B4', ec=C_GREEN, lw=0.9, radius=0.01)
    c.text(8.36, yb + 0.52, '石英窗口', fs=6.4, color=C_GREEN)
    # pressure taps (upper wall, outside duct)
    pts = [2.10, 2.90, 3.55, 4.30, 5.10, 5.75, 6.40, 7.10, 7.90, 8.60, 9.40, 10.20, 11.60, 13.10]
    for i, x in enumerate(pts):
        c.line([(x, yt - 0.26), (x, yt - 0.76)], color=C_RED, lw=0.8)
        c.ax.add_patch(Circle((x, yt - 0.80), 0.055, fc=C_RED, ec='none'))
        c.text(x, yt - 1.02, 'P%d' % (i + 1), fs=5.9, color=C_RED)
    # wall temperature taps (lower wall, outside duct)
    for i, x in enumerate([2.55, 4.65, 7.30, 9.90, 12.40]):
        c.line([(x, yb + 0.26), (x, yb + 0.60)], color=C_PURPLE, lw=0.8)
        c.ax.add_patch(Circle((x, yb + 0.64), 0.055, fc=C_PURPLE, ec='none'))
        c.text(x, yb + 0.86, 'T%d' % (i + 1), fs=5.9, color=C_PURPLE)
    # thrust and vibration
    c.arrow((9.60, yb + 0.90), (9.60, yb + 1.55), color=C_BLUE, lw=1.4, ms=9)
    c.text(9.60, yb + 1.75, '推力 F（推力架传感器）', fs=6.8, color=C_BLUE)
    c.arrow((11.30, yt - 1.10), (11.30, yt - 1.75), color=C_TEAL, lw=1.2, ms=9)
    c.text(11.30, yt - 1.95, '壁面振动 / 应变测点', fs=6.8, color=C_TEAL)
    # legend boxes
    c.box(0.35, 0.35, 8.80, 1.05,
          '测点说明：P1–P14 壁面静压（隔离段、凹腔、扩张段）；T1–T5 壁温/气流总温；F 推力架测力；\n'
          '石英窗口用于纹影与 OH-PLIF 成像，判断火焰稳定性与燃烧区形态',
          fc='#F7FBFF', ec=C_BLUE, fs=7.2, radius=0.06, ha='left')
    c.box(9.35, 0.35, 6.50, 1.05,
          '结构关注点：燃烧室承压段（设计压力 3.0 MPa）、支板与凹腔前缘\n热防护、法兰与卡箍连接、推力架约束与热膨胀补偿',
          fc='#FFF9F4', ec=C_ORANGE, fs=7.2, radius=0.06, ha='left')
    return c.save('fig2_2.png')


def fig_2_3():
    c = Canvas(16.2, 8.4)
    x_l, x_r, y0 = 1.30, 15.60, 3.55     # time axis
    c.line([(x_l, y0), (x_r, y0)], color=C_GREY, lw=1.4)
    for x, lab in [(x_l, 't=0'), (3.20, '-180 s'), (5.40, '-120 s'), (7.40, '-60 s'),
                   (9.20, '0 s'), (10.60, '+5 s'), (12.20, '+15 s'), (13.80, '+30 s'), (x_r, '+60 s')]:
        c.line([(x, y0 - 0.10), (x, y0 + 0.10)], color=C_GREY, lw=1.2)
        c.text(x, y0 + 0.34, lab, fs=7.0, color=C_GREY)
    phases = [
        (1.30, 3.20, 1, '人员到位、口令核对、\n气密与绝缘检查', C_BLUE),
        (3.20, 5.40, 2, '氮气吹除、\n系统预冷/预热', C_TEAL),
        (5.40, 7.40, 3, '启动采集、\n开启冷却水', C_GREEN),
        (7.40, 9.20, 4, '加热器点火、\n燃料喷注、点火', C_ORANGE),
        (9.20, 12.20, 5, '稳定燃烧与\n参数扫描（5~15 s）', C_RED),
        (12.20, 13.80, 6, '关机、切断燃料、\n氮气后吹除', C_PURPLE),
        (13.80, 15.60, 7, '数据保存、\n解锁与撤收', C_GREY),
    ]
    for xa, xb, n, lab, col in phases:
        c.box(xa, 1.55, xb - xa - 0.05, 0.62, '%d' % n, fc=col, ec=col, tc='white', bold=True,
              fs=8.0, radius=0.06)
        c.box(xa, 2.25, xb - xa - 0.05, 1.10, lab, fc='white', ec=col, fs=6.9, radius=0.06)
    # command marks above
    cmds = [(3.20, '口令 2'), (5.40, '口令 4'), (7.40, '口令 6'), (9.20, '口令 9 点火'),
            (12.20, '口令 11 关机'), (13.80, '口令 13 解除')]
    for x, t in cmds:
        c.arrow((x, 4.55), (x, y0 - 0.15), color=C_RED, lw=0.9, ms=7)
        c.text(x, 4.72, t, fs=6.8, color=C_RED)
    c.text(8.00, 5.30, '关键控制点：点火前 60 s 完成“最后一次人员清场与锁门”，燃烧期间试验间禁止人员进入',
           fs=8.0, color=C_BLUE, bold=True)
    c.box(1.30, 5.90, 14.30, 1.55,
          '时间窗管理原则：① 任何时刻只允许一个“唯一状态指令”，口令—复诵—确认三要素齐全方可操作；\n'
          '② 异常判据（压力突降、推力振荡、壁温超限、光学图像异常）触发后立即执行“紧急关机”口令，不再等待上级指令；\n'
          '③ 关机后至少保持 120 s 氮气吹除与冷却水循环，确认无残压、无残火后方可解除警戒。',
          fc='#F7FBFF', ec=C_BLUE, fs=7.4, radius=0.08, ha='left')
    return c.save('fig2_3.png')


def fig_2_4():
    c = Canvas(16.2, 10.6)
    c.box(0.40, 0.40, 15.40, 9.60, '', fc='#FBFBFB', ec=C_GREY, lw=1.6, radius=0.01)
    c.text(0.75, 0.78, '试验区域平面布置示意（比例 1:200，尺寸单位：m）', fs=8.4, bold=True, color=C_GREY, ha='left')

    # test room
    c.box(0.80, 1.30, 5.60, 4.10, '', fc='#FDF3F3', ec=C_RED, lw=1.2, radius=0.01)
    c.text(3.60, 1.62, '试验间 A101（防爆间 / 泄爆面朝外）', fs=8.0, bold=True, color=C_RED)
    c.box(2.90, 3.20, 2.30, 1.20, 'RBCC 发动机\n+ 推力架', fc='white', ec=C_RED, fs=7.4, radius=0.04)
    c.box(0.95, 2.30, 1.55, 1.00, '气瓶组\n（N2/O2）', fc='white', ec=C_GREY, fs=7.0, radius=0.04)
    c.box(0.95, 4.15, 1.55, 0.95, '燃料/酒精\n防爆柜', fc='white', ec=C_GREY, fs=6.8, radius=0.04)
    c.box(4.95, 2.30, 1.20, 1.00, '扩压\n排气', fc='white', ec=C_RED, fs=6.8, radius=0.04)
    c.arrow((6.30, 2.80), (7.55, 2.80), color=C_RED, lw=3.0, ms=16)
    c.text(6.95, 2.50, '排气/喷射方向', fs=6.8, color=C_RED)

    # gas cylinder room
    c.box(0.80, 5.65, 5.60, 1.05, '气瓶间 A105（直通室外、强制排风、防倾倒）',
          fc='#F2F2F2', ec=C_GREY, lw=1.0, radius=0.01, fs=7.4)

    # control room with observation window
    c.box(6.90, 4.15, 3.95, 2.55, '', fc='#F7FBFF', ec=C_BLUE, lw=1.2, radius=0.01)
    c.text(8.88, 4.45, '测控间 A103（观察/指挥位）', fs=8.0, bold=True, color=C_BLUE)
    c.box(7.10, 4.75, 1.70, 0.95, '控制台\n点火/阀门', fc='white', ec=C_BLUE, fs=7.0, radius=0.04)
    c.box(8.95, 4.75, 1.70, 0.95, '采集上位机\n视频监视', fc='white', ec=C_BLUE, fs=7.0, radius=0.04)
    c.box(7.10, 5.85, 3.55, 0.70, '广播/通信/应急照明控制', fc='white', ec=C_BLUE, fs=7.0, radius=0.04)
    # window
    c.line([(6.90, 4.25), (6.90, 4.95)], color=C_YELLOW, lw=4.0)
    c.text(6.80, 5.05, '防爆观察窗', fs=6.2, color=C_YELLOW, ha='right')

    # assembly room
    c.box(11.15, 4.15, 4.15, 2.55, '', fc='#F8FBF5', ec=C_GREEN, lw=1.2, radius=0.01)
    c.text(13.23, 4.45, '装配/准备间 A104', fs=8.0, bold=True, color=C_GREEN)
    c.box(11.35, 4.75, 1.85, 0.90, '装配台/工具', fc='white', ec=C_GREEN, fs=7.0, radius=0.04)
    c.box(13.35, 4.75, 1.75, 0.90, '火工品暂存柜\n（双人双锁）', fc='white', ec=C_GREEN, fs=6.6, radius=0.04)
    c.box(11.35, 5.80, 3.75, 0.75, 'PPE 柜 / 洗眼器 / 急救箱', fc='white', ec=C_GREEN, fs=7.0, radius=0.04)

    # corridor
    c.box(0.80, 6.95, 14.50, 1.00, '疏散走廊（净宽 ≥ 1.80 m，两侧设应急照明与疏散指示，严禁堆放）',
          fc='#FFF2CC', ec=C_YELLOW, lw=1.0, radius=0.01, fs=7.4)
    # exits
    c.box(0.35, 7.10, 0.50, 0.70, '安全\n出口', fc=C_GREEN, ec=C_GREEN, tc='white', fs=5.8, radius=0.03)
    c.box(15.40, 7.10, 0.50, 0.70, '安全\n出口', fc=C_GREEN, ec=C_GREEN, tc='white', fs=5.8, radius=0.03)
    c.arrow((2.20, 7.45), (0.90, 7.45), color=C_GREEN, lw=1.6, ms=11)
    c.arrow((13.20, 7.45), (15.30, 7.45), color=C_GREEN, lw=1.6, ms=11)

    # warning line (30 m downwind)
    c.line([(7.60, 9.55), (7.60, 2.20)], color=C_RED, lw=1.2, ls=(0, (6, 3)))
    c.text(7.72, 9.35, '点火警戒线（喷射方向 30 m 内禁止停留与通行）', fs=7.0, color=C_RED, ha='left')
    # wind direction
    c.arrow((13.20, 9.20), (15.10, 9.20), color=C_TEAL, lw=1.4, ms=11)
    c.text(14.15, 9.55, '主导风向（夏季东南风）', fs=6.8, color=C_TEAL, ha='center')
    # legend
    c.box(0.80, 8.40, 5.95, 1.30,
          '① 试验区实行定员定量管理，无关人员不得进入；\n② 点火前 10 min 清场、锁门、设警戒线与警示灯；\n③ 测控间为唯一指挥位，观察窗正对试验件轴线',
          fc='white', ec=C_GREY, fs=6.8, radius=0.04, ha='left')
    c.box(8.80, 7.95, 6.50, 0.60, '北 ↑（图上方向），建筑南北向布置，试验间设于一层外墙侧',
          fc='white', ec=C_GREY, fs=6.8, radius=0.04)
    return c.save('fig2_4.png')


def fig_2_5():
    c = Canvas(16.2, 9.2)
    x0, y0, cw, ch = 2.35, 1.35, 2.03, 1.20
    items = {'H1': (3, 5, '高压气瓶/管路泄漏'), 'H2': (3, 5, '氧气系统沾油着火'),
             'H3': (3, 4, '煤油/酒精泄漏火灾'), 'H4': (4, 3, '高温燃气灼伤'),
             'H5': (2, 5, '点火误触发/火工品'), 'H6': (3, 3, '触电/静电放电'),
             'H7': (2, 4, '氮气窒息'), 'H8': (5, 2, '噪声听力损伤'),
             'H9': (3, 4, '吊装/机械伤害'), 'H10': (3, 2, '危化品与危废污染'),
             'H11': (4, 4, '火焰回火/结构超压'), 'H12': (2, 3, '误入试验间')}
    for L in range(1, 6):
        for S in range(1, 6):
            rs = L * S
            col = '#E8B4B8' if rs >= 15 else ('#F7D9B8' if rs >= 9 else ('#FBF0C0' if rs >= 5 else '#DCEBCB'))
            x = x0 + (L - 1) * cw
            y = y0 + (5 - S) * ch
            c.rect(x, y, cw, ch, text='', fc=col, ec='white', lw=1.5, radius=0.0, pad=0.0)
            codes = [k for k, v in items.items() if v[0] == L and v[1] == S]
            c.text(x + cw - 0.15, y + 0.18, str(rs), fs=6.4, color='#8C8C8C', ha='right')
            if codes:
                c.text(x + cw / 2, y + ch / 2 + 0.10, '\n'.join(codes), fs=8.6, bold=True, color=C_RED)
    for L in range(1, 6):
        c.text(x0 + (L - 1) * cw + cw / 2, y0 + 5 * ch + 0.30, str(L), fs=8.6, bold=True)
    for S in range(1, 6):
        c.text(x0 - 0.35, y0 + (5 - S) * ch + ch / 2, str(S), fs=9, bold=True)
    c.text(x0 + 5 * cw / 2, y0 + 5 * ch + 0.80, '可能性 L（1 极不可能 — 5 极可能）', fs=8.6, bold=True, color=C_BLUE)
    c.text(x0 - 0.95, y0 + 5 * ch / 2, '严重性 S（1 轻微 — 5 灾难）', fs=8.6, bold=True, color=C_BLUE, rot=90)
    # legend
    leg = [('#E8B4B8', '红区 RS≥15：重大/较大风险，制定专项措施并报学院备案'),
           ('#F7D9B8', '橙区 9≤RS<15：较大风险，落实工程技术＋管理措施'),
           ('#FBF0C0', '黄区 5≤RS<9：一般风险，加强培训与检查频次'),
           ('#DCEBCB', '绿区 RS<5：低风险，日常检查维持')]
    for i, (col, t) in enumerate(leg):
        c.rect(2.40, 0.25 + i * 0.28, 0.24, 0.20, text='', fc=col, ec=C_GREY, lw=0.5, radius=0.0, pad=0.0)
        c.text(2.75, 0.35 + i * 0.28, t, fs=6.6, ha='left', color=C_GREY)
    # item index on the right
    c.box(12.85, 1.15, 3.05, 6.85, '', fc='white', ec=C_GREY, lw=0.8, radius=0.03)
    c.text(14.37, 1.42, '危险源清单（LEC 法定级）', fs=7.4, bold=True)
    yy = 1.85
    for k, (L, S, name) in items.items():
        c.text(13.00, yy, k, fs=6.4, ha='left', color=C_RED, bold=True)
        c.text(13.55, yy, name, fs=6.0, ha='left')
        c.text(15.75, yy, 'L%dS%d' % (L, S), fs=5.8, ha='right', color=C_GREY)
        yy += 0.55
    return c.save('fig2_5.png')


def fig_2_6():
    c = Canvas(16.2, 9.4)
    steps = [
        (1, '发现异常 / 触发报警', '超压、泄漏、超温、火焰异常、断电', C_BLUE),
        (2, '声光报警 + 广播呼叫', '一键急停（切断燃料与气源）', C_RED),
        (3, '紧急关机并按预案切断', '关闭主阀、停止点火、保持吹除', C_RED),
        (4, '人员撤离至集合点', '沿疏散指示方向，禁止折返', C_ORANGE),
        (5, '清点人数 + 现场警戒', '指挥员点名，设置警戒线', C_ORANGE),
        (6, '上报与请求支援', '1 小时内报学校，必要时 119/120', C_TEAL),
        (7, '现场处置', '灭火、隔离、通风、急救', C_TEAL),
        (8, '状态确认与恢复评估', '残压/残火确认，专家复评后方可复工', C_GREEN),
    ]
    x0, y0, w, h, dx, dy = 1.05, 1.55, 3.35, 1.20, 3.60, 2.85
    pos = []
    for i, (n, t, sub, col) in enumerate(steps):
        col_i = i % 4
        row_i = i // 4
        x = x0 + col_i * dx * 1.02
        y = y0 + row_i * dy
        if row_i == 1:
            x = x0 + (3 - col_i) * dx * 1.02
        pos.append((x, y))
        c.box(x, y, w, h, '%d  %s\n%s' % (n, t, sub), fc='white', ec=col, fs=7.4, radius=0.10)
    for i in range(7):
        (xa, ya), (xb, yb) = pos[i], pos[i + 1]
        if abs(ya - yb) < 0.01:
            if xb > xa:
                c.arrow((xa + w, ya + h / 2), (xb, yb + h / 2), color=C_GREY)
            else:
                c.arrow((xa, ya + h / 2), (xb + w, yb + h / 2), color=C_GREY)
        else:
            c.arrow((xa + w / 2, ya + h), (xb + w / 2, yb), color=C_GREY)
    c.box(1.05, 7.00, 14.15, 1.95,
          '应急处置卡（现场悬挂于控制台与门口）：明确“谁报警、谁切断、谁清点、谁上报”四个角色的姓名与电话；\n'
          '关键动作时限：报警 ≤ 10 s，切断 ≤ 30 s，撤离至集合点 ≤ 2 min，口头报告 ≤ 5 min；\n'
          '每次试验后对处置流程进行桌面推演，每年至少组织 2 次实操演练（依据实验室分级管理要求）。',
          fc='#FDF3F3', ec=C_RED, fs=7.6, radius=0.08, ha='left')
    return c.save('fig2_6.png')


def fig_2_7():
    c = Canvas(16.2, 8.0)
    layers = [
        ('① 消除 / 替代', '取消不必要的压力试验；以水压试验替代气压试验；用低毒、低燃介质替代', C_GREEN, C_GREEN_L, 1.05),
        ('② 工程技术控制', '泄爆与防爆墙、强制排风与气体报警联锁、安全阀与爆破片、远程阀控与紧急停车', C_TEAL, C_TEAL_L, 2.45),
        ('③ 管理控制', '试验大纲/细则、作业许可、口令化指挥、双人确认、检查表、培训与考核', C_BLUE, C_BLUE_L, 3.85),
        ('④ 个体防护', '防静电工作服、护目镜/面屏、防噪声耳罩、隔热手套、必要时正压呼吸器', C_ORANGE, C_ORANGE_L, 5.25),
    ]
    for t, d, c1, c2, y in layers:
        c.box(0.75, y, 4.60, 1.05, t, fc=c1, ec=c1, tc='white', bold=True, fs=9.2, radius=0.08)
        c.box(5.55, y, 10.10, 1.05, d, fc=c2, ec=c1, fs=7.6, radius=0.08, ha='left')
    c.arrow((0.40, 1.10), (0.40, 6.35), color=C_RED, lw=1.4, ms=11)
    c.text(0.22, 3.70, '管控优先级（高→低）', fs=8.0, color=C_RED, rot=90)
    c.box(0.75, 6.75, 14.90, 0.95,
          '原则：“能用工程措施解决的，不依赖管理措施；能用管理措施约束的，不依赖个体防护。”'
          '（依据《高等学校实验室安全规范》与 TCCSAS 011-2021 风险控制层级原则整理）',
          fc='white', ec=C_GREY, fs=7.4, radius=0.06, ha='left')
    return c.save('fig2_7.png')


if __name__ == '__main__':
    fig_2_1(); fig_2_2(); fig_2_3(); fig_2_4(); fig_2_5(); fig_2_6(); fig_2_7()
