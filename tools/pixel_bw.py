# -*- coding: utf-8 -*-
"""把一个透明 PNG 转成游戏的「黑白 + 像素」风格。

用法：
    python tools/pixel_bw.py 源图 输出图 [块大小=2] [色阶=16]
"""
import sys

import numpy as np
from PIL import Image


def pixel_bw(src, dst, block=2, levels=16, lift=0.0):
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    alpha = im.getchannel("A")

    g = im.convert("RGB").convert("L")
    arr = np.array(g).astype(np.float32)
    lo, hi = np.percentile(arr, 1), np.percentile(arr, 99)
    arr = np.clip((arr - lo) / max(1.0, hi - lo) * 255, 0, 255)
    if lift:
        # 抬暗部：纯黑变成深灰，深色轮廓在黑色背景上才看得见
        arr = arr * (1.0 - lift) + 255.0 * lift
    g = Image.fromarray(arr.astype(np.uint8), mode="L")

    small = (max(1, w // block), max(1, h // block))
    s = g.resize(small, Image.LANCZOS)

    a = np.array(s).astype(np.float32) / 255.0
    a = np.round(a * (levels - 1)) / (levels - 1) * 255
    s = Image.fromarray(a.astype(np.uint8), mode="L").resize((w, h), Image.NEAREST)

    sa = alpha.resize(small, Image.LANCZOS).resize((w, h), Image.NEAREST)

    Image.merge("RGBA", (s, s, s, sa)).save(dst)
    print(dst, "块 %dpx 色阶 %d" % (block, levels))


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    block = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    levels = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    lift = float(sys.argv[5]) if len(sys.argv) > 5 else 0.0
    pixel_bw(src, dst, block, levels, lift)
