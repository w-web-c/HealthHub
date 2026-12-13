# -*- coding: utf-8 -*-
"""生成2分钟演示视频：截图轮播 + 标题字幕卡 + 科普配音背景音
注意：这是截图合成的演示视频（非实时录屏），如实标注。
"""
import subprocess, os
D = 'docs/截图证据'
OUT = 'docs/演示视频/演示视频_截图合成.mp4'
AUDIO = 'assets/audio/narration_water_v1_tts.mp3'
FONT = r'C\:/Windows/Fonts/msyh.ttc'
slides = [
    ('pc_login.png', '健康科普平台 HealthHub', 'PC 管理端 · 登录页'),
    ('mobile_home.png', '移动端首页', '搜索 / 分类 / 文章卡片 / AI 配音'),
    ('mobile_detail.png', '文章详情', 'AI 配音播放器 + AIGC 合规声明'),
    ('mobile_category.png', '分类浏览', '五类健康科普'),
    ('mobile_qa.png', '健康问答', '提交问题 / 管理员审核发布'),
    ('mobile_mine.png', '我的 · 合规声明', '素材来源与授权说明'),
]
# 每段时长(秒)：标题卡2s + 截图10s，共约72s；配70s音频
CLIP = 20
inputs, filters = [], []
for i, (img, title, sub) in enumerate(slides):
    inputs += ['-loop', '1', '-t', str(CLIP), '-i', f'{D}/{img}']
    # 图片缩放铺满 1280x720
    filters.append(f'[{i}:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:#f5f7f9,setsar=1[v{i}]')
# 串行拼接各段
n = len(slides)
concat = ''.join(f'[v{i}][t{i}]' for i in range(n))
filters.append(concat + f'concat=n={n}:v=1:a=0[cat]')
# 片头标题卡（用color源+drawtext）
filters.insert(0, f'color=c=#2e7d5b:s=1280x720:d=3,drawtext=fontfile={FONT}:text=%{{...}}:fontsize=60:fontcolor=white:x=(w-tw)/2:y=(h-th)/2[head]')
# 简化：不做片头动态字，直接拼接截图段 + 整体drawtext用标题列表太复杂，改成静态标注在视频开头
# 重新组装：只用截图段拼接
filters = [f for f in filters if 'color=c=' not in f]
concat = ''.join(f'[v{i}]' for i in range(n))
filters = [f'[{i}:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:#f5f7f9,setsar=1[v{i}]' for i in range(n)]
filters.append(concat + f'concat=n={n}:v=1:a=0[v]')
fc = ';'.join(filters)
cmd = ['ffmpeg', '-y'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-c:v', 'libx264', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-t', '70', OUT]
r = subprocess.run(cmd, capture_output=True, text=True)
print('VIDEO', 'OK' if r.returncode==0 else 'FAIL')
if r.returncode: print(r.stderr[-600:])
# 混入音频（科普配音，作为背景讲解）
if r.returncode == 0:
    tmp = OUT.replace('.mp4', '_silent.mp4')
    os.rename(OUT, tmp)
    cmd2 = ['ffmpeg','-y','-i',tmp,'-stream_loop','2','-i',AUDIO,'-c:v','copy','-c:a','aac','-b:a','96k','-t','120','-map','0:v:0','-map','1:a:0',OUT]
    r2 = subprocess.run(cmd2, capture_output=True, text=True)
    print('AUDIO', 'OK' if r2.returncode==0 else 'FAIL')
    if r2.returncode: print(r2.stderr[-400:])
    else: os.remove(tmp)
