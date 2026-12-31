@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=5.7"
title A1 II open gate apply rate30 - kit %VERSION%
rem A1 II (firmware 4.00): THE OPEN GATE WITH 29.97p (30p) as well as 24p and 25p (run it after open_gate_apply has worked on your camera): the read-only check, then L5, L16, M19, J19, S16, C19, all in ONE USB session. 30p is in XAVC S 4K and XAVC S-I 4K (a PAL camera has 25p there, and the plain open gate covers that). 30p has recorded on two A1s; nobody has reported it on an A1 II yet. NOT SET UP: 60p, 50p, 120p, 100p and S&Q; such a recording can freeze the camera. Ends with the read-only Movie check.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
cd /d "%~dp0"
echo ==== A1 II open gate apply rate30, kit %VERSION%: a1m2_apply.py apply --rate30 (93c85135947f); L5 744b8f19 L16 2f09b46b M19 0507bab0 J19 a2910c0c S16 a4d4c801 C19 a42eef38 ====
echo A1 II open gate test kit %VERSION% (build 37ab0dd9fc3a5f6c62a72aea2fbf8d0b) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" apply --rate30 %*
echo.
echo (A1 II open gate apply rate30, kit %VERSION%, finished)
pause
