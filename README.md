# A1 II open gate: test kit 5.0 (firmware 4.00)

**A test kit: its sensor steps have not run on an A1 II yet.** They were built from the camera's own firmware 4.00 files and checked in
emulation only. The goal is an open gate on the Sony A1 II (ILCE-1M2): a **3840 × 2560 recording of the whole 3:2 sensor** in XAVC HS 4K,
XAVC S 4K and XAVC S-I 4K at 23.98p (25p on a PAL camera), MP4 headers that say 3840 × 2560, the whole picture at 3:2 on the rear screen,
and the C3 button cycling an anamorphic preview (3:2 → 2:1 → 2.25:1 → 2.4:1 → 3:2).

Everything is written to the camera's memory only. A cold boot (battery out for 10 seconds) returns the camera to stock.

**Right now: run `test7_window` first and tell us whether the picture moved.** Every launcher shows **kit 5.0** in its window title and
first line.

## Why every earlier kit restarted the camera

The sensor settings those kits changed choose only the rows the *autofocus* reads. The *picture* has its own window in the sensor: an
on/off switch, a first row and a number of rows. In the 4K modes that switch is off, and the sensor then always sends its 16:9 band. The
camera had been told to wait for 2,880 rows. They never came, and a stage that waits for missing rows restarts the camera. The A1 has the
same sensor and did the same.

A tester's tripod comparison (issue 2) is what showed it: with kit 2's test 0 the picture had not moved.

| Date (2026) | What ran | Result |
|---|---|---|
| 26 November | kit 1: the whole open gate | the picture sat too high with a purple/black band at the bottom, then the camera restarted |
| 26 November | kit 2, test 0: the autofocus rows only | no restart; stripes and a colour cast; on a tripod, framed as stock |
| 28 November | kit 3, test 5: a normal-size picture from the bottom of the frame | restarted, four times out of four |
| 29 November | kit 4, test 6 and `open_gate_3x3` (the sensor mode swap), at 24p and 30p | the camera restarted within seconds of MOVIE (five restarts in the logs). **Three table values in that kit were wrong**, so it too waited for rows that never come: this says nothing against the mode swap itself |

## What kit 5.0 does

It switches the picture's window on and sets it. **What nobody knows yet is whether the sensor obeys it in the 4K movie mode**: none of
Sony's own movie modes uses it for a picture taller than 16:9. So there is a small test first.

**`test7_window`** keeps the number of rows as it is, so nothing should have to wait for rows that are missing, and only takes them from
the top of the sensor:

- **The picture moves by about 9% of its height** (more of the scene at the top, less at the bottom): the window works. Run
  `open_gate_apply` next.
- **The picture is framed exactly as stock**: the sensor ignores the window in this mode. Please report that. The next thing to try is then
  the mode swap, `test6_mode_swap_only`.

## Order of work

1. **A stock clip to compare with.** Put the camera on a tripod in front of a scene with clear detail along the top and the bottom edge.
   MOVIE, XAVC HS 4K at 24p (25p on PAL), S&Q, Proxy Recording, APS-C/Super 35, De-Squeeze Display and SteadyShot Off, manual focus (so that
   focus breathing does not change the framing). Record 5 seconds. From here on, do not move the camera and do not touch the focus or zoom.
2. **`test7_window`.** Set STILL, cold boot (battery out for 10 seconds), connect USB and run it. It asks for the firmware version and a
   typed YES, checks the camera first and writes nothing unless that check says `VERDICT READY`. Leave the cable in until the script asks
   for the closing Movie check (below), and record the test clip there. Then compare the framing of the two clips.
3. **`open_gate_apply`, only if test 7 moved the picture.** Put test 7 back first (`test7_putback`) or cold boot. It applies the whole state
   in one USB connection: the sensor window at full height, the 3840 × 2560 output, the encoders, the rear screen and C3. You should see the
   whole 3:2 picture filling the rear screen, C3 should cycle the preview, and a recording should be 3840 × 2560.
4. **`test5_bottom_band`, only if test 7 moved the picture but `open_gate_apply` restarted the camera.** It takes a normal-size picture from
   the bottom of the full-height frame. Compare the **bottom edge** with stock: **A)** a normal 16:9 picture framed about 9% **lower**, or
   **B)** a purple/black band and/or a restart.
5. **`test6_mode_swap_only`, only if test 7 or the open gate fails.** This is the other way: the 4K movie modes borrow the sensor set-up of a
   full-height live-view mode, which reads the whole 3:2 sensor and combines 3 × 3 pixels into one (2880 × 1920). You should see a normal,
   clean 16:9 picture (the middle of the 3:2 frame), a little softer, with no stripes and no restart. If it is clean, `open_gate_3x3` makes
   a 3840 × 2560 file of it: about 2.9K of real detail, scaled up.

Cold boot between two different tests, or put the first one back. Put-backs: `test7_putback`, `open_gate_putback`, `test5_putback`,
`test6_putback`, `open_gate_3x3_putback`; a cold boot does the same.

### The closing Movie check

Every apply and every test ends with one more USB session that **only reads**. The script asks you to:

1. unplug the cable and set **MOVIE** at 4K 24p (25p on PAL),
2. watch the rear screen for 15 seconds and record a clip of 3 to 5 seconds,
3. plug the cable in again, still in MOVIE, without switching the camera off.

It then says whether the camera restarted since the steps were written, and what the sensor's window registers hold. A restart on this
camera is quick and easy to miss: an odd or dark picture for a moment, then a normal one, which is the stock camera again. Once the kit
works on your camera you can leave the check out with `--no-movie-session` (in the window: *Skip the closing Movie check*).

In kit 4 this check started by itself a few seconds after the write, because the camera drops off USB for a moment when a session ends and
the kit took that for your unplug. It now counts only a cable that has been out for 8 seconds.

### If the camera restarts

That is a result too, and it does no harm: the patch is only in memory, and the camera comes back stock. **Leave the battery in** and plug
USB in again when the script asks. It reads the camera's kernel log, which says when the restart was. If no script is waiting any more, run
`dump_info`. If the camera does not respond at all, take the battery out.

### What to send back

- The newest folders in `windows/camera_private`, zipped (Android: *Export logs*).
- The stock clip and the test clip, or one frame from each, of the same scene from the same tripod position.
- What the screen showed in MOVIE (a phone photo helps), and whether and when the camera restarted.
- After `open_gate_apply` or `open_gate_3x3`: the clip's size (MediaInfo, see below), whether it shows the whole 3:2 frame, what C3 did and
  whether the focus frames sit right.

## All launchers

Windows `.cmd`; macOS `.command` with the same names; the Android app has the same steps as buttons.

| Launcher | What it does | Writes to the camera? |
|---|---|---|
| `test7_window` / `test7_putback` | **First**: only the sensor's picture window, taken from the top | **Yes: memory only** |
| `open_gate_apply` / `open_gate_putback` | The open gate: sensor window, 3840 × 2560 output, encoders, rear screen, C3 | **Yes: memory only** |
| `test5_bottom_band` / `test5_putback` | The full height with a normal-size picture from the bottom of the frame | Yes: memory only |
| `test6_mode_swap_only` / `test6_putback` | The other way: only the sensor mode swap | Yes: memory only |
| `open_gate_3x3` / `open_gate_3x3_putback` | The open gate on the mode swap | Yes: memory only |
| `screen_putback` | Puts back only the rear-screen and C3 steps | Yes: memory only |
| `check_readonly` | Confirms that the camera runs the 4.00 software the port was made from, and reads what every patch site holds. READY / NOT READY (while a state of this kit is applied it says NOT READY: expected). The launchers that apply something run it by themselves | No |
| `dump_info` | **The debug dump for testers.** Everything the check reads, plus the kernel log, the sensor's register state, the stored mode records, the resize set-up's view and margins, and the display | No |
| `open_gate_window` | The desktop window (below) | (runs the launchers' applies) |

Options you can add to `open_gate_apply` and `open_gate_3x3`: `--no-screen` (no rear-screen and C3 steps), `--no-si` (no XAVC S-I step),
`--no-meta` (the MP4 headers keep saying 3840 × 2160). Only for `open_gate_apply`, once it has worked: `--real-rows` (the first scaler keeps
all 2,880 rows). `--hold-view` adds one more step, only if the closing check says that the resize view DIFFERS. Every launcher accepts
`--dry-run` (shows what would be sent; sends nothing).

## One USB connection, and the desktop window

- **One connection for the whole run.** Plug in once and leave the cable in until the script asks for the closing check. The run stops at
  the first step that does not end in DONE or NOTHING TO DO. This has run on an A1 II, an A1, an A7 IV and an FX2. If a run stops at its
  second step because the camera does not take a second program in one session, cold boot and run it again with `--replug` (one connection
  per step, after a saved READY check).
- **The desktop window**: `windows/open_gate_window.cmd` and `macos/open_gate_window.command` open a window with every write launcher as a
  button, two boxes (*Replug between steps*, *Skip the closing Movie check*), the extra options, Self-test and Dry run. It runs the same
  script as the launchers and asks its questions in dialogs; on macOS it asks for your password once per run. It needs a Python with Tk
  (python.org's installer has it). Not run with a camera yet; more in `desktop/README.md`.

## Before you start

1. The camera's menu must show **Ver. 4.00**. On any other version, stop and tell us the version.
2. Set **USB Connection Mode: Mass Storage (MSC)**.
3. Use a charged battery. Do not record or play back while a step runs.
4. **Modes.** Below, "STILL" means the Still/Movie/S&Q switch under the mode dial on **Still**, with the mode dial on P, A, S or M. "MOVIE" means the switch on **Movie**.

## Windows, once

1. Install Python 3.10 or later from python.org (with the "py launcher").
2. Run `windows/setup.cmd`.
3. Install the libusb-win32 driver for the camera with [Zadig](https://zadig.akeo.ie): Options, List All Devices, pick the camera, choose libusb-win32, Replace Driver. The first run switches the camera to service mode, where it shows up as a new device: install the driver for that one too, then run the step again.

## macOS, once

1. Install Python 3.9 or later. The one macOS offers with the Xcode Command Line Tools works (run `xcode-select --install` in Terminal), or install it from python.org.
2. Double-click `macos/setup.command`.
3. Each Windows launcher has a macOS twin with the same name (`macos/test7_window.command` and so on). Each live run asks for your Mac password: it is needed to hand the camera's USB connection to the script.

If macOS refuses to open a .command file, open System Settings > Privacy & Security and click "Open Anyway". Or open Terminal, type `bash` and a space, drag the file into the window, and press Return.

## Android

`android/A1II-OpenGate.apk` (version 5.0, the same number as the kit) runs this kit from a phone connected by USB-C. It carries exactly the
files in `windows/tools` and runs them unchanged. It has *Setup* and *Log* tabs; *Self-test*, *Dry run*, *USB devices* and *Export logs* are
under *Tools*. This version has not run on a phone yet.

1. Set **USB Power Supply: Off** on the camera.
2. Press **Test 7 (first)**. If the picture moved, press **Put back Test 7** or cold boot, then **Open gate**. Test 5, Test 6 and Open gate
   3x3 are under *If Test 7 or the open gate fails*.
3. Leave the cable in until the log asks for the closing Movie check (or, with *Replug between steps* ticked, says unplug and plug in
   again); then do that with the phone cable. Never switch the camera off.
4. After a restart, leave the battery in and plug in again when the log asks. If nothing is waiting any more, press **Dump info**.
5. **Export logs** writes a zip to `Download/A1II-OpenGate/`: send it back.

## Checking a clip

- **MediaInfo:** `mediainfo --Output="Video;%Width%x%Height% original %Width_Original%x%Height_Original%" FILE` gives 3840x2160 after the
  tests, and should give 3840x2560 with no "original" size after `open_gate_apply` or `open_gate_3x3`. ffprobe cannot show the header change:
  it reads the size from the stream.
- **Field of view:** take a still photo of the same scene from a tripod. It shows how much of the sensor height the clip covers.

## While an open gate is applied

- Use only **XAVC HS 4K, XAVC S 4K or XAVC S-I 4K at 24p (23.98p), or 25p on PAL.** 29.97p/30p shows the picture but its encoder is not set up: it does not record correctly.
- 60p, 120p, S&Q, HD, the Super 35 crop and Proxy Recording are not set up.
- Keep **RAW output over HDMI off**: at full height the camera's raw buffer is too small for it.
- **8K cannot record** while it is applied. A cold boot restores it.
- Keep the A1 II's own **De-Squeeze Display Off**. C3 runs the preview cycle in MOVIE instead of its assigned function.
- The viewfinder is not changed.
- Playback of the 3840 × 2560 clips on the camera is expected to work but has not been tried. Try ONE clip; if it cannot display it, do not retry.
- Keep the camera switched on from the first step to the last. The power switch appears to only suspend this camera (its log goes on afterwards), and whether the patch survives that is not known. A restart clears it, and so does taking the battery out for 10 seconds.

## If something stops

Every stop prints a reason and says whether anything was sent. Please send that text.

- *the camera is in service mode but that device has no libusb driver yet*: do the Zadig step for the new device and run again.
- *DeviceInfo.xml is not the file of the 4.00 update*, or *DIFFERS from the 4.00 update*: not an A1 II on 4.00. Nothing further is sent.
- *The read-only check did not say READY*: cold boot and run again. While a state of this kit is applied in the same power-on, the check says NOT READY: put it back or cold boot first.
- *the stored records hold neither timing variant*: the camera's mode records are not what 4.00 computes. Nothing was written; send the folder.
- *a libJit.so is already on the service partition*: a session broke half-way. Replug and run the same step with `--remove-only`.

## What is in here

- `windows/`: the launchers, `setup.cmd`, and `tools/`: the scripts, the pinned program files and their source, the patch designs, and the emulations.
- `macos/`: `setup.command` and one `.command` per Windows launcher.
- `desktop/`: the desktop window.
- `android/A1II-OpenGate.apk`: the phone app.
- `PORT_NOTES.md`: how the port was built, the runs so far, the kits up to 5.0, the address map, the pins, and what is not known.

Built on [Sony-PMCA-RE](https://github.com/ma1co/Sony-PMCA-RE) (vendored under `windows/tools/third_party`, MIT licence).

## Licence and credit

Copyright (C) 2026 Arcane Lantern — https://github.com/ArcaneLantern

Licensed under the GNU General Public License, version 3 only (GPL-3.0-only), with additional terms under section 7. See [LICENSE](LICENSE) and [NOTICE](NOTICE).

If you use this work, or anything taken from it (code, designs, patch sites and values, helper libraries, findings), including a port to another camera:

- keep the copyright line and the link above, and the LICENSE and NOTICE files;
- credit **Arcane Lantern** with a link to https://github.com/ArcaneLantern, in your source, your README and where your program shows its legal notices;
- mark your changes, and don't present this work, or a work based on it, as your own original work or claim copyright in it;
- keep the licence: a work based on this one stays GPL-3.0-only with the NOTICE terms, so it can't be relicensed (MIT, Apache or closed source);
- don't use the name Arcane Lantern, or our contributors' names, to promote your work or in its name: "based on Arcane Lantern's work" with the link is the credit to give.

Thank you to patrickronaghi (the tripod comparison and two fault reports), moonlitkat-beep (test runs on an A1), Maximapple and leogenot (macOS layer). Sony-PMCA-RE (MIT, ma1co) is vendored in `windows/tools/third_party`. See NOTICE for every contribution and third-party licence.

Contributors keep the copyright in their own contributions (see NOTICE). Not affiliated with Sony. This kit comes with ABSOLUTELY NO WARRANTY; patching a camera is at your own risk.
