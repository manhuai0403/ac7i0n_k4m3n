# ============================================================
# definitions.rpy —— 角色、变量、工具函数
# ============================================================

# ---------- 开发开关（发布版全部关掉） ----------
define SHOW_DEMO_MENU = True      # 主菜单的「节点选择」入口（按住 Shift 点开始游戏，或右键点开始游戏）
define DEBUG_SKIP = False         # 跳过序章
define DEBUG_AUTO = False         # 选项自动选第一项

# ---------- 角色 ----------
define me = Character("我", color="#d9dee6")
define boss = Character("老板", color="#e5c07b")
define netizen = Character("？？？", color="#7fdbff")
define unk = Character("？？？", color="#cfcfcf")

# 旁白（没有名字框，直接显示文字）
# 直接用裸字符串 "..." 就是旁白，不需要定义

# 纯黑背景（引擎没有内置，需要自己定义）
image black = Solid("#000000")

# ---------- 额外音频通道 ----------
init python:
    # 红屏故障用的蜂鸣音，单独一条通道，可以随时骤停
    renpy.music.register_channel("buzz", mixer="sfx", loop=True)

# ---------- 背景音乐 ----------
# bgm_day：日常（网吧、聊天、论坛）
# bgm_mem：回忆（高中那几年）
define audio.bgm_day = "audio/bgm_2.ogg"
define audio.bgm_mem = "audio/bgm_1.ogg"

# ---------- 玩家的账号资料 ----------
# 主角的真名（想换只改这里）
default player_real_name = ""
default input_name = ""

image emo_xi = "images/emo_xi.png"
image emo_bei = "images/emo_bei.png"
image emo_xi_red = "images/emo_xi_red.png"
image emo_han = "images/emo_han.png"

# 回忆里的他（黑白像素立绘）
image wren_mem = "images/wren_stand_bw.png"
image boss_stand = "images/boss_stand_bw.png"
default player_nick = ""
default player_birthday = ""
default player_gender = ""
default player_email = ""

# ---------- 注册页的临时状态 ----------
default reg_nick = ""
default reg_code = ""
default reg_input = ""
default reg_error = ""
default reg_email = ""
default reg_year = 1998
default reg_month = 3
default reg_day = 17
default reg_gender = "不愿透露"

# ---------- 记事簿：对网友的了解程度 ----------
default notebook = []

# 打字音效：同一段录音的六个不同起点，随机选一个，避免每次听起来一样
define KEYBOARD_SFX = [
    "audio/kb_1.mp3",
    "audio/kb_2.mp3",
    "audio/kb_3.mp3",
    "audio/kb_4.mp3",
    "audio/kb_5.mp3",
    "audio/kb_6.mp3",
]

# ---------- 游戏内时间（分钟数，0 = 00:00）----------
default day_count = 1
default clock_minutes = 75          # 注册完成那一刻：01:15

init python:

    import time as _wall
    def ta():
        """按玩家注册时选的性别，给出第三人称代词。"""
        g = renpy.store.player_gender
        if g == "男":
            return "他"
        if g == "女":
            return "她"
        return "ta"

    # ---------- 游戏内时间 ----------
    def clock_text():
        h = (renpy.store.clock_minutes // 60) % 24
        m = renpy.store.clock_minutes % 60
        return "%02d:%02d" % (h, m)

    def advance_time(mins):
        renpy.store.clock_minutes += mins
        return True

    def hhmm(mins):
        h = (mins // 60) % 24
        m = mins % 60
        return "%02d:%02d" % (h, m)

    def fmt_num(n):
        return "{:,}".format(n)

    def fmt_wan(n):
        if n >= 10000:
            return "%.1f万" % (n / 10000.0)
        return str(n)

    def post_time(mins_ago):
        total = renpy.store.clock_minutes - mins_ago
        return hhmm(total)

    def os_display_name():
        """Windows 的「显示名」——设置 > 账户 里最上面那个名字。"""
        try:
            import ctypes

            buf = ctypes.create_unicode_buffer(257)
            size = ctypes.c_ulong(257)

            # EXTENDED_NAME_FORMAT: NameDisplay = 3
            ok = ctypes.windll.secur32.GetUserNameExW(3, buf, ctypes.byref(size))
            if ok:
                return (buf.value or "").strip()
        except Exception:
            pass
        return ""

    def os_user_candidates():
        """玩家电脑上的各种“名字”，从最像真名的排到最不像的。"""
        import os

        out = []

        # 1) 设置 > 账户 里显示的名字（最接近你看到的那栏）
        disp = os_display_name()
        if disp:
            out.append(disp)

        # 2) 登录名
        for key in ("USERNAME", "USER", "LOGNAME"):
            v = os.environ.get(key)
            if v:
                out.append(v)

        try:
            import getpass
            out.append(getpass.getuser())
        except Exception:
            pass

        # 3) C:\\Users\\xxx
        prof = os.environ.get("USERPROFILE") or ""
        if prof:
            tail = prof.replace("/", "\\").rstrip("\\").split("\\")[-1]
            if tail and tail.lower() not in ("users", "public"):
                out.append(tail)

        seen = []
        for v in out:
            v = (v or "").strip()
            if v and v not in seen:
                seen.append(v)
        return seen

    def os_user_name():
        """最接近真名的那个。"""
        c = os_user_candidates()
        return c[0] if c else ""

    def _norm_name(s):
        import re
        s = (s or "").strip().lower()
        # 只保留字母、数字、汉字，空格和各种符号全部丢掉
        return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", s)

    def _name_score(s):
        """给一个候选名字打分：越像真实姓名分越高。"""
        import re

        s = (s or "").strip()
        if not s:
            return -100

        score = 0

        # 汉字最优先，其次字母
        if re.search(r"[\u4e00-\u9fff]", s):
            score += 50
        elif re.search(r"[A-Za-z]", s):
            score += 20

        # 中间有空格（名 姓）
        if " " in s:
            score += 15

        # 长度
        if len(s) >= 2:
            score += 10
        if len(s) >= 4:
            score += 5
        if len(s) > 20:
            score -= 10

        # 纯数字、系统默认名，减分
        if s.isdigit():
            score -= 60

        low = s.lower()
        for bad in ("admin", "administrator", "user", "test", "default", "guest", "pc"):
            if low == bad:
                score -= 30

        return score

    def best_account_name():
        """在所有候选里挑一个最像真实姓名的。"""
        cands = []

        try:
            v = (os_display_name() or "").strip()
        except Exception:
            v = ""
        if v and v not in cands:
            cands.append(v)

        import os
        for key in ("USERNAME", "USER", "LOGNAME"):
            v = (os.environ.get(key) or "").strip()
            if v and v not in cands:
                cands.append(v)

        if not cands:
            return ""

        best = max(cands, key=_name_score)
        return best

    def same_as_os_user(name):
        """玩家填的名字，是否等于他电脑上最像真名的那个。"""
        a = _norm_name(name)
        if not a:
            return False

        best = best_account_name()
        if not best:
            return False

        return a == _norm_name(best)

    def red_plan_make(count=46):
        """预先算好每个红笑脸的位置、大小、透明度。"""
        import random
        random.seed(2012)

        plan = []
        for i in range(count):
            prog = float(i) / count
            size = int(60 + prog * 320 + random.randint(-30, 90))
            plan.append((
                random.randint(-80, 1280),
                random.randint(-80, 720),
                size / 240.0,
                min(1.0, 0.5 + prog),
            ))
        return plan

    def red_show(i):
        plan = renpy.store.red_plan
        x, y, zoom, alpha = plan[i]
        tr = Transform("emo_xi_red", zoom=zoom, xpos=x, ypos=y, alpha=alpha)
        renpy.show("red_smile_%d" % i, what=tr, tag="red_smile_%d" % i)
        return True

    def demo_or_start():
        """点「开始游戏」时：按住 Shift 就开演示菜单，否则正常开始。"""
        try:
            if shift_down():
                renpy.show_screen("demo_menu")
                return
        except Exception:
            pass
        renpy.jump_out_of_context("start")

    def shift_down():
        """按住 Shift 时为真（用来开演示入口）。"""
        try:
            import pygame_sdl2
            m = pygame_sdl2.key.get_mods()
            return bool(m & (pygame_sdl2.KMOD_LSHIFT | pygame_sdl2.KMOD_RSHIFT))
        except Exception:
            return False

default demo_building = False
default demo_seed = 1
default dm_preview = ""
default dm_time = 0
default dm_unread_count = 0

# ---------- 论坛用户 ----------
default forum_named_users = ["忧郁的刀客塔", "114514", "夜猫子", "老王"]

init 1 python:
    forum_extra_users = [make_user_name(1000 + i * 37) for i in range(8)]
    forum_users = ["忧郁的刀客塔", "114514", "夜猫子", "老王"] + forum_extra_users

# ---------- 论坛状态 ----------
default forum_tab = 0
default forum_target = 1
default forum_replied = False
default forum_story_done = False
default forum_nopost_open = False

# ---------- 私信 ----------
default dm_unread = False
default dm_threads = []
default dm_friends_read = 0

# ---------- 吧的体量 ----------
default forum_followers = 68412
default forum_post_count = 214637

# ---------- 演示节点（每加一天就加一行）----------
define DEMO_NODES = [
    ("第 1 天 · 广场（注册完成）", "demo_e_forum"),
    ("第 1 天 · 私信", "demo_e_chat1"),
    ("第 2 天 · 面包", "demo_e_chat2"),
    ("第 3 天 · 论文与猫", "demo_e_chat3"),
    ("第 4 天 · 广场与私信红点", "demo_e_day4"),
    ("后来 · 新朋友与嫉妒", "demo_e_later"),
    ("后来 · 和 wren 的那晚", "demo_e_jealous"),
    ("半个月后 · 开不了机", "demo_e_later2"),
    ("红光之后 · 找 wren 帮忙", "demo_e_later3"),
    ("回忆 · 高二那年", "demo_e_memory"),
]

# ---------- 凌晨吧的帖子 ----------
default forum_posts = [
    {
        "title": "有没有人也睡不着",
        "target": True,
        "author": forum_users[0],
        "t": 65,
        "body": "凌晨两点，翻来覆去。\n随便发一贴，有人回我就聊聊。",
        "replies": [
            (forum_users[2], "同", 66),
            (forum_users[0], "你也睡不着？", 68),
            (forum_users[2], "习惯了", 70),
        ],
    },
    {
        "title": "旧巷那片到底拆不拆",
        "author": forum_users[3],
        "t": 58,
        "body": "公告贴出来了，下个月动工。\n在那住了二十多年，说拆就拆。\n有没有人一起去看看最后一眼。",
        "replies": [
            (forum_users[4], "早该拆了，脏得很", 59),
            (forum_users[3], "你不懂", 61),
            (forum_users[0], "我也去", 64),
        ],
    },
    {
        "title": "网吧夜班提神有什么办法",
        "author": forum_users[2],
        "t": 47,
        "body": "上到第四个小时就开始困。\n烟抽多了咳嗽，咖啡喝了胃疼。\n有没有别的招。",
        "replies": [
            (forum_users[5], "站着", 48),
            (forum_users[2], "……", 50),
            (forum_users[3], "别干了", 52),
        ],
    },
    {
        "title": "QQ飞车双喷到底怎么按",
        "author": forum_users[1],
        "t": 35,
        "body": "练了一个礼拜还是不出。\n是不是要改键。",
        "replies": [
            (forum_users[6], "方向键加漂移，节奏问题", 36),
            (forum_users[1], "我再试试", 37),
            (forum_users[5], "现在的年轻人还玩这个？", 39),
        ],
    },
    {
        "title": "炫舞cpdd，会跳的来",
        "author": forum_users[7],
        "t": 22,
        "body": "找个cp，一起跳情侣模式。\n技术一般就行，别骂人。",
        "replies": [
            (forum_users[4], "我我我", 23),
            (forum_users[8], "还玩炫舞啊", 24),
            (forum_users[7], "怀旧不行吗", 25),
        ],
    },
    {
        "title": "炫舞还有人跳吗",
        "author": forum_users[8],
        "t": 9,
        "body": "合区之后人少了好多。\n晚上八点上去，广场上只剩三个房间。",
        "replies": [
            (forum_users[0], "我在，就是不太会了", 10),
            (forum_users[8], "慢慢来", 11),
        ],
    },
    {
        "title": "英雄联盟上单求带",
        "author": forum_users[1],
        "t": 1431,
        "body": "刚打到二十级。\n有没有一起上分的，我打上单。",
        "replies": [
            (forum_users[9], "上单先练补刀", 1432),
            (forum_users[1], "补刀是什么", 1433),
            (forum_users[9], "……", 1435),
        ],
    },
    {
        "title": "CF挑战模式求带",
        "author": forum_users[6],
        "t": 1413,
        "body": "野队太难了。\n有固定队的带我一个，什么位置都行。",
        "replies": [
            (forum_users[1], "你枪法怎么样", 1414),
            (forum_users[6], "一般", 1416),
            (forum_users[1], "那算了", 1418),
        ],
    },
    {
        "title": "DNF现在还有人玩吗",
        "author": forum_users[4],
        "t": 1382,
        "body": "退坑两年了，想回来看看。\n听说改得面目全非。",
        "replies": [
            (forum_users[3], "早不是那个游戏了", 1383),
            (forum_users[4], "……", 1385),
        ],
    },
    {
        "title": "梦幻西游藏宝阁被骗了",
        "author": forum_users[3],
        "t": 1360,
        "body": "线下交易，钱打过去人就没了。\n一千二。\n兄弟们记住，别私下转。",
        "replies": [
            (forum_users[2], "报警了吗", 1361),
            (forum_users[3], "报了，说不好查", 1363),
            (forum_users[5], "贪便宜", 1365),
        ],
    },
    {
        "title": "劲舞团还有人玩吗",
        "author": forum_users[10],
        "t": 1331,
        "body": "十几年前的游戏了。\n今天突然想起来，去官网一看还在。",
        "replies": [
            (forum_users[8], "童年回忆", 1332),
        ],
    },
    {
        "title": "出个显示器，九成新",
        "author": forum_users[5],
        "t": 1308,
        "body": "CRT 的，十七寸，还能用。\n五十块，自提。",
        "replies": [
            (forum_users[4], "现在谁还用这个", 1309),
            (forum_users[5], "便宜啊", 1311),
        ],
    },
    {
        "title": "谁还记得4399那些小游戏",
        "author": forum_users[0],
        "t": 1265,
        "body": "今天想起来一个，死活搜不到名字。\n就是一个火柴人在楼顶跑来跑去的。",
        "replies": [
            (forum_users[9], "是那个跑酷的吧", 1266),
            (forum_users[0], "对！", 1268),
        ],
    },
]
default notebook_open = False


init python:
    import random
    import re

    # QQ 邮箱：一串数字 + @qq.com
    QQ_MAIL_RE = re.compile(r"^\d{5,12}@qq\.com$")

    def valid_qq_mail(text):
        """判断是不是一个像样的 QQ 邮箱。"""
        return bool(QQ_MAIL_RE.match((text or "").strip().lower()))

    # 去掉了容易看错的 0 O 1 I L
    CAPTCHA_CHARS = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"

    def new_code():
        """生成 4 位验证码。"""
        return "".join(random.choice(CAPTCHA_CHARS) for _ in range(4))

    def refresh_code():
        """换一个验证码，并清空输入框和错误提示。"""
        renpy.store.reg_code = new_code()
        renpy.store.reg_input = ""
        renpy.store.reg_error = ""
        return True

    def bump_var(name, delta, lo, hi):
        """把 store 里的整数变量加减，并夹在范围内。返回 True 刷新界面。"""
        value = getattr(renpy.store, name) + delta
        setattr(renpy.store, name, max(lo, min(hi, value)))
        return True

    def fmt_date(year, month, day):
        return "%d 年 %d 月 %d 日" % (year, month, day)

    def wren_id():
        """wren 的贴吧昵称 = wren_ + 玩家生日的月日（四位）"""
        try:
            return "wren_%02d%02d" % (renpy.store.reg_month, renpy.store.reg_day)
        except Exception:
            return "wren_0000"

    def unlock(keyword, clue=""):
        """解锁一条记事簿条目：关键词 + 一条线索。重复解锁不会报错。"""
        for _k, _c in renpy.store.notebook:
            if _k == keyword:
                return True

        renpy.store.notebook.append((keyword, clue))

        # 六条都集齐了，自己会冒出一条推论
        if len(renpy.store.notebook) >= 6:
            has = any(k == "他在说他自己" for k, _c in renpy.store.notebook)
            if not has:
                renpy.store.notebook.append(
                    ("他在说他自己", "他说的每一件事，我都经历过。")
                )
        return True

    # ---------- 随机昵称 ----------
    # 格式：形容词 + 的 + 名词 + 四位数字，例如「潇洒的曲奇4566」
    NICK_ADJ = [
        "潇洒", "自信", "孤独", "沉默", "温柔", "迟钝", "迷路", "认真",
        "早睡", "会飞", "透明", "过期", "匿名", "失眠", "擅长", "不太",
        "廉价", "二手", "低温", "偶尔", "其实", "假装", "未命名", "很困",
    ]

    NICK_NOUN = [
        "曲奇", "羽毛球", "路灯", "泡面", "键盘", "风扇", "塑料袋", "硬币",
        "影子", "野猫", "雨伞", "插座", "耳机", "烟灰", "公交车", "抽屉",
        "旧报纸", "台灯", "楼梯", "信号", "网线", "水杯", "拖鞋", "枕头",
    ]

    def random_nick():
        """生成一个随机昵称，例如「潇洒的曲奇4566」。"""
        return "%s的%s%04d" % (
            random.choice(NICK_ADJ),
            random.choice(NICK_NOUN),
            random.randint(0, 9999),
        )

    # ---------- 贴吧头像 ----------
    AVATARS = [
        "images/av_cat.png",
        "images/av_moon.png",
        "images/av_skull.png",
        "images/av_star.png",
        "images/av_cup.png",
        "images/av_eye.png",
        "images/av_key.png",
        "images/av_bird.png",
        "images/av_cloud.png",
        "images/av_bolt.png",
    ]

    # 指定用户的头像（下标对应 AVATARS）
    FIXED_AVATAR = {
        "忧郁的刀客塔": 2,
        "114514": 3,
        "夜猫子": 1,
        "老王": 4,
    }

    def _h(s):
        return sum((i + 7) * ord(c) for i, c in enumerate(s))

    # 主角在所有地方统一用这张黑色剪影（聊天页那个）
    PLAYER_AVATAR = "images/avatar_me.png"

    def avatar_of(name):
        """同一个人永远拿到同一个头像；主角永远是他自己那张。"""
        if name == renpy.store.player_nick:
            return PLAYER_AVATAR
        if name in FIXED_AVATAR:
            return AVATARS[FIXED_AVATAR[name]]
        return AVATARS[_h(name) % len(AVATARS)]

    def make_user_name(seed):
        """按既定规则生成一个稳定的用户名。"""
        r = random.Random(seed)
        return "%s的%s%04d" % (
            r.choice(NICK_ADJ),
            r.choice(NICK_NOUN),
            r.randint(0, 9999),
        )

    def set_random_nick():
        """随机按钮调用的函数。"""
        renpy.store.reg_nick = random_nick()
        renpy.store.reg_error = ""
        return True

# ---------- 私信 ----------
default chat_log = []
default chat_typing = False
default chat_skip_type = False
default chat_partner = "wren_0000"

init python:
    def chat_reset():
        renpy.store.chat_log = []
        renpy.store.chat_typing = False
        return True

    def chat_push(who, text):
        renpy.store.chat_log.append({"who": who, "text": text})
        return True

# ---------- 输入框 ----------
default chat_draft = ""
default chat_typing_me = False
default chat_type_left = ""
default emoji_open = False

init python:
    # 喜 怒 忧 思 悲 恐 惊
    EMOJI = [
        "images/emo_xi.png",
        "images/emo_nu.png",
        "images/emo_you.png",
        "images/emo_si.png",
        "images/emo_bei.png",
        "images/emo_kong.png",
        "images/emo_jing.png",
    ]

# ---------- 输入框状态 ----------
default chat_options = []
default chat_pick = None
default chat_emoji = ""

init python:
    def pick_emoji(path):
        # 面板里显示黑色线条，插入消息时换成白色版本
        # （玩家的气泡是深色，黑线会看不见）
        white = path.replace(".png", "_w.png")
        tag = "{image=" + white + "}"
        renpy.store.chat_emoji = "" if renpy.store.chat_emoji == tag else tag
        return True
