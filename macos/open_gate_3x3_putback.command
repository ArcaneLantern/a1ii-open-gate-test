#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Copyright (C) 2026 leogenot (contributor; see NOTICE)
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit the authors above, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# A1 II (firmware 4.00): put the open_gate_3x3 state back to stock (C20, S17, J20, M20, L17, M6; steps that find stock say NOTHING TO DO).
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; a sleep or the power switch undoes only a part of it.
VERSION="5.6"
printf '\033]0;%s\007' "A1 II open gate 3x3 putback - kit $VERSION"
echo "==== A1 II open gate 3x3 putback, kit $VERSION: a1m2_apply.py putback-3x3 (ceaa0f893cdc); C20 c3167a72 S17 3849213c J20 00f8ad7e M20 fabfb6a5 L17 2f5516dd M6 4ff8f019 ===="
echo "A1 II open gate test kit $VERSION (build e79b7acb72d32443aa32b981c7ff2d95) - Copyright (C) 2026 Arcane Lantern, https://github.com/ArcaneLantern"
echo "GPL-3.0-only with additional terms (see NOTICE). No warranty: patching a camera is at your own risk."
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply putback-3x3 "$@"
rc=$?
echo "(A1 II open gate 3x3 putback, kit $VERSION, finished)"
exit $rc
