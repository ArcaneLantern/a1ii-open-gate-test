#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): TEST 7 (run this FIRST; cold boot, tripod, manual focus, SteadyShot and De-Squeeze Display OFF): only the sensor's picture window is switched on, with as many rows as stock, taken from the top of the sensor. Does the framing move by about 9% (more of the scene at the TOP, less at the bottom), with normal colours? Blue, or fine bands: stop there and send one frame. Ends with the read-only Movie check.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch does is not known.
VERSION="5.2"
printf '\033]0;%s\007' "A1 II open gate test7 window - kit $VERSION"
echo "==== A1 II open gate test7 window, kit $VERSION: a1m2_apply.py test7 (67c5e43b116b); P16 8d084ea9 ===="
echo "A1 II open gate test kit $VERSION (build 7036accee9379de4ff24fc9a363c7f09) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test7 "$@"
rc=$?
echo "(A1 II open gate test7 window, kit $VERSION, finished)"
exit $rc
