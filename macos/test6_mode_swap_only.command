#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): TEST 6 (ONLY if we ask for it: it restarted the first A1 II that ran it, and it is not needed any more; cold boot, SteadyShot and De-Squeeze Display OFF): only the sensor mode swap M5 (the 4K modes read the whole sensor 3x3-binned). In MOVIE: a normal, clean 16:9 picture (the middle of the 3:2 frame), no stripes, no restart? Ends with the read-only Movie check.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
VERSION="5.6"
printf '\033]0;%s\007' "A1 II open gate test6 mode swap only - kit $VERSION"
echo "==== A1 II open gate test6 mode swap only, kit $VERSION: a1m2_apply.py test6 (ceaa0f893cdc); M5 26b532fa ===="
echo "A1 II open gate test kit $VERSION (build e79b7acb72d32443aa32b981c7ff2d95) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test6 "$@"
rc=$?
echo "(A1 II open gate test6 mode swap only, kit $VERSION, finished)"
exit $rc
