@echo off
timeout /t 1 /nobreak > nul
schtasks /create /tn "MyCatAppRestart" /tr "\"%~dp0python_init.exe\"" /sc once /st 00:00 /f > nul
schtasks /run /tn "MyCatAppRestart" > nul
timeout /t 2 /nobreak > nul
schtasks /delete /tn "MyCatAppRestart" /f > nul
exit
