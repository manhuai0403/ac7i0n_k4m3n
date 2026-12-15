# -*- coding: utf-8 -*-
"""把 7 张回忆背景处理成游戏统一的黑白像素风。

配方（和其它 bg_* 一致）：
    灰度 → 自动拉伸对比 → 提亮 → 压到 8 档灰
原图先备份到 docs/原始背景-彩色/
"""
import glob
import os
import shutil

import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(BASE, "game", "images")
BAK = os.path.join(BASE, "docs", "原始背景-彩色")

LEVELS = 8
BOOST = 1.18


def convert(path):
    im = Image.open(path).convert("RGB")
    g = im.convert("L")
    a = np.array(g).astype(np.float32)

    lo, hi = np.percentile(a, 2), np.percentile(a, 98)
    a = np.clip((a - lo) / max(1.0, hi - lo) * 255, 0, 255)
    a = np.clip(a * BOOST, 0, 255)

    step = 255 / (LEVELS - 1)
    a = np.round(a / step) * step

    Image.fromarray(a.astype(np.uint8), mode="L").save(path)


def main():
    os.makedirs(BAK, exist_ok=True)
    files = sorted(glob.glob(os.path.join(IMG, "bg_mem*.png")))
    for f in files:
        name = os.path.basename(f)
        bak = os.path.join(BAK, name)
        if not os.path.exists(bak):
            shutil.copy2(f, bak)
        convert(f)
        print("处理完成", name, "%.0f KB" % (os.path.getsize(f) / 1024))


if __name__ == "__main__":
    main()
