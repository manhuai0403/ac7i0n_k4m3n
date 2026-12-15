# -*- coding: utf-8 -*-
# ============================================================
# ui_forum.rpy —— 凌晨吧：广场 / 私信 / 我的
#
# 一个屏幕内部切换三个页签（SetVariable 不会结束交互）。
# 帖子内容在 definitions.rpy 的 forum_posts 里。
# 主角在「有没有人也睡不着」下面留言，wren 看到这条才找上来的。
# ============================================================

# 提示弹窗：淡入 -> 停留 -> 淡出
transform popup_fade:
    alpha 0.0
    linear 0.16 alpha 1.0
    pause 1.0
    linear 0.38 alpha 0.0


# ------------------------------------------------------------
# 广场列表
# ------------------------------------------------------------
screen forum_plaza(static=False):
    frame:
        xfill True
        ysize 370
        background None
        padding (16, 0)

        viewport:
            xsize 588
            ysize 370
            mousewheel True
            yinitial 0.0

            vbox:
                spacing 0
                xsize 588

                for i, post in enumerate(forum_posts):
                    button:
                        xfill True
                        background None
                        hover_background "#c4c4c4"
                        padding (10, 7)
                        action (NullAction() if static else Return(i))

                        fixed:
                            xsize 548
                            ysize 34

                            hbox:
                                spacing 10

                                add avatar_of(post["author"]):
                                    xysize (26, 26)
                                    yalign 0.0

                                vbox:
                                    spacing 2

                                    text post["title"] size 16 color "#141414"

                                    hbox:
                                        spacing 12

                                        text post["author"] size 10 color "#6a6a6a"
                                        text (hhmm(post["t"]) + "   回复 " + str(len(post["replies"]))) size 10 color "#9a9a9a"

                            # 有新回复的红点
                            if i == forum_target and not forum_story_done:
                                add "images/dot_red.png":
                                    xysize (9, 9)
                                    xalign 1.0
                                    yalign 0.5

                    add Solid("#9a9a9a") xysize (568, 1) xalign 0.5


# ------------------------------------------------------------
# 私信列表
# ------------------------------------------------------------
screen forum_dm():
    frame:
        xfill True
        yfill True
        background None
        padding (16, 10)

        if dm_threads:
            viewport:
                xsize 548
                ysize 340
                mousewheel True
                scrollbars None

                vbox:
                    spacing 2

                    for _i, _th in enumerate(dm_threads):
                        button:
                            xfill True
                            background None
                            hover_background "#c4c4c4"
                            padding (10, 8)
                            action Return(("open_dm", _i))

                            fixed:
                                xsize 520
                                ysize 40

                                hbox:
                                    spacing 9

                                    add avatar_of(_th["name"]):
                                        xysize (30, 30)
                                        yalign 0.1

                                    vbox:
                                        spacing 4

                                        hbox:
                                            spacing 8

                                            text _th["name"] size 15 color "#141414"
                                            text hhmm(_th["t"]) size 10 color "#9a9a9a" yalign 0.6

                                        text _th["preview"] size 11 color "#7a7a7a"

                                if _th["unread"]:
                                    add "images/dot_red.png":
                                        xysize (9, 9)
                                        xalign 1.0
                                        yalign 0.5

        elif dm_preview:
            button:
                xfill True
                background None
                hover_background "#c4c4c4"
                padding (10, 10)
                action Return("open_dm")

                fixed:
                    xsize 540
                    ysize 44

                    hbox:
                        spacing 9

                        add avatar_of(chat_partner):
                            xysize (30, 30)
                            yalign 0.1

                        vbox:
                            spacing 4

                            hbox:
                                spacing 8

                                text chat_partner size 15 color "#141414"
                                text hhmm(dm_time) size 10 color "#9a9a9a" yalign 0.6

                            text dm_preview size 11 color "#7a7a7a"

                    if dm_unread:
                        if dm_unread_count > 0:
                            hbox:
                                xalign 1.0
                                yalign 0.5
                                spacing 7

                                frame:
                                    background "#b02820"
                                    padding (5, 1)
                                    yalign 0.5

                                    text ("%d" % dm_unread_count):
                                        size 12
                                        color "#f2f2f2"

                                add "images/dot_red_big.png":
                                    xysize (15, 15)
                                    yalign 0.5
                        else:
                            add "images/dot_red.png":
                                xysize (9, 9)
                                xalign 1.0
                                yalign 0.5
        else:
            text "还没有私信。":
                xalign 0.5
                yalign 0.45
                size 13
                color "#8a8a8a"


# ------------------------------------------------------------
# 我的
# ------------------------------------------------------------
screen forum_me():
    frame:
        xfill True
        yfill True
        background None
        padding (28, 18)

        vbox:
            spacing 12

            hbox:
                spacing 12
                yalign 0.5

                add avatar_of(player_nick):
                    xysize (44, 44)

                text player_nick size 20 color "#141414" yalign 0.5

            add Solid("#b4b4b4") xysize (520, 1)

            hbox:
                spacing 10
                text "生日" size 11 color "#8a8a8a" min_width 50
                text player_birthday size 13 color "#242424"

            hbox:
                spacing 10
                text "性别" size 11 color "#8a8a8a" min_width 50
                text player_gender size 13 color "#242424"

            hbox:
                spacing 10
                text "邮箱" size 11 color "#8a8a8a" min_width 50
                text player_email size 13 color "#242424"

            add Solid("#b4b4b4") xysize (520, 1)

            text "加入时间：2012 年冬" size 11 color "#8a8a8a"
            text "发帖 1   回复 1   关注 0" size 11 color "#8a8a8a"


# ------------------------------------------------------------
# 主界面：显示器 + 窗口 + 导航
# ------------------------------------------------------------
screen forum_page(static=False):
    # 屏蔽滚轮回退
    key "rollback" action NullAction()
    # 页签状态兜底：None 或非法值一律当广场
    $ tab = forum_tab if forum_tab in (0, 1, 2) else 0

    add "images/bg_game.png"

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

    frame:
        xpos 310
        ypos 60
        xsize 620
        ysize 440
        background "#cecece"
        padding (0, 0)

        vbox:
            spacing 0

            # ---------- 标题栏 ----------
            frame:
                xfill True
                background "#dcdcdc"
                padding (14, 6)

                hbox:
                    spacing 14

                    text "凌晨吧" size 13 color "#3a3a3a" kerning 1
                    text ("关注 " + fmt_wan(forum_followers) + "    帖子 " + fmt_num(forum_post_count)) size 10 color "#8a8a8a" yalign 0.5

            # ---------- 三个页签 ----------
            if tab == 0:
                use forum_plaza(static)
            elif tab == 1:
                use forum_dm
            else:
                use forum_me

    # ---------- 发帖按钮（只在广场页显示） ----------
    if tab == 0:
        button:
            xpos 886
            ypos 64
            xysize (30, 30)
            background None
            action SetVariable("forum_nopost_open", True)

            add "images/icon_plus.png":
                xysize (30, 30)

    # ---------- 底部导航（绝对定位，不参与上面的排版） ----------
    if not static:
        frame:
            xpos 310
            ypos 460
            xsize 620
            ysize 40
            background "#d8d8d8"
            padding (0, 0)

            # 顶边一条细线，把列表和导航分开
            add Solid("#b0b0b0") xysize (620, 1) ypos 0

            hbox:
                xalign 0.5
                yalign 0.5

                textbutton "广场":
                    xsize 150
                    background None
                    text_xalign 0.5
                    text_size 14
                    text_idle_color ("#141414" if tab == 0 else "#9a9a9a")
                    text_hover_color "#000000"
                    action SetVariable("forum_tab", 0)

                button:
                    xsize 150
                    background None
                    action SetVariable("forum_tab", 1)

                    hbox:
                        xalign 0.5
                        yalign 0.5
                        spacing 5

                        text "私信":
                            size 14
                            color ("#141414" if tab == 1 else "#9a9a9a")

                        if dm_unread:
                            add ("images/dot_red_big.png" if dm_unread_count > 0 else "images/dot_red.png"):
                                xysize ((12, 12) if dm_unread_count > 0 else (7, 7))
                                yalign 0.4

                textbutton "我的":
                    xsize 150
                    background None
                    text_xalign 0.5
                    text_size 14
                    text_idle_color ("#141414" if tab == 2 else "#9a9a9a")
                    text_hover_color "#000000"
                    action SetVariable("forum_tab", 2)

        # ---------- CRT 滤镜 ----------
    add "images/fx_scanlines.png" at crt_flicker:
        xpos 294
        ypos 44

    # ---------- 发帖提示：自己淡入淡出，不用点 ----------
    if forum_nopost_open:
        add Solid("#00000066") at popup_fade

        frame at popup_fade:
            xalign 0.5
            yalign 0.5
            background "#cecece"
            padding (30, 20)

            text "我现在没什么想发的。":
                xalign 0.5
                size 15
                color "#141414"

        timer 1.55 action SetVariable("forum_nopost_open", False)

    # 关掉贴吧（放在窗口右上角外侧）
    textbutton "关掉":
        xpos 940
        ypos 30
        background None
        text_size 12
        text_idle_color "#8a8a8a"
        text_hover_color "#f2f2f2"
        action Return("close")


# ------------------------------------------------------------
# 帖子详情
# ------------------------------------------------------------
screen forum_post_page(idx, static=False):
    $ post = forum_posts[idx]

    add "images/bg_game.png"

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
                padding (14, 6)

                hbox:
                    spacing 12

                    if not static:
                        textbutton "< 返回":
                            background None
                            text_size 11
                            text_idle_color "#6a6a6a"
                            text_hover_color "#111111"
                            action Return("back")

                    text "凌晨吧" size 10 color "#9a9a9a" yalign 0.5

            frame:
                xfill True
                ysize 370
                background None
                padding (16, 10)

                vbox:
                    spacing 8

                    text post["title"] size 18 color "#141414"

                    hbox:
                        spacing 8

                        add avatar_of(post["author"]):
                            xysize (22, 22)

                        text (post["author"] + "   " + hhmm(post["t"])):
                            size 10
                            color "#8a8a8a"
                            yalign 0.5

                    add Solid("#8a8a8a") xysize (560, 1)

                    text post["body"] size 15 color "#242424" xmaximum 560

                    null height 4

                    for who, what, when in post["replies"]:
                        vbox:
                            spacing 4

                            hbox:
                                spacing 7

                                add avatar_of(who):
                                    xysize (18, 18)
                                    yalign 0.0

                                text who size 12 color "#6a6a6a" yalign 0.5
                                text hhmm(when) size 10 color "#9a9a9a" yalign 0.5

                            text what:
                                size 13
                                color "#2e2e2e"
                                xmaximum 500
                                xoffset 25

                        add Solid("#9a9a9a") xysize (560, 1)

            # ---------- 留言 / 返回 ----------
            if not static:
                frame:
                    xfill True
                    ysize 40
                    background "#d8d8d8"
                    padding (12, 0)

                    add Solid("#b0b0b0") xysize (596, 1) ypos 0

                    if idx == forum_target and not forum_replied:
                        hbox:
                            spacing 8
                            yalign 0.5

                            text "留言：" size 11 color "#7a7a7a" yalign 0.5

                            textbutton "我也睡不着。":
                                background None
                                text_size 12
                                text_idle_color "#242424"
                                text_hover_color "#000000"
                                action Return("reply0")

                            textbutton "这个点还在的，都差不多。":
                                background None
                                text_size 12
                                text_idle_color "#242424"
                                text_hover_color "#000000"
                                action Return("reply1")
                    else:
                        hbox:
                            xalign 1.0
                            yalign 0.5

                            textbutton "回到列表":
                                background None
                                text_size 13
                                text_idle_color "#7a7a7a"
                                text_hover_color "#111111"
                                action Return("back")

    add "images/fx_scanlines.png" at crt_flicker:
        xpos 294
        ypos 44


# ------------------------------------------------------------
# 右上角时钟：黑字白描边
# ------------------------------------------------------------
screen game_clock():
    zorder 500

    text clock_text():
        xalign 0.985
        yalign 0.018
        size 20
        color "#141414"
        outlines [(2, "#ffffff", 0, 0)]
