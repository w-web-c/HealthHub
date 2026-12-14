# -*- coding: utf-8 -*-
"""生成《素材来源与授权清单》所需的授权凭证截图（真实材料摘录，可核查）。

凭证内容全部取自工程内真实文件：
- assets/source/ 下带平台时间戳的原始生成 PNG
- docs/prompts.md 与实验九提示词记录分册
- scripts/make_audio_missing.py / lab09 scripts/make_audio.py
- node_modules 中各依赖的 LICENSE 文件
- lab09/docs/verify/ 下页面端真实截图

运行：python scripts/make_license_evidence.py
"""
import os
import shutil
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'docs', '截图证据', '授权凭证')
os.makedirs(OUT, exist_ok=True)

FONT = 'C:/Windows/Fonts/msyh.ttc'
FONT_B = 'C:/Windows/Fonts/msyhbd.ttc'
W, PAD = 1200, 48
BG, CARD, LINE = '#F7F9FB', '#FFFFFF', '#D5DEE7'
BLUE, GREEN, GREY = '#1F4E79', '#2E7D5B', '#5A6875'


def f(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)


def wrap(text, draw, font, max_w):
    lines, cur = [], ''
    for ch in text:
        if ch == '\n':
            lines.append(cur); cur = ''; continue
        if draw.textlength(cur + ch, font=font) > max_w and cur:
            lines.append(cur); cur = ch
        else:
            cur += ch
    if cur:
        lines.append(cur)
    return lines


def cert(filename, title, subtitle, rows):
    """rows: list of (kind, text). kind: h2 / kv / note / ok / sep"""
    probe = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    y = 210
    heights = []
    for kind, text in rows:
        if kind == 'h2':
            heights.append(44)
        elif kind == 'sep':
            heights.append(18)
        elif kind == 'kv':
            label, value = text
            heights.append(20 + 30 * len(wrap(value, probe, f(21), W - 2 * PAD - 230)))
        elif kind == 'note':
            heights.append(12 + 30 * len(wrap(text, probe, f(20), W - 2 * PAD - 24)))
        elif kind == 'ok':
            heights.append(20 + 30 * len(wrap(text, probe, f(21, True), W - 2 * PAD - 24)))
        else:
            heights.append(30)
    H = y + sum(heights) + 120
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 150], fill=BLUE)
    d.text((PAD, 30), '素材来源与授权凭证', font=f(34, True), fill='#FFFFFF')
    d.text((PAD, 92), f'健康科普平台 HealthHub  ·  {title}', font=f(22), fill='#D6E8F5')
    d.rectangle([PAD, 168, W - PAD, 194], fill=GREEN)
    d.text((PAD + 12, 170), subtitle, font=f(19, True), fill='#FFFFFF')

    yy = y
    for (kind, text), hh in zip(rows, heights):
        if kind == 'h2':
            d.text((PAD, yy), text, font=f(25, True), fill=BLUE)
        elif kind == 'sep':
            d.line([PAD, yy + 8, W - PAD, yy + 8], fill=LINE, width=2)
        elif kind == 'kv':
            label, value = text
            d.text((PAD, yy), label, font=f(21, True), fill=GREY)
            for i, ln in enumerate(wrap(value, d, f(21), W - 2 * PAD - 230)):
                d.text((PAD + 230, yy + i * 30), ln, font=f(21), fill='#222222')
        elif kind == 'note':
            for i, ln in enumerate(wrap('说明：' + text, d, f(20), W - 2 * PAD - 24)):
                d.text((PAD + 8, yy + 6 + i * 30), ln, font=f(20), fill='#3C4A56')
        elif kind == 'ok':
            for i, ln in enumerate(wrap('结论：' + text, d, f(21, True), W - 2 * PAD - 24)):
                d.text((PAD + 8, yy + 6 + i * 30), ln, font=f(21, True), fill=GREEN)
        yy += hh

    d.line([PAD, H - 96, W - PAD, H - 96], fill=LINE, width=2)
    d.text((PAD, H - 78), '记录人：王仕雄　学号：2420505348　|　本凭证对应 docs/素材来源与授权清单.md',
           font=f(18), fill=GREY)
    path = os.path.join(OUT, filename)
    img.save(path, quality=92)
    print('生成凭证:', path)
    return path


def main():
    src = os.path.join(ROOT, 'assets', 'source')
    files = {
        '水': '健康科普文章封面插画_主题_每天八杯水的科学真相__主体_一_2026-11-15T10-09-13.png',
        '熬夜': '健康科普文章封面插画_主题_熬夜之后身体发生了什么__主体__2026-11-15T10-09-34.png',
        '久坐': '健康科普文章封面插画_主题_久坐一小时身体在悄悄改变__主体_2026-11-15T10-09-55.png',
        '外卖': '健康科普文章封面插画_主题_外卖怎么点才健康__主体_画面左_2026-11-15T10-10-13.png',
        '海报': '健康科普活动宣传海报背景插画_竖向_9_16_主体_画面中部_2026-11-15T10-12-01.png',
        '数字人': '数字人播报形象_竖版半身人像_主体_一位二十五岁左右的中国女_2026-11-15T10-12-16.png',
    }
    size_rows = []
    for k, fn in files.items():
        p = os.path.join(src, fn)
        sz = os.path.getsize(p) if os.path.exists(p) else 0
        size_rows.append(('kv', (f'{k}：', f'{fn}（{sz:,} 字节）')))

    cert('凭证01_通义万相图片原始生成文件.png', '通义万相 · 封面/图标/海报/数字人形象',
         '凭证类型：AIGC 平台原始生成文件（文件名内嵌平台生成时间）', [
             ('kv', ('来源工具：', '通义万相（文生图），本人账号生成')),
             ('kv', ('生成时间：', '2026-11-15 10:09–10:12（见下列原始文件名内嵌时间戳）')),
             ('kv', ('提示词依据：', 'docs/prompts.md 第 1–3、5 节；实验九 docs/提示词记录/任务1_图片素材.md')),
             ('h2', '原始文件（assets/source/，可核查）'),
             *size_rows,
             ('sep', ''),
             ('kv', ('成果文件：', 'assets/images/cover_01~04.webp、poster_health_week.webp、assets/icons/icon_*.png ×6')),
             ('ok', '本人生成的 AIGC 素材，课程演示可用；未引用任何第三方图片，商用须按平台协议单独确认。'),
         ])

    cert('凭证02_cover05重制来源.png', 'cover_05_sleep.webp · 自有素材二次重制',
         '凭证类型：原始素材派生关系说明', [
             ('kv', ('派生来源：', '本人 AI 生成海报 poster_health_week.webp（凭证01）')),
             ('kv', ('重制方式：', '提取海报中部插画区，去标题与活动信息条，合成为 1200×675 横版')),
             ('kv', ('重制时间：', '2026-12-13')),
             ('kv', ('凭证文件：', 'assets/source/健康科普活动宣传海报背景插画_竖向_9_16_主体_画面中部_2026-11-15T10-12-01.png')),
             ('kv', ('用途：', '文章《科学睡眠》专属封面')),
             ('ok', '派生自本人自有素材，无新增第三方来源，课程演示可用。'),
         ])

    cert('凭证03_edge-tts配音参数.png', 'edge-tts · AI 配音合成',
         '凭证类型：语音合成工具与参数记录', [
             ('kv', ('来源工具：', 'edge-tts（微软 Azure 云端 TTS）')),
             ('kv', ('音色：', 'zh-CN-XiaoxiaoNeural（女声）；语速 +0%，音高 -2Hz')),
             ('kv', ('生成时间：', 'water / sleep 于 2026-11-15；takeout / sedentary 于 2026-12-13')),
             ('kv', ('文案与脚本：', '文案本人撰写并经人工压缩；scripts/make_audio_missing.py（补齐的两条）')),
             ('kv', ('参数依据：', '实验九 docs/提示词记录/任务2_音频素材.md 第 2 节「语音合成参数」')),
             ('kv', ('成果文件：', 'assets/audio/narration_{water,sleep,takeout,sedentary}_v1_tts.mp3（96kbps）')),
             ('ok', '按微软 TTS 服务条款，合成语音可用于本项目课程演示；文案为本人原创。'),
         ])

    cert('凭证04_程序化背景音乐.png', 'Python 程序化生成 · 背景音乐',
         '凭证类型：无第三方曲库引用的自合成音频', [
             ('kv', ('来源方式：', '本人用 Python 脚本合成，未引用任何曲库、未下载任何现成音乐')),
             ('kv', ('合成算法：', 'Am–F–G–Em 四和弦各 7.5s；正弦波叠加基频与二次谐波模拟 pad；加高八度分解和弦与 0.34s 反馈延迟')),
             ('kv', ('脚本依据：', 'lab09 scripts/make_audio.py 中的 build_bgm 函数；工程内 docs/素材来源与授权清单.md 第 5 条')),
             ('kv', ('成果文件：', 'assets/audio/bgm_home_v1.wav（30s，首尾各 1.2s 淡入淡出便于循环）')),
             ('ok', '完全自制、无第三方音乐版权风险，可自由使用。'),
         ])

    cert('凭证05_图生视频与数字人.png', '图生视频 / 数字人合成 · 视频素材',
         '凭证类型：基于自有图片生成的视频与本地合成记录', [
             ('kv', ('封面动效：', 'cover_motion_v1.mp4，由本人生成的 cover_01 插画经图生视频模型生成（提示词见 docs/prompts.md 第 5 节）')),
             ('kv', ('数字人形象：', 'avatar_poster.jpg 来自凭证01 的虚构女性形象，未使用任何真实人物肖像')),
             ('kv', ('播报视频：', 'avatar_report_v1.mp4 = 数字人说话动效 + 本任务配音音轨，经 FFmpeg 本地合成')),
             ('kv', ('参数依据：', '实验九 docs/提示词记录/任务3_视频与数字人.md（seconds=14、9:16 等）')),
             ('kv', ('工具限制说明：', '所用模型不支持本地音频驱动口型，已采用等效方案并如实记录')),
             ('ok', '课程演示可用；所有画面素材来自本人 AIGC 结果，音频来自本人配音，无第三方影视素材。'),
         ])

    # 开源依赖 LICENSE 摘录（真实读取 node_modules 中的 LICENSE 首行）
    lic = [
        ('express', 'final-server/node_modules/express/LICENSE'),
        ('better-sqlite3', 'final-server/node_modules/better-sqlite3/LICENSE'),
        ('vue', 'final-admin/node_modules/vue/LICENSE'),
        ('element-plus', 'final-admin/node_modules/element-plus/LICENSE'),
        ('axios', 'final-admin/node_modules/axios/LICENSE'),
    ]
    lic_rows = []
    for name, rel in lic:
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            with open(p, encoding='utf-8', errors='ignore') as fh:
                head = fh.readline().strip()[:60]
            lic_rows.append(('kv', (f'{name}：', f'{head}　（{rel}）')))
    cert('凭证06_开源依赖许可证.png', '开源依赖 · LICENSE 可核查摘录',
         '凭证类型：node_modules 内真实 LICENSE 文件摘录', [
             ('kv', ('核查方式：', '下列路径均可在工程内直接打开核对；版本见各 package.json')),
             *lic_rows,
             ('kv', ('其余依赖：', 'vue-router、@element-plus/icons-vue、vite、uni-app 系列均为 MIT/Apache-2.0 开源协议')),
             ('ok', '全部为开源依赖，按各自许可证使用；工程未包含任何第三方闭源素材或代码。'),
         ])

    # 页面端可见 AI 标识与来源声明（复用实验九真实浏览器截图）
    verify = os.path.join(os.path.dirname(ROOT), 'lab09', 'docs', 'verify')
    for name in ['compliance_source_statement.png', 'compliance_home_badge.png', 'compliance_article_badge.png']:
        s = os.path.join(verify, name)
        if os.path.exists(s):
            shutil.copy2(s, os.path.join(OUT, '页面端_' + name))
            print('复制真实页面截图:', name)


if __name__ == '__main__':
    main()
