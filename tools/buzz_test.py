import io
import os
tp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "zz_tmp_splash.rpy")
io.open(tp, "w", encoding="utf-8").write('''label splashscreen:
    play music bgm_day fadein 1.0
    $ renpy.pause(2.0, hard=True)
    call red_flood
    $ renpy.pause(600, hard=True)
''')
print("ok")
