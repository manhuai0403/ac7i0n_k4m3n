# -*- coding: utf-8 -*-
"""把背景音乐放慢到 0.9 倍（同时降调），转成 Ren'Py 用的 .ogg。

做法：用线性插值把波形拉长 1/0.9 倍，采样率保持 44100 不变。
     —— 拉长 + 采样率不变 = 变慢且降调（磁带没电那种感觉）
     —— libsndfile 的 Vorbis 编码器只接受标准采样率，所以不能直接改采样率
"""
import os

import numpy as np
import soundfile as sf

SRC_DIR = r"原音频"   # 放慢前的原始音频放在这里
DST_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "audio")

JOBS = [
    ("背景音乐1.mp3", "bgm_1.ogg"),
    ("背景音乐2.mp3", "bgm_2.ogg"),
]

RATE = 0.9          # 0.9 = 放慢到 90%
FADE = 0.2          # 首尾淡入淡出，防爆音


def stretch(data, rate):
    """把波形拉长到 1/rate 倍（rate<1 即变慢）。"""
    n_in = data.shape[0]
    n_out = int(round(n_in / rate))
    x_in = np.arange(n_in, dtype=np.float64)
    x_out = np.linspace(0.0, n_in - 1, n_out)
    out = np.empty((n_out, data.shape[1]), dtype=np.float32)
    for ch in range(data.shape[1]):
        out[:, ch] = np.interp(x_out, x_in, data[:, ch])
    return out


def process(src, dst):
    data, sr = sf.read(src, always_2d=True)
    data = data.astype(np.float32)

    peak = float(np.abs(data).max())
    if peak > 0:
        data = data / peak * 0.9

    data = stretch(data, RATE)

    fade_n = int(FADE * sr)
    if fade_n > 0 and data.shape[0] > 2 * fade_n:
        ramp = np.linspace(0.0, 1.0, fade_n, dtype=np.float32)[:, None]
        data[:fade_n] *= ramp
        data[-fade_n:] *= ramp[::-1]

    # 一次性写整段会让 libsndfile 崩掉，分块写
    with sf.SoundFile(dst, "w", samplerate=sr, channels=data.shape[1],
                      format="OGG", subtype="VORBIS") as f:
        step = 65536
        for i in range(0, data.shape[0], step):
            f.write(data[i:i + step])

    print("%s → %s" % (os.path.basename(src), os.path.basename(dst)))
    print("   %.1f 秒 → %.1f 秒   %.2f MB"
          % (data.shape[0] / sr / (1 / RATE) * RATE, data.shape[0] / sr,
             os.path.getsize(dst) / 1024 / 1024))


if __name__ == "__main__":
    os.makedirs(DST_DIR, exist_ok=True)
    for a, b in JOBS:
        process(os.path.join(SRC_DIR, a), os.path.join(DST_DIR, b))
