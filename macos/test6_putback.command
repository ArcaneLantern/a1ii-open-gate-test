#!/bin/bash
# A1 II (firmware 4.00): put back test6 (M6). After open_gate_3x3 use open_gate_putback or a cold boot.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate test6 putback - kit $VERSION"
echo "==== A1 II open gate test6 putback, kit $VERSION: a1m2_apply.py putback-test6 (61e56b8f44f6); M6 95fc1710 ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply putback-test6 "$@"
rc=$?
echo "(A1 II open gate test6 putback, kit $VERSION, finished)"
exit $rc
