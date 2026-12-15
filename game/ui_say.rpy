# ============================================================
# ui_say.rpy —— 对白框
#
# 覆盖引擎默认的 say 屏幕：
#   屏幕下方一条半透明黑框，名字在上、正文在下。
# 序章、老板对话、内心独白都用这一个样式。
# ============================================================

screen say(who, what):

    window:
        id "window"

        xfill True
        yalign 1.0
        ysize 186
        background "#000000a8"
        padding (96, 26, 96, 30)

        vbox:
            spacing 8

            if who is not None:
                text who:
                    id "who"
                    size 20
                    color "#d8d8d8"
                    kerning 3

            text what:
                id "what"
                size 24
                color "#f2f2f2"
                line_spacing 8


## 名字框不再单独画背景，只提供样式钩子
style namebox is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue
