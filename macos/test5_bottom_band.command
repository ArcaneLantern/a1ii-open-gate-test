#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): TEST 5 (ONLY if open_gate_apply restarts the camera. CORRECTED IN KIT 5.8: up to kit 5.7 a fault of ours made it restart any camera. In this form it HAS NOT RUN ON A CAMERA YET; cold boot, tripod, APS-C S35 and SteadyShot OFF): the full-height sensor step with the stock-size picture taken from the BOTTOM of the frame. Compare the BOTTOM edge with stock: A) a normal 16:9 picture framed about 9% LOWER, or B) a purple/black band and/or a restart? Ends with the read-only Movie check.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
VERSION="5.8"
printf '\033]0;%s\007' "A1 II open gate test5 bottom band - kit $VERSION"
echo "==== A1 II open gate test5 bottom band, kit $VERSION: a1m2_apply.py test5 (e6af58c05a80); T5 e2424d7b ===="
echo "A1 II open gate test kit $VERSION (build ede7b8b63d561cdc184753517981da94) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test5 "$@"
rc=$?
echo "(A1 II open gate test5 bottom band, kit $VERSION, finished)"
exit $rc
