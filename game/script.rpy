# ============================================================
# script.rpy —— 主线剧情
#
# 结构：一整夜（20:00 上班 → 次日 08:00 下班），按时间推进，不分章节
#
# 每一段前面有【可改】标记的地方，都可以换成你自己的文字。
# 改完按 Shift+R 就能在游戏里看到效果，不用重启。
# ============================================================

label start:
    # 测试开关：见 zz_debug.rpy，发布前删掉那个文件
    if DEBUG_SKIP:
        $ config.skipping = None
        $ renpy.notify("调试模式：已跳过序章")
        jump expression DEBUG_START_LABEL

    scene black
    with fade

    # ---------- 转学 ----------
    "高二那年，我转学了。"

    "走的那天，没有人送我。"
    "我把课桌里的东西装进一个纸箱，粉笔灰掉了一路。"

    # ---------- 另一个城市 ----------
    scene black
    with fade

    "新学校在另一个城市。"
    "我在那儿念完了高中，又随便念了个大学。"
    "五年，没回来过一次。"

    # ---------- 回来 ----------
    scene bg_street
    with fade

    play music bgm_day fadein 4.0

    "毕业那年，我回来了。"

    "学校不好看，也没什么手艺。"
    "打了些零工，一直没找到正经工作。"

    "直到一家网吧缺人。"

    scene bg_netcafe_out
    with fade

    "招牌上写着「极速网吧」，那个「速」字缺了一半，晚上亮起来像「极束」。"

    $ renpy.pause(1.2)

    "我在门口站了一会儿，才推门进去。"

    scene bg_netcafe
    with fade

    boss "坐坐坐，别站着。"

    "他四十来岁，胖，衬衫下摆没收进去，笑起来眼角全是褶。"

    show boss_stand at boss_pose
    with Dissolve(1.0)

    boss "多大了？"

    me "二十二。"

    boss "本地的？"

    me "嗯。以前在外地念书，刚回来。"

    boss "回来好啊。"
    boss "家里就你一个？"

    me "……嗯。"

    "他看了我一眼，没再往下问，起身给我倒了杯水。"

    boss "会开机吗？"

    me "会。"

    boss "那就行。"
    boss "这活儿没什么技术含量，剩下的一晚上就学会了。"

    boss "夜班，晚上八点到早上八点。两千四。"
    boss "不轻松，不过夜里清静，没人管你。"

    me "好。"

    boss "明天来。"

    "他伸出手。我愣了一下才反应过来，跟他握了。"

    "他的手很粗，握起来像块砖。"

    "我就这样开始了我的新工作。"

    hide boss_stand
    with Dissolve(0.8)

    # ---------- 上班 ----------
    "第一个晚上，我学会了开卡、重启、卖泡面、赶人、拖地。"
    "第八个晚上，我已经不需要想这些了。"
    "凌晨三点，是整晚最安静的时候。机箱的风扇在响，空调外机在响，除此之外什么都没有。"

    # ---------- 无聊 ----------
    "我不抽烟，不会打游戏，也没什么人可以说的话。"

    "柜台上有一台电脑，一直亮着。"
    "我从来没碰过它。以前在外地住群租房，屋里放不下一台机子；回到家里，家里也没有。"

    "凌晨一点十五分。"
    "网吧里还是满的，烟味散不掉。"
    "我盯着桌面上自己的倒影看了很久。"
    "太安静了。"

    "无聊得发慌。"
    "风扇嗡嗡地转，空调外机在响，别的什么动静都没有。"
    "一整个晚上，能说的话不超过十句。"

    show boss_stand at boss_pose
    with Dissolve(0.8)

    boss "站那儿干嘛？"

    me "没事做。"

    boss "坐呗。"
    boss "柜台上那台机子空着，你玩你的。"

    me "不会玩。"

    boss "不会玩？"

    "他嗓门一下子大了，整个网吧都能听见。"

    boss "这年头还有不会玩电脑的？"

    me "家里没电脑。"

    boss "……"

    boss "那你更得玩玩了。"

    "他绕进柜台，把我按在椅子上，两根手指在键盘上戳了几下。"

    boss "这个，叫论坛。"
    boss "贴吧知道吧？"

    me "不知道。"

    boss "……"

    boss "行吧，当我没说。"

    boss "反正就是一个你可以随便发表想法的地方。"
    boss "可以和一堆陌生人瞎聊。"
    boss "起个名，注册一个账号，想说什么说什么。"
    boss "看看别人聊什么，发了什么段子。"

    "他拍了拍我肩膀，力道不轻。"

    boss "慢慢就熟了。"

    "他把椅子往前推了推，屏幕离我近了一点。"

    hide boss_stand
    with Dissolve(0.8)

    "我把键盘拉到面前，屏幕的光照在脸上。"
    "注册框是空的。"
    "光标在第一个格子里闪。"

    jump register

# ============================================================
# 注册
# ============================================================

label register:
    # 自绘界面不是引擎的跳过停止点，这里强制关掉跳过
    $ config.skipping = None
    $ reg_nick = ""
    $ reg_input = ""
    $ reg_email = ""
    $ reg_error = ""
    $ reg_code = new_code()
    $ reg_year = 1998
    $ reg_month = 3
    $ reg_day = 17
    $ reg_gender = "不愿透露"

label register_loop:
    call screen register_page

    if _return == "edit_nick":
        show screen register_page
        $ _typed = renpy.input("昵称", default=reg_nick, length=16)
        hide screen register_page
        $ reg_nick = _typed.strip()
        $ reg_error = ""
        jump register_loop

    if _return == "edit_email":
        show screen register_page
        $ _typed = renpy.input("QQ 邮箱", default=reg_email, length=32)
        hide screen register_page
        $ reg_email = _typed.strip()
        $ reg_error = ""
        jump register_loop

    if _return == "edit_code":
        show screen register_page
        $ _typed = renpy.input("验证码", default=reg_input, length=4)
        hide screen register_page
        $ reg_input = _typed.strip().upper()
        $ reg_error = ""
        jump register_loop

    if _return == "cancel":
        "我把网页关了。"
        "……三分钟后，还是打开了。"
        jump register

    if reg_nick.strip() == "":
        $ reg_error = "昵称不能为空。"
        jump register_loop

    if not valid_qq_mail(reg_email):
        $ reg_error = "邮箱要填 QQ 邮箱，形如 123456@qq.com。"
        jump register_loop

    if reg_input.strip().upper() != reg_code:
        $ reg_error = "验证码不正确，换一个吧。"
        $ reg_code = new_code()
        $ reg_input = ""
        jump register_loop

    jump register_done

label register_done:
    $ clock_minutes = 75
    show screen game_clock

    $ player_nick = reg_nick.strip()
    $ player_birthday = fmt_date(reg_year, reg_month, reg_day)
    $ player_gender = reg_gender
    $ player_email = reg_email.strip().lower()

    scene black
    with fade

    "「凌晨吧」——一个我从来没听说过的论坛。"
    "注册成功。"

    $ reg_no = fmt_num(forum_followers + 1)

    "系统给我发了一条站内信："
    "「欢迎来到凌晨吧，你是第 [reg_no] 位居民。」"

    "六万多人。"
    "可这个点还在说话的，没几个。"

    "我随手翻了几页。"

    # ---------- 逛贴吧 ----------
    $ chat_partner = wren_id()
    $ forum_posts[0]["author"] = chat_partner

    # 逛贴吧；留言之后 forum_loop 会直接 jump chat_1
    # 用 jump 而不是 call，避免把调用栈留在后面（否则章节结束时 return 会跳回来）
    jump forum_loop

# ============================================================
# 凌晨吧 · 浏览
# ============================================================

label forum_loop:
    $ forum_tab = 0
    $ forum_replied = False
    $ forum_target = next(i for i, p in enumerate(forum_posts) if p.get("target"))

    while True:
        call screen forum_page

        # 关掉 / Esc 打断
        if _return == "close" or _return is None:
            if forum_replied:
                jump chat_1
            $ renpy.notify("……还是先把那句话发出去吧。")
        else:
            # 点开了某张贴子
            # 注意：call 一个 label 会把 _return 清掉，所以先存下来
            $ forum_open_idx = _return
            $ advance_time(2)

            # 目标帖第一次点进去：先走剧情（回复就是在这里发出去的）
            if forum_open_idx == forum_target and not forum_story_done:
                $ forum_story_done = True
                call forum_story
                jump chat_1

            call screen forum_post_page(forum_open_idx)

            if _return == "reply0":
                $ forum_posts[forum_target]["replies"].append((player_nick, "我也睡不着。", clock_minutes))
                $ forum_replied = True
            elif _return == "reply1":
                $ forum_posts[forum_target]["replies"].append((player_nick, "这个点还在的，都差不多。", clock_minutes))
                $ forum_replied = True


# ============================================================
# 点进「有没有人也睡不着」触发的剧情（内容待定）
# ============================================================

label forum_story:
    # 帖子当背景，内心独白用下方半透明对白框显示
    show screen forum_post_page(forum_target, static=True)
    with dissolve

    "「凌晨两点，翻来覆去。」"
    "「随便发一贴，有人回我就聊聊。」"

    "发帖的叫「忧郁的刀客塔」。"
    "下面三条回复，最近一条是十分钟前。"

    "看来这会儿没睡的，不止我一个。"

    "我把光标点进回复框。"
    "打了几个字，删了，又打。"
    "最后就留了这么一句。"

    "网吧夜班，今夜无眠。"

    $ forum_posts[forum_target]["replies"].append((player_nick, "网吧夜班，今夜无眠", clock_minutes))
    $ forum_replied = True

    "发出去了。"
    "刷新了一下，没动静。"
    "半夜发帖就这样，没人会马上回。"

    $ advance_time(6)

    hide screen forum_post_page
    with dissolve

    return


# ============================================================
# 主角打字：一个字一个字敲出来
# ============================================================

label me_type(text, suffix=""):
    $ config.skipping = None
    $ chat_draft = ""
    $ chat_type_left = text
    $ chat_skip_type = False
    $ chat_typing_me = True
    show screen chat_draft_box

    $ renpy.sound.play(renpy.random.choice(KEYBOARD_SFX))

label me_type_loop:
    if chat_type_left:
        $ _ch = chat_type_left[0]
        $ chat_type_left = chat_type_left[1:]
        $ chat_draft = chat_draft + _ch

        # 记一下这一拍该停多久；玩家中途点鼠标，pause 会被提前打断
        if _ch in "，。？！":
            $ _gap = 0.30
        else:
            $ _gap = 0.12

        $ _t0 = _wall.time()
        $ renpy.pause(_gap)
        $ _elapsed = _wall.time() - _t0

        # 两种判定：屏幕上的点击标记，或者这一拍被明显缩短
        if chat_skip_type or _elapsed < _gap * 0.6:
            $ chat_skip_type = False
            $ renpy.sound.stop()
            $ chat_draft = text
            $ chat_type_left = ""

        jump me_type_loop

    $ renpy.sound.stop()

    $ renpy.pause(0.55)

    hide screen chat_draft_box
    $ chat_typing_me = False
    $ chat_push("me", text + suffix)
    $ chat_draft = ""
    $ renpy.pause(0.35, hard=True)

    return


# ============================================================
# 演示入口（Shift + 开始游戏）
# ============================================================

label demo_setup:
    $ player_nick = "深夜的泡面1234"
    $ player_birthday = "1994年3月17日"
    $ player_gender = "男"
    $ player_email = "demo@qq.com"
    $ chat_partner = wren_id()
    $ forum_followers = 68412
    $ forum_post_count = 214637
    $ clock_minutes = 75
    return


label demo_e_forum:
    call demo_setup
    $ forum_posts[0]["author"] = chat_partner
    show screen game_clock
    jump forum_loop


label demo_e_chat1:
    call demo_setup
    jump chat_1


label demo_e_chat2:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    jump chat_2


label demo_e_chat3:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    jump chat_3


label demo_e_memory:
    jump memory_highschool


label demo_e_later3:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    jump later_3


label demo_e_later2:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    jump later_2


label demo_e_jealous:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    jump chat_jealous


label demo_e_later:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    $ forum_followers = 68900
    $ forum_post_count = 216000
    jump later_days


label demo_e_day4:
    call demo_setup
    $ forum_story_done = True
    $ forum_replied = True
    $ forum_followers = 68660
    $ forum_post_count = 215000
    jump forum_day4


# ============================================================
# 这一夜 · 私信
# ============================================================

label chat_them(text):
    $ config.skipping = None
    $ chat_typing = True
    $ renpy.pause(1.0)
    $ chat_typing = False
    $ chat_push("them", text)
    $ renpy.pause(0.5)
    return

label chat_choose_ui(options):
    $ chat_options = options
    $ chat_pick = None
    $ chat_emoji = ""
    $ emoji_open = False

    if DEBUG_AUTO:
        # 调试：自动选第一项，用来整章跑通
        $ chat_pick = 0
        $ renpy.pause(0.5)
    else:
        # 按 Esc 打开菜单会打断 call screen，返回时可能还是 None。
        # 没选中就重新显示底栏，不要直接去索引列表。
        while chat_pick is None:
            call screen chat_send

    $ _base = chat_options[chat_pick]
    $ _said = _base + chat_emoji

    # 选完不在框里瞬间出现，也一个字一个字敲
    if not _base.startswith("（"):
        call me_type(_base, chat_emoji)

    # 每次选一句话，过四分钟
    $ advance_time(4)
    return

label chat_1:
    $ config.skipping = None
    $ chat_reset()

    if not DEBUG_SKIP:
        scene black
        with fade
        "三分钟后，屏幕上跳出一条私信。"

    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("你好")
    call chat_them("刚刚在忧郁的刀客塔的帖子下看到你，你也没睡")

    call chat_choose_ui(["嗯。睡不着。", "你是？", "（不回）"])

    if _base == "你是？":
        call chat_them("一个同样睡不着的人")
    elif _base == "（不回）":
        call chat_them("……")
        call chat_them("抱歉，打扰了")

    call chat_them("这个点不睡，是失眠了吗？")

    call me_type("不是，上夜班，你呢？")

    call chat_them("睡不着呀，逛逛贴吧")
    call chat_them("其实看看别人在干嘛，也挺有意思的")

    call me_type("这是我第一次用贴吧")

    call chat_them("是吗？")

    call me_type("嗯，之前很长一段时间没机会接触这些。你呢？")

    call chat_them("我每天都会看看")
    call chat_them("能和陌生人在网络上聊天，你不觉得很神奇吗")

    call chat_choose_ui(["挺神奇的。", "还好吧。", "（不回）"])

    if _base == "挺神奇的。":
        call chat_them("对吧")
        call chat_them("两个这辈子都碰不上的人，现在正在说话")
    elif _base == "还好吧。":
        call chat_them("也是")
        call chat_them("大概我比较容易满足")
    else:
        call chat_them("打扰了")

    call chat_them("那你忙吧，不耽误你上班")
    call chat_them("我再去翻翻帖子")

    $ advance_time(12)

    hide screen notebook_button
    hide screen chat_page
    window auto

    scene black
    with fade

    "对话框停在那里。"
    "他的头像还亮着，没下线。"

    "那一夜剩下的几个小时，他没再说话。"
    "我也没再说。"

    call memory_alone

    call day_end(2, "bg_game")
    jump chat_2


# ============================================================
# 第 2 天 · 面包
# ============================================================

label chat_2:
    # 过了一天，吧里又多了些帖子
    $ forum_followers += 37
    $ forum_post_count += 113

    $ clock_minutes = 1290
    $ chat_reset()
    show screen game_clock
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("在吗")
    call chat_them("你吃饭了吗")

    call chat_choose_ui(["随便吃了点。", "还没。", "（不回）"])

    if _base == "还没。":
        call chat_them("这么晚了")
        call chat_them("夜班也要好好吃饭")
    elif _base == "（不回）":
        call chat_them("……")
        call chat_them("是不是问得太多了")
    else:
        call chat_them("随便吃了点可不行")
        call chat_them("夜班也要好好吃饭")

    call me_type("哼哼")

    call chat_them("笑什么")

    $ advance_time(3)

    call chat_them("那你平时在网吧吃什么")

    call chat_choose_ui(["泡面。", "火腿肠。", "楼下便利店的饭团。"])

    if _base == "泡面。":
        call chat_them("泡面啊")
        call chat_them("不腻吗")
    elif _base == "火腿肠。":
        call chat_them("就这个？")
        call chat_them("那不叫吃饭")
    else:
        call chat_them("饭团")
        call chat_them("凉的，胃受不了")

    call chat_choose_ui(["习惯了。", "能吃饱就行。", "（不回）"])

    if _base == "习惯了。":
        call chat_them("……")
        call chat_them("我不太喜欢这个词")

    call chat_them("那你自己喜欢吃什么")
    call chat_them("不是能吃的，是你想吃的")

    call chat_choose_ui(["没有想过。", "想不起来。", "随便吧。"])

    call chat_them("想不起来也没关系")
    call chat_them("有些东西是要别人问了才想得起来的")

    $ advance_time(6)

    call chat_them("我的话，喜欢吃蜂蜜面包")
    call chat_them("你呢")

    call me_type("蜂蜜面包吗，好久没吃了")

    call chat_them("好久没吃")
    call chat_them("是多久")

    call chat_choose_ui(["三四年吧。", "记不清了。", "（不回）"])

    if _base == "记不清了。":
        call chat_them("那就是很久了")

    call chat_them("为什么")

    call chat_choose_ui(["说不上来。", "后来就没人买了。", "（不回）"])

    if _base == "后来就没人买了。":
        call chat_them("……")

    call chat_them("哦")

    $ unlock("蜂蜜小面包", "他说他喜欢吃蜂蜜面包。我说好久没吃了。")

    "提到蜂蜜面包，确实会想到很久以前的事。"
    "外面甜甜脆脆的蜂蜜面包，如果说不喜欢，也谈不上。"
    "高中那段时间，我天天都要买几个当早餐。"
    "我自己吃两个，剩下的顺手丢给没早饭吃的同班同学。"

    call play_memory("memory_bread")

    $ advance_time(10)

    call chat_them("我这边有家老店还在卖")
    call chat_them("一袋五个，五块钱")
    call chat_them("我每天路过都买")

    call chat_choose_ui(["五块钱？", "你还真是没换过。", "（不回）"])

    call chat_them("你要是在这边就好了")

    $ chat_typing = True
    $ renpy.pause(2.4)
    $ chat_typing = False

    call chat_them("不对，我不是那个意思")
    call chat_them("我是说，可以给你带")
    call chat_them("……")

    call chat_choose_ui(["谢了。", "太远了。", "（不回）"])

    call chat_them("也是")

    $ advance_time(8)

    call chat_them("问得有点多了")
    call chat_them("你几点下班")
    call chat_them("早点休息")

    $ chat_typing = True
    $ renpy.pause(2.2)
    $ chat_typing = False

    call chat_them("晚安")

    hide screen notebook_button
    hide screen chat_page
    window auto

    scene black
    with fade

    "他下线了。"
    "我看了一眼时间。"
    "九点四十。"

    call day_end(3, "bg_game")
    jump chat_3


# ============================================================
# 第 3 天 · 三点
# ============================================================

label chat_3:
    $ forum_followers += 41
    $ forum_post_count += 128

    $ clock_minutes = 1360
    $ chat_reset()
    show screen game_clock
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("今天人多吗")

    call chat_choose_ui(["挺满的。", "跟前两天一样。", "不想说这个。"])

    if _base == "不想说这个。":
        call chat_them("好")
        call chat_them("那不打扰你了")
        call chat_choose_ui(["开玩笑的。", "（不回）"])
        if _base == "开玩笑的。":
            call chat_them("那就好")
            call chat_them("差点以为又踩雷了")
    else:
        call chat_them("那今晚有的忙")

    $ advance_time(7)

    call chat_them("我刚坐下喘口气")

    call me_type("这么忙？")

    call chat_them("嗯")
    call chat_them("白天改论文，晚上带家教，刚回来")

    call chat_choose_ui(["嗯。", "……", "（不回）"])

    $ advance_time(4)

    call chat_them("你在听吗")

    call chat_choose_ui(["在。", "（不回）"])

    if _base == "在。":
        call chat_them("那就好")
        call chat_them("我刚说了一串，你一句话都没回")

    "大学的事，我一句都插不上。"
    "不懂的东西，我不太敢问。问多了，人家就知道我不懂了。"

    call chat_them("换个话题")
    call chat_them("你那边现在几个人")

    call chat_choose_ui(["满座。", "人不少，挺吵的。", "（不回）"])

    call chat_them("那比我这热闹")
    call chat_them("我这儿就一只猫")

    call chat_choose_ui(["猫？", "你养猫", "（不回）"])

    call chat_them("楼下便利店的")
    call chat_them("每天这个点蹲在门口")
    call chat_them("我把面包掰了一半给它")

    call chat_them("你喜欢猫吗")

    call chat_choose_ui(["喜欢。", "还行。", "（不讨厌）"])

    if _base == "还行。":
        call chat_them("那就是喜欢")

    call chat_them("我以前有个朋友也喜欢")
    call chat_them("但是%s猫毛过敏" % ta())

    call me_type("这也是没办法的事，我也猫毛过敏，能懂%s的感受" % ta())

    $ chat_typing = True
    $ renpy.pause(2.6)
    $ chat_typing = False
    $ renpy.pause(0.5)

    call chat_them("……")
    call chat_them("是吗")
    call chat_them("那挺巧的")

    call play_memory("memory_cat")

    $ advance_time(10)

    call chat_them("几点了")

    call chat_choose_ui(["快十二点了。", "还早。", "（不回）"])

    call chat_them("那我不占你时间了")

    $ advance_time(4)

    call chat_them("早点休息")

    $ chat_typing = True
    $ renpy.pause(2.0)
    $ chat_typing = False

    call chat_them("晚安")

    hide screen notebook_button
    hide screen chat_page
    window auto

    scene black
    with fade

    "他匆匆下线了。"
    "我则是继续刷着贴吧。"
    "在网吧的二手烟和空调的响声中消磨时光。"

    call day_end(4, "bg_game")
    jump forum_day4


# ============================================================
# 第 4 天 · 广场（帖子换了一批）
# ============================================================

label forum_day4:
    $ forum_followers += 52
    $ forum_post_count += 146

    $ dm_unread = True
    $ dm_preview = "在吗"
    $ dm_time = 1351

    $ clock_minutes = 1335
    $ forum_posts = make_day4_posts()
    $ forum_tab = 0
    $ forum_target = -1
    $ forum_replied = False

    show screen game_clock
    show screen notebook_button

    while True:
        call screen forum_page

        # 关掉 / Esc
        if _return == "close" or _return is None:
            jump forum_day4_end

        # 点开私信
        if _return == "open_dm":
            $ dm_unread = False
            jump chat_4

        $ forum_open_idx = _return
        $ advance_time(2)
        call screen forum_post_page(forum_open_idx)


# ============================================================
# 第 4 天 · 私信（睡不着）
# ============================================================

label chat_4:
    $ chat_reset()
    show screen game_clock
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("在吗")
    call chat_them("睡了吗")

    call chat_choose_ui(["没。在上班。", "……", "（不回）"])

    if _base == "……":
        call chat_them("那我猜你没睡")

    $ advance_time(4)

    call chat_them("我又醒了")

    call chat_choose_ui(["怎么说？", "又？", "（不回）"])

    if _base == "又？":
        call chat_them("嗯")
        call chat_them("老毛病")
    else:
        call chat_them("三点多醒的")
        call chat_them("躺着睡不着，就起来了")

    $ advance_time(6)

    call chat_them("之前也这样")
    call chat_them("不过这两天倒是习惯找你聊聊天再睡")

    call chat_choose_ui(["那我算什么", "……", "（不回）"])

    if _base == "那我算什么":
        call chat_them("……")
        call chat_them("一个能说话的人")
        call chat_them("我这边没什么能说话的人")
    else:
        call chat_them("聊一会儿就困了")
        call chat_them("比数羊管用")

    $ advance_time(8)

    call chat_them("你几点下班")

    call chat_choose_ui(["八点。", "还早。", "（不回）"])

    call chat_them("那你熬得住吗")

    call chat_choose_ui(["习惯了。", "熬不住也得熬。", "（不回）"])

    if _base == "习惯了。":
        call chat_them("……")
        call chat_them("这两个字你总说")

    $ advance_time(10)

    call chat_them("我又困了")
    call chat_them("但一躺下就醒")
    call chat_them("有时候两点，有时候四点")

    $ unlock("睡不着", "他说他半夜老是醒，躺到天亮。")

    call play_memory("memory_insomnia")

    "三更半夜有人找我聊天，也不是第一次。"

    "有的事情，习惯是为了别人改变。"
    "有的事情，就是没办法。"
    "就像我现在坐在网吧管理一群网瘾少年一样。"
    "从晚上到白天。"

    $ advance_time(6)

    call chat_them("不说这个")
    call chat_them("你忙吧")

    $ chat_typing = True
    $ renpy.pause(2.0)
    $ chat_typing = False

    call chat_them("晚安")

    hide screen notebook_button
    hide screen chat_page
    window auto

    scene black
    with fade

    "他下线了。"
    "我又刷了会儿贴吧。"

    call month_card_show
    jump half_month


label forum_day4_end:
    hide screen notebook_button
    hide screen game_clock

    scene black
    with fade

    "过了一会儿，我把贴吧关了。"
    "网吧还是那么吵，烟味一点没散。"

    call day_end(5, "bg_game")

    return


# ============================================================
# 半个月后 · 私信
# ============================================================

label half_month:
    $ clock_minutes = 1290
    $ forum_followers += 731
    $ forum_post_count += 2480
    $ forum_posts = make_day4_posts()
    $ forum_target = -1
    $ forum_tab = 2

    show screen game_clock
    show screen forum_page

    "半个月。"

    "这半个月，我和 wren 每天都在聊。"
    "有时候三言两语，有时候一直聊到天亮。"

    "我知道了他无聊的时候会锻炼，知道他一般晚上九十点来找我聊天，"
    "知道他对什么游戏都是玩两下就觉得没意思——因为太简单。"

    "他也知道了我几点下班。"

    "今天是月假。老板一个月给一天。"

    "我睡了一整天。醒来的时候，窗外已经黑了。"

    "再看论坛，已经是第二天晚上。"

    hide screen forum_page

    $ forum_tab = 1
    $ dm_unread = True
    $ dm_unread_count = 9
    $ dm_preview = "你回我一句好不好"
    $ dm_time = 1275

    while True:
        call screen forum_page

        if _return == "open_dm":
            $ dm_unread = False
            $ dm_unread_count = 0
            jump chat_5

        # 别的地方先不让点
        if _return == "close" or _return is None:
            $ renpy.notify("……先看看私信吧。")

    return


# ============================================================
# 半个月后 · 私信里的那堆消息
# ============================================================

label chat_5:
    $ chat_reset()
    show screen game_clock
    window hide
    show screen chat_page
    show screen notebook_button

    "我点开了私信。"

    $ advance_time(2)

    call chat_them("今天怎么样")
    call chat_them("我这边下雨了")

    $ advance_time(40)

    call chat_them("在吗")

    $ advance_time(25)

    call chat_them("你是不是在忙")

    $ advance_time(90)

    call chat_them("……")

    $ advance_time(30)

    call chat_them("你今天没回我")

    $ advance_time(20)

    call chat_them("是不是出什么事了")

    $ advance_time(15)

    call chat_them("还是我哪里说错了")

    $ advance_time(10)

    call chat_them("你回我一句好不好")

    $ advance_time(3)

    call chat_choose_ui(["抱歉。睡了一天。", "手机没电了。", "（不回）"])

    if _base == "手机没电了。":
        call chat_them("……")
        call chat_them("我还以为")
        call chat_them("没什么。你人没事就好")
    else:
        call chat_them("……")
        call chat_them("你吓死我了")
        call chat_them("我还以为是我哪里做错了")

    $ advance_time(4)

    call chat_choose_ui(["月假。一个月就一天。", "睡过头了。", "（不回）"])

    call chat_them("原来是放假")
    call chat_them("那挺好的")

    $ advance_time(6)

    call chat_them("饿不饿")

    call chat_choose_ui(["还行。", "懒得动。", "（不回）"])

    call chat_them("我也经常这样")
    call chat_them("饿过头就不饿了")

    $ advance_time(8)

    call chat_them("对了")

    $ chat_typing = True
    $ renpy.pause(3.2)
    $ chat_typing = False
    $ renpy.pause(0.8)

    call chat_them("我好像离你上班的网吧挺近的")

    call chat_choose_ui(["多远？", "你怎么知道", "（不回）"])

    call chat_them("地图上看了看")
    call chat_them("坐公交四十分钟")
    call chat_them("不算远")

    if _base == "你怎么知道":
        call chat_them("你之前提过那条街")
        call chat_them("我记了一下")

    $ unlock("挺近的", "他说他离我上班的网吧挺近。坐公交四十分钟。")

    call chat_them("……")
    call chat_them("没什么")
    call chat_them("就是突然发现")

    $ advance_time(7)

    call chat_them("对了")
    call chat_them("你叫什么名字")
    call chat_them("要是我有机会来上网，我就可以找到你了")

    call chat_choose_ui(["……", "干什么。", "（不回）"])

    if _base == "干什么。":
        call chat_them("不干什么")
        call chat_them("就是想知道")

    "名字。"
    "这半个月，我们什么都聊过，就是没聊过名字。"

    # 玩家自己打字
    $ input_name = ""
    call screen name_input

    # 玩家没填名字（Esc 或留空）
    $ player_real_name = (input_name.strip() if input_name else "")
    $ input_name = ""

    # 记一笔到 log.txt，方便核对：填的名字 vs 程序读到的账户名
    $ print("NAME CHECK: input=%r  account=%r  match=%s" % (player_real_name, best_account_name(), same_as_os_user(player_real_name)))

    if not player_real_name:
        call me_type("……")

        $ chat_typing = True
        $ renpy.pause(3.0)
        $ chat_typing = False

        call chat_them("算了")
        call chat_them("不想说也没关系")

        "他没再问。"

        $ unlock("名字", "他问了我的名字。我没说。")

        jump name_done

    call me_type(player_real_name)

    $ chat_typing = True
    $ renpy.pause(3.4)
    $ chat_typing = False
    $ renpy.pause(0.6)

    if same_as_os_user(player_real_name):
        # 名字和电脑用户名一致
        call chat_them("好的，我记住了")
        call chat_them("{image=emo_xi}")

        call me_type("期待你来找我的那天")

        $ unlock("名字", "他问了我的名字。我说了，他记住了。")

        $ advance_time(6)

        "他下线了。"
    else:
        # 一直显示"对方正在输入…"，但什么都不发
        $ chat_typing = True

        $ renpy.pause(6.0)

        "他一直在输入中。"

        $ renpy.pause(4.0)

        "却没再发消息。"

        $ renpy.pause(5.0)

        $ chat_typing = False
        $ renpy.pause(1.2)

        "过了一会儿，那个「对方正在输入」也消失了。"

        $ unlock("名字", "他问了我的名字。我说了。他一直在输入，最后什么都没发。")

label name_done:
    hide screen notebook_button
    hide screen chat_page
    window auto
    hide screen game_clock

    scene black
    with fade

    "他下线了。"
    "我盯着天花板看了很久。"

    call tenth_card_show
    jump later_days


# ============================================================
# 后来 · 主角学会了上网
# ============================================================

label later_days:
    $ clock_minutes = 1310
    $ forum_post_count += 312
    $ forum_followers += 58
    $ forum_posts = make_later_posts()

    call memory_before

    # 独白要有画面垫底，否则对白框会浮在黑屏上
    scene bg_game
    with fade

    "我开始会用了。"

    "会开机，会关机，会重启，会重装系统。"
    "客人问 WiFi 密码，我能答上来。"

    "再往后会发帖了。"
    "知道「顶」是把帖子翻上去，「马克」是留个记号。"
    "知道发帖要选版块，回复要按「引用」。"

    "柜台那台机子，我一晚上能开七八个页面。"

    "私信列表里，慢慢多了几个名字。"

    # ---------- 私信列表 ----------
    $ chat_partner = wren_id()
    $ dm_friends_read = 0

    $ dm_threads = [
        {"name": chat_partner, "t": 1290, "preview": "晚安", "unread": False},
        {"name": "山与海", "t": 1320, "preview": "你也醒着", "unread": True},
        {"name": "年少の殇", "t": 1330, "preview": "你说人为什么要上学", "unread": True},
        {"name": "代练工作室", "t": 1336, "preview": "DNF 代练，通宵五十", "unread": True},
        {"name": "招打字员", "t": 1341, "preview": "日结三百，只要一台电脑", "unread": True},
    ]

    show screen game_clock

    jump dm_hub


# ============================================================
# 私信中心：点谁跟谁聊
# ============================================================

label dm_hub:
    $ forum_tab = 1
    $ forum_target = -1

    while True:
        call screen forum_page

        if _return == "close" or _return is None:
            $ renpy.notify("……还挺有意思的。")
        elif isinstance(_return, tuple) and _return[0] == "open_dm":
            $ dm_pick = _return[1]

            if dm_pick == 1:
                call dm_shanyuhai
                $ dm_threads[1]["unread"] = False
                $ dm_friends_read += 1
                call dm_check_wren
            elif dm_pick == 2:
                call dm_shaoshang
                $ dm_threads[2]["unread"] = False
                $ dm_friends_read += 1
                call dm_check_wren
            elif dm_pick == 3:
                call dm_ad_dailian
                $ dm_threads[3]["unread"] = False
            elif dm_pick == 4:
                call dm_ad_jianzhi
                $ dm_threads[4]["unread"] = False
            else:
                if dm_friends_read >= 2:
                    $ dm_threads[0]["unread"] = False
                    jump chat_jealous
                else:
                    $ renpy.notify("他还没说话。")

    return


label dm_check_wren:
    if dm_friends_read >= 2:
        $ dm_threads[0]["unread"] = True
        $ dm_threads[0]["t"] = clock_minutes
        $ dm_threads[0]["preview"] = "你好像不再是只和我一个人聊天了"
    return


# ---------- 山与海 ----------
label dm_shanyuhai:
    $ chat_partner = "山与海"
    $ chat_reset()
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("你也醒着")
    call chat_them("我上夜班，刚歇")

    call chat_choose_ui(["这么巧。", "你也是？", "（不回）"])

    call chat_them("我睡不着，天天这样")
    call chat_them("翻帖子翻到你这个吧")
    call chat_them("人不多，但都挺能聊")

    call chat_choose_ui(["你说话挺直接。", "……", "（不回）"])

    call chat_them("半夜了还绕弯子干嘛")
    call chat_them("我先去忙了，空了聊")

    $ advance_time(12)

    hide screen chat_page
    hide screen notebook_button

    "山与海。"
    "在另一个城市上白班，晚上睡不着。"
    "我们聊的都是废话：天气、泡面、他厂里的事。"

    return


# ---------- 年少の殇 ----------
label dm_shaoshang:
    $ chat_partner = "年少の殇"
    $ chat_reset()
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("在吗")
    call chat_them("你说人为什么要上学")

    call chat_choose_ui(["为了以后能上班。", "不想上就别上了。", "（不回）"])

    call chat_them("……")
    call chat_them("你说话好丧")
    call chat_them("不过我喜欢")

    call chat_choose_ui(["你多大。", "作业写完了吗。", "（不回）"])

    call chat_them("十七")
    call chat_them("别问我作业")
    call chat_them("我刚跟我妈吵完架")

    $ advance_time(10)

    hide screen chat_page
    hide screen notebook_button

    "十七。"
    "我十七岁那年在另一个城市，一个人住。"

    return


# ---------- 广告 1 ----------
label dm_ad_dailian:
    $ chat_partner = "代练工作室"
    $ chat_reset()
    $ chat_push("them", "兄弟在吗")
    $ chat_push("them", "DNF 代练，通宵五十，包过图")
    $ chat_push("them", "先付后练，信誉保证")

    show screen chat_page
    call screen chat_back_btn
    hide screen chat_page

    return


# ---------- 广告 2 ----------
label dm_ad_jianzhi:
    $ chat_partner = "招打字员"
    $ chat_reset()
    $ chat_push("them", "你好，看到你在这个吧挺活跃的")
    $ chat_push("them", "我们这边招打字员，日结三百")
    $ chat_push("them", "只要一台电脑，时间自由")

    show screen chat_page
    call screen chat_back_btn
    hide screen chat_page

    "后来在吧里看到有人发帖，说这是骗子。"

    return


label chat_jealous:
    $ clock_minutes = 1360
    $ chat_reset()
    $ chat_partner = wren_id()
    show screen game_clock
    window hide
    show screen chat_page
    show screen notebook_button

    call chat_them("你好像不再只是和我一个人聊天了")

    call chat_choose_ui(["……", "怎么了。", "（不回）"])

    call chat_them("没什么")
    call chat_them("就是看到了")

    call chat_choose_ui(["你怎么知道。", "你偷窥我？", "（不回）"])

    if _base == "你偷窥我？":
        call me_type("我开玩笑的。")

    $ chat_typing = True
    $ renpy.pause(4.5)
    $ chat_typing = False
    $ renpy.pause(0.5)

    call chat_them("{image=emo_xi}")

    call chat_them("你发的帖子，在帖子下留的回复，每一条我都看过。")

    $ unlock("看得见", "他好像比我想的更关注我。")

    call chat_choose_ui(["（不回）", "……", "是吗。"])

    call chat_them("我没想跟你说这些。")
    call chat_them("今天还是那么忙吗？")

    call chat_choose_ui(["一般般。", "就那样。", "还行吧。"])

    call chat_them("才回来一个多月，最近有觉得安定下来吗？")

    call chat_choose_ui(["你怎么知道我是从外地过来的。", "你怎么知道。"])

    call chat_them("{image=emo_xi}")

    call me_type("我确实之前是转学去了外地，前段时间才回来。")

    call chat_them("还是这里好，对吧？")

    call chat_choose_ui(["……", "嗯。"])

    call chat_them("{image=emo_bei}")

    $ renpy.pause(0.6)
    call chat_them("{image=emo_bei}")
    $ renpy.pause(0.5)
    call chat_them("{image=emo_bei}")
    $ renpy.pause(0.4)
    call chat_them("{image=emo_bei}")

    call chat_choose_ui(["怎么了？", "？"])

    call chat_them("你离开这么久，以前的同学朋友肯定很想你吧。")

    call play_memory("memory_leaving")

    call chat_choose_ui(["……", "也许吧。", "没跟他们联系了。"])

    call chat_them("不会觉得可惜吗？")

    call me_type("当年出了点事。")
    call me_type("所以换了手机，之前的 qq 号也没接着用了。")

    call chat_them("原来你还是个有故事的人。")

    call me_type("不要迷恋哥，哥只是个传说。")

    call chat_them("哈哈哈哈哈。")

    call me_type("你呢？")

    $ chat_typing = True
    $ renpy.pause(2.4)
    $ chat_typing = False

    call chat_them("{image=emo_xi}")

    $ renpy.pause(1.2)

    "他没再说话。"

    $ renpy.pause(1.0)

    "那个笑脸停在聊天框最底下。"

    hide screen notebook_button
    hide screen chat_page
    window auto
    hide screen game_clock

    call month_card_show
    jump later_2


# ============================================================
# 半个月后 · 开不了机
# ============================================================

label later_2:
    $ clock_minutes = 1205
    $ forum_post_count += 289
    $ forum_followers += 61
    $ forum_posts = make_later_posts()

    scene bg_game
    with fade

    "我已经习惯了网吧夜班昼夜颠倒的生活。"
    "晚上八点上班，饿了就吃泡面，渴了就喝可乐。"
    "有的时候还能吃上老板请的盒饭。"

    "不过这段时间，wren 一直没给我发消息。"
    "倒是我和山与海、年少の殇的联系还照旧。"

    $ advance_time(5)

    "新的一天。"
    "我照例坐在柜台的电脑前，按动开机键。"

    "机箱响了。风扇转起来，指示灯也亮了。"

    $ renpy.pause(0.8)

    "但是屏幕是黑的。"

    $ renpy.pause(0.6)

    "我等了半分钟。"

    "还是黑的。"

    "我蹲下去看插头——插得好好的。"
    "又拍了拍显示器。"

    "没有用。"

    call glitch_popup

    jump later_3


# ============================================================
# 屏幕上涌出红色笑脸
# ============================================================

label red_flood:
    # 音乐硬切掉（不淡出，直接断）
    stop music

    # 蜂鸣音起来，先轻
    play buzz "audio/buzz.ogg"
    $ renpy.music.set_volume(0.18, channel="buzz")

    # 整个画面黑掉
    scene black
    with Dissolve(0.25)

    pause 0.8

    # 中间先浮出一个大的
    show emo_xi_red at red_center
    $ renpy.music.set_volume(0.32, channel="buzz")

    pause 1.2

    $ red_plan = red_plan_make()
    $ red_i = 0

label red_spawn_loop:
    if red_i < len(red_plan):
        $ red_show(red_i)
        $ red_i += 1
        pause 0.06
        jump red_spawn_loop

    # 最后整屏被红色吃掉
    show screen red_full
    $ renpy.music.set_volume(0.55, channel="buzz")

    pause 2.2

    hide screen red_full
    scene black
    with Dissolve(0.4)

    stop buzz fadeout 0.6

    pause 1.2

    return


# ============================================================
# 红光之后 · 电脑自己好了
# ============================================================

label later_3:
    $ clock_minutes = 1215
    play music bgm_day fadein 3.0
    $ forum_post_count += 164
    $ forum_followers += 33
    $ forum_posts = make_later2_posts()
    $ forum_tab = 0

    show screen game_clock
    show screen forum_page(static=True)

    "那片红色退下去，电脑正常进入了贴吧界面。"

    "我的呼吸近乎一滞。"

    "网吧工作前，我几乎就是个电脑白痴。"
    "刚刚发生了什么，我一点都搞不清楚。"

    "老板人挺好的。"
    "但我要是把刚刚的故障告诉他，会怎么样……"
    "总不能跟他说，我刷贴吧把电脑刷坏了吧。"

    "不过我知道，有个人能帮我。"

    hide screen forum_page

    $ renpy.pause(0.6, hard=True)

    "我默默点进和 wren 的聊天界面。"

    $ chat_reset()
    $ chat_partner = wren_id()
    $ chat_push("them", "{image=emo_xi}")

    window hide
    show screen chat_page
    show screen notebook_button

    jump wren_help_1


# ============================================================
# 找 wren 帮忙
# ============================================================

label wren_help_1:
    $ chat_push("me", "{image=emo_han}")

    $ renpy.pause(0.5)

    call me_type("唉，我上班柜台的电脑好像中病毒了。")

    $ advance_time(2)

    call chat_them("什么病毒？")

    call me_type("就是刚刚我开机的时候黑屏")
    call me_type("然后整个屏幕全红了")
    call me_type("密密麻麻全是字，一大半是乱码")

    $ chat_typing = True
    $ renpy.pause(3.4)
    $ chat_typing = False

    call chat_them("{image=emo_xi}")
    call chat_them("是吗")
    call chat_them("那就没事了")

    call chat_choose_ui(["什么意思？", "为什么？", "嗯？"])

    $ chat_typing = True
    $ renpy.pause(3.0)
    $ chat_typing = False

    call chat_them("其实是我搞的")

    $ advance_time(3)

    call chat_them("因为你一直不找我聊天")

    $ advance_time(3)

    call me_type("那些字是你打的？")

    call chat_them("嗯")

    $ renpy.pause(1.2)

    call chat_them("{image=emo_bei}")

    $ advance_time(4)

    call me_type("……")

    call me_type("你吓到我了。")

    $ chat_typing = True
    $ renpy.pause(2.8)
    $ chat_typing = False

    call chat_them("能被你需要真好")
    call chat_them("{image=emo_xi}")

    call chat_choose_ui(["……", "（无语）"])

    $ renpy.pause(1.4)

    call chat_them("你不要不理我")

    $ renpy.pause(1.0)

    call chat_them("{image=emo_bei}")

    $ advance_time(3)

    call chat_choose_ui(["我们只是网友。", "你别这样。", "（不回）"])

    $ chat_typing = True
    $ renpy.pause(4.2)
    $ chat_typing = False

    call chat_them("只是网友吗")

    $ renpy.pause(2.0)

    call chat_them("你对我来说不是")

    $ renpy.pause(1.4)

    call chat_them("你当然很重要")

    $ renpy.pause(1.0)

    call chat_them("对我来说，你是救命恩人")

    $ renpy.pause(0.8)

    call chat_them("{image=emo_xi}")

    $ advance_time(4)

    call me_type("随你怎么说。")

    $ chat_typing = True
    $ renpy.pause(3.0)
    $ chat_typing = False

    call chat_them("我没开玩笑")

    call chat_them("真的")

    $ advance_time(5)

    call me_type("救命恩人？")

    call me_type("你是不是想太多了")

    call me_type("我也就是陪你聊聊天")

    $ chat_typing = True
    $ renpy.pause(4.0)
    $ chat_typing = False

    call chat_them("……")

    call chat_them("你不记得就算了")

    $ advance_time(6)

    call chat_them("反正你别不理我")

    call chat_them("别的我都不管")

    $ advance_time(4)

    call chat_choose_ui(["……", "我尽量。", "（不回）"])

    $ advance_time(8)

    call chat_them("嗯")

    call chat_them("那你早点睡")

    call chat_them("晚安")

    $ chat_typing = True
    $ renpy.pause(2.2)
    $ chat_typing = False

    call chat_them("{image=emo_xi}")

    $ advance_time(10)

    hide screen notebook_button
    hide screen chat_page
    window auto

    "他下线了。"

    "我盯着那句「救命恩人」看了很久。"

    "可我先想起来的，是那满屏的红字。"

    $ renpy.pause(0.8)

    "「你为什么离开我」"

    "「你是不是不要我了」"

    $ advance_time(5)

    "现在上网的人都流行这样吗。"

    "动不动要死要活，救命救命，伤春悲秋的。"

    $ renpy.pause(0.8)

    "少玩几年电脑，原来我和人家已经有这么大代沟了。"

    scene black
    with fade

    jump memory_highschool


# ============================================================
# 暂时到这里（开发中）
# ============================================================

label story_pause:
    scene black
    with fade

    $ renpy.pause(0.6, hard=True)

    "—— 第一章 完 ——"

    $ renpy.pause(1.0, hard=True)

    $ renpy.full_restart()


# ============================================================
# 回忆 · 高二那年
# ============================================================

label memory_highschool:
    play music bgm_mem fadein 2.0

    scene black
    with fade

    $ renpy.pause(1.0, hard=True)

    # ---------- 教室：班上的异样 ----------
    scene bg_classroom
    with Dissolve(1.4)

    "高二那年，我们班上好像变得怪怪的。"

    $ renpy.pause(0.6)

    "后面我才意识到，原来是我们班上有个男生被霸凌了。"

    "大多数人忽视他，或者在路过时推搡他。"

    $ renpy.pause(1.2)

    # ---------- 校门外：巷子 ----------
    scene bg_gate
    with Dissolve(1.2)

    "后面进展到带着高年级的，在学校外的巷子堵他，抢走他买早饭的钱。"

    $ renpy.pause(1.6)

    # ---------- 厕所：一桶冷水 ----------
    scene bg_toilet
    with Dissolve(1.0)

    "一节体育课，我看见他浑身湿透站在厕所里，捂着肚子。"

    show wren_mem at wren_memory
    with Dissolve(1.2)

    $ renpy.pause(0.6)

    "他被人从头浇了一桶冷水。"

    $ renpy.pause(2.0)

    "我问他怎么回事。"

    me "哇……什么情况。"

    unk "……"

    $ renpy.pause(1.0)

    unk "不好意思……"

    "他看着我，有些无措。"

    $ renpy.pause(0.8)

    "我没多说，脱下我的外套盖在他身上，抓住他的手腕离开厕所。"

    $ advance_time(4)

    # ---------- 校门口 ----------
    scene bg_gate
    with Dissolve(1.4)

    # scene 会清空画面，这里把立绘重新放回去
    show wren_mem at wren_memory

    "趁着周围没别人，我终于让他告诉我发生了什么。"

    $ renpy.pause(1.4)

    "我才知道他从很久之前就开始没钱吃早饭。"
    "甚至吃不上正常的午饭。"

    $ renpy.pause(1.8)

    "自那之后，我每天都多买两个蜂蜜面包。"

    $ renpy.pause(1.2)

    call memory_first_bread

    # 回忆是切 scene，回来要把画面和立绘还原
    scene bg_gate
    with Dissolve(0.9)

    show wren_mem at wren_memory

    "他并不矮，但很瘦弱。"

    "他不怎么说话，却很聪明。"

    hide wren_mem
    with Dissolve(1.4)

    $ renpy.pause(1.8)

    "……不要迷恋哥，哥只是个传说。"

    $ renpy.pause(2.2)

    play music bgm_day fadein 3.0

    scene black
    with fade

    jump story_pause
