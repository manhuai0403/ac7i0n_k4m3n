# ============================================================
# 回忆穿插（7 处）—— 作者交付创作包
#
# 背景图：images/bg_mem1_dorm.png ~ bg_mem7_classroom.png（1280x720，16位像素风）
# 接入方式：在下方注明的 script.rpy 位置用 call 调用对应 label
# 注意：
#   - 所有 label 均以 return 结束，不改变调用处的执行流
#   - call memory_first_bread 会因 scene 清空 wren_mem 立绘，
#     如需恢复，在 call 之后重新 show wren_mem at wren_memory
# ============================================================

# ---------- 回忆 1：转学后的自己 ----------
# 插入点：script.rpy:582-583（"那一夜剩下的几个小时，他没再说话。""我也没再说。"之后、call day_end 之前）
label memory_alone:
    play music bgm_mem fadein 1.5

    scene bg_mem1_dorm
    with Dissolve(1.2)

    "转学之后，我在那个城市住过两个地方。"
    "一个在学校旁边，一个在更远一点。"
    "都是一个人。"

    $ renpy.pause(1.0)

    "吃饭一个人。"
    "放学一个人走。"
    "睡不着就躺着，听走廊里有脚步声过去。"

    $ renpy.pause(1.4)

    "后来也习惯了。"

    $ renpy.pause(1.2)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 2：校门口的小卖部 ----------
# 插入点：script.rpy:683（"我自己吃两个，剩下的顺手丢给没早饭吃的同班同学。"之后）
# 时序注意：先发生"厕所浇冷水"才了解到他没早饭吃，这里只讲"买面包的习惯"，
# 递面包的互动留给 memory_first_bread。
label memory_bread:
    play music bgm_mem fadein 1.5

    scene bg_mem2_shop
    with Dissolve(1.2)

    "高中那会儿，我每天早上都去校门口的小卖部。"
    "一袋蜂蜜面包，五毛钱。"
    "柜台后面站着的阿姨每次都说：又买啊。"

    $ renpy.pause(1.0)

    "我就点点头，把钱递过去。"
    "那会儿买面包是顺手的事。"
    "多买两个，也是顺手的事。"

    $ renpy.pause(1.2)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 3：小时候捡过一只猫 ----------
# 插入点：script.rpy:820（"那挺巧的"之后、$ advance_time(10) 之前）
label memory_cat:
    play music bgm_mem fadein 1.5

    scene bg_mem3_home
    with Dissolve(1.2)

    "猫毛过敏这个事……小时候我也捡过一只猫。"
    "橘的，很瘦，见人就躲。"
    "喂了它三天，它才肯让我摸。"

    $ renpy.pause(1.2)

    "后来我身上起了疹子。"
    "我妈说是猫毛过敏。"
    "猫就送走了。"

    $ renpy.pause(1.4)

    "后来一直没再养过。"
    "怕麻烦。"

    $ renpy.pause(1.2)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 4：转学那几年的失眠 ----------
# 插入点：script.rpy:960（unlock("睡不着", ...) 之后）
label memory_insomnia:
    play music bgm_mem fadein 1.5

    scene bg_mem4_room
    with Dissolve(1.2)

    "睡不着这个毛病，不是现在才有的。"
    "转学那几年，我经常半夜醒。"

    $ renpy.pause(1.0)

    "出租屋的灯亮一整夜。"
    "楼下有人吵架，楼上有人拖椅子。"
    "听着听着，也就天亮了。"

    $ renpy.pause(1.4)

    "后来到了网吧，倒是不怕夜了。"
    "反正也是一个人待着。"

    $ renpy.pause(1.0)

    "他说他也这样。"
    "我盯着屏幕看了一会儿。"
    "没接话。"

    $ renpy.pause(1.4)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 5：高二以前 ----------
# 插入点：script.rpy:1250（label later_days 开头、进入 dm_hub 前）
label memory_before:
    play music bgm_mem fadein 1.5

    scene bg_mem5_playground
    with Dissolve(1.2)

    "高二以前，我不是这样的。"

    $ renpy.pause(1.0)

    "有球友，下课有人喊我打球。"
    "同桌作业借我抄，我请他吃辣条。"

    $ renpy.pause(1.2)

    "那会儿以为日子能一直那样过。"
    "后来才知道不行。"

    $ renpy.pause(1.6)

    "算了。"
    "想这些没用的干什么。"

    $ renpy.pause(1.0)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 6：转学那天 ----------
# 插入点：script.rpy:1502（"你离开这么久，以前的同学朋友肯定很想你吧。"之后）
label memory_leaving:
    play music bgm_mem fadein 1.5

    scene bg_mem6_gate
    with Dissolve(1.2)

    "走的那天我起得很早。"
    "东西不多，一个纸箱就装完了。"

    $ renpy.pause(1.0)

    "在校门口站了一会儿。"
    "想回头看看，又不知道在看什么。"

    $ renpy.pause(1.4)

    "后来谁也没告诉。"
    "换了手机号，QQ 也没再登过。"

    $ renpy.pause(1.2)

    "我以为不联系了，这事就算过去了。"

    $ renpy.pause(1.6)

    play music bgm_day fadein 2.5

    return


# ---------- 回忆 7：第一次把面包递给他 ----------
# 插入点：script.rpy:1939（"自那之后，我每天都多买两个蜂蜜面包。"之后、"他并不矮，但很瘦弱。"之前）
# 注意：scene 会清空 wren_mem 立绘，如需恢复请在 call 之后重新 show
label memory_first_bread:
    play music bgm_mem fadein 1.5

    scene bg_mem7_classroom
    with Dissolve(1.2)

    "第一次把面包递给他，是早自习前。"
    "教室里没几个人。"

    $ renpy.pause(1.0)

    "他坐在最后一排，低着头。"
    "我把两个蜂蜜面包放他桌上。"
    "他抬头，愣了。"

    $ renpy.pause(1.2)

    "我没看他。"
    "吃吧。"
    "我说。"

    $ renpy.pause(1.6)

    "他小声说了句谢谢。"

    $ renpy.pause(1.4)

    play music bgm_day fadein 2.5

    return


# ============================================================
# 聊天中间插回忆用的包装：
#   聊天界面是 show screen，scene 换背景盖不住它，
#   所以进回忆前先收起来，回来再放回去。
# ============================================================
label play_memory(which):
    hide screen notebook_button
    hide screen chat_page
    window auto

    call expression which

    window hide
    show screen chat_page
    show screen notebook_button
    play music bgm_day fadein 2.5

    return
