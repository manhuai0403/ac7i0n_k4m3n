import io
import os
tp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "zz_tmp_splash.rpy")
io.open(tp, "w", encoding="utf-8").write('''label splashscreen:
    "测试：开始播放蜂鸣"
    play buzz "audio/buzz.ogg"
    $ renpy.pause(3.0, hard=True)
    "测试：蜂鸣应该响了 3 秒"
    stop buzz
    $ renpy.pause(600, hard=True)
''')
print("ok")
