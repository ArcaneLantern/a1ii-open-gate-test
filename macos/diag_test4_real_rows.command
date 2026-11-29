#!/bin/bash
# A1 II (firmware 4.00): DIAGNOSTIC (kit v2 test 4): the full state with the real-rows sensor step, R5, L16, L19, I19, S16, C19, then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate diag test4 real rows - kit $VERSION"
echo "==== A1 II open gate diag test4 real rows, kit $VERSION: a1m2_apply.py test4 --movie-check (61e56b8f44f6); R5 fcb27cdb L16 2f09b46b L19 88c96675 I19 bf3d88bc ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test4 --movie-check "$@"
rc=$?
echo "(A1 II open gate diag test4 real rows, kit $VERSION, finished)"
exit $rc
