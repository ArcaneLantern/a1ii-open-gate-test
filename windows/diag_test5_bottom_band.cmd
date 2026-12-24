@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=4.1"
title A1 II open gate diag test5 bottom band - kit %VERSION%
rem A1 II (firmware 4.00): DIAGNOSTIC (kit v3 test 5; run 3: restarted): the full-height 4K sensor step with the stock-size picture taken from the BOTTOM of the frame. Then one read-only session.
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
cd /d "%~dp0"
echo ==== A1 II open gate diag test5 bottom band, kit %VERSION%: a1m2_apply.py test5 --movie-check (b6e76c3a3df4); T5 479d1c89 ====
echo A1 II open gate test kit %VERSION% (build 4ad13a601b2ffb7b24ed9259575d4fe9) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" test5 --movie-check %*
echo.
echo (A1 II open gate diag test5 bottom band, kit %VERSION%, finished)
pause
