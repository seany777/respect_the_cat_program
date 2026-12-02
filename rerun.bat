@echo off
set _MEIPASS=
set _MEIPASS2=
timeout /t 5 /nobreak > nul
cd /d "C:\MyCatApp"
start "" "%~dp0python_init.exe"
exit