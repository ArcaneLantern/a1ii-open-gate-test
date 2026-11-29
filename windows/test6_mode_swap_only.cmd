@echo off
set "VERSION=4.0"
title A1 II open gate test6 mode swap only - kit %VERSION%
rem A1 II (firmware 4.00): KIT v4 TEST 6 (run this FIRST, from a cold boot, SteadyShot and De-Squeeze Display OFF): only the sensor mode swap M5 (the 4K modes read the whole sensor 3x3-binned). In MOVIE: a normal, clean 16:9 picture (the middle of the 3:2 frame), no stripes, no restart? Then one read-only session.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate test6 mode swap only, kit %VERSION%: a1m2_apply.py test6 --movie-check (61e56b8f44f6); M5 998661f3 ====
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test6 --movie-check %*
echo.
echo (A1 II open gate test6 mode swap only, kit %VERSION%, finished)
pause
