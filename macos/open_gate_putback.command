#!/bin/bash
# A1 II (firmware 4.00): put the open_gate_3x3 state back to stock (C20, S17, I20, L20, L17, M6; steps that find stock say NOTHING TO DO).
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate putback - kit $VERSION"
echo "==== A1 II open gate putback, kit $VERSION: a1m2_apply.py putback (61e56b8f44f6); I20 0390c917 L20 93c9a642 L17 2f5516dd M6 95fc1710 C20 c3167a72 S17 3849213c ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply putback "$@"
rc=$?
echo "(A1 II open gate putback, kit $VERSION, finished)"
exit $rc
