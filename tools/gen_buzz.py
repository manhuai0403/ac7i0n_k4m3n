# -*- coding: utf-8 -*-
"""合成一段 CRT 故障蜂鸣音，给红屏那段用。

设计：
    低频锯齿（58Hz）+ 二次谐波（116Hz）+ 高频电流声（1180Hz）+ 一点底噪
    叠加 0.5Hz 的缓慢起伏，听起来像显示器在硬撑

循环处理：
    时长 4 秒，所有频率都是 0.25Hz 的整数倍，首尾自然衔接，循环无缝。
"""
import os

import numpy as np
import soundfile as sf

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "audio", "buzz.ogg")

SR = 44100
DUR = 4.0
N = int(SR * DUR)
t = np.arange(N) / SR


def saw(freq):
    """锯齿波（相位 0~2π 循环）"""
    return 2.0 * ((t * freq) % 1.0) - 1.0


def square(freq):
    return np.sign(np.sin(2 * np.pi * freq * t))


rng = np.random.default_rng(2012)

# 主音：低频锯齿，闷、压
sig = 0.55 * saw(58.0)
sig += 0.22 * saw(116.0)

# 电流声：高频方波，音量很小，只在脑仁里响
sig += 0.05 * square(1180.0)

# 底噪
sig += 0.02 * rng.standard_normal(N)

# 缓慢起伏（0.5Hz，整数倍所以能无缝循环）
trem = 0.82 + 0.18 * np.sin(2 * np.pi * 0.5 * t)
sig *= trem

# 稍微削一下尖峰，别刺耳
sig = np.tanh(sig * 1.2) * 0.55

# 单声道转立体声
stereo = np.stack([sig, sig], axis=1).astype(np.float32)

with sf.SoundFile(OUT, "w", samplerate=SR, channels=2, format="OGG", subtype="VORBIS") as f:
    step = 65536
    for i in range(0, stereo.shape[0], step):
        f.write(stereo[i:i + step])

print("生成", os.path.basename(OUT), "%.1f 秒  %.0f KB" % (DUR, os.path.getsize(OUT) / 1024))
