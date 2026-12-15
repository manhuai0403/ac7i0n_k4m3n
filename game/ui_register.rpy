# ============================================================
# ui_register.rpy —— 贴吧注册页
#
# 视觉：和聊天页同一套——俯视桌面 + 长方形显示器，表单是屏幕里的一个窗口。
#
# 交互：所有文字输入都做成"点方框 -> 居中弹窗 -> 回车回填"。
#       原因是 Ren'Py 一个 screen 里只能有一个 input 抢到键盘焦点。
# ============================================================

screen register_page():
    add "images/bg_game.png"

    # 正对镜头的显示器（和聊天页同一组数字，保证两页一致）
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

    # 屏幕上的注册窗口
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
                padding (14, 5)

                text "凌晨吧 / 注册新账号" size 11 color "#6a6a6a" kerning 1

            # ---------- 表单 ----------
            frame:
                xfill True
                background None
                padding (22, 12)

                vbox:
                    spacing 13

                    # --- 昵称 ---
                    text "昵称" size 10 color "#6a6a6a"

                    hbox:
                        spacing 10

                        button:
                            xysize (250, 30)
                            background "#ffffff"
                            hover_background "#f7f7f7"
                            action Return("edit_nick")

                            text (reg_nick if reg_nick else "点击输入"):
                                size 17
                                color ("#141414" if reg_nick else "#b8b8b8")
                                xoffset 8
                                yalign 0.5

                        textbutton "随机":
                            background None
                            text_size 13
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            yalign 0.5
                            action Function(set_random_nick)

                    # --- 生日 ---
                    text "生日" size 10 color "#6a6a6a"

                    hbox:
                        spacing 3
                        yalign 0.5

                        textbutton "<":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_year", -1, 1980, 2012)

                        text "[reg_year]":
                            size 16
                            color "#141414"
                            min_width 48
                            text_align 0.5

                        textbutton ">":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_year", 1, 1980, 2012)

                        text "年" size 10 color "#8a8a8a"

                        null width 12

                        textbutton "<":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_month", -1, 1, 12)

                        text "[reg_month]":
                            size 16
                            color "#141414"
                            min_width 30
                            text_align 0.5

                        textbutton ">":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_month", 1, 1, 12)

                        text "月" size 10 color "#8a8a8a"

                        null width 12

                        textbutton "<":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_day", -1, 1, 31)

                        text "[reg_day]":
                            size 16
                            color "#141414"
                            min_width 30
                            text_align 0.5

                        textbutton ">":
                            background None
                            text_size 15
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(bump_var, "reg_day", 1, 1, 31)

                        text "日" size 10 color "#8a8a8a"

                    # --- 性别 ---
                    text "性别" size 10 color "#6a6a6a"

                    hbox:
                        spacing 14
                        yalign 0.5

                        for g, gw in (("男", 44), ("女", 44), ("不愿透露", 96)):
                            textbutton g:
                                xsize gw
                                background None
                                text_xalign 0.5
                                text_size 15
                                text_idle_color ("#111111" if reg_gender == g else "#a8a8a8")
                                text_hover_color "#000000"
                                action SetVariable("reg_gender", g)

                    # --- 邮箱 ---
                    text "邮箱" size 10 color "#6a6a6a"

                    button:
                        xysize (280, 30)
                        background "#ffffff"
                        hover_background "#f7f7f7"
                        action Return("edit_email")

                        text (reg_email if reg_email else "点击输入 QQ 邮箱"):
                            size 17
                            color ("#141414" if reg_email else "#b8b8b8")
                            xoffset 8
                            yalign 0.5

                    # --- 验证码 ---
                    text "验证码" size 10 color "#6a6a6a"

                    hbox:
                        spacing 12
                        yalign 0.5

                        text "[reg_code]":
                            size 17
                            color "#141414"
                            kerning 7

                        button:
                            xysize (110, 30)
                            background "#ffffff"
                            hover_background "#f7f7f7"
                            action Return("edit_code")

                            text (reg_input if reg_input else "输入"):
                                size 14
                                color ("#141414" if reg_input else "#b8b8b8")
                                align (0.5, 0.5)

                        textbutton "换一个":
                            background None
                            text_size 12
                            text_idle_color "#7a7a7a"
                            text_hover_color "#111111"
                            action Function(refresh_code)

                        text "不区分大小写" size 10 color "#a8a8a8"

                    # --- 错误提示 ---
                    text reg_error size 11 color "#a03a2b"

            # ---------- 底部按钮 ----------
            frame:
                xfill True
                background None
                padding (22, 10)

                hbox:
                    spacing 16

                    textbutton "注册":
                        xsize 150
                        background "#141414"
                        hover_background "#000000"
                        text_xalign 0.5
                        text_size 16
                        text_idle_color "#f2f2f2"
                        text_hover_color "#ffffff"
                        action Return("submit")

                    textbutton "算了，不注册了":
                        background None
                        text_size 12
                        text_idle_color "#8a8a8a"
                        text_hover_color "#111111"
                        yalign 0.5
                        action Return("cancel")

    # ---------- CRT 滤镜 ----------
    add "images/fx_scanlines.png" at crt_flicker:
        xpos 294
        ypos 44
