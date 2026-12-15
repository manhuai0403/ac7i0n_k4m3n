param(
    [string]$Out = "tmp/preview.png",
    [int]$Wait = 9,
    [switch]$KeepRunning,
    [switch]$Fit
)

# 只截图，不动窗口。加 -Fit 才会把窗口移到左上角并缩到 1280x720。

$ErrorActionPreference = "SilentlyContinue"
$proj = (Split-Path -Parent $PSScriptRoot)
$exe = "D:\Users\renpy\renpy-8.5.3-sdk\renpy.exe"

if (-not $KeepRunning) {
    Get-Process renpy | Stop-Process -Force
    Start-Sleep -Milliseconds 700
    Start-Process -FilePath $exe -ArgumentList "`"$proj`"" -WorkingDirectory $proj
    Start-Sleep -Seconds $Wait
}

Add-Type -AssemblyName System.Drawing
Add-Type -AssemblyName System.Windows.Forms
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class ShotApi {
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int c);
  [DllImport("user32.dll")] public static extern bool MoveWindow(IntPtr h, int x, int y, int w, int ht, bool r);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr a, int x, int y, int cx, int cy, uint f);
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, IntPtr r);
}
"@

[void][ShotApi]::SetProcessDPIAware()

$p = Get-Process renpy | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $p) {
    Write-Output "ERROR: no renpy window"
    exit 1
}

$h = $p.MainWindowHandle
[void][ShotApi]::ShowWindow($h, 9)

if ($Fit) {
    [void][ShotApi]::MoveWindow($h, 0, 0, 1280, 720, $true)
}

[void][ShotApi]::SetWindowPos($h, (New-Object System.IntPtr -1), 0, 0, 0, 0, 0x0001 -bor 0x0002)
Start-Sleep -Seconds 2

$buf = [System.Runtime.InteropServices.Marshal]::AllocHGlobal(16)
[void][ShotApi]::GetWindowRect($h, $buf)
$left = [System.Runtime.InteropServices.Marshal]::ReadInt32($buf, 0)
$top = [System.Runtime.InteropServices.Marshal]::ReadInt32($buf, 4)
$right = [System.Runtime.InteropServices.Marshal]::ReadInt32($buf, 8)
$bottom = [System.Runtime.InteropServices.Marshal]::ReadInt32($buf, 12)
[System.Runtime.InteropServices.Marshal]::FreeHGlobal($buf)

Write-Output "rect: $left,$top -> $right,$bottom"

if ($right -le $left -or $bottom -le $top) {
    Write-Output "ERROR: bad rect (window minimized?)"
    exit 1
}

$screen = [System.Windows.Forms.Screen]::PrimaryScreen.Bounds
$cl = [Math]::Max($left, $screen.Left)
$ct = [Math]::Max($top, $screen.Top)
$cr = [Math]::Min($right, $screen.Right)
$cb = [Math]::Min($bottom, $screen.Bottom)

$w = $cr - $cl
$ht = $cb - $ct
if ($w -le 0 -or $ht -le 0) {
    Write-Output "ERROR: window off screen"
    exit 1
}

$bmp = New-Object System.Drawing.Bitmap $w, $ht
$g = [System.Drawing.Graphics]::FromImage($bmp)
$g.CopyFromScreen($cl, $ct, 0, 0, (New-Object System.Drawing.Size $w, $ht))
$path = Join-Path $proj $Out
New-Item -ItemType Directory -Force (Split-Path $path) | Out-Null
$bmp.Save($path, [System.Drawing.Imaging.ImageFormat]::Png)
$g.Dispose()
$bmp.Dispose()

[void][ShotApi]::SetWindowPos($h, (New-Object System.IntPtr -2), 0, 0, 0, 0, 0x0001 -bor 0x0002)

Write-Output "saved $path (${w}x${ht})"

