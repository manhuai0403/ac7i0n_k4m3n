# -*- coding: utf-8 -*-
"""去掉立绘的白底，输出透明背景的 PNG。

1. 从四边洪水填充，把「和边缘连通的近白色」认成背景
2. 再扫一遍：被包围住的、几乎纯白的大块区域也算背景（比如手臂和头之间的空隙）
3. 边缘收缩 1 像素 + 轻微羽化，去掉白边
"""
import sys
from collections import deque

import numpy as np
from PIL import Image, ImageFilter


def _flood(near_white, seeds):
    h, w = near_white.shape
    bg = np.zeros((h, w), dtype=bool)
    dq = deque()

    for y, x in seeds:
        if 0 <= y < h and 0 <= x < w and near_white[y, x] and not bg[y, x]:
            bg[y, x] = True
            dq.append((y, x))

    while dq:
        y, x = dq.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near_white[ny, nx] and not bg[ny, nx]:
                bg[ny, nx] = True
                dq.append((ny, nx))

    return bg


def remove_white_bg(src, dst, thresh=236, pure=252, min_hole=400):
    im = Image.open(src).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape

    near_white = (a[:, :, 0] >= thresh) & (a[:, :, 1] >= thresh) & (a[:, :, 2] >= thresh)

    # 1) 从四边灌
    seeds = [(y, x) for x in range(w) for y in (0, h - 1)]
    seeds += [(y, x) for y in range(h) for x in (0, w - 1)]
    bg = _flood(near_white, seeds)

    # 2) 被包围的白色：
    #    大多数是头发/手臂之间的空隙（要挖掉），
    #    但眼镜的镜片也是白的——镜片周围有深蓝色镜框，用这个区分。
    pure_white = (a[:, :, 0] >= pure) & (a[:, :, 1] >= pure) & (a[:, :, 2] >= pure)
    rest = pure_white & ~bg

    blue = (a[:, :, 2].astype(int) - a[:, :, 0].astype(int) > 35) & (a[:, :, 2] > 70)

    seen = np.zeros((h, w), dtype=bool)
    for y0 in range(h):
        for x0 in range(w):
            if rest[y0, x0] and not seen[y0, x0]:
                comp = _flood(rest, [(y0, x0)])
                seen |= comp

                ys, xs = np.where(comp)
                y1, y2 = ys.min(), ys.max()
                x1, x2 = xs.min(), xs.max()

                # 往外扩 4 像素，看这一圈里有没有蓝色镜框
                ry1, ry2 = max(0, y1 - 4), min(h, y2 + 5)
                rx1, rx2 = max(0, x1 - 4), min(w, x2 + 5)
                ring_blue = blue[ry1:ry2, rx1:rx2].sum()

                if ring_blue < 12:
                    bg |= comp

    # 2.5) 镜片补白：镜片和背景是同一种白，抠图时会被连根拔掉。
    #      先把白色腐蚀 2 像素（断开镜片和外部背景之间的细缝），
    #      再找被包住的白块，其中贴着深蓝镜框的就是镜片。
    blue_mask = ((a[:, :, 2].astype(int) - a[:, :, 0].astype(int) > 30) & (a[:, :, 2] > 60))
    whiteish = (a[:, :, 0] >= 240) & (a[:, :, 1] >= 240) & (a[:, :, 2] >= 240)

    w_img = Image.fromarray((whiteish * 255).astype(np.uint8), mode="L")
    w_er = np.asarray(w_img.filter(ImageFilter.MinFilter(5))) > 128     # 腐蚀 2 像素

    seeds_l = [(y, x) for x in range(w) for y in (0, h - 1)]
    seeds_l += [(y, x) for y in range(h) for x in (0, w - 1)]
    outside = _flood(w_er, seeds_l)

    islands = w_er & ~outside

    lens = np.zeros((h, w), dtype=bool)
    if islands.any() and blue_mask.any():
        blue_d = np.asarray(
            Image.fromarray((blue_mask * 255).astype(np.uint8), mode="L").filter(ImageFilter.MaxFilter(9))
        ) > 128

        seen_l = np.zeros((h, w), dtype=bool)
        ys0, xs0 = np.where(islands)
        for y0, x0 in zip(ys0, xs0):
            if seen_l[y0, x0]:
                continue
            comp = _flood(islands, [(y0, x0)])
            seen_l |= comp
            if (comp & blue_d).any():
                lens |= comp

        # 腐蚀时缩掉的边缘再补回来
        lens_img = Image.fromarray((lens * 255).astype(np.uint8), mode="L").filter(ImageFilter.MaxFilter(5))
        lens = (np.asarray(lens_img) > 128) & whiteish

    print("镜片补白像素:", int(lens.sum()))

    alpha = np.where(bg, 0, 255).astype(np.uint8)

    # 3) 颜色外扩：把不透明区域的颜色往半透明边缘"渗"过去，
    #    这样边缘不会残留白边（白边本质是白色像素 + 半透明）
    rgb = a.astype(np.float32)
    opaque = alpha >= 250

    for _ in range(6):
        acc = np.zeros_like(rgb)
        cnt = np.zeros((h, w, 1), dtype=np.float32)

        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            shifted_rgb = np.roll(rgb, (dy, dx), axis=(0, 1))
            shifted_ok = np.roll(opaque, (dy, dx), axis=(0, 1)).astype(np.float32)[..., None]
            acc += shifted_rgb * shifted_ok
            cnt += shifted_ok

        need = (cnt[..., 0] > 0) & (~opaque) & (alpha > 0)
        if not need.any():
            break
        rgb[need] = acc[need] / cnt[need]

    # 3.5) 孤立白点：贴着轮廓、周围大半是透明的白色像素，一律清掉
    trans = (alpha == 0).astype(np.float32)
    trans_img = Image.fromarray((trans * 255).astype(np.uint8), mode="L")
    trans_ratio = np.asarray(trans_img.filter(ImageFilter.BoxBlur(3))).astype(np.float32) / 255.0

    light = (rgb.min(axis=2) >= 238)
    kill = light & (alpha > 0) & (trans_ratio > 0.55)
    alpha = alpha.copy()
    alpha[kill] = 0
    print("清掉孤立白点:", int(kill.sum()))

    # 4) 收缩 1 像素，再轻微羽化
    ai = Image.fromarray(alpha, mode="L")
    ai = ai.filter(ImageFilter.MinFilter(3))
    ai = ai.filter(ImageFilter.GaussianBlur(0.6))
    alpha = np.array(ai)
    alpha[alpha < 26] = 0

    # 2.6) 兜底：原图是白、现在透明、但四周几乎都是实心的像素，多半是被误抠的镜片
    opaque_ratio = np.asarray(
        Image.fromarray(((alpha > 0) * 255).astype(np.uint8), mode="L").filter(ImageFilter.BoxBlur(2))
    ).astype(np.float32) / 255.0
    glasses_box = np.zeros((h, w), dtype=bool)
    if blue_mask.any():
        ys_b, xs_b = np.where(blue_mask)
        by1, by2 = max(0, ys_b.min() - 8), min(h, ys_b.max() + 9)
        bx1, bx2 = max(0, xs_b.min() - 8), min(w, xs_b.max() + 9)
        glasses_box[by1:by2, bx1:bx2] = True

    # 被镜框围住的透明区域：从画面边缘灌进去到不了的，就是镜片内部
    transparent = (alpha == 0)
    seeds_t = [(y, x) for x in range(w) for y in (0, h - 1)]
    seeds_t += [(y, x) for y in range(h) for x in (0, w - 1)]
    outside_t = _flood(transparent, seeds_t)
    enclosed_t = transparent & ~outside_t

    refill = whiteish & glasses_box & (enclosed_t | ((opaque_ratio > 0.42) & transparent))
    lens = lens | refill
    print("兜底补白像素:", int(refill.sum()))

    rgb[lens] = (255, 255, 255)
    alpha[lens] = 255

    out = np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alpha])
    Image.fromarray(out, mode="RGBA").save(dst)
    print(dst, "背景占比 %.1f%%" % (100.0 * bg.sum() / (h * w)))


if __name__ == "__main__":
    remove_white_bg(sys.argv[1], sys.argv[2])
