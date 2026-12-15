# ============================================================
# fx_glitch.rpy —— 「跳出游戏的故障弹窗」
#
# 外部程序：game/fx_glitch.ps1
#
# 原理：
#   剧情走到这里，游戏把 fx_glitch.ps1 读出来、释放到系统临时目录，
#   用 Windows 自带的 PowerShell 启动它。
#   弹窗是一个独立的进程，不属于游戏窗口，所以能盖在游戏上面、出现在
#   任务栏之外，也不受游戏画面影响。
#   它自己 10 秒后退出，游戏这边等到它真的退出再继续。
#
# 之所以要"释放到临时目录"，是因为打包成 exe 后 game 目录会被打进
# archive.rpa，PowerShell 没法直接执行归档里的文件。
#
# 想临时关掉这个效果（录屏、或者杀软拦截的时候）：
#   把 GLITCH_ENABLED 改成 False，会退回原来的游戏内红屏。
# ============================================================

init python:

    import os
    import sys
    import tempfile
    import time
    import subprocess

    # ---- 开关 ----
    GLITCH_ENABLED = True     # False = 不弹窗，走游戏内红屏
    GLITCH_SECONDS = 10       # 弹窗停留秒数
    GLITCH_TIMEOUT = 25       # 兜底时限（目前没用到，留着备查）

    def _glitch_extract_script():
        """把 fx_glitch.ps1 释放到临时目录，返回路径；失败返回 None。"""
        try:
            data = renpy.open_file("fx_glitch.ps1").read()
        except Exception as e:
            renpy.log("[glitch] 读取 fx_glitch.ps1 失败: %r" % (e,))
            return None

        if not data:
            renpy.log("[glitch] fx_glitch.ps1 是空的")
            return None

        if isinstance(data, str):
            data = data.encode("utf-8")

        path = os.path.join(tempfile.gettempdir(), "__yl_glitch.ps1")

        try:
            with open(path, "wb") as f:
                f.write(data)
        except Exception as e:
            renpy.log("[glitch] 写临时文件失败: %r" % (e,))
            return None

        return path

    def _glitch_powershell():
        """找到 Windows PowerShell（不能在 .NET Core 上跑 WinForms 的那套里找）。"""
        root = os.environ.get("SystemRoot", r"C:\Windows")
        exe = os.path.join(root, "System32", "WindowsPowerShell", "v1.0", "powershell.exe")
        if os.path.exists(exe):
            return exe
        return "powershell.exe"

    def launch_glitch_popup(seconds=None):
        """
        启动故障弹窗。成功返回 True，失败返回 False。
        进程句柄挂在 sys 上，不进 store，免得污染存档。
        """
        if not GLITCH_ENABLED:
            return False

        script = _glitch_extract_script()
        if script is None:
            return False

        if seconds is None:
            seconds = GLITCH_SECONDS

        args = [
            _glitch_powershell(),
            "-NoProfile",
            "-ExecutionPolicy", "Bypass",
            "-WindowStyle", "Hidden",
            "-STA",
            "-File", script,
            "-Seconds", str(int(seconds)),
        ]

        log_path = os.path.join(tempfile.gettempdir(), "__yl_glitch_err.txt")
        log_fh = None
        try:
            log_fh = open(log_path, "wb")
        except Exception:
            log_fh = None

        try:
            creationflags = 0x08000000   # CREATE_NO_WINDOW，别闪黑框
            proc = subprocess.Popen(args, creationflags=creationflags,
                                    stdout=log_fh, stderr=log_fh)
        except Exception as e:
            renpy.log("[glitch] 启动 PowerShell 失败: %r" % (e,))
            try:
                with open(log_path, "ab") as f:
                    f.write(("Popen EXC: %r\nARGS: %r\n" % (e, args)).encode("utf-8", "replace"))
            except Exception:
                pass
            if log_fh:
                log_fh.close()
            return False

        sys._yl_glitch_proc = proc
        renpy.log("[glitch] 弹窗已启动 pid=%s" % (proc.pid,))
        return True

    def glitch_alive():
        """弹窗进程是否还在跑。"""
        proc = getattr(sys, "_yl_glitch_proc", None)
        if proc is None:
            return False
        try:
            return proc.poll() is None
        except Exception:
            return False


label glitch_popup:

    $ _glitch_ok = launch_glitch_popup()

    if not _glitch_ok:
        call red_flood
        return

    # 游戏这边同时黑屏 + 蜂鸣，一个是为了衔接，一个是别让玩家在窗口缝里看见贴吧
    scene black
    with Dissolve(0.12)

    play buzz "audio/buzz.ogg" loop
    $ renpy.music.set_volume(0.45, channel="buzz")

    # 先给 1.5 秒让窗口起来；如果脚本没起来，就别让玩家干等
    $ renpy.pause(1.5, hard=True)

    if glitch_alive():
        $ renpy.pause(float(GLITCH_SECONDS) - 0.8, hard=True)

    # 弹窗没了，留一点黑和余音再往下走
    $ renpy.pause(0.8, hard=True)

    stop buzz fadeout 0.8

    $ renpy.pause(0.3)

    return
