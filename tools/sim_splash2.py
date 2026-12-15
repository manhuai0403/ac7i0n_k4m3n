import io
import os
tp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "game", "zz_tmp_splash.rpy")
io.open(tp, "w", encoding="utf-8").write('''label splashscreen:
    $ player_nick = "深夜的泡面1234"
    $ player_birthday = "1998年3月17日"
    $ player_gender = "男"
    $ chat_partner = wren_id()
    $ forum_story_done = True
    $ forum_replied = True
    jump forum_loop
''')
print("ok")
