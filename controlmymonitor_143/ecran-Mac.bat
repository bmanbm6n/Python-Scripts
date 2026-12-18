@echo off
rem Bascule l'ecran Dell U2415 sur le Mac (entree HDMI 2 = code 18)
rem Codes : 15 = DisplayPort, 16 = mini-DP, 17 = HDMI 1, 18 = HDMI 2
rem A placer dans le meme dossier que ControlMyMonitor.exe (C:\Outils\controlmymonitor_143)
cd /d "%~dp0"
ControlMyMonitor.exe /SetValue "CFV9N93Q14ML" 60 18
if errorlevel 1 (
  timeout /t 2 >nul
  ControlMyMonitor.exe /SetValue "CFV9N93Q14ML" 60 18
)
