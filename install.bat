@echo off
chcp 65001 > nul

set "TARGET_DIR=C:\MyCatApp"
if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%"

set "REPO_URL=https://github.com/사용자명/저장소명.git"

git clone "%REPO_URL%" "%TARGET_DIR%"

cd /d "%TARGET_DIR%"
start /min "" "run.bat"
pause