# -*- coding: utf-8 -*-
"""Part-1 figures: safety workflow of a research experiment project (必做题3)."""
from figlib import *


def fig_1_1():
    c = Canvas(16.2, 8.9)
    stages = [
        ('① 立项与风险预判', ['合同/任务书签订', '识别实验任务', '初判危险源', '填报基本信息'],
         '输出：实验任务清单', C_BLUE, C_BLUE_L),
        ('② 评估与方案编制', ['专家评审', '确定风险等级', '编制安全实施方案', '编制试验大纲'],
         '输出：评估意见+方案', C_TEAL, C_TEAL_L),
        ('③ 准入与条件准备', ['三级培训考核', '分级分类上牌', '设备与PPE到位', '预案与演练'],
         '输出：准入证书+确认单', C_GREEN, C_GREEN_L),
        ('④ 实施与过程管控', ['作业前确认', '口令化指挥', '变更审批', '检查整改闭环'],
         '输出：检查/变更记录', C_ORANGE, C_ORANGE_L),
        ('⑤ 收尾与复盘改进', ['卸压断电清理', '危废暂存处置', '档案归档', '复盘与反馈'],
         '输出：试验报告+复盘', C_PURPLE, C_PURPLE_L),
    ]
    W, GAP = 2.98, 0.26
    x0 = 0.40
    for i, (title, items, out, c1, c2) in enumerate(stages):
        x = x0 + i * (W + GAP)
        c.box(x, 0.42, W, 0.95, title, fc=c1, ec=c1, tc='white', bold=True, fs=8.8, radius=0.10)
        c.box(x, 1.50, W, 3.95, '', fc='white', ec=c1, lw=1.0, radius=0.10)
        for j, it in enumerate(items):
            c.box(x + 0.16, 1.78 + j * 0.92, W - 0.32, 0.72, it, fc=c2, ec='none', fs=8.2, radius=0.10)
        c.box(x, 5.60, W, 0.92, out, fc=C_GREY_L, ec=C_GREY, fs=7.8, radius=0.10)
        if i < len(stages) - 1:
            c.arrow((x + W + 0.01, 0.90), (x + W + GAP - 0.01, 0.90), color=C_GREY, lw=1.6, ms=11)
    # timeline
    c.line([(0.40, 7.05), (15.90, 7.05)], color='#BFBFBF', lw=1.0, ls=(0, (4, 3)))
    c.text(0.36, 7.05, 't', fs=10, ha='right', color=C_GREY, style='italic')
    # feedback loop
    c.poly_arrow([(15.10, 6.95), (0.14, 6.95), (0.14, 0.90), (0.34, 0.90)], color=C_RED, lw=1.2, ms=10)
    c.text(8.15, 7.42, '复盘反馈：隐患、未遂事件与经验教训回流至下一轮立项预判（闭环改进）', fs=8.4, color=C_RED)
    c.text(0.40, 8.18, '责任主体：项目负责人（第一责任人）→ 学院/研究院（直接管理）→ 科学技术研究院（监管）→ 校安全生产委员会（统一领导）',
           fs=7.6, ha='left', color=C_BLUE)
    c.text(0.40, 8.62, '运行主线：立项即评估、评估后准入、准入后受控、受控中留痕、收尾必复盘', fs=8.0,
           ha='left', color=C_GREY)
    return c.save('fig1_1.png')


def fig_1_2():
    c = Canvas(16.0, 12.3)
    cx = 7.0

    c.box(3.2, 0.30, 7.6, 0.75, '科研项目立项（合同签订 / 任务书下达）', fc=C_BLUE, ec=C_BLUE,
          tc='white', bold=True, fs=8.8, radius=0.10)
    c.arrow((cx, 1.07), (cx, 1.32), color=C_GREY)
    c.box(3.2, 1.35, 7.6, 0.78, '研判：项目中是否包含实验（试验）、科研生产任务？', fc='white', ec=C_BLUE, fs=8.6)
    c.arrow((cx, 2.15), (cx, 2.36), color=C_GREY)

    c.diamond(cx, 2.96, 5.4, 1.18, '是否存在\n安全风险？', fs=8.6)
    c.arrow((9.72, 2.96), (11.36, 2.96), color=C_GREEN)
    c.text(10.5, 2.72, '否', fs=9, color=C_GREEN)
    c.box(11.36, 2.36, 4.34, 1.20, '按常规项目管理\n填写实验基本信息库', fc=C_GREEN_L, ec=C_GREEN, fs=8.0)

    c.arrow((cx, 3.56), (cx, 3.82), color=C_RED)
    c.text(cx + 0.16, 3.69, '是', fs=9, color=C_RED, ha='left')
    c.box(3.2, 3.85, 7.6, 0.85, '危险源辨识与风险初评\n（对照《高校实验室安全分级表》《风险评价表》）',
          fc=C_BLUE_L, ec=C_BLUE, fs=8.2)
    c.arrow((cx, 4.71), (cx, 4.96), color=C_GREY)
    c.box(3.2, 4.99, 7.6, 0.85, '项目负责人向学院提出风险评估申请\n（提交试验方案与危险源清单）', fs=8.2)
    c.arrow((cx, 5.85), (cx, 6.12), color=C_GREY)
    c.box(4.0, 6.15, 6.0, 0.95, '学院组织专家评审（副高以上，安全专家≥1/3）\n出具《科研实验安全风险评估报告》',
          fc=C_TEAL_L, ec=C_TEAL, fs=8.0)
    c.arrow((cx, 7.11), (cx, 7.38), color=C_GREY)

    c.diamond(cx, 7.98, 5.2, 1.18, '评估通过？', fs=8.6)
    c.poly_arrow([(9.60, 7.98), (11.36, 7.98)], color=C_RED)
    c.text(10.45, 7.74, '否', fs=9, color=C_RED)
    c.box(11.36, 7.38, 4.34, 1.20, '按评估意见整改\n完善方案后重新评审', fc=C_RED_L, ec=C_RED, fs=8.0)
    c.poly_arrow([(13.53, 7.36), (13.53, 6.62), (10.04, 6.62)], color=C_RED, lw=1.1)

    c.arrow((cx, 8.58), (cx, 8.83), color=C_GREEN)
    c.text(cx + 0.16, 8.71, '是', fs=9, color=C_GREEN, ha='left')
    c.box(3.2, 8.86, 7.6, 0.95, '确定风险等级（Ⅰ/Ⅱ/Ⅲ/Ⅳ级）\n形成《安全实施方案》', fc=C_TEAL_L, ec=C_TEAL, fs=8.2)
    c.arrow((cx, 9.82), (cx, 10.07), color=C_GREY)
    c.box(3.2, 10.10, 7.6, 0.75, '学院/研究院审定后执行；Ⅰ级（红色）实验室报主管部门备案',
          fc=C_GREY_L, ec=C_GREY, fs=8.0)
    c.arrow((cx, 10.86), (cx, 11.11), color=C_GREY)
    c.box(3.2, 11.14, 7.6, 0.78, '纳入科研项目全过程管理：资料归档、动态更新实验信息库',
          fc=C_BLUE, ec=C_BLUE, tc='white', bold=True, fs=8.2)
    return c.save('fig1_2.png')


def fig_1_3():
    import math
    c = Canvas(15.8, 8.6)
    cx, cy = 7.9, 3.35
    R = 2.60
    nodes = [('① 检查\n日巡 / 周查 / 月检', 90), ('② 登记\n隐患台账 / 信息系统', 18),
             ('③ 整改\n定人 / 定时 / 定措施', -54), ('④ 复查\n验证措施有效性', -126),
             ('⑤ 销号\n归档与举一反三', 162)]
    pos = []
    for label, ang in nodes:
        a = math.radians(ang)
        pos.append((cx + R * math.cos(a), cy - R * math.sin(a)))
    for i, ((label, ang), (x, y)) in enumerate(zip(nodes, pos)):
        c.box(x - 1.28, y - 0.50, 2.56, 1.00, label, fc=C_BLUE_L if i % 2 == 0 else C_TEAL_L,
              ec=C_BLUE if i % 2 == 0 else C_TEAL, fs=7.9, radius=0.12)
    for i in range(len(pos)):
        a1 = math.radians(nodes[i][1])
        a2 = math.radians(nodes[(i + 1) % len(nodes)][1])
        p1 = (cx + R * 1.00 * math.cos(a1), cy - R * 1.00 * math.sin(a1))
        p2 = (cx + R * 1.00 * math.cos(a2), cy - R * 1.00 * math.sin(a2))
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        n = math.hypot(dx, dy)
        ux, uy = dx / n, dy / n
        c.arrow((p1[0] + ux * 1.30, p1[1] + uy * 0.62), (p2[0] - ux * 1.30, p2[1] - uy * 0.62),
                color=C_ORANGE, lw=1.4, rad=-0.16, ms=10)
    c.ax.add_patch(Circle((cx, cy), 1.05, fc='#FDF3F3', ec=C_RED, lw=1.0, ls=(0, (4, 2)), zorder=1))
    c.text(cx, cy - 0.18, '隐患排查治理', fs=9.2, bold=True, color=C_RED)
    c.text(cx, cy + 0.30, '闭环管理', fs=9.2, bold=True, color=C_RED)
    c.box(0.30, 6.20, 7.45, 2.10,
          '隐患来源\n（1）三级检查发现的问题（岗位日巡、课题组周查、二级单位月检、学校季查）\n（2）师生举报：隐患举报邮箱、电话、信箱\n（3）监测报警与联锁动作记录（超压、泄漏、超温）\n（4）未遂事件与事故调查、外部监督检查意见\n注：“三定”指定人、定时、定措施；“两不放过”指原因不清不放过、措施不落实不放过',
          fc='#F7FBFF', ec=C_BLUE, fs=7.2, radius=0.10, ha='left', va='top')
    c.box(7.95, 6.20, 7.55, 2.10,
          '闭环标识与要求\n（1）台账状态：待整改 → 整改中 → 已复查 → 已销号\n（2）重大隐患：整改完成前不得开展实验，实行挂牌督办\n（3）同类问题：形成“一问题一措施”清单，举一反三\n（4）月度分析：重复出现的隐患纳入考核并修订规程',
          fc='#FFF9F4', ec=C_ORANGE, fs=7.2, radius=0.10, ha='left', va='top')
    return c.save('fig1_3.png')


def fig_1_4():
    c = Canvas(16.0, 8.1)
    c.box(0.30, 0.30, 7.35, 7.30, '', fc='#F7FBFF', ec=C_BLUE, lw=1.0, radius=0.10)
    c.text(3.97, 0.70, '第一重预防：风险分级管控', fs=10.5, bold=True, color=C_BLUE)
    levels = [('Ⅰ级/红色 重大风险', C_RED, C_RED_L, '学校党政主要负责人每年≥1次检查；报主管部门备案'),
              ('Ⅱ级/橙色 高风险', C_ORANGE, C_ORANGE_L, '分管校领导每年≥1次；职能部门每季度≥1次'),
              ('Ⅲ级/黄色 中风险', C_YELLOW, C_YELLOW_L, '职能部门每半年≥1次；二级单位每季度≥1次'),
              ('Ⅳ级/蓝色 低风险', C_BLUE, C_BLUE_L, '职能部门每年≥1次；二级单位每半年≥1次')]
    for i, (lab, c1, c2, txt) in enumerate(levels):
        y = 1.12 + i * 0.94
        c.box(0.62, y, 2.72, 0.76, lab, fc=c1, ec=c1, tc='white', bold=True, fs=7.9, radius=0.10)
        c.box(3.44, y, 3.95, 0.76, txt, fc=c2, ec='none', fs=7.0, radius=0.10)
    c.text(3.97, 5.08, '管控措施优先级：工程技术措施 ＞ 管理措施 ＞ 个体防护', fs=8.0, color=C_BLUE)
    c.text(3.97, 5.52, '分级依据：危险源存量 + 风险评价表累计评分', fs=7.4, color=C_GREY)
    c.box(0.62, 5.90, 6.75, 1.35,
          '风险清单（一源一档）：危险源—可能后果—现有措施—剩余风险—责任人—检查频次',
          fc=C_BLUE_L, ec=C_BLUE, fs=7.6, radius=0.10)

    c.box(8.35, 0.30, 7.35, 7.30, '', fc='#FFF9F4', ec=C_ORANGE, lw=1.0, radius=0.10)
    c.text(12.02, 0.70, '第二重预防：隐患排查治理', fs=10.5, bold=True, color=C_ORANGE)
    items = ['人员行为：不培训上岗、违章操作、擅自变更',
             '设备设施：压力容器/气瓶超期、联锁失效',
             '介质物料：可燃液体超量存放、氧气系统沾油',
             '环境条件：通风不良、通道占用、标识缺失',
             '管理缺陷：制度空转、记录不全、演练走过场']
    for i, it in enumerate(items):
        c.box(8.70, 1.12 + i * 0.94, 6.65, 0.76, '●  ' + it, fc=C_ORANGE_L, ec='none', fs=7.2,
              radius=0.10, ha='left')
    c.box(8.70, 5.90, 6.65, 1.35,
          '检查频次：岗位日巡（实验结束必巡）— 课题组周查 —\n二级单位月检 — 学校季度抽查\n治理要求：重大隐患挂牌督办，整改完成前停止实验',
          fc=C_ORANGE_L, ec=C_ORANGE, fs=7.0, radius=0.10, ha='left')
    c.text(8.0, 7.90, '两条防线共同指向“事故预防”；以变更管理和应急准备兜底，形成“管风险—治隐患—强应急”闭环',
           fs=8.2, bold=True, color=C_RED)
    return c.save('fig1_4.png')


def fig_1_5():
    c = Canvas(16.0, 7.4)
    c.box(0.30, 0.35, 4.60, 6.45, '', fc='#F7FBFF', ec=C_BLUE, lw=1.0, radius=0.10)
    c.text(2.60, 0.72, '变更触发条件', fs=10, bold=True, color=C_BLUE)
    trig = ['新增危险源（新介质、新火工品）', '工艺参数越界（压力/温度/流量）', '设备设施变更（试验件、管路）',
            '人员变更（新生、外协人员）', '场地与流程变更（搬迁、时序）', '外部条件变化（法规、标准）']
    for i, t in enumerate(trig):
        c.box(0.60, 1.10 + i * 0.90, 3.95, 0.72, t, fc=C_BLUE_L, ec=C_BLUE, fs=7.2, radius=0.10)
    c.box(5.55, 2.45, 4.25, 2.25,
          '变更申请与审批\n\n填写《试验/工艺变更审批表》\n明确变更内容、影响范围、\n临时控制措施与恢复条件',
          fc=C_TEAL_L, ec=C_TEAL, fs=7.8, radius=0.12)
    c.arrow((4.90, 3.55), (5.53, 3.55), color=C_GREY, lw=2.0, ms=12)
    c.text(5.22, 3.25, '提出', fs=8)
    outs = [('经验证：风险等级不变，按原方案执行', C_GREEN, C_GREEN_L, 3.00),
            ('经验证：等级升高，升级管控并报备', C_ORANGE, C_ORANGE_L, 3.55),
            ('经验证：存在不可接受风险，停止实验', C_RED, C_RED_L, 4.10)]
    for t, c1, c2, ey in outs:
        c.box(10.55, 1.20 + outs.index((t, c1, c2, ey)) * 1.75, 5.10, 1.20, t, fc=c2, ec=c1,
              fs=7.8, radius=0.10)
        c.arrow((9.82, 3.10 + outs.index((t, c1, c2, ey)) * 0.45), (10.53, ey), color=c1, lw=1.3, rad=0.10)
    c.poly_arrow([(13.10, 6.55), (7.68, 6.55), (7.68, 4.75)], color=C_GREY, lw=1.1, ms=8)
    c.line([(7.68, 6.55), (7.68, 4.75)], color=C_GREY, lw=1.1, ls=(0, (4, 3)))
    c.text(10.40, 6.75, '实施记录与效果验证 → 更新风险清单、作业指导书与培训内容', fs=7.8, color=C_GREY)
    return c.save('fig1_5.png')


def fig_1_6():
    c = Canvas(16.0, 8.4)
    layers = [
        ('法律法规\n与国家标准', '《安全生产法》《消防法》《突发事件应对法》；GB 50016、GB 2894、GB 18218 等', C_RED, C_RED_L),
        ('部门规章\n与行业规范', '教育部《高等学校实验室安全规范》《实验室安全分级分类管理办法》；GJB 9549、QJ 1167A', C_ORANGE, C_ORANGE_L),
        ('学校制度', '《科研实验安全风险评估与管理办法》（校科字〔2023〕28号）等校级文件、安全生产责任书', C_YELLOW, C_YELLOW_L),
        ('学院细则\n与项目文件', '学院实施细则、试验大纲、试验细则、操作规程（SOP）、应急处置卡', C_TEAL, C_TEAL_L),
        ('执行记录\n与表单', '风险评估报告、准入证书、检查表、隐患整改单、变更审批表、培训记录、演练记录', C_BLUE, C_BLUE_L),
    ]
    for i, (t, d, c1, c2) in enumerate(layers):
        y = 0.35 + i * 1.48
        c.box(0.35, y, 3.05, 1.25, t, fc=c1, ec=c1, tc='white', bold=True, fs=8.6, radius=0.10)
        c.box(3.55, y, 12.05, 1.25, d, fc=c2, ec=c1, fs=7.8, radius=0.10, ha='left')
        if i < len(layers) - 1:
            c.arrow((1.87, y + 1.27), (1.87, y + 1.46), color=C_GREY, lw=1.2, ms=8)
    c.text(8.0, 8.15, '“上一层立规矩、下一层抓落实”：制度向下传导，记录向上支撑，形成可追溯的证据链',
           fs=8.2, color=C_BLUE)
    return c.save('fig1_6.png')


if __name__ == '__main__':
    fig_1_1(); fig_1_2(); fig_1_3(); fig_1_4(); fig_1_5(); fig_1_6()
