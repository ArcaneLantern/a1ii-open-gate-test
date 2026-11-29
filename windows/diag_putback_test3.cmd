@echo off
set "VERSION=4.0"
title A1 II open gate diag putback test3 - kit %VERSION%
rem A1 II (firmware 4.00): put back the diagnostic test1 or test3 state (C20, S17, I20, L20, L17, F17, L6).
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate diag putback test3, kit %VERSION%: a1m2_apply.py putback-test3 (61e56b8f44f6); I20 0390c917 L20 93c9a642 L17 2f5516dd F17 2d3c1ef6 L6 7188f400 ====
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" putback-test3 %*
echo.
echo (A1 II open gate diag putback test3, kit %VERSION%, finished)
pause
