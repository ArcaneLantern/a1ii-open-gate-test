#!/bin/bash
# A1 II (firmware 4.00): DIAGNOSTIC (kit v3 test 5; run 3: restarted): the full-height 4K sensor step with the stock-size picture taken from the BOTTOM of the frame. Then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate diag test5 bottom band - kit $VERSION"
echo "==== A1 II open gate diag test5 bottom band, kit $VERSION: a1m2_apply.py test5 --movie-check (61e56b8f44f6); T5 479d1c89 ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test5 --movie-check "$@"
rc=$?
echo "(A1 II open gate diag test5 bottom band, kit $VERSION, finished)"
exit $rc
