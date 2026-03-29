@echo off
cd /d "%~dp0"
set PATH=%PATH%;%LOCALAPPDATA%\Microsoft\WinGet\Links
call venv\Scripts\activate.bat
python run.py --execution-provider cuda
pause
