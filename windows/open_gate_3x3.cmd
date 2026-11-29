@echo off
set "VERSION=4.0"
title A1 II open gate 3x3 - kit %VERSION%
rem A1 II (firmware 4.00): KIT v4 OPEN GATE (after test6; cold boot, SteadyShot and De-Squeeze Display OFF): the sensor mode swap M5, L16, L19, I19, S16, C19: a 3840x2560 file of the whole 3:2 sensor at 3x3 detail (about 2.9K, upscaled), rear screen 3:2, C3 cycles the de-squeeze preview. Then one read-only session in Movie.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate 3x3, kit %VERSION%: a1m2_apply.py apply --movie-check (61e56b8f44f6); M5 998661f3 L16 2f09b46b L19 88c96675 I19 bf3d88bc S16 a4d4c801 C19 a42eef38 ====
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" apply --movie-check %*
echo.
echo (A1 II open gate 3x3, kit %VERSION%, finished)
pause
