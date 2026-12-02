@echo off
schtasks /create /tn "MyCatAppRestart" /tr "\"%~dp0python_init.exe\"" /sc once /st 00:00 /f > nul
schtasks /run /tn "MyCatAppRestart" > nul
schtasks /delete /tn "MyCatAppRestart" /f > nul
exit
