#!/bin/bash
# A1 II (firmware 4.00): put back the diagnostic test1 or test3 state (C20, S17, I20, L20, L17, F17, L6).
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate diag putback test3 - kit $VERSION"
echo "==== A1 II open gate diag putback test3, kit $VERSION: a1m2_apply.py putback-test3 (61e56b8f44f6); I20 0390c917 L20 93c9a642 L17 2f5516dd F17 2d3c1ef6 L6 7188f400 ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply putback-test3 "$@"
rc=$?
echo "(A1 II open gate diag putback test3, kit $VERSION, finished)"
exit $rc
