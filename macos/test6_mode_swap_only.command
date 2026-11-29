#!/bin/bash
# A1 II (firmware 4.00): KIT v4 TEST 6 (run this FIRST, from a cold boot, SteadyShot and De-Squeeze Display OFF): only the sensor mode swap M5 (the 4K modes read the whole sensor 3x3-binned). In MOVIE: a normal, clean 16:9 picture (the middle of the 3:2 frame), no stripes, no restart? Then one read-only session.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate test6 mode swap only - kit $VERSION"
echo "==== A1 II open gate test6 mode swap only, kit $VERSION: a1m2_apply.py test6 --movie-check (61e56b8f44f6); M5 998661f3 ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply test6 --movie-check "$@"
rc=$?
echo "(A1 II open gate test6 mode swap only, kit $VERSION, finished)"
exit $rc
