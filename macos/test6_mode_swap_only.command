#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): KIT v4 TEST 6 (run this FIRST, from a cold boot, SteadyShot and De-Squeeze Display OFF): only the sensor mode swap M5 (the 4K modes read the whole sensor 3x3-binned). In MOVIE: a normal, clean 16:9 picture (the middle of the 3:2 frame), no stripes, no restart? Then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.1"
printf '\033]0;%s\007' "A1 II open gate test6 mode swap only - kit $VERSION"
echo "==== A1 II open gate test6 mode swap only, kit $VERSION: a1m2_apply.py test6 --movie-check (b6e76c3a3df4); M5 998661f3 ===="
echo "A1 II open gate test kit $VERSION (build 4ad13a601b2ffb7b24ed9259575d4fe9) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test6 --movie-check "$@"
rc=$?
echo "(A1 II open gate test6 mode swap only, kit $VERSION, finished)"
exit $rc
