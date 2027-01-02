# A1 II (ILCE-1M2) 4.00: port notes

How the open gate of the A7 IV / A7S III / FX3 kits was built for the A1 II, what was checked and how, and what is not known. Everything here
is static reading of the 4.00 update or emulation of its own code, except the tester runs described below.

Status 2027-01-02, kit 5.8: **the open gate records.** With kits 5.4 and 5.5 (v5: L5; the sensor's window from row 87) one A1 II made six clean 3840 × 2560 clips on
26 and 28 December 2026, one of them 3:02 minutes long, without a restart (runs 9 and 10 below; issue 4, which GitHub no longer shows). On 28 December an A1 did so with the same sensor values (its kit 0.13). On 30 December a second A1 II recorded with kit 5.6 (run 12).
Kit 5.8 leaves the open gate as it is, and corrects [the columns of test 5](#the-columns-of-a-half-kit-58-2027-01-02). Kit 5.7 corrected [the real rows](#real-rows-the-missing-ratio-kit-57-2026-12-31), and since then the kit says [how a PAL camera has to stand](#a-pal-camera-apply-on-movie-kit-57-2026-12-31) and [what can freeze the camera](#what-can-freeze-the-camera-kit-57-2026-12-31). Kit 5.6 has the
same open gate, byte for byte, and beside it the encoder side for more frame rates: [29.97p](#2997p-kit-56-2026-12-28) (M19 and J19, a second form of the two encoder steps) and
[59.94p and 50p](#5994p-and-50p-kit-56-2026-12-28) (H19, one more step on top of those). 59.94p records on
this A1 II (run 11) and on an A1, 29.97p on two A1s; nobody has reported 25p or 50p. Real rows (R5) ran on an A1 in both forms, not on an A1 II. Test 5 (T5) and test 7 (v4: P16) in
their present form have **not run on a camera**. The versions before: kit 5.0's open gate (v2) recorded with a blue cast and fine bands, kit 5.3's (v4: start
row 79, other margins) restarted the same camera twice, and so did the mode swap (M5). The design files keep the status line of the day they were
built, "never run on a camera".

## The firmware

- `BODYDATA.DAT` 4.00 (model code 0x40030023) decrypts with the public CXD90057 key, like the A7 IV's. Same file set: `cpapp-b.bin`
  (image processor, Thumb, loads at 0x108000), `av-cam.bin`, `libmpr.so`, `appFw.so`, `libsencore.so`, `libJiritsu.so`.
- **Service route:** `libsencore.so` holds the A7 IV's three service-login keys (0x59f58 / 0x5a158 / 0x5a358) and `libJiritsu.so` the same
  file-write-and-load command (`adj_cmd_set_file2`, `dlopen`, `/tmp/jiritsu`). So the kit's USB route is the A7 IV's (not the A7 V's).
- av-cam.bin at physical 0x401000000 (`kemco.txt` `memrsv=0x01000000@0x401000000:ex`), as the A7 IV.
- `DeviceInfo.xml` is byte-identical to the A7 IV's and the A1's: the known-answer read cannot tell the bodies apart. The check compares four
  pages of image-processor code that differ from every other body on disk (0x128000, 0x279000, 0x501000, 0xa0d000), and every write step
  refuses unless every byte it changes holds the A1 II 4.00 stock value.

## Sensor side (since kit 5.4: `ogsq_a1m2_v5`; alternative `ogh2880_a1m2_v6`)

The A1 II's sensor is the A1's (the register matrices of the two bodies are identical). Its drive-parameter object has 44 drive modes.

| What | A1 II 4.00 |
|---|---|
| mode ids | 0xe9eb40 (44) |
| constructor caller / constructor / base constructor | 0xa0d5ec / 0xa0f442 / 0xa10246 |
| calculator (vtable slot 3) | 0x132320 |
| sensor object, drive-parameter pointer | 0x1790350 (getter 0xa0b200), control +0x6cc |
| stored records | 0x170 bytes each, base 0x24dba14 in emulation (the write step follows the pointer chain) |
| register matrix / column map | 0x11ee600 (100 rows of 32 bytes: shadow pointer + 28 columns) / 0x11ef2a0 |
| register copy / start / send routines, register list | 0xa0ea90 / 0xa0e648 / 0xa0d92e, 0x11ee244 (238 registers) |
| per-mode tables | crop 0xe9ebf0 (20 B rows), stream-0 window 0xfa02aa (38), stream-1 (phase detect) 0xfa09ca (38), LC 0xfa10ea (14), read-out 0xea0808 (44), geometry 0xe4b640 (12-byte rows by mode id) |
| autofocus layouts | 0xe18e14 / 0xe190c4 (the 4K modes), 0xe1b914 / 0xe1bbc4 (mode 0x5020), 0x2b0 bytes each |
| record selector | 0x279f20: 0x820/0x8c0 -> 0xdf6844 / 0xdf73fc; 0x2820/0x28c0 -> 0xe023c4 / 0xe02f7c |

- **What full-frame 4K reads:** modes 0x820, 0x2820 (59.94p and 29.97p; 0x820 also at 25p on a PAL camera, as the dumps of issue 5 show), 0x8c0, 0x28c0 (23.98p) use matrix column 2
  (sensor mode 0x14, 2 × 2 binning), which no other mode uses: 4320 × 2430 of the 8640 × 5760 sensor, the first scaler 1:1, the second scaler
  makes 3840 × 2160.
- **A frame is the autofocus rows, then the picture rows.** Autofocus rows = stream-1 fields [9] + [13] + [15]; picture rows = stream-0
  fields [10] + ... + [15]. The register matrix sets both (a cell at shadow +o holds the value of the register whose number stands at +o - 2):

| Register | Cell | What it sets | Stock 4K | Test 7 | Full height |
|---|---|---|---|---|---|
| 0x0039 | 0x11ee7a6 | picture window on / off | 0 | 1 | 1 |
| 0x001f, 0x0020 | 0x11ee666, 0x11ee686 | its first row (low byte, high bits) | 382, unused | 287 | 87 |
| 0x0021, 0x0022 | 0x11ee6a6, 0x11ee6c6 | its number of rows / 4 (low byte, high bits) | 1714, unused | 613 | 724 |
| 0x0029, 0x002a, 0x005d | 0x11ee706, 0x11ee726, 0x11ee846 | autofocus rows: start, half-height, count | 6, 25, 58 | stock | 1, 30, 63 |

- **From the firmware:** in every cropped movie column (sensor modes 0x12, 0x14, 0x17), 4 × the rows value = the rows sent + 2, and in modes
  0x14 and 0x17 the first row = LC [4] - binning × stream-0 [11] - 4, exactly. The magnifier's code writes its vertical position into the
  first-row register. With the window off, the sensor sends the mode's own band: the 16:9 band in the 4K modes.
- **From the cameras:** with only the autofocus cells changed (kit 2's test 0), a tripod comparison shows the picture framed as stock
  (issue 2 of this repository: 0.7 % difference, not 9 %). With the window switched on (kit 5.0) the taller frame arrives: the picture stage
  waited for 3,189 rows and the camera recorded whole clips.
- **The start row (kit 5.2).** The first-row register counts sensor rows, and in this read-out setting a window starts on a step of 8:
  - *Tables:* LC [4] - binning × stream-0 [11] - 4 gives 527 (the 4K modes' own band), 799 (mode 0x7e0) and 1343 (0xb21, 0xbc1, 0xae1) for the
    2 × 2 columns, 975 and 1335 for the 3 × 3 ones: each is 7 more than a multiple of 8. The three of the 4K modes' own setting (2 × 2) are
    even 15 more than a multiple of 16; so is 79, and 87 is not. The bands of kit 5.0 repeat every 8 sensor rows, so a step of 8 should do. If a
    clip made with 87 has bands that repeat every 16, the step is 16, and the next row to try is 95.
  - *Code:* the focus magnifier's routine (0x3d4b64) rounds its vertical position down to 8 rows before it writes the register.
  - *Kit 5.0* started on 83, four rows off the step: it had taken the row margins of the still modes (stream-0 [11..15] = 2, 6, 2880, 6, 0,
    LC [4] = 91). The bands of the clips made with it repeat about 607 times per frame with test 7's 2,430 rows and 722 times with 2,880
    (jacky5ting-ops): once per 4 binned rows, so once per 8 sensor rows. Maximapple named the start row in the same issue, from the tables alone.
  - *Kits 5.2 and 5.3* took the row margins of Sony's own cropped 2 × 2 mode 0x7e0 (6, 4, .., 4, 0) and band row 2, so LC [4] = 95 and the start was
    95 - 12 - 4 = 79. The 2,880 picture rows are the same sensor rows as before; the rows sent (3,189) and the read-out length stay too.
  - *On a camera:* test 7 of kit 5.2 started on 79 (jacky5ting-ops, 26 December 2026): no blue cast, and none of the bands of 8 sensor rows.
  - *Kit 5.3's open gate* started on 79 too, and restarted the camera twice (jacky5ting-ops, the same day). That row alone does not do it, as
    test 7 shows. Most likely it was the 16 missing columns ([below](#the-columns-of-a-half-kit-58-2027-01-02)).
  - *Kit 5.4* takes kit 5.0's margins again and moves the band row alone, 0 -> 2: LC [4] = 95 and the start is 95 - 4 - 4 = 87. The places that name
    the row go with it: LC [4], crop [3], the geometry's band row and +0x95e of each record. The rows sent (3,189) and the read-out length stay. The
    picture lies two rows of the read-out lower than before. *On a camera:* two clean clips, no restart; the bands of 8 sensor rows are gone (run 9).
- **The autofocus rows' map (kit 5.3).** The sensor's autofocus pixels sit in fixed rows, the same ones in every 60 (30 in the 2 × 2 read-out). Every
  movie picture record points at up to three bit maps of these rows (+0x948, +0x94c, +0x950; length at +0x958; loader 0x7def90)
  and says at +0x95e at which sensor row its picture starts. In all six stock movie settings of both bodies that is the real row, crop [3].
  - So a design has to write the row it uses, or move the picture by a multiple of 30 rows of the read-out. The full open gate writes it
    (offset 0). Test 7 of kit 5.2 moved the picture by 224 rows and wrote nothing, so the camera corrected the wrong rows.
  - *On a camera:* that test's clip has bands every 30 rows of the read-out (26.7 output rows; jacky5ting-ops, issue 4). Blue is lowest on rows 9 to 11 and
    14 to 16 of every 30 in an older A1 II clip whose picture came 20 rows late; the third map marks rows 9, 10, 15 and 16.
  - *With the map right* (kit 5.4's open gate, run 9) the bands every 30 rows are gone to the eye. About 0.1 of 1023 is left of them, below the grain; an A1's stock clip has them too.
- **Who waits:** the picture stage waits for the last row its picture record names, the autofocus stage for the last row of its layout. When a
  stage is still busy after 11 frames the camera core forces an exception ('FW: S-Ele Refresh ng', pc 0x509c76) and the camera restarts.

Counted this way, and with [the columns](#the-columns-of-a-half-kit-58-2027-01-02) beside the rows, every result but one comes out right, on both bodies (`a1_rows.py`; rows per frame in the 4K modes; what falls short is in bold):

| Design | The sensor sends | Picture stage waits for | Autofocus stage waits for | The right half hands on, of 1,280 columns | On a camera |
|---|---|---|---|---|---|
| stock | 2,725 | 2,725 | 2,725 | 1,280 | runs |
| kit 2, test 0 (`fhband_a1m2_v1`) | 2,745 | 2,725 | 2,725 | 1,280 | ran, framed as stock |
| kits 1 to 3: open gate (`ogsq_a1m2_v1`) | 2,745 | **3,193** | 2,725 | 1,280 | restarted |
| kits 1 to 3: test 5 (`ogbb_a1m2_v1`) | 2,745 | **3,193** | 2,725 | **832** | restarted |
| kit 4: mode swap (`ogm2_a1m2_v1`) | 2,251 | **2,253** | **2,725** | 896 of 896 | restarted |
| kit 5.0, test 7 (`fhband_a1m2_v2`) | 2,725 | 2,725 | 2,725 | 1,280 | recorded, blue and banded |
| kit 5.0, open gate (`ogsq_a1m2_v2`) | 3,189 | 3,189 | 2,725 | 1,280 | recorded 3840 × 2560, blue and banded |
| kit 5.0, mode swap (`ogm2_a1m2_v2`) | 2,251 | 2,251 | 2,251 | 896 of 896 | **restarted: neither rows nor columns explain this one** |
| kit 5.2, test 7 (`fhband_a1m2_v3`) | 2,725 | 2,725 | 2,725 | 1,280 | recorded, no blue cast; bands every 30 rows, from the map |
| kit 5.2, open gate and real rows (`ogsq`, `ogh2880_a1m2_v3`) | 3,189 | 3,189 | 2,725 | **1,264** | not run |
| kit 5.3, open gate (`ogsq_a1m2_v4`) | 3,189 | 3,189 | 2,725 | **1,264** | **restarted, twice** |
| kit 5.3, real rows (`ogh2880_a1m2_v4`) | 3,189 | 3,189 | 2,725 | **1,264** | not run |
| kits 5.0 to 5.7, test 5 (`ogbb_a1m2_v2` to `_v5`) | 3,189 | 3,189 | 2,725 | **832** | not run |
| **kits 5.4 to 5.8, open gate** (`ogsq_a1m2_v5`) | 3,189 | 3,189 | 2,725 | 1,280 | **recorded 3840 × 2560, clean: nine clips** |
| kits 5.4 to 5.6, real rows (`ogh2880_a1m2_v5`) | 3,189 | 3,189 | 2,725 | 1,280 | not run on an A1 II; recorded once on an A1, [too tall](#real-rows-the-missing-ratio-kit-57-2026-12-31) |
| kits 5.7 and 5.8, real rows (`ogh2880_a1m2_v6`) | 3,189 | 3,189 | 2,725 | 1,280 | not run on an A1 II; recorded once on an A1, [in the right shape](#real-rows-the-missing-ratio-kit-57-2026-12-31) |
| kit 5.8, test 5 (`ogbb_a1m2_v6`) | 3,189 | 3,189 | 2,725 | 1,280 | not run |
| kits 5.3 to 5.8, test 7 (`fhband_a1m2_v4`) | 2,725 | 2,725 | 2,725 | 1,280 | not run |

The builders now refuse a design in which a stage waits for more rows than the sensor sends, whose window
starts off the step of 8, whose picture lies where its map does not fit, whose records keep another frame's row count, or in which a half does not hand on exactly the columns that its later
stages wait for (since kit 5.8).

- **The version that recorded in blue, the one that restarted, and the one that records clean** (24p and 25p full-frame 4K; the other steps are the same library files in all three):

| | kit 5.0 (v2), recorded, blue | kit 5.3 (v4), restarted | kits 5.4 to 5.8 (v5), clean |
|---|---|---|---|
| first row of the window; rows it covers | 83; 83 to 5874 | 79; 79 to 5870 | 87; 87 to 5878 |
| lead, margin above, margin below, trail (stream-0 [11], [12], [14], [15]) | 2, 6, 6, 0 | 6, 4, 4, 0 | 2, 6, 6, 0 |
| stage rows; spare rows behind the first scaler | 2,892; 4 + 4 | 2,888; 2 + 2 | 2,892; 4 + 4 |
| the 16 margin fields of each record pair (below) | 8, as stock | 4 | 8, as stock |
| band row: crop [3], geometry, record +0x95e | 0 | 2 | 2 |
| first column of the right half (record +0x55e); columns it hands on, of 1,280 | 16; 1,280 | **32; 1,264** | 16; 1,280 |
| 98 row fields of the RAW output pair (below) | filled | empty, as stock | empty, as stock |

Sony's own modes read rows 82 to 5889. Kit 5.3's window started above those, and it had fewer spare rows; test 7
of kit 5.2 started on 79 without a restart (with the stock number of rows). The most likely reason is [the columns](#the-columns-of-a-half-kit-58-2027-01-02).

- **The design's other cells:** crop band row 222 -> 2 and first phase-detect block 5 -> 0; stream-0 [11..15] 2, 8, 2430, 8, 2 -> 2, 6, 2880, 6, 0;
  stream-1 phase-detect rows 114 -> 134; LC [4] 535 -> 95 (= 91 + 2 × band row in 2 × 2) and [6] 631 -> 151; read-out [11] 58 -> 63 and length
  679 -> 790 (rows / 4 + 63.5, as stock); geometry band row 222 -> 2.
- **Picture records:** a row model fitted on the A1 II's own 2 × 2-binned pairs (4K, the 3840 crop, two S35 FHD pairs): 134 / 135 fields per
  side follow the stage rows, the phase-detect rows, the window row, the active rows or the band row; the A7 IV's own fitted row fields are
  all among them. Column geometry and every register word come from the firmware's split planner and packers (they rebuild every stock A1 II
  4K, crop and S35 pair byte for byte). Self-test: four cross-rebuilds of stock pairs from one another, 0 differing fields. Design: first
  stage 4332 × 2892 (crop 4320 × 2880), Lrc step 4855/4096 into the stock 4320 × 2430 front end, row pad 8 -> 4 (the firmware's fit), 208 fields per
  record, 159 in the pair for RAW output; stored records +6/+7 2/1 -> 27/16 (over +4/+5 = 2/1:
  27/32), NTSC and PAL variants. A PAL camera [has the PAL one only in MOVIE](#a-pal-camera-apply-on-movie-kit-57-2026-12-31).
- **Two things in the picture records (`a1_rows.py`).** 268 fields of a record pair follow one of the frame's row counts by the same rule in all six stock
  movie settings, and the builders check every one. 16 of them name the margin above the picture. Kits 5.0 and 5.2 left them at the stock 8, where
  their frames had 6 and 4; kit 5.3 wrote 4; kit 5.4 leaves them at 8 again, as in the version that recorded, where its frame has 6. The builder lets
  only these 16 pass. The other thing: the pair of modes 0x2820 and 0x28c0 (RAW output over HDMI) leaves 302 fields empty where the 4K pair holds a
  value. Our designs wrote row counts into 98 of them (test 5: 8) until kit 5.2. They stay empty since kit 5.3. What either does to the picture is not
  known.
- **Real rows (`ogh2880_a1m2_v6`, R5/R6):** the same cells and window; the first scaler keeps all rows (4320 × 2880 front end), the stored
  records have the ratio of L5 ([they had not until kit 5.6](#real-rows-the-missing-ratio-kit-57-2026-12-31)), the second scaler makes 3840 × 2560 at 1.125 on both axes.
- **Test 7 (`fhband_a1m2_v4`, P16/P17):** only four of the picture-window cells (on, first row, number of rows; the first row's high byte is the
  stock one and is checked, not written), with as many rows as stock. The window starts on row 287 = 527 - 240, so the picture moves by 120
  rows of 2,430, 4.9 % of the picture height (more of the scene at the top). 240 is a multiple of the 60 rows of the map and of the step of 8.
- **Test 5 (`ogbb_a1m2_v6`, T5/T6):** the full height with the stock-size 2,446-row stage 444 rows further down, so that its last row is the
  last one the sensor sends ([corrected in kit 5.8](#the-columns-of-a-half-kit-58-2027-01-02)).
- **Mode swap (`ogm2_a1m2_v2`, M5/M6; not needed, and it restarts the camera):** the four 4K movie modes get the 3 × 3-binned full-height live-view
  mode 0x5020's sensor set-up: the column map 0x11ef2a8 (2 -> 8), the crop, stream-0, stream-1, LC, read-out, 0x24 (class kept 0), 0x28 and
  0x3c rows, both timing tables (60 Hz: 29.97p 600 × 2002, 23.976p 600 × 2500 + 3/5; 50 Hz: 25p 600 × 2400), the geometry rows, both
  autofocus layouts, and both picture-record pairs (frame 2888 × 1928, first scaler 1:1, front end 2880 × 1920). 18 sites and the four
  stored records (91 bytes each, NTSC and PAL).
  Two more faults, seen on 31 December and left as they are, because the step is not needed. The ratio of the stored records is missing here too ([as in the real rows](#real-rows-the-missing-ratio-kit-57-2026-12-31); 81/32 would be the right one), so the picture of
  `open_gate_3x3` would be 1.185 times too tall. And the PAL form of the records does not fit a real PAL camera: at +0xdc it expects 94 04 (0x820, 0x2820) and d0 (0x8c0, 0x28c0), where that camera holds 64 05 and 64. The step
  would write nothing there.

## Output size and memory (`outsz2560_a1m2_v1`)

- Movie size table 0x1938488 (set-up 0x501834, reader 0x5214fe case 3 loads base + 0xcc): word 0x19384d0 `000f7008` -> `000f000a`
  (3840 × 2560), guards 0x19384c8 / 0x19384d4. Output buffer id 0x2d9 (11 units of 13,271,040 bytes) holds 3840 × 2560 at format code 2.
- **No raw-write-buffer step:** id 0x43e / key 0x57f has seven units of 21,410,048 bytes, about 4,800 rows of the 4K line; the stage needs
  2,888. Raw port check 0x26b9a0. The normal 4K modes write one byte per pixel (0x515b62: format 6 unless the RAW-output word is 2, and
  0x526284 clears that word each frame for every mode but the RAW ones, 0xbbfac8: 0x2820, 0x2830, 0x2880, 0x28c0, 0x28d0). With **RAW output
  over HDMI** the camera writes two bytes per pixel, and the full height would need 25,021,632 bytes: that does not fit, so keep it off.

## Encoder side (`ogfile2560_hs_s_a1m2_v2`, `_v1`, `ogfilesi2560_a1m2_v1`; with 29.97p: `ogfile2560_hs_s_a1m2_v3`, `ogfilesi2560_a1m2_v2`; 59.94p and 50p: `ogfile2560r60_a1m2_v1`)

- Tables: libmpr comb table 0x2d2ca8; av-cam unit-type table 0x3ab234, 686 descriptors at 0x3ab2d4, profiles 0x3c34b4 / 0x3da8b4, clip table
  0x3a9158 (codes 3 / 23); MP4 heights 0x224154 (AVC) / 0x2241a0 (HEVC) (the A7 IV's writer moved by +0x15c4); `m_vpcSt` 0x2e8a50.
- L19: 29 long-GOP descriptors (12 HEVC, 17 AVC) with their profiles, 4 comb rows, clip row, unit row, + the two MP4 heights (code sites,
  guarded by their neighbouring instructions). N19 = without the heights. I19: 4 S-I descriptors, 12 profiles, comb row 9.
- M19 and J19 (`--rate30`) are these two with [29.97p](#2997p-kit-56-2026-12-28) as well: 43 long-GOP and 6 S-I descriptors. H19 (`--rate60`) comes on top of them, with 22 descriptors of [59.94p and 50p](#5994p-and-50p-kit-56-2026-12-28).
- **Unit row 3 := row 2 stays** (as on the A7 IV): the A1 II's 8K class has memory, but its frame-buffer id is 0 and its ES block is the
  alternative of the 4K frame buffer in one 304.7 MB block. So **8K cannot record while applied**.
- av-cam functions are another compile than the A7 IV's (matcher 0x234acc, memory 0x22c9e8, clip 0x1a4134, start block 0x2307fc); the codec
  firmware is byte-identical to the A7 IV's.
- Checked: `emu_mp4_meta.py --build a1m2_400` (416 accepted 4K requests: tkhd / stsd / PROF say 3840 × 2560, stock profile ids, square
  pixels); `run_ogfile_emu_a1m2.py` 28 checks incl. the S-I step on top of L19, 22 with `--rate30` and 14 with `--rate60`.
- **Playback** is expected to work (decode set-up 0x227548 opens the 8K channel 0x47c / 0x47e unless the clip type is 14, as the A7 IV), not
  traced end to end.

## Rear screen and C3 (`lcdfill_a1m2_v1`, `lcdcycle_a1m2_v1`)

- Rear panel: 2,095,104 dots = 1024 × 682 × 3: 3:2 expected (type byte 0x1a1c638, 3; viewfinder 0x1a1c768, 4:3, not changed).
- S16: VDF fit word 0x1faca4 3 -> 0 (fit function 0x1fac50, the A7 IV's byte for byte), and the three frame tables' 3:2-panel 16:9 entries
  (0xf82404, 0xf8247c, 0xf824f4) (0, 38, 640, 404) -> (0, 0, 640, 480). 7 words, 11 guards. 11 emulated cases incl. the A1 II's own frame check.
- C19: raw C3 event 0x2150006 hooked in `process_input_event` 0x1d22164 (movie mode only, the event swallowed); the routine (1,676 bytes) in
  the zero tail of appFw's first segment, 0x4d0d8b0-0x4d0df3c (segment file size 0x4d0d8a5, mapping 0x4d0e000); calls dlsym (.plt
  0x155fe80) -> libsencore `dmm_alloc` / `sen_dma_transfer` / `dmm_free`, the system-mode accessor 0x268eb3c (+0xd508) and the layout wrapper
  0x317926c. Each press writes the fit word, the letterbox constants 0x1fafa4 / 0x1fafa8 and the three frame entries. 77 emulated cases.
- The A1 II's own De-Squeeze Display uses another calculator (0x1fae78): keep it Off.

## The kit

| Step | SHA-256 of `libJit_a1m2_<step>.so` |
|---|---|
| check (`a1m2read_v8`, read-only) | 320ce1e9ae373dd89af43499ada1e806f3aace125e70e1ce3eed4754cdb3fff1 |
| dump (`a1m2read_v8`, read-only) | e778d6896f638e38c0529212e39bf6acefd6f18239bbd9b9ca029218857b7461 |
| **L5 / L6 (`ogsq_a1m2_v5`: the open gate's sensor step)** | 744b8f193c94fb144762923dc97cde29a494da36af51581a3636cac53eac615c / 283d95b54683c4ddae26b0b55cb8b53efef3dad5d70bca487958e72df537b27d |
| **R5 / R6 (`ogh2880_a1m2_v6`: `--real-rows`)** | 2cdb9fd675427a7dc7c84c046d9dd2b5dd8eb3ded98db8b328ad855f000aadc4 / 2df789c777cba5956296ab921b79af6a0940f5e7a83a9487eba92af04f9e6bfa |
| **T5 / T6 (`ogbb_a1m2_v6`: test 5)** | e2424d7bde9143841a793f07bf4ea2d1d76e362ab3936064fc683c2881fabd45 / f550f3906ed61832034aa8a612bbe0ddc48777bd5359d433dbe5d2debf5fb706 |
| **P16 / P17 (`fhband_a1m2_v4`: test 7)** | 6f5ac86a60668f15127fe7fb27c4fb81812c259321a7d3f4dcd640c2784b0fd2 / 8ade4815cfdcdc331a074e3a78592bdcc2602f9e7b1798fca97ce9373c152557 |
| M5 / M6 (`ogm2_a1m2_v2`: test 6 and `open_gate_3x3`) | 26b532fa80c563ddc93aea83588e65ce20006af41fd8654df78d9e8335c9ae46 / 4ff8f0194de1ae20164dd28464889d5084e36182b3a1503bd0d2c7af148b5309 |
| F16 / F17 (`fehold_a1m2_v1`: `--hold-view`) | bd38f3d9ef71ff426f2e9c85394613cba7b77cca8f0483b8450a0bb0cc018d90 / 2d3c1ef67737264768947e3791d40106a466f5fd3b898ad8ed1e5c442abe9211 |
| L16 / L17 (`outsz2560_a1m2_v1`) | 2f09b46b607794fae3479d9bef9f8aad228546012ab145a859025f3a74acbfba / 2f5516ddd577bcc679120a4fef68fe3acc6ff3c292ab28daa238c9c031b56ab4 |
| L19 / L20 (`ogfile2560_hs_s_a1m2_v2`) | 88c96675d996b9c1c4ef54dcbf94bde59e2fc05a848bf6f5f05630ca33eb4d2e / 93c9a6427b098883c79b9e8b19bf4beb6603f6e56fcb70e603db8d084f9f500b |
| M19 / M20 (`ogfile2560_hs_s_a1m2_v3`: `--rate30`) | 0507bab01d477cfccbdd211db0aaa1068a4f5d959c2e92f7376d5672880f276e / fabfb6a5166719ca0848c5baa48ebb2994cbd73844ffad4c60ae25f59c96986e |
| N19 (`ogfile2560_hs_s_a1m2_v1`: `--no-meta`) | 3e6304d5ca9bd42ed6a9e1f14bce71f0dcba0a7d2b03d8db29bd0edfab1669fa |
| I19 / I20 (`ogfilesi2560_a1m2_v1`) | bf3d88bc8bc621007bd51d13d208b8a9350f64e5b91187d00ea4971101c77018 / 0390c9179ce8daa7c273c91bba187118118a3500eec25eac02d8528f2e213d83 |
| J19 / J20 (`ogfilesi2560_a1m2_v2`: `--rate30`) | a2910c0c23fc0bd6983d0debf6da5e829396f4aa53185953474919a618269990 / 00f8ad7e781648b7ef3ba9f30f9244a884235b70940e6db5b76c68f331117ad8 |
| H19 / H20 (`ogfile2560r60_a1m2_v1`: `--rate60`) | 1085e14883106413e86c8e3c230eab302aedd72ae4f4cdae31508b6ad33b9f32 / 057a88e3bead3926709d91843ea57c57897b48036fa55f921105d70e7f95c49c |
| S16 / S17 (`lcdfill_a1m2_v1`) | a4d4c8011c30f06f433b11e2011c1b40d0430f9e13a383fb6272719991a5587d / 3849213c9560131ec523c26f4d55e1c7ab48d094a6687f4039097eaf5fe7b070 |
| C19 / C20 (`lcdcycle_a1m2_v1`) | a42eef38bdea70763faeac4c1d9a5c207fe5eacbe87c3719cbdef83644dda0eb / c3167a72f599033619ca3171c8d77822632934833e158c1d1f78d2e1f7a78c38 |

- The write libraries are the A7 IV helper's code (`helper/readcheck.c`, unchanged since kit 4) built with the A1 II's headers
  (`helper_a1m2/gen_a1m2_write.py`) and constants (`build_a1m2_write.sh`): IMAGER 0x1790350, CTRL_DRVPARAM 0x6cc, REC 0x170, MULTI_REC with
  four stored records in NTSC and PAL variants; av-cam at 0x401000000; the C step with MP_LIB appFw.so. Every library rebuilds byte for byte
  from this repository's own source.
- **Checks that pass (kits 5.6 to 5.8; the open gate's designs and libraries are kit 5.4's):** the camera core's own register routines run in Unicorn for each drive mode: with the new designs the four 4K
  modes send window on, start 87 and 724 × 4 rows (test 7: 287 and 613 × 4), and no other mode changes. `emu_a1m2_write.py` 258 cases (every step: apply, again, put
  back, NTSC and PAL, a mixed-variant camera, lost writes, foreign bytes, null pointers, a missing mode id, guards, the sensor steps against
  each other's states, the C routine's order and a short mapping; other cameras' kits write nothing on an A1 II). `emu_a1m2.py` 38 cases
  (stock NTSC/PAL, applied, 30p and 60p, no screen, no meta, real rows, test 7, three older kits' states, four other bodies, no kernel log named on the command
  line, ...) + 4 other cameras' kits. `a1m2_run.py <step> --selftest` for
  all 31 libraries; `a1m2_apply.py` for every launcher, each also as one simulated session. The resize set-up emulated with the new designs:
  the view keeps the records' size at every margin, so F16 is not needed (9 of 9). The part of the picture that goes into the file, for every version (`emu_fit_rows_a1.py`, [below](#real-rows-the-missing-ratio-kit-57-2026-12-31)); and what a change between 50
  and 60 Hz leaves of each sensor step ([PAL](#a-pal-camera-apply-on-movie-kit-57-2026-12-31)).
- **The restart check** (`restart_log.py`): the kernel log keeps a restart until the battery is taken out, because the power switch only
  suspends the camera. The dump therefore looks at the patch first: if any of it is still on the camera core there was no restart since the write.
  Otherwise only restarts after the write count, and older ones are listed as older. Read back on 34 saved dumps from both bodies. Whether *all* of it
  is there is the other question (below).
- **The closing Movie check** waits for a cable that was out for 8 seconds in a row. The camera leaves USB by itself for 0.8 to 3 seconds when
  a service session ends (52 sessions measured); kit 4 took that for the unplug and read the camera while it was still in Still.
- **The dump** (`a1m2read_v8`): what the check reads, plus the kernel log, the resize view at 0x1612c84 (seen right on a camera, 29 November),
  the picture-window cells and the sensor's register copy with a verdict (stock, test 7, open gate, other).
- **The dump's register check (corrected in kit 5.2).** The sensor's register copy (100 registers) is compared with every column of the
  register matrix, and the closest column names the sensor setting. Kits 5.0 and 5.1 compared it with the matrix of the 4.00 file. The full
  open gate changes eight cells of column 2, and two of the new values (window on, high bits of the row count) are those of column 1
  (0x7e0, 0x7e2: the 1.125x crop of 4K at 120p): column 1 came out ahead by 81 to 79, and the line that says what the window registers were last set to was left out (found by
  jacky5ting-ops, issue 4). The check now reads the matrix in the camera's memory. It trusts that only if it is the file's everywhere but in
  those eight cells, and otherwise falls back to the file's. Column 2 then has 87 of 100 (the other 13 hold values of the moment). The report
  shows the result against the file's matrix beside it when the two differ. The self-test rebuilds the tester's numbers from a model of the
  camera's memory.

## The runs so far

What each run showed, read again with the row count above. Where the notes of the time drew another conclusion, that conclusion was wrong and
is named here.

- **Run 1 (kit 1, 26 November 2026; the whole open gate).** Every step DONE. In MOVIE the picture sat too high with a purple/black band at the
  bottom; about 15 seconds later, or at once at record start, the camera restarted: a data abort at 0x509c76, the forced 'S-Ele Refresh ng'
  exception. The lower part of the frame never arrived because the sensor was not asked for it. Two other candidates of the time are ruled
  out: the resize set-up's first-scaler override (emulated: it never changes the size here) and a too small raw buffer (traced: the
  normal 4K modes write one byte per pixel, about 12.8 of the unit's 21.4 million bytes).
- **Run 2 (kit 2, test 0: the three autofocus cells and the read-out length).** No restart; fine stripes about every 30 rows and a magenta
  cast. *"The sensor honours the full-height window"* was wrong: the stripes come from the autofocus rows, and the picture had not moved.
  patrickronaghi's tripod comparison showed it (issue 2 of this repository).
- **Run 3 (kit 3, test 5, 28 November).** Four applies, four restarts within seconds of MOVIE. *"The 4K sensor mode never gives a frame taller
  than 16:9, whatever the window registers say"* was wrong: the picture's own window registers had not been touched.
- **Runs 4 and 5 (kit 4, the mode swap at 24p and at 30p, 29 November).** Five restarts in the logs, each 4 to 12 seconds after the cable came
  out, as MOVIE live view started. The swap waited for two picture rows too many (last row 2252 where the frame ends at 2250) and kept the 4K
  modes' autofocus layouts, which wait for row 2724; its records also named 118 autofocus rows as the first count where mode 0x5020 has 161.
  So these restarts do not say whether the camera core accepts the live-view sensor mode in a 4K movie mode.

- **Run 6 (kit 5.0, 25 December 2026, jacky5ting-ops, issue 4; from the phone app, the camera on a table).**
  - *Test 7:* a 3840 × 2160 clip with a strong blue cast and fine bands; the framing seemed to move. The dump: window on, first row 83, 2,452
    rows, as written.
  - *The open gate:* a 3840 × 2560 clip, strong blue bands from beginning to end, no restart in the dump that followed. The resize set-up's view was the
    design's: crop 4320 × 2880, first scaler 4320 × 2430, output 3840 × 2560, drive mode 0x8c0. So the taller frame passes the whole path; what is
    wrong is already in the picture the sensor sends, because test 7, which changes nothing after the sensor, shows the same.
  - *APS-C with it applied:* 3840 × 2560 without the bands, stretched vertically. The crop's 24p mode is 0x8c1 and has a window of its own, which the kit does
    not touch; its 16:9 picture then goes through the later steps' 3840 × 2560 ([below](#the-aps-c--super-35-crop-2026-12-27)).
  - *Test 6:* 22 of 22 places read back; a restart on switching to MOVIE, the forced 'S-Ele Refresh ng' exception; stock afterwards. The rows are balanced
    this time, so the live-view sensor mode does not run under a 4K movie mode for another reason. Not followed up: the window route records.

- **Run 7 (kit 5.2, 26 December 2026, jacky5ting-ops, issue 4).** Test 7 alone, 144 frames at 23.98p. Every place written and read back, no
  restart. The view moved up by about 200 of 2,160 output rows (9.26 %; 9.22 % planned). No blue cast and none of the bands of 8 sensor rows. Left:
  a warmer cast and fixed yellow and blue bands about 27 output rows apart. They stopped there, as the kit told them to, so the open gate of
  kit 5.2 has not run. Maximapple pointed at the table fields that test 7 leaves at stock (LC [4], stream-0 [11], crop [3]); the record's copy
  of crop [3] is the row the map goes by. *"A clean test 7 before the open gate"* was wrong: that test could not be clean.

- **Run 8 (kit 5.3, 26 December 2026, jacky5ting-ops, issue 4; from two Android apps that carry the published files).** The full open gate, twice. All
  six steps DONE and read back; then the live image broke up and the camera restarted, with the forced 'S-Ele Refresh ng' exception, and was stock
  afterwards. 17.2 seconds passed between the end of the USB connection and the exception. The rows are balanced, so that count does not explain it;
  the table above has what kit 5.3 had changed, and [the columns](#the-columns-of-a-half-kit-58-2027-01-02) are the most likely reason. The camera's logs hold no line for a mode switch or for the start of a recording (15 kernel logs of
  A1 II runs; Maximapple came to the same from the firmware), so whether REC had been pressed is not known. The kit now asks for 15 seconds of live
  view first.

- **Run 9 (kit 5.4, 26 December 2026, jacky5ting-ops, issue 4; from Android): clean.** The whole open gate (L5, L16, L19, I19, S16, C19), applied twice.
  - *The clips:* two of 180 frames, XAVC HS 4K at 23.98p, HEVC 4:2:2 10-bit, 3840 × 2560. No restart in either run. Measured on all 360 frames: none repeated,
    brightness steady within 4 of 1023, the average colour within 6 of 1023 of neutral, picture to the last row and column. The bands of 8 sensor rows:
    0.03 of 1023 in one clip and 0.001 in the other.
  - *Two faint fixed patterns* are left, both below the grain of a single frame (1.8 to 3.5 of 1023): one every 26.7 output rows = 60 sensor rows, the repeat of
    the autofocus rows, about 0.1; and one every 7.1 output rows = 16 sensor rows, 0.34 in one clip and 0.07 in the other. Row 87 is 7 above a multiple
    of 16, and every one of Sony's own starts (527, 799, 1343) is 15 above one, so the second pattern may be ours. (It is, and the first one is the camera's own: see the A1's clips below.)
  - *The dump in Movie:* window on from row 87, 2,896 rows; resize view 4320 × 2880 -> 4320 × 2430 -> 3840 × 2560 in drive mode 0x8c0. Of the steps' 30 places on
    the camera core 28 read exactly our value; the report marks the other two as filled in by the camera at run time, which in every saved read-out were
    stored records. The encoder side held all 107. The clip's own data: 9,504 µs of read-out against 8,020 µs in a stock clip, which is 2880 / 2430; the
    focus tag says manual. SteadyShot, ISO and lens were not stated.
  - *After a sleep:* the second dump was taken after the camera had been suspended (kernel log: "CPU3: shutdown", then "Enabling non-boot CPUs"; whether by
    power saving, the monitor or the power switch is not known). The camera core was back at stock in every place, with it the output size and
    the screen. The encoder side still held all 107. So a sleep undoes only a part, and the kit asks for power saving to be off.

- **Run 10 (kit 5.5, 28 December 2026, jacky5ting-ops, issue 4; from a repackaged Android app for several cameras, with the files of our app 5.5): clean, and with a stock clip to compare.**
  - *The clips:* five at 23.98p in XAVC S-I 4K (H.264, 4:2:2 10-bit, all-intra), so I19 works on a camera. A wall, stock and open gate (288 pictures each); AF-C, with a PDMOVIE motor on a manual-focus lens
    (540); SteadyShot on (672); and one take of 3:02 minutes (4,368). Measured on every picture of the four open-gate clips: none repeated, every time step 1001/24000 s, no jump in brightness; in the long take the
    picture keeps its place to within a row. C3 cycled the preview on the rear screen.
  - *The wall, stock beside open gate:* the stock picture lies inside the taller one at the same scale, 197 rows from its top. On the same part of the wall the colours agree within 0.8 of 1023. No fixed coloured dot in either
    clip, and the taller one flickers no more than stock.
  - *The fixed patterns:* every 26.7 output rows 0.140 of 1023 in both clips, so this one is the camera's own. Every 7.1 output rows (16 sensor rows) 0.145 with the open gate and 0.008 in stock: this one is ours, as the A1's
    clips had shown, and it is far below the grain. Weaker ones every 13.3, 8.9, 6.7, 5.3 and 4.4 rows are the same in both.
  - *The closing check* of the second of two applies found all 137 places in place, no restart and the preview at 3:2, before the clips were made. That of the first could not start: something in the app had taken the
    Python package `pmca` away during the run (`ModuleNotFoundError`). The script said that it was not known whether the steps were still in place, further up, and the app showed exit code 0
    ([changed since](#the-end-of-an-apply-and-ten-lines-less-kit-56-2026-12-28)).
  - *Not shown:* autofocus with a native lens, and playback in the camera. They have not judged how well SteadyShot and the tracking work.

- **Run 11 (kit 5.6, 28 December 2026, jacky5ting-ops, issue 4): 59.94p, clean.** Three clips in H.264, 4:2:2 10-bit: one in XAVC S 4K (207 Mbit/s, 1,110 pictures) and two in XAVC S-I 4K (567 and 569 Mbit/s,
  1,080 and 1,110). Measured on every picture: 3840 × 2560, every time step 1001/60000 s, none repeated. In an earlier session of that day, from Android, M19, J19 and H19 said DONE, and the closing check found no
  restart. With a shutter speed of 1/48 s every picture came twice, with 1/125 s and 1/250 s none did. That is most likely the camera's own way, because 1/48 s is longer than one picture lasts; no stock clip was compared.
  - *Not shown:* XAVC HS 4K at 59.94p (it records on an A1), sound, a long take, 50p.

- **Run 12 (kit 5.6, 30 and 31 December 2026, marcusguacamole, issue 5; a second A1 II, from macOS).**
  - *Set to NTSC:* six steps DONE. Clips in XAVC S-I 4K at 23.98p (4:2:2 10-bit), the longest 1:17 minutes, with a Tamron 35-150 mm: 3840 × 2560, and right by their own look on a computer. The lens's autofocus "seems to work
    perfectly", and every SteadyShot mode looks right to them. No restart seen. The closing check did not finish, and no clip was sent.
  - *Set to PAL, applied on STILL,* twice: L5 took the NTSC form. In MOVIE 18 of its 22 places, the other steps whole; no restart, no crash record. The first runs on a PAL camera that anyone has reported ([what they showed](#a-pal-camera-apply-on-movie-kit-57-2026-12-31)).
  - *Set to PAL, applied on MOVIE* at 25p in XAVC S-I 4K, twice, the second time with the battery out before and the switch on MOVIE from the start: L5 took the PAL form, every step was DONE, and the closing check in MOVIE found all 137 places in place; resize view 4320 × 2430 -> 3840 × 2560 in drive mode 0x820. No restart.
  - *Not shown:* a clip at 25p.

**The A1** (same sensor, its own kit). On 28 December it made a clean 3840 × 2560 clip of the whole 3:2 picture with these sensor values (rrm30008, issue 2 of the A1 kit; its kit 0.13, full frame,
XAVC HS 4K at 23.98p, no restart), with a stock clip of the same scene beside it. That answered what the A1 II's clips of 26 December could not, because they had no stock clip beside them:

- The stock picture lies inside the taller one at the same scale, 197 rows from its top and 203 from its bottom, and the colours agree within 4.3 of 1023.
- On a plain wall the pattern every 60 sensor rows (26.7 output rows) is in the stock clip too: 0.043 of 1023 against 0.042. **The one every 16 sensor rows (7.1 output rows) is ours:** 0.025 in Y and 0.03 in Cr,
  against 0.004 and 0.000. It is far below the grain, so the first row stays 87. If it ever matters, the next row to try is 95: 15 above a multiple of 16, and its rows 95 to 5886 lie inside Sony's 82 to 5889.
- One magenta dot, 3 to 4 pixels, stands in the same place through the whole clip, and the stock clip has nothing there. Most likely it is a faulty pixel of that sensor: the camera corrects those from lists laid out for its
  16:9 picture. In clip B of run 9 we found none; the many edges of clip A would hide one.

Earlier on the A1: on 27 December, with kit 0.12, 3840 × 2560 without a restart, but in its APS-C / Super 35 crop, which does not use these values. Before that test 5 restarted too; the ladder's rung 0 ran and rung 16
restarted, which is the row count above.

## Not known yet

- Whether an A1 II records 3840 × 2560 at 29.97p, as A1s do ([below](#2997p-kit-56-2026-12-28)), and whether any camera does at 50p ([below](#5994p-and-50p-kit-56-2026-12-28)). *59.94p is answered by run 11.*
- Bright dots in dark pictures. With the open gate an A1 shows hundreds, because it still takes the list of faulty pixels made for the 16:9 picture (issue 4 of the A1 kit). It may well be the same here.
  On a bright wall this A1 II shows none, stock or open gate (run 10); a clip with the lens cap on would tell.
- How well the autofocus of a native lens works at full height (its layouts stay stock, as on the bodies whose open gate works; run 12 has a tester's word that it does), and how well SteadyShot holds the taller picture; takes of more than three minutes, heat.
- A clip at 25p (run 12 shows the live view with everything in place), and XAVC S 4K at 23.98p; playback of 3840 × 2560 clips.
- The picture's proportions against a still photo of the same scene.
- *Most likely answered on 2 January 2027:* why kit 5.3's open gate restarted the camera ([the columns](#the-columns-of-a-half-kit-58-2027-01-02)).
- Why the mode swap restarts the camera. Open differences, from Maximapple's reading in issue 4: the third fields of the 0x28 and 0x3c rows,
  32 fields of mode 0x5020's autofocus layouts, and the 23.976p timing row, which is built by the stock rules (29.97p uses a stock row).
- The real-rows alternative [in its corrected form](#real-rows-the-missing-ratio-kit-57-2026-12-31) on an A1 II. (On an A1 it recorded, and showed no more detail than L5.)

## 29.97p (kit 5.6, 2026-12-28)

hehemetaball-stack asked for it (issue 3 of the A1 kit) and named what was missing: the encoder steps covered 23.98p and 25p only. `apply --rate30`, or `open_gate_apply_rate30`, runs M19
in L19's place and J19 in I19's. **Both record on two A1s;** from an A1 II nobody has reported 29.97p.

- **Sensor side: nothing to add.** Drive modes 0x820 and 0x2820 (29.97p) are two of the four that L5 changes, with the same values as 0x8c0 and 0x28c0. The sensor itself runs
  at twice the file's rate there, 59.94 pictures a second ([why](#5994p-and-50p-kit-56-2026-12-28)). One picture has 5,056 line periods (6,320 at 23.98p, 5,888 on a PAL camera), and the taller one sends 3,189 rows. The data in an A1 II's clip put the
  read-out of the taller picture at 9.5 ms, and it has 16.7.
- **Encoder side: two designs that hold the plain ones.** The camera looks up its encoder set-up by format, size and frame rate, and 29.97p has rows of its own.
  M19 (`ogfile2560_hs_s_a1m2_v3`) is L19's 107 places with the same bytes, and 48 more: 14 long-GOP descriptors (43 instead of 29) and 34 places in their profiles.
  J19 (`ogfilesi2560_a1m2_v2`) is I19's 17 places, and 8 more: 2 XAVC S-I descriptors (6 instead of 4) and 6 places in their profiles. As in stock at this rate, one encoder core
  works on a long-GOP stream and both on XAVC S-I. The memory blocks are those of 23.98p, and the bit rates stay the menu's.
- **In the menu** 29.97p is in XAVC S 4K and XAVC S-I 4K only, and so is 25p on a PAL camera. XAVC HS 4K has 23.98p, 59.94p and 119.88p. The table rows of XAVC HS at 29.97p are changed as well, but no menu asks for them.
- **On top of the plain open gate** M19 writes only its 48 further places and J19 only its 8. L19 on a camera that holds M19 says NOTHING TO DO. M20 puts back L19, N19 and M19, and J20 puts back I19 and J19, so the put
  back runs J20 and M20, whatever was applied. L20 and I20 are kept as the plain steps' own put backs; after M19 or J19 they would leave the further places.
- **Checked** on the A1 II's own code: 22 emulation checks (every changed descriptor is found at 3840 × 2560 and at no other size; other rates, formats and 8K answer as before; the memory of every row fits the 4K class's
  blocks; the start blocks; the MP4 headers), and 34 more emulated write cases.
- **On a camera:** two A1s record 3840 × 2560 at 29.97p, in XAVC S 4K and XAVC S-I 4K (issues 2 and 3 of the A1 kit). An FX2 (pull request 36 of its kit) and an FX30 (issue 44 of the Patch Kit) had done so before, with the same kind of encoder step.

## 59.94p and 50p (kit 5.6, 2026-12-28)

jacky5ting-ops asked for it (issue 4). `apply --rate60`, or `open_gate_apply_rate60`, runs the steps of `--rate30` and then one more, H19 (`ogfile2560r60_a1m2_v1`). **It records on an A1 II** (run 11) **and on an A1.**

- **Sensor side: nothing to add here either.** For full-frame 4K at 59.94p and 50p the camera's mode chooser (0x50aefc) takes drive mode 0x820, or 0x2820 with RAW output, as it does for 29.97p. L5 changes both. By the timing
  tables the sensor runs at 59.94 pictures a second in these modes, also when the file has 29.97. One picture has 5,056 line periods (5,888 at 50p), and the taller one sends 3,189 rows.
- **Encoder side:** 22 descriptors of 59.94p and 50p (14 XAVC S, 6 XAVC HS 4:2:0 10-bit, 2 XAVC S-I) and their profiles, 148 places, all in av-cam.bin, none of them a place of another step. Both encoder cores work on
  one picture, 1,280 rows each, as Sony's own 3840 × 2160 entries at 119.88p and 100p do it. XAVC S and XAVC HS get Level 6,
  the lowest whose picture size holds 3840 × 2560; XAVC S-I keeps its level, as at 24p. The bit rates stay the menu's.
- **Left out:** XAVC HS 4K at 4:2:2 10-bit (#401, 402, 440, 441, 551 and 552). At these rates its encoder keeps one reference picture more and needs a block of 59.0 MB for 2,560 rows; the 4K class has 50.8. The camera finds no entry
  for 3840 × 2560 there. An A1 that tried to record in it froze: the recording stayed at 0:00, and the menu and USB did not answer until the battery was out for 10 seconds (issue 2 of the A1 kit).
- **Order:** H19 goes on after M19 and J19 and comes off before them (H20, J20, M20). The put back always runs H20; `putback-3x3` does not, because `open_gate_3x3` never has it. `--rate60` is refused together with `--no-si` and `--no-meta`.
- **Checked** on the A1 II's own code: 14 emulation checks (every changed descriptor is found at 3840 × 2560, the ones left out are not, 736 other requests answer as before; the memory of every row; the start
  blocks with 1,280 rows for the first core; the MP4 headers), and 19 more emulated write cases.
- **The load,** for the record: each core gets 295 million pixels a second, against 498 in Sony's own entries for XAVC S and XAVC HS. In XAVC S-I it is 1.11 times Sony's largest S-I entry (4096 x 2160). The sensor side delivers
  746 million a second, against 1,258 for 8K at 29.97p and 994 for 4K at 119.88p.
- **On a camera:** the stages between the sensor and the encoder keep up. No picture is repeated in the three clips of run 11 in XAVC S 4K and XAVC S-I 4K (3,300 pictures) and in an A1's clip in XAVC HS 4K (1,290).
  Not known: longer takes, and 50p.
- **Corrected: the frame rates of the drive modes.** Until now these notes took the clock of the timing tables for 36 MHz, and so gave the drive modes half their real frame rate. It is 72 MHz. A row of the full-frame 4K
  read-out takes 237.5 of its ticks, which is 3.30 µs. That is what an A1 II's clips say themselves: 8,020 µs for the 2,430 rows of stock, 9,504 µs for the 2,880 of the open gate. Read-out times measured in a
  [lab](https://www.cined.com/sony-a1-lab-test-rolling-shutter-dynamic-range-and-latitude/) fit it as well. So mode 0x820 runs at 59.94 pictures a second and 0x8c0 at 47.95. Mode 0x7e0, a 1.125x crop, runs at 119.88: it belongs to 4K at 120p, not to 60p and 30p.

## What can freeze the camera (kit 5.7, 2026-12-31)

An A1 froze in XAVC HS 4K at 59.94p with 4:2:2 10-bit ([above](#5994p-and-50p-kit-56-2026-12-28)). That setting is not special. It is one of many without an entry in the encoder tables, on the A1 II as on the A1.

- **Why there are so many:** the size that the camera asks its encoder for stands in one table row for each format (`g_videoParamComb` in libmpr.so, rows 0, 2, 5, 7, and 9 for XAVC S-I). The frame rate has no part in it. So
  after an apply the camera asks for 3840 × 2560 at every frame rate, and finds an entry only where a step has changed one.
- **In emulation** (the A1 II's own search routine over its own tables, asked for 3840 × 2560 with each stock 3840 × 2160 entry) it finds one in the settings that the kit names, and nothing in any other:

| After | Finds an entry | Finds none |
|---|---|---|
| `apply` | 23.98p, 25p | 29.97p, 50p, 59.94p, 100p, 119.88p; every S&Q entry |
| `apply --rate30` | 23.98p, 25p, 29.97p | 50p, 59.94p, 100p, 119.88p; every S&Q entry |
| `apply --rate60` | 23.98p, 25p, 29.97p, 50p, 59.94p | XAVC HS 4K 4:2:2 10-bit at 50p and 59.94p; 100p, 119.88p; every S&Q entry |

- **On a camera** only the A1's one case has been seen. What the camera does after an empty answer was not traced, so the kit says *can freeze*.
- **`--no-si`** leaves row 9 at stock, so XAVC S-I 4K still finds Sony's own 3840 × 2160 entry, while the stage before the encoder makes 2,560 rows. That is no such dead end, but it is not set up either.
- **What changed in the kit:** `not_set_up()`, `freeze_warning()` and `record_in()` in `a1m2_apply.py`, and the same words in the window and in the app.

## A PAL camera: apply on Movie (kit 5.7, 2026-12-31)

A PAL A1 II, applied on STILL and then set to MOVIE, held 18 of the 22 places of L5. Applied on MOVIE at 25p, it held all 22 (marcusguacamole, issue 5: two runs each way, with their dumps). The four places are the stored records of the four 4K
modes. Read in the code, and run in emulation:

- **With still images the camera runs at 60 Hz,** whatever *NTSC/PAL Selector* says. The mode-change code takes the camera's own setting for Movie, S&Q, playback and the rest, but NTSC for the stills live view (0x52575e,
  behind a flag that is set once at start-up (0x501896 -> 0x1938444; 1 in all 39 saved dumps)). So a PAL camera changes its system on every way between the two. An NTSC camera never does.
- **On a change** (wanted 0x1a0737c against present 0x1a0737b, called from 0x526432 and 0x5264d6) 0xb9c926 calls the method 0xa1029c, and that runs the calculator 0x132320 for all 44 drive modes again, from the tables in memory. Ours are
  among them. So the new records have our window, band row, autofocus rows and read-out length, now with the 50 Hz timing.
- **What gets lost** is the vertical step of the picture, +6/+7 of the record. The calculator can only write a whole number there: 2/1 comes out where the open gate has 27/16. This is the one thing in L5 that no table holds.
- **What that does:** the resize calculation then takes the middle 2,430 of the 2,880 rows for the file (the [next section](#real-rows-the-missing-ratio-kit-57-2026-12-31)). The tester's dumps hold the camera's own result: 4320 × 2050.3 of the first scaler's 4320 × 2430,
  from row 189.8, and in the second run, with SteadyShot's cut on top, 1,822.7 rows where the right state has 2,160.3. So a clip would hold the normal 16:9 picture, 1.185 times too tall. None was sent.
- **Checked in emulation,** with the calculator and the method above, for every sensor step on both bodies: at each change, to 50 Hz and back, L5 and R5 lose these two bytes in each of the four records and nothing else. T5 keeps
  every byte (it has the stock ratio on purpose), and P16 does not touch the records. For the tester's first dump the emulation gives the four records byte for byte.
- **Visiting Movie before the apply** is no way out: back in still images the camera is at 60 Hz again.
- **What the kit does.** `a1m2_apply.py` says where the camera has to stand, for NTSC and for PAL (`ON_STILL`, `ON_MOVIE`). The closing check knows the state as *worked out again* (`worked_out_again()` in `what_it_says.py`), and says what it means
  instead of naming four odd places. A second apply or a put back over it writes nothing: the library finds *neither timing variant*, and the script says why (`neither_form()`). `check_readonly` alone still says READY there.
- **Not built:** a step that repairs the state, or one that survives the change. The second needs code in the camera's own calculation.

## Real rows: the missing ratio (kit 5.7, 2026-12-31)

A fault of ours, found while reading the PAL dumps. The first scaler of R5 does not squeeze the picture, so we had left the ratio in its stored records at the camera's own 2/1 over 2/1. But the camera uses that ratio
once more. Its resize calculation (0xbced5c, called from 0x5221cc) works out from it which part of the first scaler's picture has the shape 16:9, and hands that part to the last scaler. The output size is set
elsewhere, and stays 3840 × 2560.

| Version | +4 to +7 | It takes | The picture |
|---|---|---|---|
| stock, test 5 | 2/1, 2/1 | 4320 × 2430 of 4320 × 2430 | right |
| the open gate (L5) | 2/1, 27/16 | 4320 × 2430 of 4320 × 2430, which hold all 2,880 rows | right |
| real rows until kit 5.6 (`ogh2880_a1m2_v5`) | 2/1, 2/1 | the middle 4320 × 2430 of 4320 × 2880 | 16:9 framing, 1.185 times too tall |
| real rows since kit 5.7 (`ogh2880_a1m2_v6`) | 2/1, 27/16 | 4320 × 2880 of 4320 × 2880 | right |

- **How it was checked:** `modding/a1m2/emu_fit_rows_a1.py` runs the camera's own set-up and its own calculation on the records of each version, NTSC and PAL. Where a tester's dump holds the camera's result
  (ten words at 0x1950578), it is the same: in all four dumps of issue 5, two of them in the state of the section above, three with SteadyShot's cut on top.
- **On a camera:** one A1 ran both forms at 23.98p in XAVC S 4K, set to NTSC (hehemetaball-stack, issue 5 of the A1 kit; their measurements, no clip was sent). *The old one,* on 30 December for six seconds: no restart, every place in place; the shape went
  unnoticed that day, by us as well. Measured later, it was 1.18 to 1.19 times too tall. *The new one,* on 31 December for 11 seconds: 264 pictures, no restart, all 22 places in place, no bands, no colour cast. Its shape agrees with a clip of L5 from
  the same position to about 0.01 %, and the camera's own data say 4320 × 2880 of 4320 × 2880. On an A1 II neither has run.
- **No more detail than L5:** not at 3x magnification, and not in the mean of 64 pictures either. That is one indoor scene with one lens (FE 28mm F2), so not the last word, but L5 stays the one to use. Nobody has reported long takes, 29.97p, 59.94p, XAVC HS or
  XAVC S-I with R5.
- **What changed:** the design, and the libraries of R5 and R6. Two bytes in each of the four stored records are new. Every other library is the file of kit 5.6.

## The columns of a half (kit 5.8, 2027-01-02)

A fault of ours in test 5, found while comparing the versions that restarted a camera with those that run. The camera makes each picture in two halves, left and right, and each half has a picture record of its own. In the 4K modes:

| Place in the record | What it holds | Left half | Right half |
|---|---|---|---|
| +0x55e | the first column that the half hands on | 0 | 16: the halves overlap |
| +0x562 | the last one | 1,183 | 1,295 |
| +0x62e | the last column that the later stages wait for, counted from 0 | 1,183 | 1,279 |
| +0x6b0 | how many they wait for | 1,184 | 1,280 |

So (+0x562) - (+0x55e) + 1 = (+0x62e) + 1 = (+0x6b0). That holds in all 140 halves of Sony's own movie modes that we read, on 13 cameras. Our builder had taken +0x55e for a row: the one on which the first stage starts, rounded up to a
multiple of 16. That fits the four records it was fitted on, and gives the right 16 for a stage that starts on row 14, as in stock. It is no rule: in this camera's own mode 0xaa0 the stage starts on row 18, and the column is 16. Our check against the
other modes should have shown that, but it left out every rule with a rounding in it.

| Version | The first stage starts on row | +0x55e, right half | Columns handed on, of 1,280 | On a camera |
|---|---|---|---|---|
| stock, the open gate (L5), real rows (R5), test 7 | 14 | 16 | 1,280 | run |
| kit 5.3's open gate (`ogsq_a1m2_v4`) | 18 | **32** | **1,264** | restarted, twice |
| test 5 until kit 5.7 (`ogbb_a1m2_v1` to `_v5`) | 458 (v1: 464) | **464** | **832** | v1 restarted; v2 to v5 not run |
| test 5 since kit 5.8 (`ogbb_a1m2_v6`) | 458 | 16 | 1,280 | not run |

- **What happens then:** the later stages wait for columns that never come, so the picture is never finished. After 11 frames the camera core stops on purpose, and the camera restarts. Missing rows end the same way.
- **What speaks for it:** the first kits' open gate had every column and too few rows, kit 5.3's every row and too few columns. Both restarted the camera. All 12 runs of our versions with too few columns, on both bodies, ended in a restart (ten of them had too
  few rows as well). Before two of those restarts the dark screen of an A1 showed something on the right: two vertical bars (test 5) and two grey lines (the ladder's rung 16).
- **What it does not show:** no run has had this number changed alone. So it is the most likely reason for kit 5.3's restarts, not a proven one. The mode swap (M5) has all its rows and columns (896 of 896), and restarted too: that one is not explained.
- **What changed in kit 5.8:** the design, and the libraries of T5 and T6. In the right-hand record of the 4K pair, and in that of the pair for RAW output (672 of 1,120 columns before), +0x55e stays the camera's own: two bytes in each. Every other library is
  the file of kit 5.7. The builder now checks the columns of both halves in every design (`columns()` in `modding/a1m2/a1_rows.py`), and its rounded rules against every movie mode.
- **How it was checked:** the rows, the columns, the sensor registers and the part of the picture that goes into the file, each from the camera's own tables or code, NTSC and PAL. Test 5 passes all of them, and has not run on a camera.

## The end of an apply, and ten lines less (kit 5.6, 2026-12-28)

Both come from jacky5ting-ops's report on the A1 II's kit 5.5 (issue 4).

- **The exit code.** 0: every step says DONE or NOTHING TO DO, and the closing check, if there is one, says "in place". 1: the run stopped before that. 3: the steps are applied, but the closing check found something else,
  could not start or did not finish. (2 is a wrong option.) Until kit 5.5 the runs of the last kind ended with 0. And if the check had not finished, the sentence that said so stood above many other lines. Now it is the last thing that
  the script prints: APPLIED, BUT NOT CONFIRMED. The window and the phone app show the code.
- **`!! read failed -21`.** Every write step first reads some of the camera's files for the report, by a fixed list of names. Ten of them, `/proc/driver/pcie/0` to `4`, `pcie_c`, `pcie_i`, `pcie_n`, `pcie_m0` and `pcie_m1`,
  are folders, and reading a folder as a file ends with -21. It is harmless and has nothing to do with the step: an open gate of six steps showed 60 such lines. The libraries are the same and still try, so
  `readcheck_result.txt` has the lines. The report leaves out exactly these (`problem_lines()` in `what_it_says.py`). Any other failed read is still shown.

## 8K at 3:2: what stands in the way (2026-12-28, read, nothing built)

jacky5ting-ops asked for it as well (issue 4).

- **Time.** The 8K modes (0x280 at 29.97p, 0x2c0 at 23.98p) read every row. The whole height needs 5,814 rows for the picture and about 467 for autofocus, about 6,281 together. At 23.98p a picture has 6,580 line periods: that
  would fit. At 29.97p it has 5,264 and at 25p 5,888: with the camera's own timing that does not.
- **Memory.** The raw buffer of 8K is two units of 42,128,640 bytes, exactly 8640 × 4876 rows. The whole height needs 8640 × 5776, 49,904,640.
- **Encoder.** 7680 × 5120 has 39.3 million pixels. The HEVC levels up to 6.2 allow 35.7 million, and the camera's 8K entries are made for 4,320 rows. 6480 × 4320 would stay below that, and so would the 3:2 picture squeezed into an
  ordinary 7680 × 4320 file.
- **Not beside the 4K open gate:** that one hands the memory class of 8K to the 4K modes. An 8K open gate would need an encoder step of its own.

## How "in place" is decided (kit 5.5, 2026-12-27)

Until kit 5.4 one place on the camera core that held a value of ours was enough for "in place": `in_place()` in `a1m2_run.py` asked only whether there was
any. With one place right, and all the others at stock, foreign or not read, the closing check would have said that the steps are still in place.
Maximapple found it by reading the code, jacky5ting-ops asked for full agreement (issue 4 of the A1 II kit). No camera has shown such a state: a restart
and a sleep both put the whole camera core back.

- **Two questions, two answers.** *Did the camera restart or sleep since the write?* One value of ours that is still on the camera core is enough to say
  no (`any_left()`, `restart_log.py`: "no restart"). *Is everything there?* takes every place (`steps_held()` in `what_it_says.py`). The closing check says
  "in place" only if both say so.
- **What is compared.** Each step has its design file, the one its library was built from. `steps_held()` takes every place that the read-out covers and that a
  design writes, and compares it byte for byte: on the camera core, the four rows and the MP4 heights in libmpr.so, and av-cam.bin by its count. The four stored
  records count as a whole, in the NTSC or the PAL form. The report gives the numbers per step: L5 22 places, L16 1, L19 107, S16 7.
- **What it can say.** *In place*: every place of every step holds its value. *Partly*: some do not; they are named, with what they hold instead. *Mixed*:
  whole steps are there, but the sensor side, the output size and the encoder side do not belong together, for example after a sleep. *Not known*: a place
  could not be read. *Stock*, *encoder side only*: as before. *Worked out again* (since kit 5.7): [a PAL camera](#a-pal-camera-apply-on-movie-kit-57-2026-12-31) has changed between STILL and MOVIE. For everything but the first the closing check stops with a box, says not to record like
  this, and asks for the battery to come out and a new apply. It never applies anything again by itself.
- **The C3 preview** writes the screen step's places itself: all of them, with the values of its state. A preview left at 2:1, 2.25:1 or 2.4:1 therefore counts as
  in place, if every screen word that was read fits that one state (`preview_state()`; the states come from the routine's design file). The lines then say where the
  preview is. The routine as shipped was pressed in emulation from every state: it leaves exactly these words and changes no others.
- **After a sleep** a press of C3 changes nothing on an A1 II (on an A1 it puts the screen back at 3:2, on its own). So after a run that changed more than the screen, the screen's places do not
  count as a sign that the camera core has not started again (`any_left()`), and the report still says that the camera slept.
- **What it does not look at.** The steps for XAVC S-I (I19, J19) and the C3 preview (C19) change places that neither read-only library reads. M19, the encoder step with 29.97p, holds L19's
  107 places with the same values and 48 more: the 107 are compared, the 48 are not. The 148 places of H19, the step for 59.94p and 50p, are not compared either. The report says so.
- **Checked.** The kit's own check and dump libraries ran on an emulated camera: 28 states of the kit in NTSC and PAL, 72 cases with one single place put
  to stock or to a foreign value, 14 with a page that cannot be read. All 114 are named right. The 26 saved read-outs of testers' cameras that hold values of a
  kit (both bodies) agree in full with the design versions of their time, so the rule raises no false alarm on real read-outs. A camera fills in some
  fields of the stored records by itself while it runs. In the 60 saved read-outs that show such a record none of those bytes is one that the record is
  judged by, and laid over the present design each of them still reads as in place. The first camera to run this rule will be a tester's.

## The APS-C / Super 35 crop (2026-12-27)

The open gate changes the full-frame 4K modes only: 0x820, 0x2820, 0x8c0 and 0x28c0, column 2 of the register matrix. The crop has drive modes of its own, and
they are easy to get into: *APS-C S35 Shooting* stands on *Auto* or *On*, and on *Auto* an APS-C lens is enough.

| Drive mode | Column | What it reads | Used for |
|---|---|---|---|
| 0x8c1, 0x821 | 5 (sensor mode 0x12) | 5760 × 3240, every pixel, from row 1341, left margin 1476 | 4K: 0x8c1 at 23.976p, 0x821 at 29.97p and 59.94p, and most likely at 25p and 50p on a PAL camera, as 0x820 in full frame |
| 0xbc1, 0xb21, 0xae1; 0xaa1 | 6; 7 | the same area, 2 × 2 and 3 × 3 binned | HD |
| 0x5001, 0x5201, 0x5401, 0xc010, 0xc110; 0x5021, 0x5004 | 12; 11 | 5616 × 3744, 6 × 6 and 3 × 3 binned | stills live view |

- **What happens there.** The sensor side of the open gate does not touch these modes, so the camera reads its normal 16:9 crop. The first scaler makes 4336 × 2438
  of it, and the steps for the output size and the encoder then make 3840 × 2560 of that: the normal picture, 2560 / 2160 = 1.185 times too tall. Seen on an A1
  on 27 December: mode 0x8c1, 4336 × 2438 -> 3840 × 2560. The A1 II's clip of 25 December fits it; no dump was made in that state.
- **How the kit sees it.** The resize set-up's view holds the drive mode. In all 34 saved dumps of both bodies with a mode of the table there, the sensor's registers
  are closest to the column of the same mode, so the two are only used together (`crop()` in `a1m2_run.py`). Named are the movie modes and, more softly, the stills live view.
- **Corrected.** These notes called column 1 (0x7e0, 0x7e2) "the APS-C modes". It is not: it reads 3840 × 2160 out of 4320 × 2430, a 1.125x crop.
  The camera takes it for 4K at 120p and 100p. (Until kit 5.5 this line said "at 59.94p and 29.97p", from the wrong clock: [corrected](#5994p-and-50p-kit-56-2026-12-28).)
- **Not built:** an open gate for the crop itself.

## The crash record in a dump (since kit 5.1, 2026-12-24)

A check and a dump end with WHAT THIS SAYS (`what_it_says.py`, the same file in every kit; this body's facts are `SAYS` in `a1m2_run.py`):
the steps in place, everything at stock after a run that ended in DONE, or a mixed state (the camera core at stock, the encoder side not); how that is
decided since kit 5.5 stands above. A dump also reads the crash record. Texts and report only: no step, library, design or address of the kit changed. Checked on the emulated
results of the kit's own check and dump libraries (44 states of a model camera), on made-up logs, and on 37 saved dumps of testers' A1 IIs
(26 to 29 November 2026; private, not in the repo): 19 with values of this kit or an earlier one in place, 18 at stock, 14 of all with crash
records (eleven different ones). The report has run on an A1 II since (kit 5.5, 28 December), and found no crash record there.

- **The log.** The camera core keeps its log at `0xe0000` (128 KB, `GOLK` header; the `cp_kprint_*.bin` files of a dump). It survives a
  restart, and a crash writes a record into it first: registers, stack, task, cause. Taking the battery out clears it. The power switch
  clears it as well on this body: in testers' dumps the main processor's own log goes on over a switch-off, while this one starts afresh.
- **The camera's own stop.** Task `CAM_VD_SEQUENCE`, data abort, pc `0x509c76`, lr `0x509c69`. The function is at `0x509bf0` (`cpapp-b.bin`,
  load base `0x108000`). It counts frames that did not finish, and at 11 it writes to address 0 on purpose, right after the call that writes
  "FW: S-Ele Refresh ng force exception". Eleven crash records in testers' dumps hold these addresses. jeromykovatana worked out the same
  stop on the ZV-E10 II (zve10ii-open-gate-test issues 3, 4 and 6); donisioloswijk122-oss (issue 3 there) and preston-inter (issue 9 there)
  confirmed it from their own cameras' dumps.
- **The time in the text.** On the way from the function that runs at every frame, `r9` is the last frame's time stamp (2 MHz from the
  camera core's start; 32 bits, so it wraps after 35.8 minutes) and `fp` the number of frames counted since that start. The report gives a
  time only if the stack holds that way's return address (`0x509f33` at sp + `0x14`) and the rate comes out between 20 and 130 frames a
  second.
- **What the block looks at.** The sensor side (the register matrix, the table spans, the picture and stored records), the output size, the
  encoder side, the rear-screen words and the word of `--hold-view` (F16). Each step is compared with its own design: since kit 5.5 `--real-rows`,
  `open_gate_3x3` and tests 5, 6 and 7 as well. The XAVC S-I step (I19) and the C3 routine (C19) change places that neither library reads: the block
  says so, and a saved run of only those does not count as the newest apply.
- **Two logs.** The restart check at the top of the report (`restart_log.py`) reads the main processor's kernel log. The power switch does
  not clear that one, and it dates every start. WHAT THIS SAYS takes the check's verdict and adds what only the camera core's log holds: why
  it stopped. A check has no kernel log to read, so it points to `dump_info`; the closing Movie check is a dump and has both.
