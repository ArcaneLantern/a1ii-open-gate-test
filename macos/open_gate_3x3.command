#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): OPEN GATE ON THE MODE SWAP (ONLY if we ask for it: its sensor step, test 6, restarted the camera): M5, L16, L19, I19, S16, C19: a 3840x2560 file of the whole 3:2 sensor at 3x3 detail (about 2.9K, upscaled), rear screen 3:2, C3 cycles the de-squeeze preview. NOT SET UP: 30p, 60p, 50p, 120p, 100p and S&Q; such a recording can freeze the camera. Ends with the read-only Movie check.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
VERSION="5.7"
printf '\033]0;%s\007' "A1 II open gate 3x3 - kit $VERSION"
echo "==== A1 II open gate 3x3, kit $VERSION: a1m2_apply.py apply-3x3 (93c85135947f); M5 26b532fa L16 2f09b46b L19 88c96675 I19 bf3d88bc S16 a4d4c801 C19 a42eef38 ===="
echo "A1 II open gate test kit $VERSION (build 37ab0dd9fc3a5f6c62a72aea2fbf8d0b) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply apply-3x3 "$@"
rc=$?
echo "(A1 II open gate 3x3, kit $VERSION, finished)"
exit $rc
