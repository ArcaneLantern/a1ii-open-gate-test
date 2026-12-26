# A1 II (ILCE-1M2) 4.00: port notes

How the open gate of the A7 IV / A7S III / FX3 kits was built for the A1 II, what was checked and how, and what is not known. Everything here
is static reading of the 4.00 update or emulation of its own code, except the tester runs described below.

Status 2026-12-26, kit 5.4: kit 5.0's open gate again, with only the start row of the sensor's window moved (83 -> 87) and the places that name that row.
Built and emulated. The sensor steps in this form (v5: L5, R5, T5) and test 7 (v4: P16) have **not run on a camera**. Kit 5.0's open gate (v2)
recorded 3840 × 2560 on one A1 II without a restart, with a blue cast and fine bands (25 December 2026, issue 4). Kit 5.3's (v4: start row 79, other
margins) restarted the same camera twice on 26 December. Kit 5.2's test 7 (v3, start row 79) ran there without the blue cast and without a restart,
but with bands of its own. The mode swap (M5) restarted that camera.

## The firmware

- `BODYDATA.DAT` 4.00 (model code 0x40030023) decrypts with the public CXD90057 key, like the A7 IV's. Same file set: `cpapp-b.bin`
  (image processor, Thumb, loads at 0x108000), `av-cam.bin`, `libmpr.so`, `appFw.so`, `libsencore.so`, `libJiritsu.so`.
- **Service route:** `libsencore.so` holds the A7 IV's three service-login keys (0x59f58 / 0x5a158 / 0x5a358) and `libJiritsu.so` the same
  file-write-and-load command (`adj_cmd_set_file2`, `dlopen`, `/tmp/jiritsu`). So the kit's USB route is the A7 IV's (not the A7 V's).
- av-cam.bin at physical 0x401000000 (`kemco.txt` `memrsv=0x01000000@0x401000000:ex`), as the A7 IV.
- `DeviceInfo.xml` is byte-identical to the A7 IV's and the A1's: the known-answer read cannot tell the bodies apart. The check compares four
  pages of image-processor code that differ from every other body on disk (0x128000, 0x279000, 0x501000, 0xa0d000), and every write step
  refuses unless every byte it changes holds the A1 II 4.00 stock value.

## Sensor side (kit 5.4: `ogsq_a1m2_v5`; alternative `ogh2880_a1m2_v5`)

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

- **What full-frame 4K reads:** modes 0x820, 0x2820, 0x8c0, 0x28c0 (29.97p / 23.98p at 60 Hz, all 25.00p at 50 Hz) use matrix column 2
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
  - *Kit 5.3's open gate* started on 79 too, and restarted the camera twice (jacky5ting-ops, the same day). Which of its changes does it is not known (the
    table below).
  - *Kit 5.4* takes kit 5.0's margins again and moves the band row alone, 0 -> 2: LC [4] = 95 and the start is 95 - 4 - 4 = 87. The places that name
    the row go with it: LC [4], crop [3], the geometry's band row and +0x95e of each record. The rows sent (3,189) and the read-out length stay. The
    picture lies two rows of the read-out lower than before.
- **The autofocus rows' map (kit 5.3).** The sensor's autofocus pixels sit in fixed rows, the same ones in every 60 (30 in the 2 × 2 read-out). Every
  movie picture record points at up to three bit maps of these rows (+0x948, +0x94c, +0x950; length at +0x958; loader 0x7def90)
  and says at +0x95e at which sensor row its picture starts. In all six stock movie settings of both bodies that is the real row, crop [3].
  - So a design has to write the row it uses, or move the picture by a multiple of 30 rows of the read-out. The full open gate writes it
    (offset 0). Test 7 of kit 5.2 moved the picture by 224 rows and wrote nothing, so the camera corrected the wrong rows.
  - *On a camera:* that test's clip has bands every 30 rows of the read-out (26.7 output rows; jacky5ting-ops, issue 4). Blue is lowest on rows 9 to 11 and
    14 to 16 of every 30 in an older A1 II clip whose picture came 20 rows late; the third map marks rows 9, 10, 15 and 16.
  - *Not shown:* that a clip is clean when the map fits. No open gate has recorded with the window on the step yet.
- **Who waits:** the picture stage waits for the last row its picture record names, the autofocus stage for the last row of its layout. When a
  stage is still busy after 11 frames the camera core forces an exception ('FW: S-Ele Refresh ng', pc 0x509c76) and the camera restarts.

Counted this way, every result but two comes out right, on both bodies (`a1_rows.py`; rows per frame in the 4K modes):

| Design | The sensor sends | Picture stage waits for | Autofocus stage waits for | On a camera |
|---|---|---|---|---|
| stock | 2,725 | 2,725 | 2,725 | runs |
| kit 2, test 0 (`fhband_a1m2_v1`) | 2,745 | 2,725 | 2,725 | ran, framed as stock |
| kits 1 to 3: open gate, test 5 (`ogsq_a1m2_v1`, `ogbb_a1m2_v1`) | 2,745 | **3,193** | 2,725 | restarted |
| kit 4: mode swap (`ogm2_a1m2_v1`) | 2,251 | **2,253** | **2,725** | restarted |
| kit 5.0, test 7 (`fhband_a1m2_v2`) | 2,725 | 2,725 | 2,725 | recorded, blue and banded |
| kit 5.0, open gate (`ogsq_a1m2_v2`) | 3,189 | 3,189 | 2,725 | recorded 3840 × 2560, blue and banded |
| kit 5.0, mode swap (`ogm2_a1m2_v2`) | 2,251 | 2,251 | 2,251 | **restarted: the row count does not explain this one** |
| kit 5.2, test 7 (`fhband_a1m2_v3`) | 2,725 | 2,725 | 2,725 | recorded, no blue cast; bands every 30 rows, from the map |
| kit 5.2, open gate, real rows, test 5 (`ogsq`, `ogh2880`, `ogbb_a1m2_v3`) | 3,189 | 3,189 | 2,725 | not run |
| kit 5.3, open gate (`ogsq_a1m2_v4`) | 3,189 | 3,189 | 2,725 | **restarted, twice: the row count does not explain this one either** |
| kit 5.3, real rows, test 5 (`ogh2880`, `ogbb_a1m2_v4`) | 3,189 | 3,189 | 2,725 | not run |
| **kit 5.4, open gate, real rows, test 5** (`ogsq`, `ogh2880`, `ogbb_a1m2_v5`) | 3,189 | 3,189 | 2,725 | not run |
| **kits 5.3 and 5.4, test 7** (`fhband_a1m2_v4`) | 2,725 | 2,725 | 2,725 | not run |

The builders now refuse a design in which a stage waits for more rows than the sensor sends, whose window
starts off the step of 8, whose picture lies where its map does not fit, or whose records keep another frame's row count.

- **The version that recorded, the one that restarted, and this one** (24p and 25p full-frame 4K; the other steps are the same library files in all three):

| | kit 5.0 (v2), recorded | kit 5.3 (v4), restarted | kit 5.4 (v5), not run |
|---|---|---|---|
| first row of the window; rows it covers | 83; 83 to 5874 | 79; 79 to 5870 | 87; 87 to 5878 |
| lead, margin above, margin below, trail (stream-0 [11], [12], [14], [15]) | 2, 6, 6, 0 | 6, 4, 4, 0 | 2, 6, 6, 0 |
| stage rows; spare rows behind the first scaler | 2,892; 4 + 4 | 2,888; 2 + 2 | 2,892; 4 + 4 |
| the 16 margin fields of each record pair (below) | 8, as stock | 4 | 8, as stock |
| band row: crop [3], geometry, record +0x95e | 0 | 2 | 2 |
| 98 row fields of the RAW output pair (below) | filled | empty, as stock | empty, as stock |

Sony's own modes read rows 82 to 5889. Kit 5.3's window started above those, and it had fewer spare rows; neither is shown to be the reason, and test 7
of kit 5.2 started on 79 without a restart (with the stock number of rows).

- **The design's other cells:** crop band row 222 -> 2 and first phase-detect block 5 -> 0; stream-0 [11..15] 2, 8, 2430, 8, 2 -> 2, 6, 2880, 6, 0;
  stream-1 phase-detect rows 114 -> 134; LC [4] 535 -> 95 (= 91 + 2 × band row in 2 × 2) and [6] 631 -> 151; read-out [11] 58 -> 63 and length
  679 -> 790 (rows / 4 + 63.5, as stock); geometry band row 222 -> 2.
- **Picture records:** a row model fitted on the A1 II's own 2 × 2-binned pairs (4K, the 3840 crop, two S35 FHD pairs): 134 / 135 fields per
  side follow the stage rows, the phase-detect rows, the window row, the active rows or the band row; the A7 IV's own fitted row fields are
  all among them. Column geometry and every register word come from the firmware's split planner and packers (they rebuild every stock A1 II
  4K, crop and S35 pair byte for byte). Self-test: four cross-rebuilds of stock pairs from one another, 0 differing fields. Design: first
  stage 4332 × 2892 (crop 4320 × 2880), Lrc step 4855/4096 into the stock 4320 × 2430 front end, row pad 8 -> 4 (the firmware's fit), 208 fields per
  record, 159 in the pair for RAW output; stored records +6/+7 2/1 -> 27/16 (over +4/+5 = 2/1:
  27/32), NTSC and PAL variants.
- **Two things in the picture records (`a1_rows.py`).** 268 fields of a record pair follow one of the frame's row counts by the same rule in all six stock
  movie settings, and the builders check every one. 16 of them name the margin above the picture. Kits 5.0 and 5.2 left them at the stock 8, where
  their frames had 6 and 4; kit 5.3 wrote 4; kit 5.4 leaves them at 8 again, as in the version that recorded, where its frame has 6. The builder lets
  only these 16 pass. The other thing: the pair of modes 0x2820 and 0x28c0 (RAW output over HDMI) leaves 302 fields empty where the 4K pair holds a
  value. Our designs wrote row counts into 98 of them (test 5: 8) until kit 5.2. They stay empty since kit 5.3. What either does to the picture is not
  known.
- **Real rows (`ogh2880_a1m2_v5`, R5/R6):** the same cells and window; the first scaler keeps all rows (4320 × 2880 front end), the stored
  records keep 2/1, the second scaler makes 3840 × 2560 at 1.125 on both axes.
- **Test 7 (`fhband_a1m2_v4`, P16/P17):** only four of the picture-window cells (on, first row, number of rows; the first row's high byte is the
  stock one and is checked, not written), with as many rows as stock. The window starts on row 287 = 527 - 240, so the picture moves by 120
  rows of 2,430, 4.9 % of the picture height (more of the scene at the top). 240 is a multiple of the 60 rows of the map and of the step of 8.
- **Test 5 (`ogbb_a1m2_v5`, T5/T6):** the full height with the stock-size 2,446-row stage 444 rows further down, so that its last row is the
  last one the sensor sends.
- **Mode swap (`ogm2_a1m2_v2`, M5/M6; not needed, and it restarts the camera):** the four 4K movie modes get the 3 × 3-binned full-height live-view
  mode 0x5020's sensor set-up: the column map 0x11ef2a8 (2 -> 8), the crop, stream-0, stream-1, LC, read-out, 0x24 (class kept 0), 0x28 and
  0x3c rows, both timing tables (60 Hz: 29.97p 600 × 2002, 23.976p 600 × 2500 + 3/5; 50 Hz: 25p 600 × 2400), the geometry rows, both
  autofocus layouts, and both picture-record pairs (frame 2888 × 1928, first scaler 1:1, front end 2880 × 1920). 18 sites and the four
  stored records (91 bytes each, NTSC and PAL).

## Output size and memory (`outsz2560_a1m2_v1`)

- Movie size table 0x1938488 (set-up 0x501834, reader 0x5214fe case 3 loads base + 0xcc): word 0x19384d0 `000f7008` -> `000f000a`
  (3840 × 2560), guards 0x19384c8 / 0x19384d4. Output buffer id 0x2d9 (11 units of 13,271,040 bytes) holds 3840 × 2560 at format code 2.
- **No raw-write-buffer step:** id 0x43e / key 0x57f has seven units of 21,410,048 bytes, about 4,800 rows of the 4K line; the stage needs
  2,888. Raw port check 0x26b9a0. The normal 4K modes write one byte per pixel (0x515b62: format 6 unless the RAW-output word is 2, and
  0x526284 clears that word each frame for every mode but the RAW ones, 0xbbfac8: 0x2820, 0x2830, 0x2880, 0x28c0, 0x28d0). With **RAW output
  over HDMI** the camera writes two bytes per pixel, and the full height would need 25,021,632 bytes: that does not fit, so keep it off.

## Encoder side (`ogfile2560_hs_s_a1m2_v2`, `_v1`, `ogfilesi2560_a1m2_v1`)

- Tables: libmpr comb table 0x2d2ca8; av-cam unit-type table 0x3ab234, 686 descriptors at 0x3ab2d4, profiles 0x3c34b4 / 0x3da8b4, clip table
  0x3a9158 (codes 3 / 23); MP4 heights 0x224154 (AVC) / 0x2241a0 (HEVC) (the A7 IV's writer moved by +0x15c4); `m_vpcSt` 0x2e8a50.
- L19: 29 long-GOP descriptors (12 HEVC, 17 AVC) with their profiles, 4 comb rows, clip row, unit row, + the two MP4 heights (code sites,
  guarded by their neighbouring instructions). N19 = without the heights. I19: 4 S-I descriptors, 12 profiles, comb row 9.
- **Unit row 3 := row 2 stays** (as on the A7 IV): the A1 II's 8K class has memory, but its frame-buffer id is 0 and its ES block is the
  alternative of the 4K frame buffer in one 304.7 MB block. So **8K cannot record while applied**.
- av-cam functions are another compile than the A7 IV's (matcher 0x234acc, memory 0x22c9e8, clip 0x1a4134, start block 0x2307fc); the codec
  firmware is byte-identical to the A7 IV's.
- Checked: `emu_mp4_meta.py --build a1m2_400` (416 accepted 4K requests: tkhd / stsd / PROF say 3840 × 2560, stock profile ids, square
  pixels); `run_ogfile_emu_a1m2.py` 28 checks incl. the S-I step on top of L19.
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
| **R5 / R6 (`ogh2880_a1m2_v5`: `--real-rows`)** | 951fc7d5d77215d658308e9c1815c10b5ff6a7089c4ce509ce37f358157da596 / 45fd11852a14ea9b5c61ae4bb5a22ef5c30a9182f72102218e19a9d9de30d268 |
| **T5 / T6 (`ogbb_a1m2_v5`: test 5)** | bd3e6c6f3b3b18c133650bf296c7b5d6df0783db7080dc436c86f829b9f3e03f / edd97c21e6eed5ad62621ad6be6f895933b3fd42be982dd619a7330769e468c4 |
| **P16 / P17 (`fhband_a1m2_v4`: test 7)** | 6f5ac86a60668f15127fe7fb27c4fb81812c259321a7d3f4dcd640c2784b0fd2 / 8ade4815cfdcdc331a074e3a78592bdcc2602f9e7b1798fca97ce9373c152557 |
| M5 / M6 (`ogm2_a1m2_v2`: test 6 and `open_gate_3x3`) | 26b532fa80c563ddc93aea83588e65ce20006af41fd8654df78d9e8335c9ae46 / 4ff8f0194de1ae20164dd28464889d5084e36182b3a1503bd0d2c7af148b5309 |
| F16 / F17 (`fehold_a1m2_v1`: `--hold-view`) | bd38f3d9ef71ff426f2e9c85394613cba7b77cca8f0483b8450a0bb0cc018d90 / 2d3c1ef67737264768947e3791d40106a466f5fd3b898ad8ed1e5c442abe9211 |
| L16 / L17 (`outsz2560_a1m2_v1`) | 2f09b46b607794fae3479d9bef9f8aad228546012ab145a859025f3a74acbfba / 2f5516ddd577bcc679120a4fef68fe3acc6ff3c292ab28daa238c9c031b56ab4 |
| L19 / L20 (`ogfile2560_hs_s_a1m2_v2`) | 88c96675d996b9c1c4ef54dcbf94bde59e2fc05a848bf6f5f05630ca33eb4d2e / 93c9a6427b098883c79b9e8b19bf4beb6603f6e56fcb70e603db8d084f9f500b |
| N19 (`ogfile2560_hs_s_a1m2_v1`: `--no-meta`) | 3e6304d5ca9bd42ed6a9e1f14bce71f0dcba0a7d2b03d8db29bd0edfab1669fa |
| I19 / I20 (`ogfilesi2560_a1m2_v1`) | bf3d88bc8bc621007bd51d13d208b8a9350f64e5b91187d00ea4971101c77018 / 0390c9179ce8daa7c273c91bba187118118a3500eec25eac02d8528f2e213d83 |
| S16 / S17 (`lcdfill_a1m2_v1`) | a4d4c8011c30f06f433b11e2011c1b40d0430f9e13a383fb6272719991a5587d / 3849213c9560131ec523c26f4d55e1c7ab48d094a6687f4039097eaf5fe7b070 |
| C19 / C20 (`lcdcycle_a1m2_v1`) | a42eef38bdea70763faeac4c1d9a5c207fe5eacbe87c3719cbdef83644dda0eb / c3167a72f599033619ca3171c8d77822632934833e158c1d1f78d2e1f7a78c38 |

- The write libraries are the A7 IV helper's code (`helper/readcheck.c`, unchanged since kit 4) built with the A1 II's headers
  (`helper_a1m2/gen_a1m2_write.py`) and constants (`build_a1m2_write.sh`): IMAGER 0x1790350, CTRL_DRVPARAM 0x6cc, REC 0x170, MULTI_REC with
  four stored records in NTSC and PAL variants; av-cam at 0x401000000; the C step with MP_LIB appFw.so. Every library rebuilds byte for byte
  from this repository's own source.
- **Checks that pass (kit 5.4):** the camera core's own register routines run in Unicorn for each drive mode: with the new designs the four 4K
  modes send window on, start 87 and 724 × 4 rows (test 7: 287 and 613 × 4), and no other mode changes. `emu_a1m2_write.py` 203 cases (every step: apply, again, put
  back, NTSC and PAL, a mixed-variant camera, lost writes, foreign bytes, null pointers, a missing mode id, guards, the sensor steps against
  each other's states, the C routine's order and a short mapping; other cameras' kits write nothing on an A1 II). `emu_a1m2.py` 34 cases
  (stock NTSC/PAL, applied, no screen, no meta, real rows, test 7, three older kits' states, four other bodies, no kernel log named on the command
  line, ...) + 4 other cameras' kits. `a1m2_run.py <step> --selftest` for
  all 25 libraries; `a1m2_apply.py` for every launcher, each also as one simulated session. The resize set-up emulated with the new designs:
  the view keeps the records' size at every margin, so F16 is not needed (9 of 9).
- **The restart check** (`restart_log.py`): the kernel log keeps a restart until the battery is taken out, because the power switch only
  suspends the camera. The dump therefore looks at the patch first: if it is still in memory there was no restart since the write. Otherwise
  only restarts after the write count, and older ones are listed as older. Read back on 34 saved dumps from both bodies.
- **The closing Movie check** waits for a cable that was out for 8 seconds in a row. The camera leaves USB by itself for 0.8 to 3 seconds when
  a service session ends (52 sessions measured); kit 4 took that for the unplug and read the camera while it was still in Still.
- **The dump** (`a1m2read_v8`): what the check reads, plus the kernel log, the resize view at 0x1612c84 (seen right on a camera, 29 November),
  the picture-window cells and the sensor's register copy with a verdict (stock, test 7, open gate, other).
- **The dump's register check (corrected in kit 5.2).** The sensor's register copy (100 registers) is compared with every column of the
  register matrix, and the closest column names the sensor setting. Kits 5.0 and 5.1 compared it with the matrix of the 4.00 file. The full
  open gate changes eight cells of column 2, and two of the new values (window on, high bits of the row count) are those of column 1, the
  APS-C modes: column 1 came out ahead by 81 to 79, and the line that says what the window registers were last set to was left out (found by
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
  - *APS-C with it applied:* 3840 × 2560 without the bands, stretched vertically. Mode 0x7e0 has its own window (row 799), which the kit does not
    touch, and its 16:9 picture then goes through the later steps' 3840 × 2560.
  - *Test 6:* 22 of 22 places read back; a restart on switching to MOVIE, the forced 'S-Ele Refresh ng' exception; stock afterwards. The rows are balanced
    this time, so the live-view sensor mode does not run under a 4K movie mode for another reason. Not followed up: the window route records.

- **Run 7 (kit 5.2, 26 December 2026, jacky5ting-ops, issue 4).** Test 7 alone, 144 frames at 23.98p. Every place written and read back, no
  restart. The view moved up by about 200 of 2,160 output rows (9.26 %; 9.22 % planned). No blue cast and none of the bands of 8 sensor rows. Left:
  a warmer cast and fixed yellow and blue bands about 27 output rows apart. They stopped there, as the kit told them to, so the open gate of
  kit 5.2 has not run. Maximapple pointed at the table fields that test 7 leaves at stock (LC [4], stream-0 [11], crop [3]); the record's copy
  of crop [3] is the row the map goes by. *"A clean test 7 before the open gate"* was wrong: that test could not be clean.

- **Run 8 (kit 5.3, 26 December 2026, jacky5ting-ops, issue 4; from two Android apps that carry the published files).** The full open gate, twice. All
  six steps DONE and read back; then the live image broke up and the camera restarted, with the forced 'S-Ele Refresh ng' exception, and was stock
  afterwards. 17.2 seconds passed between the end of the USB connection and the exception. The rows are balanced, so the count does not explain it;
  the table above has what kit 5.3 had changed. The camera's logs hold no line for a mode switch or for the start of a recording (15 kernel logs of
  A1 II runs; Maximapple came to the same from the firmware), so whether REC had been pressed is not known. The kit now asks for 15 seconds of live
  view first.

The A1 (same sensor, its own kit): test 5 restarted too; the ladder's rung 0 ran and rung 16 restarted, which is the row count above.

## Not known until an A1 II runs it

- **Whether this open gate runs like kit 5.0's, and whether its picture is clean.** `open_gate_apply` answers both.
- Why kit 5.3's restarts the camera. If kit 5.4's does too, test 5 (the same sensor frame, the stock-size stage) tells the sensor side from the stages
  behind it, and kit 5.0's own open gate with the same camera settings is the control.
- Whether the squeezed picture has the right proportions: the resize view was right on a camera, but the picture could not be judged under the bands.
- Autofocus at full height (its layouts stay stock, as on the bodies whose open gate works).
- Why the mode swap restarts the camera. Open differences, from Maximapple's reading in issue 4: the third fields of the 0x28 and 0x3c rows,
  32 fields of mode 0x5020's autofocus layouts, and the 23.976p timing row, which is built by the stock rules (29.97p uses a stock row).
- The output buffer's 4K format code (2 on the A7 IV), that C3 sends 0x2150006, exposure, rolling shutter, heat, playback of 3840 × 2560 clips.
- Whether the patch survives the power switch.
- The real-rows alternative: 2,880 rows through the stages after the first scaler (the A7 IV ran 2,560 and 3,840 there).

## The crash record in a dump (since kit 5.1, 2026-12-24)

A check and a dump end with WHAT THIS SAYS (`what_it_says.py`, the same file in every kit; this body's facts are `SAYS` in `a1m2_run.py`):
the steps in place, everything at stock after a run that ended in DONE, or a mixed state (the camera core at stock, the encoder side not). A
dump also reads the crash record. Texts and report only: no step, library, design or address of the kit changed. Checked on the emulated
results of the kit's own check and dump libraries (44 states of a model camera), on made-up logs, and on 37 saved dumps of testers' A1 IIs
(26 to 29 November 2026; private, not in the repo): 19 with values of this kit or an earlier one in place, 18 at stock, 14 of all with crash
records (eleven different ones). The new report has not run on a camera.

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
  encoder side, the rear-screen words and the word of `--hold-view` (F16), each with the values of the first 3840 x 2560 design (L5, L16,
  L19, S16). `--real-rows`, `open_gate_3x3` and tests 5, 6 and 7 hold other values in some of these places: the block then names the run
  that put them there, if this computer saved it, and does not call it a fault. The XAVC S-I step (I19) and the C3 routine (C19) change
  places that neither library reads: the block says so, and a saved run of only those does not count as the newest apply.
- **Two logs.** The restart check at the top of the report (`restart_log.py`) reads the main processor's kernel log. The power switch does
  not clear that one, and it dates every start. WHAT THIS SAYS takes the check's verdict and adds what only the camera core's log holds: why
  it stopped. A check has no kernel log to read, so it points to `dump_info`; the closing Movie check is a dump and has both.
