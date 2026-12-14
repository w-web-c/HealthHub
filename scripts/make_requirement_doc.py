# -*- coding: utf-8 -*-
"""生成正式 Word 版《需求与设计说明书》。

严格按作业要求八项：项目背景、用户角色、功能清单（含优先级）、数据库 ER 图或表结构、
接口清单、页面原型草图、风险与合规说明、分工与进度。含封面/目录/页眉页脚页码。
所有事实取自 final-project-redo 真实工程（db.js / routes/api.js / middleware/auth.js）。
运行：python scripts/make_requirement_doc.py
"""
import os
import tempfile
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', '需求与设计说明书.docx')
TMP = tempfile.mkdtemp(prefix='reqdoc_')

NAME = '王仕雄'
SID = '2420505348'
BLUE = RGBColor(0x1F, 0x4E, 0x79)
BLUE2 = RGBColor(0x2E, 0x74, 0xB5)
GRAY = RGBColor(0x59, 0x59, 0x59)


def font_path():
    for p in [r'C:\Windows\Fonts\msyh.ttc', r'C:\Windows\Fonts\simhei.ttf',
              r'C:\Windows\Fonts\simsun.ttc']:
        if os.path.exists(p):
            return p
    return None


FP = font_path()


def f(size, bold=False):
    if not FP:
        return ImageFont.load_default()
    try:
        return ImageFont.truetype(FP, size)
    except Exception:
        return ImageFont.load_default()


# ---------------- 文档工具函数 ----------------
def set_font(run, name='宋体', size=10.5, bold=False, color=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.append(rFonts)
    rFonts.set(qn('w:eastAsia'), name)
    rFonts.set(qn('w:ascii'), name)
    rFonts.set(qn('w:hAnsi'), name)


def h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    set_font(p.add_run(text), '黑体', 15, bold=True, color=BLUE)
    # 段下横线
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '4')
    bottom.set(qn('w:color'), '2E74B5')
    pbdr.append(bottom)
    pPr.append(pbdr)
    return p


def h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    set_font(p.add_run(text), '黑体', 12, bold=True, color=BLUE2)
    return p


def para(doc, text, size=10.5, italic=False, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.35
    if align is not None:
        p.alignment = align
    run = p.add_run(text)
    set_font(run, '宋体', size)
    run.italic = italic
    return p


def bullet(doc, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(2)
    set_font(p.add_run(text), '宋体', 10.5)
    return p


def code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.4)
    p.paragraph_format.space_after = Pt(4)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), 'F2F2F2')
    pPr.append(shd)
    run = p.add_run(text)
    set_font(run, 'Consolas', 9)
    return run and p


def table(doc, headers, rows, widths=None, size=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = t.rows[0].cells
    for i, htext in enumerate(headers):
        hdr[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(hdr[i].paragraphs[0].add_run(htext), '宋体', size, bold=True)
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:fill'), 'DCE6F1')
        hdr[i]._tc.get_or_add_tcPr().append(shd)
        if widths:
            hdr[i].width = Cm(widths[i])
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            set_font(cells[i].paragraphs[0].add_run(str(val)), '宋体', size)
            if widths:
                cells[i].width = Cm(widths[i])
    return t


def add_image(doc, path, caption, width_cm=15):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=Cm(width_cm))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(cap.add_run(caption), '宋体', 9, color=GRAY)


def add_page_number(paragraph):
    run = paragraph.add_run()
    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1); run._r.append(instrText); run._r.append(fldChar2)
    set_font(run, '宋体', 9, color=GRAY)


# ---------------- 示意图生成 ----------------
def draw_er():
    """绘制 ER 关系示意图（实体-关系）。"""
    W, H = 1000, 560
    im = Image.new('RGB', (W, H), 'white')
    d = ImageDraw.Draw(im)
    title_f = f(26, True); ent_f = f(19, True); txt_f = f(15)
    d.text((W//2 - d.textlength('数据库 ER 关系图', font=title_f)//2, 18),
           '数据库 ER 关系图', fill='#1F4E79', font=title_f)

    def box(x, y, w, h, name, fields, color):
        d.rounded_rectangle([x, y, x+w, y+h], radius=10, outline=color, width=3, fill='#F7FAFD')
        d.rectangle([x, y, x+w, y+38], fill=color)
        d.text((x+w//2-d.textlength(name, font=ent_f)//2, y+8), name, fill='white', font=ent_f)
        yy = y + 46
        for line in fields:
            d.text((x+14, yy), line, fill='#333333', font=txt_f)
            yy += 26

    # users
    box(40, 90, 230, 200, 'users 管理员', [
        'PK  id', '    username', '    password_hash', '    role', '    created_at'], '#2E74B5')
    # categories
    box(40, 340, 230, 175, 'categories 分类', [
        'PK  id', '    name', '    sort', '    created_at'], '#548235')
    # articles
    box(385, 210, 250, 260, 'articles 科普文章', [
        'PK  id', '    title / summary', '    content', '    cover',
        '    audio_url', '    views / status', 'FK  category_id', '    created_at'], '#C55A11')
    # questions
    box(730, 90, 230, 200, 'questions 问答', [
        'PK  id', '    nickname', '    question', '    answer', '    status'], '#7030A0')

    # 关系连线：categories 1 -> N articles
    d.line([270, 427, 385, 380], fill='#548235', width=3)
    d.text((280, 400), '1 : N', fill='#548235', font=txt_f)
    d.text((272, 448), 'category_id', fill='#548235', font=txt_f)
    # users 1 -> N articles（发布）
    d.line([270, 200, 385, 290], fill='#2E74B5', width=3)
    d.text((278, 225), '1 : N 发布', fill='#2E74B5', font=txt_f)
    # questions 独立
    d.text((735, 320), '独立表（用户提问）', fill='#7030A0', font=txt_f)

    p = os.path.join(TMP, 'er.png')
    im.save(p)
    return p


def draw_wireframe(kind):
    """绘制页面原型线框图。"""
    if kind == 'mobile_home':
        W, H = 380, 720
        im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
        f1 = f(20, True); f2 = f(15)
        d.rectangle([0, 0, W, 60], fill='#2E7D5B')
        d.text((14, 18), '健康科普  HealthHub', fill='white', font=f1)
        d.rounded_rectangle([14, 74, W-14, 112], radius=8, outline='#BBBBBB', width=2)
        d.text((28, 85), '🔍 搜索健康知识', fill='#999999', font=f2)
        tags = ['全部', '健康饮食', '科学运动', '睡眠健康', '用药安全']
        x = 14
        for i, t in enumerate(tags):
            w = d.textlength(t, font=f2) + 24
            d.rounded_rectangle([x, 126, x+w, 160], radius=14,
                                fill='#2E7D5B' if i == 0 else '#EEF2F0')
            d.text((x+12, 135), t, fill='white' if i == 0 else '#555', font=f2)
            x += w + 8
        for i in range(3):
            y = 178 + i*130
            d.rectangle([14, y, W-14, y+118], outline='#DDDDDD', width=2)
            d.rectangle([20, y+6, 120, y+90], fill='#E8EEF5')
            d.text((130, y+10), '科普文章标题', fill='#333', font=f2)
            d.text((130, y+36), '摘要文字...', fill='#888', font=f2)
            d.rounded_rectangle([130, y+70, 200, y+96], radius=10, fill='#2E7D5B')
            d.text((140, y+75), 'AI 配音', fill='white', font=f2)
        d.rectangle([0, H-56, W, H], fill='#F5F5F5')
        for i, t in enumerate(['首页', '分类', '问答', '我的']):
            d.text((30+i*90, H-40), t, fill='#2E7D5B' if i == 0 else '#888', font=f2)
    elif kind == 'detail':
        W, H = 380, 720
        im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
        f1 = f(19, True); f2 = f(15)
        d.rectangle([0, 0, W, 60], fill='#2E7D5B')
        d.text((120, 18), '文章详情', fill='white', font=f1)
        d.rectangle([0, 60, W, 200], fill='#E8EEF5')
        d.text((130, 125), '[ 封面大图 ]', fill='#8899AA', font=f2)
        d.text((16, 214), '科学睡眠：睡够8小时还不够', fill='#222', font=f1)
        d.text((16, 248), '睡眠健康  ·  144 阅读', fill='#888', font=f2)
        d.rounded_rectangle([14, 285, W-14, 335], radius=8, fill='#F0F6F2', outline='#2E7D5B', width=2)
        d.text((24, 295), '▶  AI 生成配音讲解', fill='#2E7D5B', font=f1)
        d.rectangle([24, 325, W-30, 329], fill='#CCCCCC')
        for j, line in enumerate(['正文段落一：睡眠质量比时长更重要...',
                                  '正文段落二：深睡眠比例、入睡潜伏期...',
                                  '正文段落三：改善睡眠环境的建议...']):
            d.text((16, 360+j*34), line, fill='#444', font=f2)
        d.rounded_rectangle([14, 500, W-14, 545], radius=6, fill='#FFF4E5')
        d.text((22, 512), '本文素材由 AIGC 生成，仅供参考', fill='#B26A00', font=f2)
    else:  # pc_admin
        W, H = 900, 560
        im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
        f1 = f(20, True); f2 = f(16)
        d.rectangle([0, 0, 170, H], fill='#2E7D5B')
        d.text((24, 20), 'HealthHub 管理后台', fill='white', font=f1)
        for i, t in enumerate(['仪表盘', '文章管理', '分类管理', '问答管理', '素材管理']):
            d.rectangle([0, 90+i*60, 170, 90+i*60+50],
                        fill='#276A4B' if i == 1 else '#2E7D5B')
            d.text((40, 105+i*60), t, fill='white', font=f2)
        d.rectangle([170, 0, W, 56], fill='#F5F7F9')
        d.text((190, 16), '首页 / 文章管理', fill='#666', font=f2)
        d.text((W-140, 16), 'admin  ▾', fill='#666', font=f2)
        # 表格
        cols = [190, 470, 600, 720, 830]
        heads = ['ID', '标题', '封面', 'AI配音', '操作']
        for i, hd in enumerate(heads):
            d.rectangle([cols[i], 80, cols[i+1] if i+1 < len(cols) else W-10, 116], fill='#DCE6F1')
            d.text((cols[i]+8, 88), hd, fill='#333', font=f2)
        for r in range(5):
            y = 116 + r*60
            d.rectangle([190, y, W-10, y+60], outline='#DDD', width=1)
            d.text((198, y+18), str(5-r), fill='#444', font=f2)
            d.text((cols[1]+8, y+18), '科普文章标题...', fill='#444', font=f2)
            d.rectangle([cols[2]+8, y+8, cols[2]+70, y+50], fill='#E8EEF5')
            d.text((cols[3]+8, y+18), 'AI生成', fill='#2E7D5B', font=f2)
            d.text((cols[4]+8, y+18), '编辑 删除', fill='#888', font=f2)
    p = os.path.join(TMP, kind + '.png')
    im.save(p)
    return p


# ---------------- 主流程 ----------------
def build():
    doc = Document()
    st = doc.styles['Normal']
    st.font.name = '宋体'
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

    # 页眉
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    set_font(hp.add_run('医药健康科普平台 HealthHub · 需求与设计说明书'), '宋体', 8, color=GRAY)
    # 页脚页码
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(fp.add_run('第 '), '宋体', 9, color=GRAY)
    add_page_number(fp)
    set_font(fp.add_run(' 页  /  王仕雄 2420505348'), '宋体', 9, color=GRAY)

    # ===== 封面 =====
    for _ in range(3):
        doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run('网页前端技术综合大作业'), '黑体', 20, bold=True, color=BLUE)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    set_font(p.add_run('需求与设计说明书'), '黑体', 30, bold=True, color=BLUE)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    set_font(p.add_run('—— 医药健康科普平台 HealthHub ——'), '黑体', 15, bold=True, color=BLUE2)
    for _ in range(4):
        doc.add_paragraph()
    for line in [f'姓名：{NAME}　　学号：{SID}',
                 '角色：组长 / 产品经理（1 人组，兼任全部角色）',
                 '版本：v1.2　　日期：2026-12-14']:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        set_font(p.add_run(line), '宋体', 12, color=RGBColor(0x40, 0x40, 0x40))
    doc.add_page_break()

    # ===== 目录 =====
    h1(doc, '目　录')
    toc = [
        '一、项目背景', '二、用户角色', '三、功能清单（含优先级）',
        '四、数据库设计（表结构 + ER 图 + 建表 SQL）', '五、RESTful 接口清单',
        '六、页面原型草图', '七、风险与合规说明', '八、分工与进度计划', '九、Git 规范（附加）',
    ]
    for t in toc:
        para(doc, t, size=11)
    para(doc, '（本说明书依据考核文档任务1步骤2要求编写，覆盖全部八项必备内容）',
         size=9, italic=True)
    doc.add_page_break()

    # ===== 一、项目背景 =====
    h1(doc, '一、项目背景')
    para(doc, '大众获取健康知识的渠道日益碎片化，短视频与社交平台上的健康信息质量参差不齐，'
              '存在伪科学、夸大宣传等风险。本项目「医药健康科普平台 HealthHub」面向公众提供'
              '经过整理的健康科普文章、AI 配音讲解与在线问答，借助 AIGC 工具生产图文与音视频素材，'
              '通过 PC 管理端维护内容、移动端触达用户，实现"一次生产、多端分发"。')
    para(doc, '平台采用三端一后端架构：PC 管理端（Vue 3 + Element Plus）负责内容维护，'
              '移动端（uni-app，可编译为 H5 与微信小程序）负责用户触达，'
              '后端（Express 4 + SQLite）提供统一 REST 接口、鉴权、限流与脱敏。'
              '开发环境使用 SQLite 零配置运行，生产环境提供 MySQL 8.0 建表 SQL 与迁移说明。')
    h2(doc, '1.1 建设目标')
    bullet(doc, '建立可维护的健康科普内容库，支持文章、分类、问答的结构化管理。')
    bullet(doc, '通过 AIGC 生成图文、配音与视频素材，降低内容生产成本并规范合规标识。')
    bullet(doc, '一套后端接口支撑 PC 管理端、移动 H5、微信小程序三端，保证数据一致。')
    bullet(doc, '落实安全基线：参数化查询、token 鉴权、敏感字段脱敏、接口限流。')

    # ===== 二、用户角色 =====
    h1(doc, '二、用户角色')
    table(doc, ['角色', '使用端', '说明', '主要诉求'], [
        ['普通读者（C 端）', '移动 H5 / 小程序', '公众用户', '浏览科普文章、播放 AI 配音、分类检索、提交健康问答'],
        ['内容管理员（B 端）', 'PC 管理端', '内容维护者', '文章/分类/问答增删改查、素材管理、查看统计数据'],
        ['系统（后端服务）', '服务器', '支撑层', '提供统一 REST 接口、鉴权、限流、脱敏与数据存储'],
    ], [3.2, 3, 2.8, 7])
    para(doc, '本组为 1 人组，本人兼任上述全部角色：既作为管理员维护内容，也作为开发者实现三端与后端，'
              '并承担需求、设计、测试与答辩工作。')

    # ===== 三、功能清单 =====
    h1(doc, '三、功能清单（含优先级）')
    para(doc, '优先级定义：P0 必须做（核心功能，缺一不可）、P1 应该做（重要增强）、'
              'P2 可选（有余力实现）。功能在 PC / 移动 / 后端三端的分布如下表。')
    table(doc, ['编号', '功能', '优先级', '端', '说明'], [
        ['F01', '文章列表（分页/搜索/按分类筛选）', 'P0', '移动 + PC', '首页核心'],
        ['F02', '文章详情（图文 + AI 配音播放）', 'P0', '移动', '集成 AIGC 配音素材'],
        ['F03', '文章管理（增删改查）', 'P0', 'PC', '管理端核心'],
        ['F04', '分类管理（增删改查）', 'P0', 'PC', '支撑 F01 筛选'],
        ['F05', '健康问答提交与列表', 'P1', '移动 + PC', '用户提问、管理员审核回复'],
        ['F06', '用户登录与鉴权', 'P0', 'PC + 后端', '管理接口需 Bearer token'],
        ['F07', 'AI 配音 / 数字人素材展示', 'P1', '移动', '素材来源与合规标识'],
        ['F08', '后台统计数据看板', 'P2', 'PC', '文章数/问答数/分类数/总阅读'],
        ['F09', '接口限流与敏感字段脱敏', 'P0', '后端', '安全基线（60 次/分钟）'],
        ['F10', '深色模式 / 主题切换', 'P2', '移动', '可选增强（未实现）'],
    ], [1.4, 6.2, 1.6, 2.8, 4])
    para(doc, '说明：F10 为可选增强项，本次未实现；其余 P0/P1 功能均已落地并通过自测。',
         size=9, italic=True)

    # ===== 四、数据库设计 =====
    h1(doc, '四、数据库设计（表结构 + ER 图 + 建表 SQL）')
    h2(doc, '4.1 表结构')
    table(doc, ['表名', '说明', '主要字段'], [
        ['users', '管理员账号', 'id(PK), username, password_hash, role, created_at'],
        ['categories', '文章分类', 'id(PK), name, sort, created_at'],
        ['articles', '科普文章', 'id(PK), title, summary, content, cover, category_id(FK), audio_url, views, status, created_at'],
        ['questions', '健康问答', 'id(PK), nickname, question, answer, status, created_at'],
        ['admins_log', '操作日志（预留可选）', 'id(PK), admin_id, action, created_at'],
    ], [2.6, 3.2, 10.2])
    para(doc, '实际运行库包含前 4 张表；admins_log 为预留表，建表 SQL 中已给出定义。')

    h2(doc, '4.2 ER 关系图')
    er = draw_er()
    add_image(doc, er, '图 4-1　数据库 ER 关系图（实体、主键/外键与基数关系）', 15)
    bullet(doc, 'categories 1 : N articles —— articles.category_id 外键关联 categories.id')
    bullet(doc, 'users 1 : N articles —— 本简化版由管理员统一发布')
    bullet(doc, 'questions 为独立表，存放用户提问与管理员回复')

    h2(doc, '4.3 建表 SQL（MySQL 8.0 生产环境）')
    code(doc,
         'CREATE DATABASE IF NOT EXISTS health_db DEFAULT CHARSET utf8mb4;\n'
         'USE health_db;\n\n'
         'CREATE TABLE users (\n'
         '  id BIGINT PRIMARY KEY AUTO_INCREMENT,\n'
         '  username VARCHAR(50) NOT NULL UNIQUE,\n'
         '  password_hash VARCHAR(255) NOT NULL,\n'
         '  role VARCHAR(20) NOT NULL DEFAULT \'admin\',\n'
         '  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP\n'
         ') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;\n\n'
         'CREATE TABLE categories (\n'
         '  id BIGINT PRIMARY KEY AUTO_INCREMENT,\n'
         '  name VARCHAR(50) NOT NULL,\n'
         '  sort INT NOT NULL DEFAULT 0,\n'
         '  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP\n'
         ') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;\n\n'
         'CREATE TABLE articles (\n'
         '  id BIGINT PRIMARY KEY AUTO_INCREMENT,\n'
         '  title VARCHAR(200) NOT NULL,\n'
         '  summary VARCHAR(500) DEFAULT \'\',\n'
         '  content TEXT,\n'
         '  cover VARCHAR(255) DEFAULT \'\',\n'
         '  category_id BIGINT NOT NULL,\n'
         '  audio_url VARCHAR(255) DEFAULT \'\',\n'
         '  views INT NOT NULL DEFAULT 0,\n'
         '  status TINYINT NOT NULL DEFAULT 1,\n'
         '  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,\n'
         '  INDEX idx_articles_category (category_id),\n'
         '  INDEX idx_articles_status (status)\n'
         ') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;\n\n'
         'CREATE TABLE questions (\n'
         '  id BIGINT PRIMARY KEY AUTO_INCREMENT,\n'
         '  nickname VARCHAR(50) DEFAULT \'匿名用户\',\n'
         '  question VARCHAR(500) NOT NULL,\n'
         '  answer TEXT,\n'
         '  status TINYINT NOT NULL DEFAULT 0,\n'
         '  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP\n'
         ') ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;')
    para(doc, '开发环境使用 SQLite（better-sqlite3）零配置运行，字段与上述 MySQL 表一一对应；'
              '密码使用 Node 内置 crypto.scryptSync 加盐哈希存储，不保存明文。',
         size=9, italic=True)

    # ===== 五、接口清单 =====
    h1(doc, '五、RESTful 接口清单')
    para(doc, '统一响应结构：{ code, message, data, total }，code=0 表示成功。'
              'Base URL：http://127.0.0.1:3000/api。鉴权方式为 Bearer token（HMAC-SHA256 签名）。')
    table(doc, ['方法', '路径', '说明', '鉴权', '主要参数'], [
        ['POST', '/auth/login', '管理员登录', '否', 'username, password'],
        ['GET', '/auth/me', '当前登录用户信息', '是', '—'],
        ['GET', '/categories', '分类列表', '否', '—'],
        ['POST', '/categories', '新增分类', '是', 'name, sort'],
        ['PUT', '/categories/:id', '修改分类', '是', 'name, sort'],
        ['DELETE', '/categories/:id', '删除分类', '是', '—'],
        ['GET', '/articles', '文章列表（分页/搜索/筛选）', '否', 'keyword, category, page, size'],
        ['GET', '/articles/:id', '文章详情（阅读量+1）', '否', '—'],
        ['POST', '/articles', '新增文章', '是', 'title, summary, content, category_id, cover, audio_url'],
        ['PUT', '/articles/:id', '修改文章', '是', '同上'],
        ['DELETE', '/articles/:id', '删除文章', '是', '—'],
        ['GET', '/questions', '问答列表（已审核、脱敏）', '否', 'page, size'],
        ['POST', '/questions', '提交问答', '否', 'nickname, question'],
        ['GET', '/admin/questions', '管理端问答全量', '是', '—'],
        ['PUT', '/questions/:id', '回答/审核问答', '是', 'answer, status'],
        ['DELETE', '/questions/:id', '删除问答', '是', '—'],
        ['GET', '/stats', '统计数据', '是', '—'],
        ['GET', '/assets/audio', 'AI 配音素材列表', '否', '—'],
    ], [1.8, 4.2, 4.6, 1.6, 3.8], size=8.5)
    para(doc, '错误码：400 参数错误、401 未登录/token 失效、403 越权、404 不存在、429 限流、500 服务端错误。'
              '共 18 个接口（含 2 个鉴权接口），完整请求/响应示例见《接口文档 API.md》与《接口自测报告》。',
         size=9, italic=True)

    # ===== 六、页面原型草图 =====
    h1(doc, '六、页面原型草图')
    h2(doc, '6.1 移动端首页')
    mh = draw_wireframe('mobile_home')
    add_image(doc, mh, '图 6-1　移动端首页原型：搜索 → 分类标签 → 文章卡片 → 底部 tabBar', 7)
    h2(doc, '6.2 文章详情页')
    dt = draw_wireframe('detail')
    add_image(doc, dt, '图 6-2　文章详情原型：封面 → 标题信息 → AI 配音播放器 → 正文 → 合规标识', 7)
    h2(doc, '6.3 PC 管理端')
    pc = draw_wireframe('pc_admin')
    add_image(doc, pc, '图 6-3　PC 管理端原型：左侧菜单 → 面包屑/用户 → 数据表格与操作', 15)
    para(doc, '三端页面共用同一套后端接口；PC 与 H5 通过 Vite 代理访问 /api，'
              '小程序通过请求层配置后端地址，接口约定以本说明书第五章为准。')

    # ===== 七、风险与合规 =====
    h1(doc, '七、风险与合规说明')
    table(doc, ['风险点', '应对措施'], [
        ['健康建议涉及医疗误导', '文章标注"科普内容仅供参考，不构成医疗建议"；问答经管理员审核后发布'],
        ['用户隐私数据', '问答昵称默认匿名；不收集手机号等敏感信息；密码用 scrypt 加盐哈希，不存明文'],
        ['AIGC 素材版权与标识', '每处 AI 素材加可见"AI 生成"标识；建立《素材来源与授权清单》与提示词记录'],
        ['内容审核', '用户提问默认 status=0，需管理员审核回复后才展示'],
        ['注入与越权', '全接口参数化查询；管理接口 Bearer token 鉴权；分页上限 30；固定窗口限流 60 次/分钟'],
    ], [4.2, 11.8])
    para(doc, '以上 8 项安全与合规检查已在《审查清单与证据》《接口自测报告》中逐项给出命令输出或截图证据。')

    # ===== 八、分工与进度 =====
    h1(doc, '八、分工与进度计划')
    para(doc, '本项目为 1 人组，本人兼任组长/产品经理、后端开发、前端 PC、前端移动、素材与测试全部角色。')
    table(doc, ['角色', '职责', '交付物'], [
        ['组长/产品经理', '需求、进度、协调、答辩主讲', '需求说明书、进度表、答辩脚本'],
        ['后端开发', '数据库设计、接口实现、接口文档', 'Express 项目、接口文档、自测报告'],
        ['前端开发（PC）', '管理端界面', 'Vue 3 项目 final-admin'],
        ['前端开发（移动）', '移动端应用', 'uni-app 项目 final-mobile（H5/小程序）'],
        ['素材与测试', 'AIGC 素材、测试、合规检查', '素材包、测试报告、合规清单'],
    ], [3.4, 6, 6.6])
    h2(doc, '8.1 进度安排')
    table(doc, ['阶段', '任务', '时间'], [
        ['1', '选题、需求与系统设计', '第 1 天'],
        ['2', 'Express 后端与接口自测', '第 2 天'],
        ['3', 'Vue3 PC 端 + uni-app 移动端', '第 3–4 天'],
        ['4', 'AIGC 素材生成与集成', '第 5 天'],
        ['5', '审查、测试与合规', '第 6 天'],
        ['6', '打包验证与答辩准备', '第 7 天'],
    ], [2, 10, 4])

    # ===== 九、Git 规范 =====
    h1(doc, '九、Git 规范（附加）')
    bullet(doc, '分支：main（稳定）、develop（开发）、feature-xxx（功能）')
    bullet(doc, '提交信息：feat: 新增文章列表接口 / fix: 修复分页越界 / docs: 补充接口文档')
    bullet(doc, '线上仓库：https://github.com/w-web-c/HealthHub（Public，评审可直接访问）')
    bullet(doc, '克隆命令：git clone https://github.com/w-web-c/HealthHub.git')

    doc.save(OUT)
    print('已生成:', OUT)
    print('段落', len(doc.paragraphs), '表格', len(doc.tables), '图片', len(doc.inline_shapes))


if __name__ == '__main__':
    build()
