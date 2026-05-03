@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Git Pull - 拉取最新代码
echo ========================================
echo.

set "REPO_PATH="
set /p "REPO_PATH=请输入Git仓库路径（回车使用当前目录）："

if not defined REPO_PATH (
    set "REPO_PATH=%cd%"
)

echo 目标路径: !REPO_PATH!
echo.

cd /d "!REPO_PATH!" 2>nul
if errorlevel 1 (
    echo 错误: 路径不存在 - !REPO_PATH!
    pause
    exit /b 1
)

if not exist ".git" (
    echo 错误: 当前目录不是Git仓库
    echo 请确保路径正确或先初始化git仓库
    pause
    exit /b 1
)

echo 正在拉取最新代码...
echo ----------------------------------------
git pull
echo ----------------------------------------

if errorlevel 1 (
    echo.
    echo 警告: git pull 执行失败
) else (
    echo.
    echo 成功拉取最新代码
)

echo.
echo ========================================
echo 操作完成
echo ========================================
pause
