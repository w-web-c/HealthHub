"""补齐综合大作业缺失的两篇 AI 科普配音。

用 edge-tts（微软在线语音合成，zh-CN-XiaoxiaoNeural 温柔女声）生成：
- narration_takeout_v1_tts.mp3 —— 外卖怎么点才健康
- narration_sedentary_v1_tts.mp3 —— 久坐一小时身体在悄悄改变

输出到 assets/audio/，与已有 narration_water / narration_sleep 风格一致。
"""
import asyncio
import os
import shutil
import subprocess

import edge_tts

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIO_DIR = os.path.join(BASE, "assets", "audio")

TEXTS = {
    "narration_takeout_v1": """点外卖也能吃得健康，关键在搭配，不在忌口。
先说主食。别只要白米饭，能选杂粮饭、荞麦面、玉米就更好；主食一份就够，别加双份。
再说蛋白质。优先蒸、煮、炖、白灼，比如清蒸鱼、白切鸡、卤牛肉；少选炸鸡、红烧肉这类油糖双高的。
然后是蔬菜。记得单独加一份青菜，哪怕是一小份焯西兰花、蒜蓉油麦菜，也比没有强。
还有三个小技巧：酱料另装，自己控制用量；备注少油少盐；汤别喝完，钠悄悄就超标了。
最后提醒一句：再健康的搭配，也别天天吃。自己做饭的机会，还是值得留一些给日常。""",
    "narration_sedentary_v1": """久坐，被称为新型吸烟，不是吓唬人。
肌肉层面，臀部长期受压、髋屈肌缩短，腰背最容易先抗议；颈椎前伸、圆肩，也跟着来。
代谢层面，久坐会让肌肉对胰岛素的敏感度下降，血糖更容易波动，循环变慢，下肢容易水肿。
眼睛和大脑也会累。盯着屏幕久了，眨眼变少、眼干，注意力下降，效率低还不自知。
怎么办？记住一个数字：三十到四十五。每坐三十到四十五分钟，起身活动三到五分钟。
接杯水、伸个懒腰、走两层楼梯都算。关键是打断连续久坐，而不在于运动多剧烈。
把这些小动作设成手机提醒，今天就开始。""",
}

VOICE = "zh-CN-XiaoxiaoNeural"
RATE = "+0%"
PITCH = "-2Hz"


async def main():
    os.makedirs(AUDIO_DIR, exist_ok=True)
    for name, text in TEXTS.items():
        out = os.path.join(AUDIO_DIR, name + "_tts.mp3")
        for attempt in range(1, 5):
            try:
                comm = edge_tts.Communicate(text.replace("\n", " "), VOICE, rate=RATE, pitch=PITCH)
                await comm.save(out)
                size = os.path.getsize(out)
                if size > 10000:
                    print(f"tts -> {out} ({size} bytes)")
                    break
            except Exception as exc:  # noqa: BLE001
                print(f"  retry {attempt}/4 {name}: {exc}")
                await asyncio.sleep(2)
        else:
            raise RuntimeError("TTS failed: " + name)


if __name__ == "__main__":
    asyncio.run(main())
