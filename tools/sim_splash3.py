import io
import os
tp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "zz_tmp_splash.rpy")
io.open(tp, "w", encoding="utf-8").write('''label splashscreen:
    jump memory_alone
''')
print("ok")
