# ============================================================
# fx_glitch.ps1 —— 《你还在线吗》跳出游戏的故障弹窗
#
# 由 fx_glitch.rpy 在剧情点调用，不依赖任何第三方组件。
# 行为：无边框置顶窗口盖住游戏，红字铺满，拦截关闭，到时间自动消失。
#
# 内容：重力系抱怨句 + 火星文 + 乱码 + 多语言「我爱你」
#       夹杂这些句子的 HTML 实体 / Unicode 转义 / UTF-8 十六进制
#
# 想调效果就改下面这几个常量：
#   -Seconds      停留秒数（游戏侧也会传，命令行优先）
#   $SCREEN_RATIO 窗口占屏幕的比例
#   $FONT_SIZE    字号（像素）
#   $GRAV         抱怨句子池
#   $LOVE         多语言我爱你池
# ============================================================

param(
    [int]$Seconds = 10
)

$ErrorActionPreference = 'Stop'

# 先加载 .NET 组件，下面的颜色常量依赖 System.Drawing
try {
    Add-Type -AssemblyName System.Windows.Forms
    Add-Type -AssemblyName System.Drawing
}
catch {
    exit 1
}

# ---------------- 可调参数 ----------------
$SCREEN_RATIO = 0.66      # 窗口占工作区宽高的比例
$FONT_SIZE    = 15        # 字号，单位是像素（不随系统缩放变化）
$CHAR_W       = 9         # 单个半角字符的估算宽度（像素）
$LINE_H       = 18        # 单行高度（像素）
$REFRESH_MS   = 120       # 刷新间隔（毫秒）
$JITTER       = 2         # 抖动幅度（像素，0 = 不抖）

$REDS = @(
    [System.Drawing.Color]::FromArgb(198, 26, 26),
    [System.Drawing.Color]::FromArgb(246, 52, 52),
    [System.Drawing.Color]::FromArgb(138, 14, 14),
    [System.Drawing.Color]::FromArgb(222, 36, 36)
)

$BG = [System.Drawing.Color]::FromArgb(7, 6, 8)

# ---------------- 内容池 ----------------

# 重力系抱怨句（核心几句高频复用）
$GRAV = @(
    '你为什么离开我？',
    '对你来说我重要吗？',
    '你只是可怜我吗？',
    '你对我的关注只是施舍吗？',
    '你为什么离开我？',
    '对你来说我重要吗？',
    '你只是可怜我吗？',
    '你对我的关注只是施舍吗？',
    '你为什么不回我？',
    '你是不是不要我了？',
    '我是不是很烦？',
    '你是不是在骗我？',
    '你从来都没有在意过我吧？',
    '我对你来说到底算什么？',
    '你会不会走？',
    '你是不是也觉得我很恶心？',
    '你为什么不对我一个人好？',
    '你在跟别人说话吗？',
    '我是不是做错了什么？',
    '你是不是很讨厌我？',
    '你会不会也这样对别人？',
    '你是不是从来没喜欢过我？',
    '我在你眼里算什么？',
    '你会记得我吗？',
    '你为什么不肯看我？',
    '你是不是想丢下我？',
    '我是不是不重要？',
    '你能不能只看我？',
    '你为什么要骗我？',
    '为什么只有我不行？'
)

# 多语言「我爱你」
$LOVE = @(
    '我爱你',
    '我愛你',
    '愛してる',
    '好きだよ',
    '大好き',
    'I love you',
    'I LOVE YOU',
    'Je t''aime',
    'Je t''aime à la folie',
    'Ich liebe dich',
    'Te quiero',
    'Ti amo',
    '사랑해',
    'Я тебя люблю',
    'eu te amo',
    'Ti voglio bene'
)

# 火星文替换表（简体字 → 千禧年非主流常用变体）
$HUOXING = @{
    '你' = @('沵', '祢', '伱', '妳')
    '我' = @('涐', '莪', '俄')
    '的' = @('旳', '滴', 'の')
    '是' = @('湜', '系', '昰')
    '不' = @('吥', '鈈', '卜')
    '爱' = @('愛', '噯')
    '为' = @('為', 'ゐ', '溈')
    '什' = @('甚', '什')
    '么' = @('麽', '庅', '嚒')
    '吗' = @('嗎', '嚒', '庅')
    '离' = @('離', '蓠', '离')
    '开' = @('閞', '開', '剀')
    '对' = @('対', '對', '队')
    '来' = @('來', '徕', '莱')
    '说' = @('說', '説', '涗')
    '会' = @('繪', '會', '徻')
    '这' = @('這', '適', '着')
    '要' = @('偠', '葽', '婹')
    '很' = @('狠', '佷', '哏')
    '心' = @('吢', '杺', '鈊')
    '恨' = @('詪', '恨', '痕')
    '想' = @('想', '缃')
    '看' = @('睝', '看', '瞰')
    '重' = @('重', '緟')
    '可' = @('岢', '可')
    '怜' = @('憐', '怜', '嗹')
    '注' = @('註', '注')
    '意' = @('意', '噫')
    '施' = @('施', '葹')
    '舍' = @('捨', '舍')
    '没' = @('沒', '莈', '庅')
    '在' = @('茬', '在', '洅')
    '过' = @('過', '濄', '过')
    '骗' = @('騙', '騗', '骗')
    '烦' = @('煩', '烦', '燔')
    '恶' = @('惡', '噁', '恶')
    '别' = @('別', '莂', '别')
    '人' = @('亾', '人', '朲')
    '走' = @('走', '趉')
    '丢' = @('丟', '丢', '銩')
    '下' = @('丅', '下', '芐')
    '记' = @('記', '记', '汜')
    '得' = @('得', '嘚')
    '肯' = @('肯', '肻')
    '只' = @('呮', '只', '祉')
    '能' = @('能', '苝')
    '觉' = @('覺', '觉', '漤')
    '做' = @('做', '莋')
    '错' = @('錯', '措', '错')
    '讨' = @('討', '讨')
    '厌' = @('厭', '厌', '餍')
    '样' = @('樣', '样', '様')
    '从' = @('從', '丛', '従')
    '然' = @('然', '燃')
    '算' = @('算', '祘')
    '眼' = @('眼', '錕')
    '里' = @('裡', '里', '裏')
    '回' = @('回', '徊')
    '都' = @('都', '嘟')
    '也' = @('也', '嘢')
    '个' = @('個', '个', '箇')
    '好' = @('好', '恏')
}

# 装饰符号（非主流专用）
$DECO = @('★', '☆', '·', '丶', '゛', '〆', '﹏', '灬', '彡', 'メ', '⊕', '╰', '╮', '〃', '°', '丶', '﹌', '×', '⌒')

# 符号乱码池
$SYM = '0123456789ABCDEF#%&*+-/<=>?@[]^_{|}~:;.,!'

# GBK 解码失败的经典残留
$CJK = '锟斤拷烫屯'

# ---------------- 初始化 ----------------
$script:rand    = New-Object System.Random
$script:canClose = $false
$script:frames  = 0

$wa = [System.Windows.Forms.Screen]::PrimaryScreen.WorkingArea

$w = [int]($wa.Width * $SCREEN_RATIO)
$h = [int]($wa.Height * $SCREEN_RATIO)
if ($w -lt 560) { $w = 560 }
if ($h -lt 360) { $h = 360 }

$script:cols = [int](($w - 26) / $CHAR_W)
$script:rows = [int](($h - 26) / $LINE_H)
if ($script:cols -lt 40) { $script:cols = 40 }
if ($script:rows -lt 12) { $script:rows = 12 }

$script:cx = 0
$script:cy = 0

# ---------------- 文本工具 ----------------

function Get-DisplayWidth {
    param([string]$Text)
    $n = 0
    foreach ($ch in $Text.ToCharArray()) {
        if ([int]$ch -gt 255) { $n += 2 } else { $n += 1 }
    }
    return $n
}

# 简体 → 火星文；每个可替换字有一定概率被换掉，保留可读性
function Convert-ToHuoxing {
    param([string]$Text)

    $sb = New-Object System.Text.StringBuilder
    foreach ($ch in $Text.ToCharArray()) {
        $k = [string]$ch
        if ($script:HUOXING.ContainsKey($k) -and $script:rand.Next(100) -lt 58) {
            $opts = $script:HUOXING[$k]
            [void]$sb.Append($opts[$script:rand.Next($opts.Length)])
        }
        else {
            [void]$sb.Append($ch)
        }
    }
    return $sb.ToString()
}

# 前后挂装饰符号
function Add-Decor {
    param([string]$Text)
    if ($script:rand.Next(100) -lt 55) {
        $d = $script:DECO[$script:rand.Next($script:DECO.Length)]
        $Text = $d + $Text
    }
    if ($script:rand.Next(100) -lt 35) {
        $d = $script:DECO[$script:rand.Next($script:DECO.Length)]
        $Text = $Text + $d
    }
    return $Text
}

# 汉字转 HTML 数字实体：&#20320;&#20026;
function Convert-ToEntity {
    param([string]$Text)
    $sb = New-Object System.Text.StringBuilder
    foreach ($ch in $Text.ToCharArray()) {
        if ([int]$ch -gt 127) {
            [void]$sb.Append('&#' + [int]$ch + ';')
        }
        else {
            [void]$sb.Append($ch)
        }
    }
    return $sb.ToString()
}

# 汉字转 Unicode 转义：\u4f60\u4e3a
function Convert-ToUnicodeEscape {
    param([string]$Text)
    $sb = New-Object System.Text.StringBuilder
    foreach ($ch in $Text.ToCharArray()) {
        if ([int]$ch -gt 127) {
            [void]$sb.Append('\u' + ('{0:x4}' -f ([int]$ch)))
        }
        else {
            [void]$sb.Append($ch)
        }
    }
    return $sb.ToString()
}

# 整句转 UTF-8 十六进制字节流
function Convert-ToUtf8Hex {
    param([string]$Text)
    $bytes = [System.Text.Encoding]::UTF8.GetBytes($Text)
    $parts = @()
    foreach ($b in $bytes) {
        $parts += ('{0:X2}' -f $b)
    }
    return ($parts -join ' ')
}

# 随机一段符号乱码
function New-SymbolBlob {
    param([int]$Len)
    $sb = New-Object System.Text.StringBuilder
    for ($i = 0; $i -lt $Len; $i++) {
        if ($script:rand.Next(100) -lt 7) {
            [void]$sb.Append($script:CJK[$script:rand.Next($script:CJK.Length)])
        }
        else {
            [void]$sb.Append($script:SYM[$script:rand.Next($script:SYM.Length)])
        }
    }
    return $sb.ToString()
}

# 恨恨恨恨恨
function New-HateRun {
    $n = $script:rand.Next(4, 15)
    if ($script:rand.Next(100) -lt 25) {
        return ('詪' * $n)
    }
    return ('恨' * $n)
}

# ---------------- 行生成 ----------------

function New-GarbageLine {
    param([int]$Cols)

    $kind = $script:rand.Next(100)

    # 整行编码：能看出是这句话，但只能靠解码读
    if ($kind -lt 9) {
        $s = $GRAV[$script:rand.Next($GRAV.Length)]
        return (Convert-ToEntity $s)
    }
    if ($kind -lt 15) {
        $s = $GRAV[$script:rand.Next($GRAV.Length)]
        return (Convert-ToUnicodeEscape $s)
    }
    if ($kind -lt 19) {
        $s = $GRAV[$script:rand.Next($GRAV.Length)]
        return (Convert-ToUtf8Hex $s)
    }

    $sb = New-Object System.Text.StringBuilder
    $width = 0

    while ($width -lt $Cols) {

        $r = $script:rand.Next(100)

        if ($r -lt 40) {
            # 抱怨句：火星文 / 原句 混着来
            $s = $GRAV[$script:rand.Next($GRAV.Length)]
            if ($script:rand.Next(100) -lt 62) {
                $s = Convert-ToHuoxing $s
            }
            $s = Add-Decor $s
            [void]$sb.Append($s)
            $width += (Get-DisplayWidth $s)
        }
        elseif ($r -lt 54) {
            # 多语言我爱你
            $s = $LOVE[$script:rand.Next($LOVE.Length)]
            if ($script:rand.Next(100) -lt 40) {
                $s = Add-Decor $s
            }
            [void]$sb.Append($s)
            $width += (Get-DisplayWidth $s)
        }
        elseif ($r -lt 66) {
            # 恨
            $s = New-HateRun
            [void]$sb.Append($s)
            $width += (Get-DisplayWidth $s)
        }
        elseif ($r -lt 90) {
            # 纯乱码
            $len = $script:rand.Next(6, 22)
            $s = New-SymbolBlob $len
            [void]$sb.Append($s)
            $width += (Get-DisplayWidth $s)
        }
        else {
            # 空白
            $len = $script:rand.Next(2, 9)
            $s = ' ' * $len
            [void]$sb.Append($s)
            $width += $len
        }

        # 片段之间加分隔，避免糊在一起
        if ($script:rand.Next(100) -lt 55) {
            $sep = ' '
            if ($script:rand.Next(100) -lt 30) {
                $sep = $script:DECO[$script:rand.Next($script:DECO.Length)]
            }
            [void]$sb.Append($sep)
            $width += (Get-DisplayWidth $sep)
        }
    }

    return $sb.ToString()
}

# 预填满整屏
$script:lines = @()
for ($i = 0; $i -lt $script:rows; $i++) {
    $script:lines += (New-GarbageLine -Cols $script:cols)
}

# ---------------- 窗口 ----------------
$script:form = New-Object System.Windows.Forms.Form
$script:form.Text = 'system'
$script:form.FormBorderStyle = [System.Windows.Forms.FormBorderStyle]::None
$script:form.StartPosition = [System.Windows.Forms.FormStartPosition]::CenterScreen
$script:form.Size = New-Object System.Drawing.Size($w, $h)
$script:form.BackColor = $BG
$script:form.TopMost = $true
$script:form.ShowInTaskbar = $false
$script:form.ControlBox = $false
$script:form.MaximizeBox = $false
$script:form.MinimizeBox = $false
$script:form.AutoScaleMode = [System.Windows.Forms.AutoScaleMode]::None

$script:label = New-Object System.Windows.Forms.Label
$script:label.Dock = [System.Windows.Forms.DockStyle]::Fill
$script:label.BackColor = $BG
$script:label.ForeColor = $REDS[0]
$script:label.Font = New-Object System.Drawing.Font('Consolas', [float]$FONT_SIZE, [System.Drawing.FontStyle]::Bold, [System.Drawing.GraphicsUnit]::Pixel)
$script:label.TextAlign = [System.Drawing.ContentAlignment]::TopLeft
$script:label.Padding = New-Object System.Windows.Forms.Padding(12)
$script:label.UseMnemonic = $false
$script:label.Text = [string]::Join("`n", [string[]]$script:lines)
$script:form.Controls.Add($script:label)

# 拦关闭：Alt+F4 会走到这里，直接取消
$script:form.Add_FormClosing({
    param($s, $e)
    if (-not $script:canClose) {
        $e.Cancel = $true
    }
})

# ---------------- 计时与刷新 ----------------
$script:sw = [System.Diagnostics.Stopwatch]::StartNew()

$script:timer = New-Object System.Windows.Forms.Timer
$script:timer.Interval = $REFRESH_MS

$script:timer.Add_Tick({
    $script:frames++

    # 每隔约 2 秒来一次全黑闪断
    if ($script:frames % 17 -eq 0) {
        $script:label.Text = ''
        $script:label.ForeColor = $BG
        return
    }

    # 每帧重画一部分行，其余保留，看起来像缓慢滚动的乱码
    $rebuild = [int]($script:rows * 0.38)
    for ($k = 0; $k -lt $rebuild; $k++) {
        $idx = $script:rand.Next($script:rows)
        $script:lines[$idx] = New-GarbageLine -Cols $script:cols
    }

    $script:label.Text = [string]::Join("`n", [string[]]$script:lines)
    $script:label.ForeColor = $REDS[$script:rand.Next($REDS.Length)]

    # 轻微抖动
    if ($JITTER -gt 0 -and ($script:frames % 4) -eq 0) {
        $dx = $script:rand.Next(-$JITTER, ($JITTER + 1))
        $dy = $script:rand.Next(-$JITTER, ($JITTER + 1))
        $script:form.Location = New-Object System.Drawing.Point(($script:cx + $dx), ($script:cy + $dy))
    }

    # 时间到，放行关闭
    if ($script:sw.Elapsed.TotalSeconds -ge $Seconds) {
        $script:timer.Stop()
        $script:canClose = $true
        $script:form.Close()
    }
})

$script:form.Add_Shown({
    # 居中交给系统算，这里把实际位置记下来当抖动的基准
    $script:cx = $script:form.Location.X
    $script:cy = $script:form.Location.Y
    $script:form.Activate()
    $script:timer.Start()
})

# ---------------- 跑 ----------------
try {
    [System.Windows.Forms.Application]::Run($script:form)
}
catch {
    exit 1
}
finally {
    if ($script:timer) { $script:timer.Stop() }
}

exit 0
