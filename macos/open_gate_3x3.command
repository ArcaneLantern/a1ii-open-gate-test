#!/bin/bash
# A1 II (firmware 4.00): KIT v4 OPEN GATE (after test6; cold boot, SteadyShot and De-Squeeze Display OFF): the sensor mode swap M5, L16, L19, I19, S16, C19: a 3840x2560 file of the whole 3:2 sensor at 3x3 detail (about 2.9K, upscaled), rear screen 3:2, C3 cycles the de-squeeze preview. Then one read-only session in Movie.
# WRITES into the camera's memory (not firmware, not settings). A cold boot (battery out for 10 seconds) returns it to stock; whether the power switch alone does on the A1 II is not known.
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate 3x3 - kit $VERSION"
echo "==== A1 II open gate 3x3, kit $VERSION: a1m2_apply.py apply --movie-check (61e56b8f44f6); M5 998661f3 L16 2f09b46b L19 88c96675 I19 bf3d88bc S16 a4d4c801 C19 a42eef38 ===="
cd "$(dirname "$0")" || exit 1
"$PWD/run.sh" apply apply --movie-check "$@"
rc=$?
echo "(A1 II open gate 3x3, kit $VERSION, finished)"
exit $rc
