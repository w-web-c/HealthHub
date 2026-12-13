# -*- coding: utf-8 -*-
"""生成2分钟演示视频：真实页面截图轮播 + 科普配音背景音。
注意：这是截图合成的演示视频（非实时录屏），如实标注。
修复记录：2026-12-13 重新截取 PC 管理端登录页/数据看板（原图为无法访问错误页），
         并修正原脚本 -t 70 导致画面只有 70 秒的截断 bug，改为画面铺满 120 秒。
"""
import subprocess, os

D = 'docs/截图证据'
OUT = 'docs/演示视频/演示视频_截图合成.mp4'
AUDIO = 'assets/audio/narration_water_v1_tts.mp3'
TOTAL = 120  # 视频总时长（秒）
SLIDES = [
    'pc_login.png',        # PC 管理端登录页（重新截取）
    'pc_admin_5174.png',   # PC 管理端数据看板（重新截取）
    'mobile_home.png',     # 移动端首页
    'mobile_detail.png',   # 文章详情
    'mobile_category.png', # 分类浏览
    'mobile_qa.png',       # 健康问答
    'mobile_mine.png',     # 我的·合规声明
]
N = len(SLIDES)
CLIP = TOTAL / N  # 每段时长，7 段共 120 秒

# 1) 每段截图缩放铺满 1280x720（保持比例，补白边），等长拼接成 120 秒无声视频
inputs, filters = [], []
for i, img in enumerate(SLIDES):
    inputs += ['-loop', '1', '-t', f'{CLIP:.3f}', '-i', f'{D}/{img}']
    filters.append(
        f'[{i}:v]scale=1280:720:force_original_aspect_ratio=decrease,'
        f'pad=1280:720:(ow-iw)/2:(oh-ih)/2:#f5f7f9,setsar=1,fps=25[v{i}]'
    )
concat = ''.join(f'[v{i}]' for i in range(N))
filters.append(f'{concat}concat=n={N}:v=1:a=0[v]')
fc = ';'.join(filters)

silent = OUT.replace('.mp4', '_silent.mp4')
cmd = ['ffmpeg', '-y'] + inputs + [
    '-filter_complex', fc, '-map', '[v]',
    '-c:v', 'libx264', '-preset', 'medium', '-pix_fmt', 'yuv420p',
    '-r', '25', silent,
]
r = subprocess.run(cmd, capture_output=True, text=True)
print('VIDEO', 'OK' if r.returncode == 0 else 'FAIL')
if r.returncode:
    print(r.stderr[-800:])
    raise SystemExit(1)

# 2) 混入科普配音作为背景讲解，循环音频铺满 120 秒
cmd2 = [
    'ffmpeg', '-y', '-i', silent, '-stream_loop', '-1', '-i', AUDIO,
    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '96k',
    '-t', str(TOTAL), '-map', '0:v:0', '-map', '1:a:0', '-shortest', OUT,
]
r2 = subprocess.run(cmd2, capture_output=True, text=True)
print('AUDIO', 'OK' if r2.returncode == 0 else 'FAIL')
if r2.returncode:
    print(r2.stderr[-800:])
else:
    os.remove(silent)
    print('OUTPUT', OUT)
