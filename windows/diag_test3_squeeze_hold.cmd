@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=4.1"
title A1 II open gate diag test3 squeeze hold - kit %VERSION%
rem A1 II (firmware 4.00): DIAGNOSTIC (kit v2 test 3 = run 1's state, restarted): L5, F16, L16, L19, I19, S16, C19, then one read-only session.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate diag test3 squeeze hold, kit %VERSION%: a1m2_apply.py test3 --movie-check (b6e76c3a3df4); L5 0b3357a3 F16 bd38f3d9 L16 2f09b46b L19 88c96675 I19 bf3d88bc ====
echo A1 II open gate test kit %VERSION% (build 4ad13a601b2ffb7b24ed9259575d4fe9) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test3 --movie-check %*
echo.
echo (A1 II open gate diag test3 squeeze hold, kit %VERSION%, finished)
pause
