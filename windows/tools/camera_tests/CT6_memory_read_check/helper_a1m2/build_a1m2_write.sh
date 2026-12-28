#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
# Build the A1 II 4.00 write libraries from the A7 IV helper's source (helper/readcheck.c), with this build's tables and constants
# (A1 II port, 2026-11-26; kit 5.4: the v5 designs, test 7's stays v4; kit 5.6: the 29.97p steps and the 59.94p one: these libraries print their design's build id). Run gen_a1m2_write.py first.
# usage: build_a1m2_write.sh        (writes libJit_a1m2_<step>.so into this folder and prints SHA-256, size, step)
# Flags are those of helper/rebuild.sh. Differences from an A7 IV build: the headers of gen_a1m2_write.py, the A1 II 4.00 libsencore.so to link
# against, and these constants (modding/A1M2_PORT.md, evidence/a1m2/helper_constants.json):
#   L5/L6, R5/R6   IMAGER 0x1790350 (the getter 0xa0b200 returns it), drive-parameter pointer at control +0x6cc (the constructor block 0xa0d682
#            stores it at 0xa0d7b2), stored record 0x170 bytes (0xa0f4ee). The headers set MULTI_REC: four stored records (0x820, 0x2820,
#            0x8c0, 0x28c0), each in an NTSC and a PAL variant. L = ogsq_a1m2_v5 (the default), R = ogh2880_a1m2_v5 (real rows, alternative),
#            T = ogbb_a1m2_v5 (test5: the stock-size stage from the bottom of the frame, active row 444), M = ogm2_a1m2_v2 (test6: the sensor mode
#            swap, the four 4K modes on the 3x3 full-height live-view mode 0x5020's set-up).
#   P16/P17   fhband_a1m2_v4 (test7): only four of the picture window's register-matrix cells, the stock row count taken 120 rows of the picture further up.
#   F16/F17   fehold_a1m2_v1: one code word of the resize set-up 0x521438 (the override 0xbceed4 skipped)
#   L19/L20, N19, I19/I20, C19/C20   av-cam.bin at physical 0x401000000 (kemco: memrsv=0x01000000@0x401000000:ex, as the A7 IV)
# Steps: L = open gate (5/6 sensor side, 16/17 output size, 19/20 encoder side with the MP4 header heights), N19 = the encoder side without the
# heights (--no-meta; L20 puts back either), I = XAVC S-I 4K (19/20), S = the rear screen words (16/17), C = the C3 preview routine in appFw.so
# (19/20). No L13/L14: the A1 II's stock raw write buffer unit holds the 2,896-row stage (modding/A1M2_PORT_DMM_SIZE.md).
# M19/M20 = the encoder side with 29.97p as well (apply --rate30, in L19's place), J19/J20 = XAVC S-I 4K with 29.97p as well (in I19's place). M20 puts
# back L19's and N19's state too, J20 I19's: their sites are M19's and J19's, with the same bytes (gen_a1m2_write.py asserts it).
# H19/H20 = the encoder's entries of 59.94p and 50p (apply --rate60, one more step after M19 and J19; put back first).
set -e
H="$(cd "$(dirname "$0")" && pwd)"
SEN="$H/../../../work/extracted/a1m2_400/0700_part_image/dev/nflasha15/lib/libsencore.so"
cd "$H/../helper"
CC=(../../../work/venv_zig/Scripts/python.exe -m ziglang cc -target aarch64-linux-gnu -std=gnu11 -O1 -Wall -Wextra -Werror -fPIC -shared -nostdlib -ffreestanding
    -fno-stack-protector -fno-builtin -fno-asynchronous-unwind-tables -Wl,-soname,libJit.so -Wl,--no-undefined -Wl,-z,now -g0 -s -Wl,-z,max-page-size=4096)
# six compilers at a time; the script stops at the first one that fails
PIDS=()
drain() { for P in "${PIDS[@]}"; do wait "$P"; done; PIDS=(); }
build() { "${CC[@]}" "$@" & PIDS+=($!); if [ ${#PIDS[@]} -ge 6 ]; then drain; fi; }
SENSOR=(-DDESIGN_LABEL=SITES_DESIGN -DIMAGER=0x1790350UL -DCTRL_DRVPARAM=0x6ccU -DREC=0x170U)
for L in 5 6; do
  for PAIR in L:ogsq_a1m2_v5 R:ogh2880_a1m2_v5 T:ogbb_a1m2_v5 M:ogm2_a1m2_v2; do
    S="${PAIR%%:*}"; D="${PAIR##*:}"
    build -DLEVEL=$L "-DSITES_H=\"expected_sites_$D.h\"" "${SENSOR[@]}" readcheck.c "$SEN" -o "$H/libJit_a1m2_$S$L.so"
  done
done
for L in 16 17; do
  build -DLEVEL=$L '-DWORDS_H="expected_words_outsz2560_a1m2_v1.h"' readcheck.c "$SEN" -o "$H/libJit_a1m2_L$L.so"
  build -DLEVEL=$L '-DWORDS_H="expected_words_lcdfill_a1m2_v1.h"' readcheck.c "$SEN" -o "$H/libJit_a1m2_S$L.so"
  build -DLEVEL=$L '-DWORDS_H="expected_words_fehold_a1m2_v1.h"' readcheck.c "$SEN" -o "$H/libJit_a1m2_F$L.so"
  build -DLEVEL=$L '-DWORDS_H="expected_words_fhband_a1m2_v4.h"' readcheck.c "$SEN" -o "$H/libJit_a1m2_P$L.so"
done
for L in 19 20; do
  build -DLEVEL=$L '-DMP_H="expected_mp_ogfile2560_hs_s_a1m2_v2.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_L$L.so"
  build -DLEVEL=$L '-DMP_H="expected_mp_ogfilesi2560_a1m2_v1.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_I$L.so"
  build -DLEVEL=$L '-DMP_H="expected_mp_ogfile2560_hs_s_a1m2_v3.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_M$L.so"
  build -DLEVEL=$L '-DMP_H="expected_mp_ogfilesi2560_a1m2_v2.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_J$L.so"
  build -DLEVEL=$L '-DMP_H="expected_mp_ogfile2560r60_a1m2_v1.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_H$L.so"
  build -DLEVEL=$L '-DMP_H="expected_mp_lcdcycle_a1m2_v1.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_C$L.so"
done
build -DLEVEL=19 '-DMP_H="expected_mp_ogfile2560_hs_s_a1m2_v1.h"' -DAVCAM_PHYS=0x401000000UL readcheck.c -o "$H/libJit_a1m2_N19.so"
drain
cd "$H"
for N in L5 L6 R5 R6 T5 T6 M5 M6 P16 P17 L16 L17 F16 F17 L19 L20 N19 M19 M20 I19 I20 J19 J20 H19 H20 S16 S17 C19 C20; do echo "$(sha256sum libJit_a1m2_$N.so | cut -d' ' -f1) $(stat -c %s libJit_a1m2_$N.so) $N"; done
