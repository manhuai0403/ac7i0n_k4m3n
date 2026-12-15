# -*- coding: utf-8 -*-
"""从一段 MP3 里按秒数截出一个小片段（按帧边界切，切出来仍是合法 MP3）。

用法：
    python slice_click.py 起始秒 时长秒
例如：
    python slice_click.py 0.35 0.12
"""
import os
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "鼠标点击音.mp3")
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "audio", "click.mp3")

BITRATES = [0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320]
RATES = [44100, 48000, 32000]


def main():
    start = float(sys.argv[1]) if len(sys.argv) > 1 else 1.04
    dur = float(sys.argv[2]) if len(sys.argv) > 2 else 0.26

    data = open(SRC, "rb").read()

    # 跳过 ID3
    pos = 0
    if data[:3] == b"ID3":
        size = ((data[6] & 0x7F) << 21) | ((data[7] & 0x7F) << 14) | ((data[8] & 0x7F) << 7) | (data[9] & 0x7F)
        pos = 10 + size

    i = data.find(b"\xff", pos)
    while i >= 0 and i + 4 < len(data):
        if (data[i + 1] & 0xE0) == 0xE0:
            break
        i = data.find(b"\xff", i + 1)

    # 按帧切开
    frames = []
    p = i
    while p + 4 < len(data) and data[p] == 0xFF and (data[p + 1] & 0xE0) == 0xE0:
        b2 = data[p + 2]
        br = BITRATES[(b2 >> 4) & 0x0F] * 1000
        sr = RATES[(b2 >> 2) & 0x03]
        pad = (b2 >> 1) & 0x01
        flen = 144 * br // sr + pad
        frames.append(data[p:p + flen])
        p += flen

    frame_ms = 26.12
    first = int(start * 1000 / frame_ms)
    count = max(1, int(dur * 1000 / frame_ms))

    chunk = frames[first:first + count]
    if not chunk:
        print("起始位置超出文件长度")
        return

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(b"".join(chunk))

    print("已截取 %.2f 秒 ~ %.2f 秒（%d 帧，%d 字节）→ %s" % (
        first * frame_ms / 1000.0,
        (first + len(chunk)) * frame_ms / 1000.0,
        len(chunk), os.path.getsize(OUT), OUT))


if __name__ == "__main__":
    main()
