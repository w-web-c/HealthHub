# -*- coding: utf-8 -*-
"""生成 2 分钟答辩演示视频：真实页面截图轮播 + 科普配音背景音。

作业要求（考核文档任务6）：选题背景 → 功能演示（PC端 + 移动端各一段）
→ AI 使用亮点（提示词/迭代/效率）→ 合规与审查。
本视频按该结构编排 10 段，覆盖 PC 管理端、移动 H5、微信小程序三端，
并展示 AI 封面 + AI 配音集成证据与合规声明。据实标注为"截图合成"而非实时录屏。

更新记录：
- 2026-12-13 上午：重截 PC 登录/看板（原为无法访问错误页），修复 -t 70 截断 bug，画面铺满 120 秒。
- 2026-12-13 晚：按作业要求补足截图，新增 后台文章管理页、HBuilder H5 运行、
  微信小程序端 三段；手机竖屏图改为"虚化背景 + 居中清晰前景"避免大片白边。10 段各 12 秒。
"""
import os, subprocess, shutil
from PIL import Image, ImageFilter, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, 'docs', '截图证据')
OUT = os.path.join(ROOT, 'docs', '演示视频', '演示视频_截图合成.mp4')
FRAMES = os.path.join(ROOT, 'docs', '演示视频', '_frames')
AUDIO = os.path.join(ROOT, 'assets', 'audio', 'narration_water_v1_tts.mp3')
TOTAL = 120
W, H = 1280, 720

# (截图, 说明) —— 顺序贴合作业讲解脚本结构
SLIDES = [
    ('pc_login.png',                  '选题背景/系统入口：管理后台登录'),
    ('pc_admin_5174.png',             '功能演示·PC端：数据看板'),
    ('pc_admin_articles_complete.png','功能演示·PC端：文章管理（AI封面+AI配音集成）'),
    ('hbuilder_h5_edge_running.png',  '功能演示·跨平台：HBuilder H5 运行'),
    ('mobile_home.png',               '功能演示·移动端：资讯首页'),
    ('mobile_detail.png',             'AI亮点：文章详情（AI配音+合规声明）'),
    ('mobile_category.png',           '功能演示·移动端：分类浏览'),
    ('mobile_qa.png',                 '功能演示·移动端：健康问答'),
    ('wechat_miniprogram_home.png',   '功能演示·跨平台：微信小程序（开发者工具）'),
    ('mobile_mine.png',               '合规与审查：我的页合规说明'),
]
N = len(SLIDES)
CLIP = TOTAL / N  # 每段 12 秒


def make_frame(src, dst):
    """把任意尺寸截图处理成 1280x720：横图 scale+补边；竖图虚化背景+居中清晰前景。"""
    im = Image.open(src).convert('RGB')
    iw, ih = im.size
    ratio = iw / ih
    if ratio >= 1.15:
        # 横图：等比缩放铺满，浅色补边
        s = min(W / iw, H / ih)
        nw, nh = int(iw * s), int(ih * s)
        fg = im.resize((nw, nh), Image.LANCZOS)
        canvas = Image.new('RGB', (W, H), '#f5f7f9')
        canvas.paste(fg, ((W - nw) // 2, (H - nh) // 2))
    else:
        # 竖图：放大虚化铺满作背景，前景等比居中（高度占 94%），加白边描边
        bs = max(W / iw, H / ih)
        bw, bh = int(iw * bs), int(ih * bs)
        bg = im.resize((bw, bh), Image.LANCZOS)
        left, top = (bw - W) // 2, (bh - H) // 2
        bg = bg.crop((left, top, left + W, top + H))
        bg = bg.filter(ImageFilter.GaussianBlur(22))
        bg = ImageEnhance.Brightness(bg).enhance(0.62)
        target_h = int(H * 0.94)
        fs = target_h / ih
        fw, fh = int(iw * fs), target_h
        fg = im.resize((fw, fh), Image.LANCZOS)
        border = Image.new('RGB', (fw + 6, fh + 6), 'white')
        border.paste(fg, (3, 3))
        bg.paste(border, ((W - fw - 6) // 2, (H - fh - 6) // 2))
        canvas = bg
    canvas.save(dst, quality=92)


# 1) 预处理所有截图为统一 16:9 帧
if os.path.isdir(FRAMES):
    shutil.rmtree(FRAMES)
os.makedirs(FRAMES, exist_ok=True)
frames = []
for i, (img, desc) in enumerate(SLIDES):
    src = os.path.join(D, img)
    dst = os.path.join(FRAMES, f'frame_{i:02d}.jpg')
    make_frame(src, dst)
    frames.append(dst)
    print(f'[{i+1:2d}/{N}] {img:32s} -> {desc}')

# 2) 等长拼接为 120 秒无声视频
inputs, filters = [], []
for i, fp in enumerate(frames):
    inputs += ['-loop', '1', '-t', f'{CLIP:.3f}', '-i', fp]
    filters.append(f'[{i}:v]scale={W}:{H},setsar=1,fps=25[v{i}]')
filters.append(''.join(f'[v{i}]' for i in range(N)) + f'concat=n={N}:v=1:a=0[v]')
silent = OUT.replace('.mp4', '_silent.mp4')
r = subprocess.run(
    ['ffmpeg', '-y'] + inputs + ['-filter_complex', ';'.join(filters), '-map', '[v]',
     '-c:v', 'libx264', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '25', silent],
    capture_output=True, text=True)
print('VIDEO', 'OK' if r.returncode == 0 else 'FAIL')
if r.returncode:
    print(r.stderr[-1000:]); raise SystemExit(1)

# 3) 混入科普配音，循环铺满 120 秒
r2 = subprocess.run(
    ['ffmpeg', '-y', '-i', silent, '-stream_loop', '-1', '-i', AUDIO,
     '-c:v', 'copy', '-c:a', 'aac', '-b:a', '96k', '-t', str(TOTAL),
     '-map', '0:v:0', '-map', '1:a:0', '-shortest', OUT],
    capture_output=True, text=True)
print('AUDIO', 'OK' if r2.returncode == 0 else 'FAIL')
if r2.returncode:
    print(r2.stderr[-1000:]); raise SystemExit(1)

shutil.rmtree(FRAMES, exist_ok=True)
os.remove(silent)
print('OUTPUT', OUT, os.path.getsize(OUT), 'bytes')
