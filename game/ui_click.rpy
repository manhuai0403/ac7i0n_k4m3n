# ============================================================
# ui_click.rpy —— 按钮点击音
#
# 挂在最底层的 default 样式上，所有按钮 / 滑块都会继承。
# 文件最后加载（u 开头），不会被 screens.rpy 覆盖。
# ============================================================

style default:
    activate_sound "audio/click.mp3"

style button:
    activate_sound "audio/click.mp3"

style textbutton:
    activate_sound "audio/click.mp3"

style imagebutton:
    activate_sound "audio/click.mp3"

style bar:
    activate_sound "audio/click.mp3"
