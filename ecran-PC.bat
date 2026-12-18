@echo off
cd /d "%~dp0"
ControlMyMonitor.exe /SetValue "CFV9N93Q14ML" 60 17
if errorlevel 1 (
  timeout /t 2 >nul
  ControlMyMonitor.exe /SetValue "CFV9N93Q14ML" 60 17
)