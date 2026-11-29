@echo off
set "VERSION=4.0"
title A1 II open gate dump info - kit %VERSION%
rem A1 II (firmware 4.00): read-only dump of facts for the port (the kernel log, tables, memory map).
rem READ-ONLY: nothing in the camera's memory or settings is changed. Extra options are passed on, e.g.  --dry-run  --selftest
cd /d "%~dp0"
echo ==== A1 II open gate dump info, kit %VERSION%: a1m2_run.py dump; dump c13e34e3 ====
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
set /p FWV=Firmware version shown in the camera's menu (Setup, Version), e.g. 4.00:
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_run.py" dump --go --firmware-shown %FWV% %*
echo.
echo The results are in windows\camera_private (newest folder). Zip that folder and send it back.
echo (A1 II open gate dump info, kit %VERSION%, finished)
pause
