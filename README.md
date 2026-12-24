# A1 II open gate: test kit v4 (firmware 4.00)

<p><b>Not proven yet: this kit tries a new way.</b> The goal is an open gate on the Sony A1 II (ILCE-1M2) firmware 4.00: a 3840 × 2560 picture of the whole 3:2 sensor in XAVC HS 4K, XAVC S 4K and XAVC S-I 4K at 23.98p (25p on a PAL camera), MP4 headers that say 3840 × 2560, the whole picture at 3:2 on the rear screen, and the C3 button cycling an anamorphic preview (3:2 → 2:1 → 2.25:1 → 2.4:1 → 3:2). Everything is written to the camera's memory only: a battery pull removes it.</p>

**Right now: run test 6 first and report. If it looks right, run `open_gate_3x3`.** Every launcher shows **kit 4.0** in its window title and first line.

## What runs 1 to 3 showed

The first three kits tried to make the camera's own 4K sensor mode read the full sensor height. That cannot work:

- **Run 1 (the full state):** the picture sat too high, with a purple/black band at the bottom, and the camera restarted after a few seconds.
- **Run 2 (test 0, the sensor's height setting alone):** no restart. The sensor did move where it starts reading, but the picture stayed 16:9.
- **Run 3 (test 5, a normal-size picture taken from the bottom of the frame):** the same restart, four times out of four. The original A1 did the same.

So in its 4K movie mode the sensor never gives the camera a frame taller than 16:9, whatever it is told. Every movie mode of this sensor is 16:9. The full 3:2 height only exists in the sensor's still and live-view modes.

## Kit v4: borrow the sensor's full-height mode

Kit v4 gives the 4K movie modes the sensor set-up of a **full-height live-view mode**. That mode reads the whole 3:2 sensor, combining 3 × 3 pixels into one (2880 × 1920). The camera then scales that up to a 3840 × 2560 file. The A7S III's open gate works the same way.

What that means for the picture:

- **The whole sensor, at about 2.9K of real detail, upscaled to 3840 × 2560.** It is softer than the A7 IV's open gate.
- **24p (23.98p), or 25p on a PAL camera.** 29.97p shows the picture but does not record correctly.
- **8K cannot record while this is applied.** A cold boot brings it back.
- **For the first run, set SteadyShot and De-Squeeze Display OFF.**

## Step 1: test 6 (the mode swap alone)

`test6_mode_swap_only.cmd` (put back: `test6_putback.cmd`; Android: **Test 6**) changes **only how the sensor is read**. The file stays 3840 × 2160 and the screen stays 16:9, so this shows whether the camera accepts the full-height mode at all.

1. In the menu, set File Format XAVC HS 4K (or XAVC S 4K) at 24p (25p on a PAL camera). Turn S&Q, Proxy Recording, APS-C/Super 35, De-Squeeze Display and SteadyShot Off.
2. Set STILL, then **cold boot**: pull the battery for 10 seconds and switch on. Do not go to MOVIE yet.
3. Connect USB and run `test6_mode_swap_only.cmd`. It asks for the firmware version and a typed YES. It starts with the read-only check in the same connection and writes nothing unless that check says VERDICT READY. **Do not switch the camera off and do not pull the battery** until it says it has finished.
4. At the end the script asks for one more session, which only reads. Unplug USB, set MOVIE and watch the rear screen for at least 20 seconds. Then plug in again; the script runs the debug dump itself.
5. Then unplug and record 10 seconds.

**What you should see:** a normal, clean 16:9 picture (the middle of the 3:2 frame, framed about like stock), perhaps a little softer. There should be no stripes, no purple or black band and no restart, and the 10-second recording should work.

**Report:** what the screen showed (a phone photo helps), whether the camera restarted and when, whether the recording worked, and the zipped `windows/camera_private` folder (Android: **Export logs**).

## Step 2: open_gate_3x3 (the full open gate)

Only after test 6 looked right. `open_gate_3x3.cmd` (Android: **Open gate 3x3**; put back: `open_gate_putback.cmd`) applies:

- the mode swap;
- the 3840 × 2560 output size;
- the XAVC HS / XAVC S encoders with MP4 headers that say 3840 × 2560;
- XAVC S-I 4K;
- the 3:2 rear screen with the focus frames;
- the C3 preview cycle.

Run it the same way as test 6: cold boot in STILL, connect, run, then the closing session in MOVIE.

**What you should see:** the whole 3:2 picture filling the rear screen. C3 cycles the preview 3:2 → 2:1 → 2.25:1 → 2.4:1 → 3:2 (for 1.33x, 1.5x and 1.6x anamorphic lenses; the file does not change). A recording should be 3840 × 2560.

**Report:** the screen (a photo of something round helps), each C3 state, whether the focus frames sit right, any restart, and a 20-second clip's size (MediaInfo, see below).

Options you can add to the launcher: `--no-screen` (no rear-screen and C3 steps), `--no-si` (no XAVC S-I step), `--no-meta` (the MP4 headers keep saying 3840 × 2160).

## If the camera restarts by itself

Do **NOT** pull the battery first. Set STILL, unplug and replug USB, and run `dump_info.cmd` (Android: **Dump info**). Only then cold boot.

The dump copies the camera's kernel log, which records a restart ("REMOTE Exception detected", then a second warm boot). It also shows whether the kit's settings were still in place: a restart returns the camera to stock. If the camera does not respond at all, pull the battery.

## Diagnostics (kits v2 and v3: not needed now)

These tests made the 4K sensor mode read the full height. Runs 1 to 3 showed that this cannot work, so run them only if asked. Each runs from a cold boot and ends with one read-only session.

| Launcher (Windows; macOS `.command` twins; Android: under *Diagnostics*) | What it applies |
|---|---|
| `diag_test5_bottom_band.cmd` (put back: `diag_test5_putback.cmd`) | Kit v3 test 5: the full-height 4K sensor step, with a normal-size picture taken from the bottom. Run 3: restarted |
| `diag_test0_sensor_band.cmd` (put back: `diag_test0_putback.cmd`) | Kit v2 test 0: only the sensor's height setting. Run 2: the read-out moved, no restart |
| `diag_test1_sensor_only.cmd` | Kit v2 test 1: the full-height 4K sensor step, squeezed into 16:9 |
| `diag_test2_real_rows_only.cmd` | Kit v2 test 2: the same, keeping every row |
| `diag_test3_squeeze_hold.cmd` | Kit v2 test 3: run 1's full state |
| `diag_test4_real_rows.cmd` | Kit v2 test 4: the full state with the real-rows step |
| `diag_putback_test3.cmd` / `diag_putback_test4.cmd` | Put back test 1 or 3 / test 2 or 4 |

## All launchers

| Launcher | What it does | Writes to the camera? |
|---|---|---|
| `test6_mode_swap_only.cmd` | **Step 1**: the mode swap alone, then one read-only session | **Yes: memory only** |
| `test6_putback.cmd` | Puts back test 6 | Yes: memory only |
| `open_gate_3x3.cmd` | **Step 2**: the full open gate, then one read-only session | **Yes: memory only** |
| `open_gate_putback.cmd` | Puts open_gate_3x3 back (a step that finds stock bytes says NOTHING TO DO) | Yes: memory only |
| `screen_putback.cmd` | Puts back only the screen and C3 steps | Yes: memory only |
| `check_readonly.cmd` | Confirms the camera runs the 4.00 software the port was made from, and reads what every patch site holds. Verdict READY / NOT READY (while a state of this kit is applied it says NOT READY: expected) | No |
| `dump_info.cmd` | **The debug dump for testers.** Everything the check reads, plus the kernel log, the sensor's register state, the stored mode records, the resize set-up's view and margins, and the display | No |
| `diag_*.cmd` | The diagnostics above | Yes: memory only |
| `open_gate_window.cmd` | The desktop window (below) | (runs the launchers' applies) |

Nothing in this kit writes to the camera's firmware or to its settings. A cold boot (battery out for 10 seconds) undoes everything.

## One USB connection, and the desktop window

- **One connection for the whole run.** Every write launcher sends all its steps in **one** USB connection: plug in once and leave the cable in until the script says it is finished. The script starts with this kit's read-only check in that connection and writes nothing unless it says VERDICT READY, so a separate `check_readonly` run first is not needed. Each step is still the same pinned program, checked the same way, and the run stops at the first step that does not end in DONE or NOTHING TO DO. This way of running has worked on an A7 IV and an FX2; **it has not run on an A1 II yet** (run 3 used one connection per step). If a run stops at its second step saying the camera may not take a second program in one session, cold boot and run it again with `--replug` added (the old way: one connection per step, with an unplug and replug between, after a saved READY check).
- **The closing read-only session:** test 6, `open_gate_3x3` and the diagnostics end with it (their launchers pass `--movie-check`). On this camera a restart is quick and easy to miss, and that session reads the logs that show one.
- **The desktop window**: `windows/open_gate_window.cmd` and `macos/open_gate_window.command` open a window with every write launcher as a button, the boxes *Replug between steps* and *Movie check after apply*, the extra options, Self-test and Dry run. It runs the same script as the launchers and asks its questions in dialogs; on macOS it asks for your password once per run. It needs a Python with Tk (python.org's installer has it). Not run with a camera yet; more in `desktop/README.md`.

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
3. Each Windows launcher has a macOS twin with the same name (`macos/test6_mode_swap_only.command` and so on). Each live run asks for your Mac password: it is needed to hand the camera's USB connection to the script.

If macOS refuses to open a .command file, open System Settings > Privacy & Security and click "Open Anyway". Or open Terminal, type `bash` and a space, drag the file into the window, and press Return.

## Android

`android/A1II-OpenGate.apk` (version 0.8, kit v4) runs this kit from a phone connected by USB-C. It carries exactly the files in `windows/tools` and runs them unchanged. It has *Setup* and *Log* tabs; *Self-test*, *Dry run*, *USB devices* and *Export logs* are under *Tools*.

**App 0.8 (2026-11-29): USB fix.** The app now sends every USB write to the camera in pieces of 16 KB, as a PC does. Before, a phone often failed to send the larger programs (about 50 KB) in one go: the run stopped with "The write got no answer" and the camera dropped off USB (seen on an A7S III tester's phone). The camera receives exactly the same data, and the kit's files are unchanged. Not run on a phone yet.

1. Set **USB Power Supply: Off** on the camera.
2. Press **Test 6** first (**Put back Test 6** undoes it). If it looks right, press **Open gate 3x3** (**Put back** undoes it). The old tests are under *Diagnostics*.
3. Leave the cable in until the log asks for the closing session (or, with *Replug between steps* ticked, says unplug and plug in again); then do that with the phone cable. Never switch the camera off.
4. After a restart, press **Dump info** before you pull the battery.
5. **Export logs** writes a zip to `Download/A1II-OpenGate/`: send it back.

## Checking a clip

- **MediaInfo:** `mediainfo --Output="Video;%Width%x%Height% original %Width_Original%x%Height_Original%" FILE` gives 3840x2160 after test 6, and should give 3840x2560 with no "original" size after `open_gate_3x3`. ffprobe cannot show the header change: it reads the size from the stream.
- **Field of view:** take a still photo of the same scene from a tripod. It shows how much of the sensor height the clip covers.

## While open_gate_3x3 is applied

- Use only **XAVC HS 4K, XAVC S 4K or XAVC S-I 4K at 24p (23.98p), or 25p on PAL.** 29.97p/30p shows the picture but its encoder is not set up: it does not record correctly.
- 60p, 120p, S&Q, HD, the Super 35 crop and Proxy Recording are not set up.
- **8K cannot record** while it is applied. A cold boot restores it.
- Keep the A1 II's own **De-Squeeze Display Off**. C3 runs the preview cycle in MOVIE instead of its assigned function.
- The viewfinder is not changed.
- Playback of the 3840 × 2560 clips on the camera is expected to work but has not been tried. Try ONE clip; if it cannot display it, do not retry.
- Whether the power switch alone removes the patch on the A1 II is not known. Keep the camera on during an apply.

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
- `PORT_NOTES.md`: how the port was built, the runs so far, kits v2 to v4, the address map, the pins, and what is not known.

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

Thank you to Maximapple and leogenot (macOS layer). Sony-PMCA-RE (MIT, ma1co) is vendored in `windows/tools/third_party`. See NOTICE for every contribution and third-party licence.

Contributors keep the copyright in their own contributions (see NOTICE). Not affiliated with Sony. This kit comes with ABSOLUTELY NO WARRANTY; patching a camera is at your own risk.
