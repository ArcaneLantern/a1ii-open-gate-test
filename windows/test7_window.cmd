@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=5.2"
title A1 II open gate test7 window - kit %VERSION%
rem A1 II (firmware 4.00): TEST 7 (run this FIRST; cold boot, tripod, manual focus, SteadyShot and De-Squeeze Display OFF): only the sensor's picture window is switched on, with as many rows as stock, taken from the top of the sensor. Does the framing move by about 9% (more of the scene at the TOP, less at the bottom), with normal colours? Blue, or fine bands: stop there and send one frame. Ends with the read-only Movie check.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch does is not known.
cd /d "%~dp0"
echo ==== A1 II open gate test7 window, kit %VERSION%: a1m2_apply.py test7 (67c5e43b116b); P16 8d084ea9 ====
echo A1 II open gate test kit %VERSION% (build 7036accee9379de4ff24fc9a363c7f09) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test7 %*
echo.
echo (A1 II open gate test7 window, kit %VERSION%, finished)
pause
