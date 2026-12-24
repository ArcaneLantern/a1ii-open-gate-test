@echo off
rem SPDX-License-Identifier: GPL-3.0-only
rem Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
rem Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
rem For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
rem never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
set "VERSION=4.1"
title A1 II open gate check readonly - kit %VERSION%
rem A1 II (firmware 4.00): read-only check of the open-gate sites. Verdict READY / NOT READY.
rem READ-ONLY: nothing in the camera's memory or settings is changed. Extra options are passed on, e.g.  --dry-run  --selftest
cd /d "%~dp0"
echo ==== A1 II open gate check readonly, kit %VERSION%: a1m2_run.py check; check 497e8902 ====
echo A1 II open gate test kit %VERSION% (build 4ad13a601b2ffb7b24ed9259575d4fe9) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern
echo GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk.
if not exist ".venv\Scripts\python.exe" (
  echo Python environment missing: run setup.cmd first.
  pause
  exit /b 1
)
set /p FWV=Firmware version shown in the camera's menu (Setup, Version), e.g. 4.00:
".venv\Scripts\python.exe" -I -B "tools\camera_tests\CT6_memory_read_check\a1m2_run.py" check --go --firmware-shown %FWV% %*
echo.
echo The results are in windows\camera_private (newest folder). Zip that folder and send it back.
echo (A1 II open gate check readonly, kit %VERSION%, finished)
pause
