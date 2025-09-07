@echo off
REM Windows batch script to run Excel merger
REM Schedule this in Windows Task Scheduler to run daily at 4:00 PM
REM The scheduling is done in Task Scheduler, not in this file

REM Change to the script directory
cd /d "C:\Users\kckri\Desktop\Merge_Files"

REM Run the daily merge script (processes today's date automatically)
python mergeDailyFiles.py

REM Log the execution with timestamp
echo %date% %time% - Excel merge completed >> merge_log.txt

REM Pause only if running manually (remove for scheduled execution)
REM pause
