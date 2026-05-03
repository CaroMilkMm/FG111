@echo off
setlocal enabledelayedexpansion

echo ========================================
echo Git 一键上传 - D:\作品\ai
echo ========================================
echo.

cd /d "D:\作品\ai" 2>nul
if errorlevel 1 (
    echo 错误: 找不到目录 - D:\作品\ai
    pause
    exit /b 1
)

echo 当前目录: %cd%
echo.

REM 检查是否已初始化git
if not exist ".git" (
    echo [1/6] 初始化Git仓库...
    git init
    echo.
)

echo [2/6] 检查状态...
git status
echo.

echo [3/6] 添加所有文件...
git add .
echo.

echo [4/6] 请输入提交信息（直接回车使用默认信息）
set /p "COMMIT_MSG=提交信息: "

if "!COMMIT_MSG!"=="" (
    set "COMMIT_MSG=更新文件"
)

echo.
echo [5/6] 提交到本地仓库...
git commit -m "!COMMIT_MSG!"
if errorlevel 1 (
    echo.
    echo 没有文件变更或提交失败
    pause
    exit /b 1
)

echo.
echo [6/6] 上传到远程仓库...
echo.
git remote -v >nul 2>&1
if errorlevel 1 (
    echo 未找到远程仓库地址
    echo.
    echo 请先添加远程仓库地址：
    echo   git remote add origin https://github.com/你的用户名/你的仓库名.git
    echo.
    echo 或者修改脚本中的远程仓库地址
    pause
    exit /b 1
)

echo 正在推送...
git push -u origin main

if errorlevel 1 (
    echo.
    echo 推送失败
    echo 可能需要先拉取更新: git pull origin main --allow-unrelated-histories
    pause
    exit /b 1
)

echo.
echo ========================================
echo 上传成功！
echo ========================================
pause
