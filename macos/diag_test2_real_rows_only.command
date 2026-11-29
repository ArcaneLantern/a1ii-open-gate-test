#!/bin/bash
# A1 II (firmware 4.00): DIAGNOSTIC (kit v2 test 2): only the real-rows 4K sensor step R5. Then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate diag test2 real rows only - kit $VERSION"
echo "==== A1 II open gate diag test2 real rows only, kit $VERSION: a1m2_apply.py test2 --movie-check (61e56b8f44f6); R5 fcb27cdb ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test2 --movie-check "$@"
rc=$?
echo "(A1 II open gate diag test2 real rows only, kit $VERSION, finished)"
exit $rc
