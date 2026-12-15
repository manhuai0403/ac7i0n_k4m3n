# -*- coding: utf-8 -*-
"""用智谱 CogView-3-Flash（免费）生成校门口背景。

用法：
    1. 去 https://bigmodel.cn/usercenter/proj-mgmt/apikeys 领一个免费 API Key
    2. 设环境变量（PowerShell）：
           $env:ZHIPU_API_KEY = "你的key"
    3. 运行：
           python tools/gen_gate.py

生成结果会保存到 game/images/bg_gate_raw.png，
之后再跑 tools/make_bg.py 转成游戏里的像素黑白风。
"""
import base64
import json
import os
import sys
import urllib.request

API = "https://open.bigmodel.cn/api/paas/v4/images/generations"

PROMPT = (
    "中国二线城市一所普通高中的校门口，傍晚，阴天，"
    "铁栅栏大门半开，门口有一小段水泥路和两棵行道树，"
    "远处是旧居民楼，画面安静、空旷、没有人物，"
    "纪实摄影风格，低饱和，灰调"
)

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "game", "images", "bg_gate_raw.png")


def main():
    key = os.environ.get("ZHIPU_API_KEY", "").strip()
    if not key:
        print("没有找到 ZHIPU_API_KEY")
        print("先去 https://bigmodel.cn/usercenter/proj-mgmt/apikeys 领一个免费的")
        print('然后在 PowerShell 里执行：$env:ZHIPU_API_KEY = "你的key"')
        sys.exit(1)

    body = json.dumps({
        "model": "cogview-3-flash",
        "prompt": PROMPT,
        "size": "1440x720",
    }).encode("utf-8")

    req = urllib.request.Request(
        API,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + key,
        },
        method="POST",
    )

    print("正在生成……")
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    url = data["data"][0]["url"]
    print("生成完成：", url)

    with urllib.request.urlopen(url, timeout=120) as img:
        raw = img.read()

    with open(OUT, "wb") as f:
        f.write(raw)

    print("已保存到", OUT)
    print("接着运行：python tools/make_bg.py <刚才那张> game/images/bg_gate.png levels=5 brightness=0.9 contrast=1.1")


if __name__ == "__main__":
    main()
