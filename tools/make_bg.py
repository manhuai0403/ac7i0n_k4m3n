# -*- coding: utf-8 -*-
"""把照片处理成游戏的像素黑白风背景（1280x720）。

做法和 bg_game.png 一致：
    灰度 -> 缩到 320x180 -> 减色阶（色块感）-> 最近邻放大 4 倍
"""
import sys
from PIL import Image, ImageEnhance


def make_bg(src, dst, crop_ratio=16 / 9, levels=6, small=(320, 180),
            brightness=1.0, contrast=1.06, gamma=1.0, mode="crop"):
    im = Image.open(src).convert("RGB")

    w, h = im.size
    target = crop_ratio

    if mode == "crop":
        # 居中裁成 16:9（会放大，适合本来就很宽的照片）
        if w / h > target:
            nw = int(h * target)
            box = ((w - nw) // 2, 0, (w - nw) // 2 + nw, h)
        else:
            nh = int(w / target)
            box = (0, (h - nh) // 2, w, (h - nh) // 2 + nh)
        im = im.crop(box)
    elif mode == "fitw":
        # 按宽度铺满，上下裁掉一点（几乎不放大）
        nw = 1280
        nh = int(h * nw / w)
        im = im.resize((nw, nh), Image.LANCZOS)
        if nh > 720:
            top = (nh - 720) // 2
            im = im.crop((0, top, nw, top + 720))
    else:
        # 保留整张图，两侧/上下补深灰，像一段记忆的画面
        canvas = Image.new("RGB", (1280, 720), (44, 44, 44))
        im.thumbnail((1280, 720), Image.LANCZOS)
        canvas.paste(im, ((1280 - im.size[0]) // 2, (720 - im.size[1]) // 2))
        im = canvas

    # 2) 灰度 + 明暗
    im = im.convert("L")
    im = ImageEnhance.Brightness(im).enhance(brightness)
    im = ImageEnhance.Contrast(im).enhance(contrast)

    # 3) 缩成低分辨率
    im = im.resize(small, Image.LANCZOS)

    # 4) 减色阶：把 0-255 压成 levels 档
    step = 255 / (levels - 1)
    px = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            v = px[x, y]
            px[x, y] = int(round(v / step) * step)

    # 5) 最近邻放大
    im = im.resize((1280, 720), Image.NEAREST)
    im = im.convert("RGB")
    im.save(dst)
    return dst


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    kw = {}
    for a in sys.argv[3:]:
        k, v = a.split("=")
        if v in ("crop", "pad", "fitw"):
            kw[k] = v
        else:
            kw[k] = float(v) if "." in v else int(v)
    print(make_bg(src, dst, **kw))
