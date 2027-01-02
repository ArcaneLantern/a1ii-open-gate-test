@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=5.8"
title A1 II open gate 3x3 putback - kit %VERSION%
rem A1 II (firmware 4.00): put the open_gate_3x3 state back to stock (C20, S17, J20, M20, L17, M6; steps that find stock say NOTHING TO DO).
rem WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
cd /d "%~dp0"
echo ==== A1 II open gate 3x3 putback, kit %VERSION%: a1m2_apply.py putback-3x3 (e6af58c05a80); C20 c3167a72 S17 3849213c J20 00f8ad7e M20 fabfb6a5 L17 2f5516dd M6 4ff8f019 ====
echo A1 II open gate test kit %VERSION% (build ede7b8b63d561cdc184753517981da94) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_apply.py" putback-3x3 %*
echo.
echo (A1 II open gate 3x3 putback, kit %VERSION%, finished)
pause
