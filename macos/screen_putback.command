#!/bin/bash
# A1 II (firmware 4.00): put back only the rear-screen and C3 steps.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate screen putback - kit $VERSION"
echo "==== A1 II open gate screen putback, kit $VERSION: a1m2_apply.py screen-putback (61e56b8f44f6); C20 c3167a72 S17 3849213c ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply screen-putback "$@"
rc=$?
echo "(A1 II open gate screen putback, kit $VERSION, finished)"
exit $rc
