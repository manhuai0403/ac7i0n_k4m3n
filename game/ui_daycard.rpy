# ============================================================
# ui_daycard.rpy —— 每天的过场
#
# 用法：
#   call day_end(1)                 # 黑屏 + 「第 1 天」
#   call day_end(1, "bg_game")      # 黑屏 + 「第 1 天」+ 慢慢浮出下一幕
#
# 第二种会从黑屏缓缓淡到指定画面，用来直接进入新一天的剧情。
# ============================================================

screen day_card(n):
    zorder 900

    add Solid("#000000")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text "第 %d 天" % n:
            xalign 0.5
            size 44
            color "#f2f2f2"
            kerning 10
            outlines []

        text "（自动存档）":
            xalign 0.5
            size 15
            color "#7a7a7a"


label day_end(n, img=None):
    # 1) 先黑下来
    scene black
    with fade

    $ renpy.pause(0.35)

    # 2) 存档，然后白字浮出来
    $ renpy.force_autosave()

    show screen day_card(n)
    with dissolve

    $ renpy.pause(2.2)

    # 3) 白字先淡出，黑屏还在
    hide screen day_card
    with dissolve

    $ renpy.pause(0.6)

    # 4) 黑屏慢慢变浅，进入下一幕
    if img is not None:
        scene expression img
        with Dissolve(1.6)
    else:
        with Dissolve(0.8)

    $ day_count = n
    return


# ------------------------------------------------------------
# 「半个月后」的过场
# ------------------------------------------------------------
screen month_card():
    zorder 900

    add Solid("#000000")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 20

        text "半个月后":
            xalign 0.5
            size 44
            color "#f2f2f2"
            kerning 10
            outlines []

        text "（自动存档）":
            xalign 0.5
            size 15
            color "#7a7a7a"


label month_card_show:
    scene black
    with fade

    $ renpy.force_autosave()

    show screen month_card
    with dissolve

    $ renpy.pause(2.5)

    hide screen month_card
    with dissolve

    $ renpy.pause(0.6)

    scene expression "bg_game"
    with Dissolve(1.8)

    return


# ------------------------------------------------------------
# 「十号」的过场
# ------------------------------------------------------------
screen tenth_card():
    zorder 900

    add Solid("#000000")

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 14

        text "后来":
            xalign 0.5
            size 44
            color "#f2f2f2"
            kerning 14
            outlines []

        text "又过了一些日子":
            xalign 0.5
            size 14
            color "#7a7a7a"


label tenth_card_show:
    scene black
    with fade

    $ renpy.force_autosave()

    show screen tenth_card
    with dissolve

    $ renpy.pause(2.4)

    hide screen tenth_card
    with dissolve

    $ renpy.pause(0.6)

    scene expression "bg_game"
    with Dissolve(1.8)

    return


# ------------------------------------------------------------
# 红色笑脸：从中间浮出来
# ------------------------------------------------------------
transform red_center:
    # 直接出现，不要放大动画
    xalign 0.5
    yalign 0.5
    zoom 2.4


screen red_full():
    zorder 500
    add Solid("#b81a1a")


# ------------------------------------------------------------
# 回忆里的立绘：靠右，底部对齐，微微压暗
# ------------------------------------------------------------
transform wren_memory:
    xalign 0.5
    ypos 720
    yanchor 1.0
    zoom 1.2


# ------------------------------------------------------------
# 老板立绘：居中，贴着画面底部
# ------------------------------------------------------------
transform boss_pose:
    xalign 0.5
    ypos 720
    yanchor 1.0
    zoom 1.12
