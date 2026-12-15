from PIL import Image
import numpy as np
import os

IMG = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "images")
names = ["emo_xi", "emo_nu", "emo_you", "emo_si", "emo_bei", "emo_kong", "emo_jing"]

for n in names:
    src = os.path.join(IMG, n + ".png")
    dst = os.path.join(IMG, n + "_w.png")
    im = Image.open(src).convert("RGBA")
    a = np.array(im)
    alpha = a[:, :, 3]
    white = np.full_like(a, 245, dtype=np.uint8)
    white[:, :, 3] = alpha
    Image.fromarray(white, mode="RGBA").save(dst)
    print("生成", n + "_w.png", "不透明像素", int((alpha > 0).sum()))
