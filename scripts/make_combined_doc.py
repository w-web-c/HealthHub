# -*- coding: utf-8 -*-
"""把 19 份分步骤证据文档合并为一份有序的 Word 文档。

复用 make_step_docs.py 的 builder 与其 helper：通过替换 new_doc / save，
让每个 builder 把内容写进同一个 Document，每步之间插入分页符，并在最前面
生成一份按任务 0-6、步骤 1-3 排序的目录。
运行：python scripts/make_combined_doc.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_step_docs as m

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn

combined = None
step_count = 0

# 目录数据（严格按任务 0-6、步骤 1-3 排序）
STEPS = [
    (0, 1, '确认选题（每组限1人）'),
    (0, 2, '确定个人角色及分配工作内容'),
    (1, 1, '用通义灵码辅助需求拆解与接口约定（决策由人做）'),
    (1, 2, '把 AI 输出转化为《需求与设计说明书》'),
    (1, 3, '建立 Git 仓库，约定分支规范与提交信息格式'),
    (2, 1, '按分层结构搭建后端，逐模块生成并测试'),
    (2, 2, '接口检查并形成《接口自测报告》（六项必查）'),
    (2, 3, '输出接口文档（含真实请求与响应示例）'),
    (3, 1, 'PC 管理端与移动端开发，共用同一套后端接口'),
    (3, 2, '建立统一的 .lingma/rules（两端共用规范）'),
    (4, 1, '按实验九生成全部素材，建立 prompts.md 记录'),
    (4, 2, '素材压缩与格式转换（WebP / 96kbps MP3 / H.264 MP4）'),
    (4, 3, '建立《素材来源与授权清单》'),
    (5, 1, '对照清单逐项检查，每项给出证据'),
    (5, 2, '编写测试用例并执行，形成《测试报告》'),
    (5, 3, '完成《AI 使用声明》'),
    (6, 1, '本地打包验证（PC build + H5 / 小程序发行）'),
    (6, 2, '准备 2 分钟演示视频及答辩讲解'),
    (6, 3, '2 分钟答辩（含代码细节追问准备）'),
]

BUILDERS = [
    m.t0s1, m.t0s2,
    m.t1s1, m.t1s2, m.t1s3,
    m.t2s1, m.t2s2, m.t2s3,
    m.t3s1, m.t3s2,
    m.t4s1, m.t4s2, m.t4s3,
    m.t5s1, m.t5s2, m.t5s3,
    m.t6s1, m.t6s2, m.t6s3,
]


def init_doc():
    """创建总文档：封面 + 按序目录。"""
    global combined
    combined = Document()
    st = combined.styles['Normal']
    st.font.name = '宋体'
    st.font.size = Pt(10.5)
    st.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

    # 封面标题
    cover = combined.add_paragraph()
    cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cover.paragraph_format.space_before = Pt(60)
    r = cover.add_run('网页前端技术综合大作业')
    m.set_font(r, '黑体', 22, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    cover2 = combined.add_paragraph()
    cover2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = cover2.add_run('分步骤证据汇总（任务 0–6，共 19 步）')
    m.set_font(r2, '黑体', 16, bold=True, color=RGBColor(0x2E, 0x74, 0xB5))
    sub = combined.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.paragraph_format.space_before = Pt(18)
    rs = sub.add_run(f'{m.NAME}　{m.SID}\n医药健康科普平台 HealthHub\n2026 年 12 月')
    m.set_font(rs, '宋体', 12, color=RGBColor(0x40, 0x40, 0x40))

    # 目录页
    pb = combined.add_paragraph()
    pb.add_run().add_break(WD_BREAK.PAGE)
    h = combined.add_paragraph()
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rh = h.add_run('目　录')
    m.set_font(rh, '黑体', 16, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))
    note = combined.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rn = note.add_run('（按作业任务 0–6、每任务步骤 1–3 顺序排列）')
    m.set_font(rn, '宋体', 9, color=RGBColor(0x80, 0x80, 0x80))
    rows = []
    for i, (t, s, title) in enumerate(STEPS, start=1):
        rows.append([str(i), f'任务{t} · 步骤{s}', title])
    m.add_table(combined, ['序号', '任务 / 步骤', '步骤名称'], rows, [1.5, 3.5, 11])
    return combined


def combined_new_doc(task, step, title):
    """每次 builder 调用时：分页 + 步骤进度 + 原标题块，返回同一个 Document。"""
    global combined, step_count
    if combined is None:
        init_doc()
    step_count += 1

    pb = combined.add_paragraph()
    pb.add_run().add_break(WD_BREAK.PAGE)

    tag = combined.add_paragraph()
    rt = tag.add_run(f'第 {step_count} / {len(STEPS)} 步')
    m.set_font(rt, '宋体', 9, color=RGBColor(0x80, 0x80, 0x80))

    h = combined.add_paragraph()
    h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = h.add_run(f'任务{task} · 步骤{step}：{title}')
    set_font_local = m.set_font
    set_font_local(r, '黑体', 16, bold=True, color=RGBColor(0x1F, 0x4E, 0x79))

    sub = combined.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rs = sub.add_run(
        f'网页前端技术综合大作业　|　{m.NAME} {m.SID}　|　医药健康科普平台 HealthHub'
    )
    m.set_font(rs, '宋体', 9.5, color=RGBColor(0x59, 0x59, 0x59))
    return combined


def combined_save(doc, filename):
    """屏蔽单文档保存，最终统一保存一次。"""
    return None


def main():
    m.new_doc = combined_new_doc
    m.save = combined_save

    for b in BUILDERS:
        b()

    out_name = '网页前端技术综合大作业-分步骤证据汇总.docx'
    out = os.path.join(m.OUT, out_name)
    combined.save(out)
    print('已生成合并文档:', out)
    print('共合并', step_count, '个步骤，段落', len(combined.paragraphs),
          '表格', len(combined.tables), '图片', len(combined.inline_shapes))
    return out


if __name__ == '__main__':
    main()
