# ============================================================
# ui_chat.rpy —— 私信界面 + 记事簿
#
# 底栏是仿微信的输入框：
#   选项列在框里 -> 点一条选中 -> 按「发送」才发出去
#   「表」按钮展开表情，选中的表情会追加到这句话后面
#
# 头像/图标替换：直接覆盖 game/images 下的同名 png，代码不用动。
# ============================================================

transform crt_flicker:
    # 极轻微的亮度抖动，模拟 CRT 的刷新不稳
    alpha 1.0
    pause 0.11
    alpha 0.87
    pause 0.05
    alpha 1.0
    pause 0.19
    alpha 0.93
    pause 0.07
    repeat


transform crt_roll:
    # 一条很淡的亮带从上往下扫，像屏幕在刷新
    ypos -180
    linear 7.0 ypos 472
    repeat


transform dot_blink(delay=0.0):
    alpha 0.15
    pause delay
    block:
        linear 0.22 alpha 1.0
        linear 0.22 alpha 0.15
        repeat


screen chat_page():
    # 滚轮在很多鼠标上就是「回退上一句」，聊天时误触很烦，这里屏蔽掉
    key "rollback" action NullAction()

    # 主角正在打字时，点一下鼠标＝剩下的字立刻全部出现
    key "dismiss" action SetVariable("chat_skip_type", True)
    add "images/bg_game.png"

    # 正对镜头的显示器：外框盖住照片里那块带透视的屏幕
    add Solid("#6e6e6e"):
        xpos 270
        ypos 20
        xysize (700, 520)

    add Solid("#3c3c3c"):
        xpos 278
        ypos 28
        xysize (684, 504)

    add Solid("#232323"):
        xpos 294
        ypos 44
        xysize (652, 472)

    # 浮在屏幕上的窗口
    frame:
        xpos 310
        ypos 60
        xsize 620
        ysize 440
        background "#cecece"
        padding (0, 0)

        vbox:
            spacing 0

            frame:
                xfill True
                background "#dcdcdc"
                padding (14, 5)

                hbox:
                    spacing 14
                    text "凌晨吧 / 私信" size 11 color "#6a6a6a"
                    text ("对方：" + chat_partner) size 11 color "#9a9a9a"

            frame:
                xfill True
                ysize 250
                background None
                padding (18, 8)

                vbox:
                    yalign 1.0
                    spacing 6
                    xfill True

                    for msg in chat_log[-3:]:
                        use chat_bubble(msg)

                    if chat_typing:
                        hbox:
                            spacing 5
                            yalign 0.5

                            text "对方正在输入" size 10 color "#9a9a9a"

                            hbox:
                                spacing 3
                                yalign 0.5

                                add Solid("#9a9a9a") xysize (3, 3) at dot_blink(0.0)
                                add Solid("#9a9a9a") xysize (3, 3) at dot_blink(0.18)
                                add Solid("#9a9a9a") xysize (3, 3) at dot_blink(0.36)

    # ---------- CRT 滤镜：扫描线 + 刷新光带 ----------
    add "images/fx_scanlines.png" at crt_flicker:
        xpos 294
        ypos 44

    add "images/fx_roll.png" at crt_roll:
        xpos 294


screen chat_bubble(msg):
    # 只发表情时换浅底，否则黑色线条表情在黑气泡上看不见
    $ _me = (msg["who"] == "me")
    $ _img = msg["text"].startswith("{image=")
    $ _bgc = ("#e2e2e2" if (_img or not _me) else "#141414")
    $ _fgc = ("#141414" if (_img or not _me) else "#f2f2f2")

    hbox:
        xalign (1.0 if msg["who"] == "me" else 0.0)
        spacing 6

        if msg["who"] == "them":
            add "images/avatar_them.png":
                xysize (38, 38)
                yalign 0.0

        frame:
            xmaximum 300
            yalign 0.0
            background _bgc
            padding (8, 4)

            text msg["text"]:
                size 19
                color _fgc

        if msg["who"] == "me":
            add "images/avatar_me.png":
                xysize (38, 38)
                yalign 0.0


screen chat_send():
    frame:
        xpos 340
        ypos 492
        yanchor 1.0
        xsize 560
        background None
        padding (0, 0)

        vbox:
            spacing 3

            if emoji_open:
                frame:
                    xfill True
                    background "#e2e2e2"
                    padding (6, 4)

                    hbox:
                        spacing 4

                        for e in EMOJI:
                            button:
                                background None
                                hover_background "#cfcfcf"
                                padding (2, 2)
                                action Function(pick_emoji, e)

                                add e:
                                    xysize (20, 20)

            frame:
                xfill True
                background "#b8b8b8"
                padding (1, 1)

                frame:
                    xfill True
                    background "#e2e2e2"
                    padding (7, 4)

                    vbox:
                        spacing 1

                        for i, opt in enumerate(chat_options):
                            button:
                                xfill True
                                background (None if chat_pick != i else "#4a4a4a")
                                hover_background ("#cfcfcf" if chat_pick != i else "#3a3a3a")
                                padding (7, 2)
                                action [SetVariable("chat_pick", i), SetVariable("chat_emoji", "")]

                                text (opt + (chat_emoji if chat_pick == i else "")):
                                    size 19
                                    color ("#f2f2f2" if chat_pick == i else "#141414")

            hbox:
                xalign 1.0
                spacing 5

                button:
                    xsize 52
                    ysize 34
                    background "#e2e2e2"
                    hover_background "#d6d6d6"
                    action ToggleVariable("emoji_open")

                    add "images/emo_btn.png":
                        xysize (18, 18)
                        align (0.5, 0.5)

                textbutton "发送":
                    xsize 100
                    ysize 34
                    background (None if chat_pick is None else "#141414")
                    hover_background "#000000"
                    sensitive (chat_pick is not None)
                    text_size 19
                    text_idle_color ("#b0b0b0" if chat_pick is None else "#f2f2f2")
                    text_hover_color "#ffffff"
                    text_xalign 0.5
                    action Return(True)


screen notebook():
    modal True
    zorder 200

    add Solid("#00000099")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 540
        background "#f4f4f4"
        padding (36, 28)

        vbox:
            spacing 14

            text "记事簿" size 24 color "#141414"
            text "关于那个人，我已经知道的：" size 12 color "#8a8a8a"
            null height 8

            if not notebook:
                text "- 还什么都不知道。" size 12 color "#b0b0b0"

            for _key, _clue in notebook:
                vbox:
                    spacing 3

                    # 最后那条是推论，单独隔开
                    if _key == "他在说他自己":
                        null height 6
                        add Solid("#c0c0c0") xysize (440, 1)
                        null height 6

                    text _key:
                        size (24 if _key == "他在说他自己" else 22)
                        color ("#000000" if _key == "他在说他自己" else "#141414")

                    if _clue:
                        text _clue:
                            size 13
                            color ("#5a5a5a" if _key == "他在说他自己" else "#6a6a6a")
                            xmaximum 440

            null height 12

            textbutton "合上":
                background None
                text_size 12
                text_idle_color "#8a8a8a"
                text_hover_color "#111111"
                action Hide("notebook")


screen notebook_button():
    vbox:
        xpos 1150
        ypos 468
        spacing 2

        imagebutton:
            idle "images/notebook_idle.png"
            hover "images/notebook_hover.png"
            xysize (84, 84)
            xalign 0.5
            action ToggleScreen("notebook")

        text "记事簿":
            xalign 0.5
            size 24
            color "#000000"
            outlines [(3, "#ffffff", 0, 0)]


# ------------------------------------------------------------
# 主角打字时，输入框里逐字出现的动画
# ------------------------------------------------------------
transform caret_blink:
    alpha 1.0
    pause 0.45
    alpha 0.0
    pause 0.45
    repeat


screen chat_draft_box():
    frame:
        xpos 340
        ypos 492
        yanchor 1.0
        xsize 560
        background "#b8b8b8"
        padding (1, 1)

        frame:
            xfill True
            background "#e2e2e2"
            padding (10, 8)

            hbox:
                spacing 1

                text chat_draft size 19 color "#141414"

                if chat_typing_me:
                    text "_" size 19 color "#141414" at caret_blink


# ------------------------------------------------------------
# 输入名字（和聊天输入框同一个位置）
# ------------------------------------------------------------
screen name_input():
    zorder 60

    frame:
        xpos 340
        ypos 492
        yanchor 1.0
        xsize 560
        background "#b8b8b8"
        padding (1, 1)

        frame:
            xfill True
            background "#e2e2e2"
            padding (10, 8)

            hbox:
                spacing 10
                yalign 0.5

                input:
                    value VariableInputValue("input_name")
                    length 12
                    size 19
                    color "#141414"
                    xsize 440

                textbutton "发送":
                    background None
                    text_size 16
                    text_idle_color "#333333"
                    text_hover_color "#000000"

                    action Return(True)


# ------------------------------------------------------------
# 聊天页里的「返回」按钮（看广告私信时用）
# ------------------------------------------------------------
screen chat_back_btn():
    textbutton "< 返回":
        xpos 862
        ypos 63
        background None
        text_size 12
        text_idle_color "#7a7a7a"
        text_hover_color "#111111"
        action Return("back")
