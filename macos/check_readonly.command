#!/bin/bash
# A1 II (firmware 4.00): read-only check of the open-gate sites. Verdict READY / NOT READY.
# READ-ONLY: nothing in the camera's memory or settings is changed. Extra options are passed on, e.g.  --dry-run  --selftest
VERSION="4.0"
printf '\033]0;%s\007' "A1 II open gate check readonly - kit $VERSION"
echo "==== A1 II open gate check readonly, kit $VERSION: a1m2_run.py check; check 497e8902 ===="
cd "$(dirname "$0")" || exit 1
read -r -p "Firmware version shown in the camera's menu (Setup, Version), e.g. 4.00: " FWV
echo "The results go to windows/camera_private (newest folder). Zip that folder and send it back."
"$PWD/run.sh" run check --go --firmware-shown "$FWV" "$@"
rc=$?
echo "(A1 II open gate check readonly, kit $VERSION, finished)"
exit $rc
