#!/bin/bash
# A1 II (firmware 4.00): DIAGNOSTIC (kit v2 test 3 = run 1's state, restarted): L5, F16, L16, L19, I19, S16, C19, then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate diag test3 squeeze hold - kit $VERSION"
echo "==== A1 II open gate diag test3 squeeze hold, kit $VERSION: a1m2_apply.py test3 --movie-check (61e56b8f44f6); L5 0b3357a3 F16 bd38f3d9 L16 2f09b46b L19 88c96675 I19 bf3d88bc ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test3 --movie-check "$@"
rc=$?
echo "(A1 II open gate diag test3 squeeze hold, kit $VERSION, finished)"
exit $rc
