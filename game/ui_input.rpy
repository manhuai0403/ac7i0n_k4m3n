# ============================================================
# ui_input.rpy —— 覆盖引擎默认的输入弹窗
#
# Ren'Py 默认把输入框放在对话框的位置（屏幕底部），在网页界面里很怪。
# 这里改成屏幕正中的一个小弹窗。
# `input id "input"` 这个 id 是必须的，引擎靠它把文字送进来。
# ============================================================

screen input(prompt):
    modal True
    zorder 200

    add Solid("#00000099")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        background "#f4f4f4"
        padding (36, 28)

        vbox:
            spacing 16

            text prompt:
                size 14
                color "#6a6a6a"
                kerning 1

            frame:
                xfill True
                background "#e8e8e8"
                padding (14, 9)

                input id "input":
                    size 20
                    color "#141414"

            text "回车确认" size 11 color "#b0b0b0"
