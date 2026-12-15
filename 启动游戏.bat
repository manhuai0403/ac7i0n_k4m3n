@echo off
chcp 65001 >nul
title 你还在线吗

set RENPY="D:\Users\renpy\renpy-8.5.3-sdk\renpy.exe"
set "PROJECT=%~dp0."

if not exist %RENPY% (
    echo.
    echo 找不到 Ren'Py：%RENPY%
    pause
    exit /b
)

start "" %RENPY% %PROJECT%
