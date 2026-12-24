#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): DIAGNOSTIC (kit v3 test 5; run 3: restarted): the full-height 4K sensor step with the stock-size picture taken from the BOTTOM of the frame. Then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.1"
printf '\033]0;%s\007' "A1 II open gate diag test5 bottom band - kit $VERSION"
echo "==== A1 II open gate diag test5 bottom band, kit $VERSION: a1m2_apply.py test5 --movie-check (b6e76c3a3df4); T5 479d1c89 ===="
echo "A1 II open gate test kit $VERSION (build 4ad13a601b2ffb7b24ed9259575d4fe9) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test5 --movie-check "$@"
rc=$?
echo "(A1 II open gate diag test5 bottom band, kit $VERSION, finished)"
exit $rc
