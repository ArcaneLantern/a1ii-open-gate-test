@echo off
set "VERSION=4.0"
title A1 II open gate diag test0 sensor band - kit %VERSION%
rem A1 II (firmware 4.00): DIAGNOSTIC (kit v2 test 0; run 2: the read-out moved): only the sensor's window registers at full height, everything else stock. Then one read-only session.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate diag test0 sensor band, kit %VERSION%: a1m2_apply.py test0 --movie-check (61e56b8f44f6); B5 f4b7f029 ====
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test0 --movie-check %*
echo.
echo (A1 II open gate diag test0 sensor band, kit %VERSION%, finished)
pause
