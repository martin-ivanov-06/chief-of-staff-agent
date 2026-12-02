@echo off
rem Runs the daily brief and logs the output. Used by Windows Task Scheduler.
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist data mkdir data
echo ===== %date% %time% ===== >> data\brief-log.txt
".venv\Scripts\python.exe" main.py brief >> data\brief-log.txt 2>&1
