@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=5.5"
title A1 II open gate test5 bottom band - kit %VERSION%
rem A1 II (firmware 4.00): TEST 5 (ONLY if open_gate_apply restarts the camera; cold boot, tripod, APS-C S35 and SteadyShot OFF): the full-height sensor step with the stock-size picture taken from the BOTTOM of the frame. Compare the BOTTOM edge with stock: A) a normal 16:9 picture framed about 9% LOWER, or B) a purple/black band and/or a restart? Ends with the read-only Movie check.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
cd /d "%~dp0"
echo ==== A1 II open gate test5 bottom band, kit %VERSION%: a1m2_apply.py test5 (32aaf209b8a7); T5 bd3e6c6f ====
echo A1 II open gate test kit %VERSION% (build 2b2247c4e965b2cebcc330871c4dcb67) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test5 %*
echo.
echo (A1 II open gate test5 bottom band, kit %VERSION%, finished)
pause
