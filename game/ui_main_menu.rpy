# ============================================================
# ui_main_menu.rpy —— 开始界面
#
# 风格：黑白、极简、安静。
# 背景以后换成你自己画的那张电脑屏幕：
#   把图片放到 game/images/title_bg.png，然后把下面的 add Solid("#000000")
#   改成：add "images/title_bg.png"
# ============================================================

screen main_menu():
    tag menu

    add "images/bg_game.png"
    add Solid("#00000022")

    # ---------- 标题 ----------
    vbox:
        xpos 620
        xanchor 0.5
        ypos 180
        spacing 8

        text "你还在线吗":
            xalign 0.5
            size 44
            color "#f2f2f2"
            kerning 4

        add Solid("#4a4a4a") xysize (180, 1) xalign 0.5

        text "ARE YOU STILL ONLINE":
            xalign 0.5
            size 11
            color "#8a8a8a"
            kerning 4

    # ---------- 按钮 ----------
    vbox:
        xpos 620
        xanchor 0.5
        ypos 300
        spacing 2

        textbutton "开始游戏":
            xalign 0.5
            xsize 240
            background None
            text_xalign 0.5
            text_size 24
            text_idle_color "#b8b8b8"
            text_hover_color "#ffffff"
            if SHOW_DEMO_MENU:
                # 开发用：按住 Shift 点进节点选择，右键也直接进
                action Function(demo_or_start)
                alternate Show("demo_menu")
            else:
                action Start()

        textbutton "继续游戏":
            xalign 0.5
            xsize 240
            background None
            text_xalign 0.5
            text_size 24
            text_idle_color "#b8b8b8"
            text_hover_color "#ffffff"
            action ShowMenu("load")

        textbutton "退出游戏":
            xalign 0.5
            xsize 240
            background None
            text_xalign 0.5
            text_size 24
            text_idle_color "#b8b8b8"
            text_hover_color "#ffffff"
            action Quit(confirm=True)


    text "v0.1":
        xalign 0.98
        yalign 0.98
        size 12
        color "#2a2a2a"


# ------------------------------------------------------------
# 演示选择页（按住 Shift 点「开始游戏」才会出现）
# ------------------------------------------------------------
screen demo_menu():
    modal True
    zorder 300

    # 刚弹出的一瞬间点不到，免得"开始游戏"那一下直接点穿第一个选项
    default ready = False
    timer 0.40 action SetScreenVariable("ready", True)

    add Solid("#000000cc")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        background "#141414"
        padding (0, 0)

        vbox:
            spacing 0

            frame:
                xfill True
                background "#1e1e1e"
                padding (30, 18)

                vbox:
                    spacing 6
                    text "节点选择（开发用）" size 20 color "#f2f2f2"
                    text "每个自动存档点都可以直接从这里开始。" size 11 color "#8a8a8a"

            frame:
                xfill True
                background None
                padding (14, 12)

                vbox:
                    spacing 6

                    for _name, _target in DEMO_NODES:
                        textbutton _name:
                            xfill True
                            background "#1a1a1a"
                            hover_background "#333333"
                            padding (18, 11)
                            text_size 15
                            text_idle_color "#d0d0d0"
                            text_hover_color "#ffffff"
                            action If(ready, Start(_target), NullAction())

            frame:
                xfill True
                background None
                padding (14, 12)

                textbutton "取消":
                    xalign 0.5
                    background None
                    text_size 13
                    text_idle_color "#7a7a7a"
                    text_hover_color "#bbbbbb"
                    action If(ready, Hide("demo_menu"), NullAction())
