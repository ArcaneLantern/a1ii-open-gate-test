# A1 II open gate: test kit 5.8 (firmware 4.00)

**It records, at 24p and at 60p.** An A1 II (ILCE-1M2) has made nine clean **3840 × 2560 clips of the whole 3:2 sensor**, without the restarts, the blue cast and the bands of the first kits
(jacky5ting-ops): six at 24p on 26 and 28 December 2026, the longest of them three minutes long, and three at 60p with kit 5.6. A second one records at 24p too, with a native lens, its autofocus and SteadyShot
(marcusguacamole, [issue 5](https://github.com/ArcaneLantern/a1ii-open-gate-test/issues/5)). Two A1s, which have the same sensor, record with the same values, at 30p as well ([their kit](https://github.com/ArcaneLantern/a1-open-gate-test)).

60p, 50p and 30p are **[options of their own](#30p-60p-and-50p)**. **A camera set to PAL has to [stand on MOVIE when you apply](#on-a-pal-camera).** It is still a test kit: two A1 IIs have recorded with it so far, **[a frame rate or format that is not set up can freeze the camera](#what-can-freeze-the-camera)**, and there are
[things nobody has tried yet](#what-to-test-next).

What it does: a 3840 × 2560 recording of the whole 3:2 sensor at 24p (23.98p) in XAVC HS 4K, XAVC S 4K and XAVC S-I 4K (on a PAL camera at 25p in XAVC S 4K and
XAVC S-I 4K), MP4 headers that say 3840 × 2560, the whole picture at 3:2 on the rear screen, and the C3 button cycling an anamorphic preview
(3:2 → 2:1 → 2.25:1 → 2.4:1 → 3:2).

Everything is written to the camera's memory only. A cold boot (battery out for 10 seconds) returns the camera to stock.

**Right now:** switch the camera's [power saving off](#keep-the-camera-awake), run `open_gate_apply` ([on a PAL camera](#on-a-pal-camera) with the switch on MOVIE), record, and tell us how it went. Every launcher
shows **kit 5.8** in its window title and first line.

## On a PAL camera

**Apply with the switch on MOVIE, and leave it there until you have your clips:**

1. Take the battery out for 10 seconds. Set the Still/Movie/S&Q switch to **Movie** and switch on, at 25p in XAVC S 4K or XAVC S-I 4K.
2. When you see the picture, connect USB and run `open_gate_apply`.
3. Stay on MOVIE. After a visit to still images, take the battery out for 10 seconds and start again.

With still images the camera always runs at 60 Hz, whatever *NTSC/PAL Selector* says. On the way into Movie a PAL camera changes to 50 Hz, and works out the settings of its sensor modes again. It takes all of
our values with it but one: how far the taller picture is squeezed on its way to the encoder. A clip made after that would hold the normal 16:9 picture, about 1.2 times too tall. Going to Movie once and back before you
apply doesn't help. An NTSC camera never changes, so it starts in still images, as before.

marcusguacamole found this ([issue 5](https://github.com/ArcaneLantern/a1ii-open-gate-test/issues/5)), twice each way: after an apply on STILL four places had changed in MOVIE, after one on MOVIE none had. Nobody has reported a clip at 25p or 50p yet. The closing check and `dump_info` know this state, and say so.

## 30p, 60p and 50p

**Two launchers beside the plain open gate.** 60p has recorded on an A1 II and an A1 ([what has run](#how-it-got-here)), and 30p on two A1s. Nobody has reported 50p yet.
hehemetaball-stack asked for 30p ([issue 3](https://github.com/ArcaneLantern/a1-open-gate-test/issues/3) of the A1 kit), jacky5ting-ops for 60p.

| Launcher | What it adds to 24p and 25p | Where the camera has it |
|---|---|---|
| `open_gate_apply_rate30` | 30p (29.97p) | XAVC S 4K and XAVC S-I 4K |
| `open_gate_apply_rate60` | 60p (59.94p), on a PAL camera 50p, and 30p | XAVC S 4K and XAVC S-I 4K; for 60p and 50p also XAVC HS 4K, but only with a **4:2:0 10bit** record setting |

1. Run the plain `open_gate_apply` first, and see that 24p works on your camera (25p on a PAL camera, which doesn't need the 30p option).
2. Then run one of the two. If the plain open gate is still in place, it only adds what is missing.
3. Set the format and the frame rate, watch the picture for 15 to 20 seconds, and only then record.

**At 60p and 50p, don't use XAVC HS 4K with a 4:2:2 10bit setting: it [can freeze the camera](#what-can-freeze-the-camera).** For 4:2:2 10bit, use XAVC S 4K or XAVC S-I 4K.

Only the encoder side is different. For 60p the camera reads the sensor just as it does for 30p. The sensor step already covers that, and the taller read-out has enough time even at 60p. The
camera's encoder tables have entries of their own for each frame rate, and these options change those too: 56 more places for 30p, and another 148 for 60p and 50p. Each one is read back
from the camera when it is written. The closing check does not look at them, and says so. `open_gate_putback` puts back whichever you applied.

The rest of the camera keeps up with 60 taller pictures a second: in the four 60p clips we measured (three from an A1 II, one from an A1), every picture is a new one. None of them is
longer than 22 seconds. So please play a longer clip back on a computer, and look for repeated pictures and for a clip that is shorter or longer than the time you recorded. Use a shutter
speed of 1/125 s or faster for that: at 1/48 s, the A1 II's 60p clips showed every picture twice.

## What can freeze the camera

**Record only in a frame rate and format that your launcher sets up.** With any other, the recording can stay at 0:00, and neither the menu nor USB answers any more. The camera doesn't restart by itself.
**If that happens, take the battery out for 10 seconds,** switch on, and apply again.

| After | Set up | Not set up: don't record in it |
|---|---|---|
| `open_gate_apply` | 24p, or 25p on a PAL camera | 30p, 60p, 50p, 120p, 100p and S&Q |
| `open_gate_apply_rate30` | 24p, 25p and 30p | 60p, 50p, 120p, 100p and S&Q |
| `open_gate_apply_rate60` | 24p, 25p, 30p, 60p and 50p | XAVC HS 4K at 60p or 50p with a 4:2:2 10bit setting; 120p, 100p and S&Q |

It has happened once, on an A1, in XAVC HS 4K at 60p with a 4:2:2 10bit setting. Nobody has reported it from an A1 II, or trying the others. But in the A1 II's own code, run on a PC, they all end the same way: the camera asks for the
taller picture at every frame rate, and finds no entry for it in its encoder tables.

Why the kit can't set up XAVC HS 4K with 4:2:2 10bit at 60p and 50p: for the taller picture, that encoder would need more memory than the camera sets aside.

## Keep the camera awake

**When the camera goes to sleep (power saving) or is switched off, only half of the open gate goes away.** The sensor side, the output size and the screen
go back to stock, and the encoder stays at 3:2 (seen on 26 December). Don't record in that state: the encoder expects a taller picture than the camera
then sends. So before you apply, set in the camera's menu, under **MENU → Setup → Power Setting Option**:

- **Power Save Start Time: Off**
- **Power Save by Monitor: Does Not Link** (otherwise the camera can go to sleep when you close the monitor)

If the camera went to sleep all the same, or was switched off: unplug USB, take the battery out for 10 seconds, switch on, and apply again.

## What kit 5.8 changes

The open gate itself does not change: `open_gate_apply`, its options for 30p and 60p, and `--real-rows` send the same values and the same program files as in kit 5.7, so what has run with that one holds for this one too.

- **Test 5 is corrected.** Until kit 5.7 it had a fault of ours that restarts any camera, so it could not have told us anything. The camera makes each picture in two halves, left and right.
  One number names the first column that the right half hands over, and our builder had taken it for a row. In test 5, which takes its picture from further down, the right half then handed over only 832 of its 1,280 columns.
  Such a picture is never finished, and after 11 of them the camera restarts by itself. We found it in the A1 II's own code and tables, read and run on a PC. The corrected test has not run on a camera yet.
- **That is also the most likely reason for the two restarts of kit 5.3** ([below](#how-it-got-here)): there, 16 columns were missing. Every open gate since kit 5.4 has the camera's own number, and our builder now checks
  it in every version.
- **`--real-rows` has recorded in the right shape, on an A1** (hehemetaball-stack, [issue 5](https://github.com/ArcaneLantern/a1-open-gate-test/issues/5) of its kit), and it shows no more detail than the plain open gate. So the plain one stays the one to use. On an A1 II it has not run yet.

## What kit 5.7 changed

The open gate itself does not change: `open_gate_apply` and its options for 30p and 60p send the same values and the same program files as in kit 5.6, so what has run with that one holds for this one too.

- **A PAL camera [applies on MOVIE](#on-a-pal-camera),** and stays there. The scripts, the window and the app say so before you start, and the closing check and `dump_info` name what is missing if it went on in still
  images. marcusguacamole found this ([issue 5](https://github.com/ArcaneLantern/a1ii-open-gate-test/issues/5)).
- **The kit now warns of [the freeze](#what-can-freeze-the-camera).** The launchers, the window and the app name the frame rates and formats that your choice does not set up, right before you confirm and again at the end.
- **`--real-rows` is corrected.** Until kit 5.6 it had a fault of ours: from the taller picture the camera took only the middle 2,430 of the 2,880 rows for the file. That is the normal 16:9 picture, 1.185 times too tall. Now it
  takes all of them, like the plain open gate. It has not run on an A1 II; an A1 has recorded with the same step of its own kit since.
- **Without the XAVC S-I step** (`--no-si`, or its switch in the app) the kit no longer tells you to record in XAVC S-I 4K.
- **What has run on a camera is up to date.** The launchers still said that 30p and 60p had not.

## What kit 5.6 changed

The open gate itself does not change: the same values and the same program files as in kits 5.4 and 5.5.

- **30p, 60p and 50p, as options of their own** ([above](#30p-60p-and-50p)): `open_gate_apply_rate30` and `open_gate_apply_rate60`.
- **One put back for all.** `open_gate_putback` puts the encoder side back to stock, whichever you applied.
- **The closing check goes with them.** After one of these options it asks for that frame rate, says so if the clip was made at 24p after all, and names the places that it does
  not look at.
- **An apply that was not confirmed says so at the end.** If the closing check could not run or did not finish, the last lines now say *APPLIED, BUT NOT CONFIRMED*. The exit code is then 3, and
  also when the check found that something was missing. Both used to end with 0, like a run that went well. A report by jacky5ting-ops showed how easy that is to miss.
- **Ten lines less in the report of every step.** `!! read failed -21` was never a fault: ten names in a list of the camera's files are folders, and a folder can't be read as a file.
  jacky5ting-ops asked about them.
- **25p on a PAL camera:** the texts now say that it is in XAVC S 4K and XAVC S-I 4K. XAVC HS 4K has no 25p.

## What kit 5.5 changed

- **"In place" now means all of it.** The closing check and `dump_info` compare every place they look at with what your run wrote: on the camera core,
  on the encoder side and for the screen. They give the numbers, for example *sensor side (L5) 22 of 22 places*, and name what does not match. Before,
  one matching place on the camera core was enough. If something is missing or could not be read, they say so, and what to do. Nothing is ever
  applied again by itself. The steps for XAVC S-I and the C3 preview change other places, which this does not look at; it says that too.
  jacky5ting-ops asked for this, and Maximapple found the gap in the code.
- **The scripts ask you to switch power saving off first,** and they know a sleep when they see one.
- **The APS-C crop has a name now.** The scripts ask you to switch it off, and the closing check and `dump_info` say so when the camera was in it, instead of
  only *not in a 4K movie mode*. An A1's run showed that this was missing.

## How it got here

The kits before 5.0 restarted the camera. The sensor settings they changed choose only the rows the *autofocus* reads. The *picture* has its
own window in the sensor: an on/off switch, a first row and a number of rows. In the 4K modes that switch is off, and the sensor then always
sends its 16:9 band. The camera had been told to wait for 2,880 rows. They never came, and a stage that waits for missing rows restarts the
camera. The A1 has the same sensor and did the same.

A tester's tripod comparison (issue 2) is what showed it: with kit 2's test 0 the picture had not moved. Kit 5.0 switched the picture's window
on, and with that the camera records the taller picture.

| Date (2026) | What ran | Result |
|---|---|---|
| 26 November | kit 1: the whole open gate | the picture sat too high with a purple/black band at the bottom, then the camera restarted |
| 26 November | kit 2, test 0: the autofocus rows only | no restart; stripes and a colour cast; on a tripod, framed as stock |
| 28 November | kit 3, test 5: a normal-size picture from the bottom of the frame | restarted, four times out of four |
| 29 November | kit 4, test 6 and `open_gate_3x3` (the sensor mode swap), at 24p and 30p | the camera restarted within seconds of MOVIE (five restarts in the logs). **Three table values in that kit were wrong**, so it too waited for rows that never come |
| 25 December | kit 5.0, test 7 (jacky5ting-ops) | recorded, no restart; a strong blue cast and fine bands; the framing seemed to move |
| 25 December | kit 5.0, `open_gate_apply` | **recorded 3840 × 2560, no restart**; strong blue bands through the whole clip |
| 25 December | the same with APS-C/Super 35 on | recorded 3840 × 2560 without the bands, stretched vertically (the crop is not set up) |
| 25 December | kit 5.0, test 6 (the mode swap with the right table values) | every value written and read back; the camera restarted on switching to MOVIE |
| 26 December | kit 5.2, test 7 | recorded, no restart; no blue cast; the picture moved up by 9%, as planned; bands every 30 rows of the 4K picture, the test's own (below) |
| 26 December | kit 5.3, `open_gate_apply`, twice | every value written and read back; the live picture broke up and **the camera restarted**, both times |
| 26 December | **kit 5.4, `open_gate_apply`**, twice | **two clean 3840 × 2560 clips** (XAVC HS 4K, 23.98p, 10-bit 4:2:2, 7.5 seconds each), **no restart**, no blue cast, no bands to see |
| 28 December | **kit 5.5, `open_gate_apply`**, twice | **four clean 3840 × 2560 clips** (XAVC S-I 4K, 23.98p, 10-bit 4:2:2; one with AF-C, one with SteadyShot on, one of 3:02 minutes), **no restart**. The closing check of the second run found every place still in its place; that of the first run could not start |
| 28 December | **kit 5.6, `open_gate_apply_rate60`** | **three clean 3840 × 2560 clips at 60p** (59.94p, 10-bit 4:2:2; one in XAVC S 4K, two in XAVC S-I 4K, 18 seconds each), no picture repeated. The closing check of an earlier run that day: **no restart** |
| 30 December | **kit 5.6, `open_gate_apply`** on a second A1 II, set to NTSC (marcusguacamole, [issue 5](https://github.com/ArcaneLantern/a1ii-open-gate-test/issues/5)) | **clean 3840 × 2560 clips** at 24p in XAVC S-I 4K (10-bit 4:2:2), the longest 1:17 minutes, with a Tamron 35-150 mm, its autofocus, and every SteadyShot mode; no restart seen. By their own word: the closing check did not finish |
| 30 and 31 December | the same camera set to PAL | applied on STILL: in MOVIE four of the 22 places on the sensor side had changed. Applied on MOVIE: every place stayed ([why](#on-a-pal-camera)). No clip was reported |

**Kit 5.4 went back to the open gate that had recorded, with one change.** Kit 5.0's open gate recorded on jacky5ting-ops's A1 II. Kit 5.3's broke up
the live picture and restarted the same camera, twice. Between the two we had changed the first row of the sensor's window, the margins around the
picture and some of the picture settings. So those runs cannot say which of the changes restarts the camera, and making them all at once was a mistake
of ours. (Since kit 5.8 we know the most likely one: [missing columns](#what-kit-58-changes).) Kit 5.4 took kit 5.0's open gate again and moved only the window's first row, from 83 to 87, with the settings that name this row. That one
records clean.

**Why the first row.** In this read-out setting a window starts on a step of 8 sensor rows: every one of Sony's own movie windows starts 7 rows after
a multiple of 8, and the camera's focus magnifier rounds its position to 8 rows. Row 83 is four rows off that step, and the fine bands in the blue
clips repeat every 8 sensor rows. Test 7 of kit 5.2 started on row 79, on the step: it ran without a restart, and the blue cast and those bands were
gone. Row 87 is on the step too, and the whole window then lies inside the rows that Sony's own modes read. In kit 5.4's clips those bands are gone as
well.

**The bands in that test 7 clip came from the test itself, by all we can read in the firmware.** They repeat every 30 rows of the 4K picture. The
sensor's autofocus pixels sit in fixed rows, the same ones in every 60 sensor rows. The camera corrects these rows with a map, and its picture settings
say at which sensor row the picture starts. That test moved the picture by 224 rows and left those settings alone, so the camera corrected the wrong
rows. The full open gate sets both, and there they fit. So test 7 cannot tell whether the open gate is right, and the open gate comes first.
Since kit 5.3 test 7 moves the picture by 120 rows, four times 30, so that the map fits.

**Two smaller things.** 16 settings of the open gate hold the stock margin of 8 rows above the picture again, as in the version that recorded,
although the new frame has 6. And the settings for RAW output over HDMI, which ordinary recording does not use, leave empty what the camera leaves
empty (since kit 5.3).

**The report.** `dump_info` compares the sensor's registers with the table in the camera's memory, and shows the comparison with Sony's own table
beside it (kit 5.2). It names no time for a restart when the camera's clock can have gone round, which it does after 36 minutes. And it now says
that it counts the seconds to a restart from the start of the USB session that wrote the steps, not from the last step (kit 5.4). jacky5ting-ops
found the first and the last of these.

## What to test next

Two A1 IIs have recorded with it: at 24p in XAVC HS 4K and XAVC S-I 4K, for up to three minutes, with SteadyShot on, and with the autofocus of a native lens; and at 60p in XAVC S 4K and
XAVC S-I 4K. C3 cycles the preview. What would help most now, in this order:

1. **25p on a PAL camera,** [applied on MOVIE](#on-a-pal-camera): 10 to 20 seconds in XAVC S 4K or XAVC S-I 4K. Then 50p.
2. **Bright dots:** a few seconds with the lens cap on at ISO 4000, stock and open gate. An A1 shows [hundreds of dots](https://github.com/ArcaneLantern/a1-open-gate-test#bright-dots-in-dark-pictures) there. An A1 II may do the same, but nobody has looked yet.
3. **[30p](#30p-60p-and-50p),** and 60p in XAVC HS 4K with a 4:2:0 10bit setting. Both record on an A1.
4. **Autofocus:** a clip with AF-C on something that moves, and on a face near the edge of the picture. Does the focus stay on it?
5. **SteadyShot, hand-held:** does it hold the picture as well as without the open gate?
6. **Playback of ONE clip on the camera.**
7. A take of ten minutes or more.

**The faint patterns are explained.** Far below the noise of a single picture, the clips hold a few fixed patterns of rows. Two clips of the same wall, one stock and one open gate, show where they come from.
The one that repeats every 27 rows of the picture is as strong in the stock clip: it is the camera's own. The one that repeats every 7 rows comes from our read-out. It is 0.15 of 1023, too little
to see. Neither of the two clips has a fixed coloured dot.

## Order of work

0. **Switch power saving off** ([how](#keep-the-camera-awake)).
1. **A stock clip to compare with.** Put the camera on a tripod in front of a scene with clear detail along the top and the bottom edge.
   MOVIE, XAVC HS 4K at 24p (on a PAL camera XAVC S 4K at 25p), S&Q, Proxy Recording, APS-C/Super 35, De-Squeeze Display and SteadyShot Off, manual focus (so that
   focus breathing does not change the framing). Record 5 seconds. From here on, do not move the camera and do not touch the focus or zoom.
2. **`open_gate_apply`.** Cold boot (battery out for 10 seconds) on STILL, or [on a PAL camera on MOVIE](#on-a-pal-camera), connect USB and run it. It asks for the firmware version and a
   typed YES, checks the camera first and writes nothing unless that check says `VERDICT READY`. It applies the whole state in one USB
   connection: the sensor window at full height, the 3840 × 2560 output, the encoders, the rear screen and C3. Leave the cable in until the
   script asks for the closing Movie check (below), and record the test clip there: **watch the picture for 15 to 20 seconds first, and only then press REC**. The
   camera's logs do not say when a recording starts, so this tells us whether the picture or the recording brings on a restart. You should see the
   whole 3:2 picture filling the rear screen, C3 should cycle the preview, and the clip should be 3840 × 2560 with the colours of your stock clip.
   Bands show best on a plain, bright surface: a wall or the sky. If the check says that everything is in place, go on and record what you like.
3. **`test5_bottom_band`, only if `open_gate_apply` restarted the camera.** It takes a normal-size picture from the bottom of the full-height
   frame. Compare the **bottom edge** with stock: **A)** a normal 16:9 picture framed about 9% **lower**, or **B)** a purple/black band and/or
   a restart. Use the one of kit 5.8 or later: before that, [a fault of ours](#what-kit-58-changes) made it restart any camera.
4. **`test7_window`, only if the picture of `open_gate_apply` has bands or a colour cast.** It keeps the number of rows as it is and moves the
   picture up by 120 rows. Compare its clip with the stock clip:
   - **Clean, and the picture moved by about 5% of its height** (more of the scene at the top, less at the bottom): the window and the map are right.
     The fault is then in the full height itself.
   - **Bands or a colour cast:** please send the clip, and a short one of a plain, bright surface. How far apart the bands are says where they come from.
   - **Framed exactly as stock:** please report that.

**Please don't run `test6_mode_swap_only` or `open_gate_3x3` unless we ask you to.** They were the other way, in case the picture's window did
not work: the 4K movie modes borrow the sensor set-up of a live-view mode that reads the whole 3:2 sensor and combines 3 × 3 pixels into one
(2880 × 1920, about 2.9K of real detail, scaled up). Test 6 restarted the first A1 II that ran it with the right table values, and it is not
needed any more.

Cold boot between two different tests, or put the first one back. Put-backs: `test7_putback`, `open_gate_putback`, `test5_putback`,
`test6_putback`, `open_gate_3x3_putback`; a cold boot does the same.

### The closing Movie check

Every apply and every test ends with one more USB session that **only reads**. The script asks you to:

1. unplug the cable and set **MOVIE** at 4K 24p (25p on PAL; after `open_gate_apply_rate30` 30p; after `open_gate_apply_rate60` 60p, or 50p on PAL),
2. watch the rear screen for 15 seconds, and only then record a clip of 3 to 5 seconds,
3. plug the cable in again, still in MOVIE, without switching the camera off or letting it go to sleep.

It then says whether **everything** is still in place, step by step, or what is missing, whether the camera restarted since the steps were
written, and what the sensor's window registers hold. A restart on this camera is quick and easy to miss: an odd or dark picture for a
moment, then a normal one, which is the stock camera again. Once the kit works on your camera you can leave the check out with
`--no-movie-session` (in the window: *Skip the closing Movie check*).

**If the last lines say *APPLIED, BUT NOT CONFIRMED*,** the check could not run or did not finish. Nothing is lost: leave the camera on, plug USB in and run `dump_info`. Its last lines say
whether everything is in place.

In kit 4 this check started by itself a few seconds after the write, because the camera drops off USB for a moment when a session ends and
the kit took that for your unplug. It now counts only a cable that has been out for 8 seconds. A camera that restarts by itself leaves USB
and comes back too. If that takes 8 seconds or more, it looks like your unplug, and the check says which of the two it was.

### If the camera restarts

That is a result too, and it does no harm: the patch is only in memory, and the camera comes back stock. **Leave the battery
in, do not switch the camera off,** and plug USB in again when the script asks. It reads the camera's own logs, which say when the restart
was and why. If no script is waiting any more, run `dump_info`: its last lines, **WHAT THIS SAYS**, say what it found. If the camera does not
respond at all, take the battery out.

### The steps said DONE, but the clip is 3840 × 2160 and `dump_info` reads stock

Both are right. DONE means that every place was written, and read back from the camera, in that USB session. It holds until the camera
restarts, is switched off or goes to sleep. A camera that restarts by itself is back at stock: its next clip is an ordinary 3840 × 2160
one, and `dump_info` finds the camera's own values. The restart is easy to miss: the screen goes dark for a moment, and the camera is on
again. A tester of our ZV-E10 II kit ran into this ([issue 17](https://github.com/ArcaneLantern/zve10ii-open-gate-test/issues/17) there). (The files of tests 5, 6 and 7 are
3840 × 2160 ones by design: there only the framing tells the difference.)

Since kit 5.1 `dump_info` says so itself. Its last lines, **WHAT THIS SAYS**, compare the camera with your newest apply and read the crash
record in the camera's own log: which task stopped, and where. The camera keeps that log over a restart. Taking the battery out clears it,
and so does the power switch. So run `dump_info` **before** you switch the camera off or take the battery out.

If the crash record names the task `CAM_VD_SEQUENCE` and pc `0x00509c76`, the restart is the camera's own doing: after 11 frames that did
not finish, its software stops on purpose and starts again. Testers' A1 IIs have stopped that way.
[jeromykovatana](https://github.com/jeromykovatana) worked this out on the ZV-E10 II. If yours shows a crash record, please send the folder.
`PORT_NOTES.md` has the technical side.

### What to send back

- The newest folders in `windows/camera_private`, zipped (Android: *Export logs*).
- The stock clip and the test clip of the same scene from the same tripod position, or one full-size frame from each.
- What the screen showed in MOVIE (a phone photo helps), and whether and when the camera restarted. If it did: had you pressed REC by then, and is
  there a cut-off or 0-byte MP4 file on the card? (Only a recording that was running leaves one.)
- The recording mode, the focus mode and the SteadyShot setting. The camera's logs do not hold them.
- After `open_gate_apply`: the clip's size (MediaInfo, see below), whether it shows the whole 3:2 frame, what C3 did and
  whether the focus frames sit right.

## All launchers

Windows `.cmd`; macOS `.command` with the same names; the Android app has the same steps as buttons.

| Launcher | What it does | Writes to the camera? |
|---|---|---|
| `open_gate_apply` / `open_gate_putback` | **First**: the open gate, that is the sensor window, 3840 × 2560 output, encoders, rear screen, C3 | **Yes: memory only** |
| `open_gate_apply_rate30` | The open gate with 30p as well as 24p and 25p ([how](#30p-60p-and-50p)). `open_gate_putback` puts it back | Yes: memory only |
| `open_gate_apply_rate60` | The open gate with 60p, 50p and 30p as well ([how](#30p-60p-and-50p)). `open_gate_putback` puts it back | Yes: memory only |
| `test5_bottom_band` / `test5_putback` | If the open gate restarts the camera: the full height with a normal-size picture from the bottom of the frame ([corrected in kit 5.8](#what-kit-58-changes)) | Yes: memory only |
| `test7_window` / `test7_putback` | If its picture has bands or a colour cast: only the sensor's picture window, moved up by 120 rows | Yes: memory only |
| `test6_mode_swap_only` / `test6_putback` | Only if we ask: the sensor mode swap. It restarted the first A1 II that ran it | Yes: memory only |
| `open_gate_3x3` / `open_gate_3x3_putback` | Only if we ask: the open gate on the mode swap | Yes: memory only |
| `screen_putback` | Puts back only the rear-screen and C3 steps | Yes: memory only |
| `check_readonly` | Confirms that the camera runs the 4.00 software the port was made from, and reads what every patch site holds. READY / NOT READY (while one of the tests or `--real-rows` is applied it says NOT READY: expected). Its last lines, **WHAT THIS SAYS**, say how much of the open gate is in place. The launchers that apply something run it by themselves | No |
| `dump_info` | **The debug dump for testers.** Everything the check reads, plus the kernel log, the sensor's register state, the stored mode records, the resize set-up's view and margins, and the display. Its last lines, **WHAT THIS SAYS**, say whether everything is still in place, went to stock after a sleep, or the camera restarted by itself | No |
| `open_gate_window` | The desktop window (below) | (runs the launchers' applies) |

Options you can add to `open_gate_apply` and `open_gate_3x3`: `--no-screen` (no rear-screen and C3 steps), `--no-si` (no XAVC S-I step),
`--no-meta` (the MP4 headers keep saying 3840 × 2160). Only for `open_gate_apply`, once it has worked: `--real-rows` (the first scaler keeps
all 2,880 rows; on an A1 it has shown no more detail than the plain open gate; it has not run on an A1 II), `--rate30` and `--rate60` (what `open_gate_apply_rate30` and `open_gate_apply_rate60` do; `--rate60` needs the XAVC S-I step and the MP4 headers). `--hold-view` adds one more step, only if the closing check says that the resize view DIFFERS. Every launcher accepts
`--dry-run` (shows what would be sent; sends nothing).

**The exit code of an apply:** 0 when every step is done and the closing check, if there is one, found everything in place; 1 when the run stopped before that; 3 when the steps are applied, but the closing
check found something else or did not finish.

## One USB connection, and the desktop window

- **One connection for the whole run.** Plug in once and leave the cable in until the script asks for the closing check. The run stops at
  the first step that does not end in DONE or NOTHING TO DO. DONE holds until the camera restarts, is switched off or goes to sleep
  ([above](#the-steps-said-done-but-the-clip-is-3840--2160-and-dump_info-reads-stock)).
  This has run on an A1 II, an A1, an A7 IV and an FX2. If a run stops at its second step because the camera does not take a second program
  in one session, cold boot and run it again with `--replug` (one connection per step, after a saved READY check).
- **The desktop window**: `windows/open_gate_window.cmd` and `macos/open_gate_window.command` open a window with every write launcher as a
  button, two boxes (*Replug between steps*, *Skip the closing Movie check*), the extra options, Self-test and Dry run. It runs the same
  script as the launchers and asks its questions in dialogs; on macOS it asks for your password once per run. It needs a Python with Tk
  (python.org's installer has it). Not run with a camera yet; more in `desktop/README.md`.

## Before you start

1. The camera's menu must show **Ver. 4.00**. On any other version, stop and tell us the version.
2. Set **USB Connection Mode: Mass Storage (MSC)**.
3. Use a charged battery, and switch [power saving off](#keep-the-camera-awake). Do not record or play back while a step runs.
4. **APS-C S35 Shooting: Off** (MENU → Shooting → Image Quality/Rec). The open gate is for the full frame only. On *Auto*, an APS-C lens switches the crop on by
   itself, and the clip is then the normal 16:9 picture, stretched.
5. **Modes.** Below, "STILL" means the Still/Movie/S&Q switch under the mode dial on **Still**, with the mode dial on P, A, S or M. "MOVIE" means the switch on **Movie**.

## Windows, once

1. Install Python 3.10 or later from python.org (with the "py launcher").
2. Run `windows/setup.cmd`.
3. Install the libusb-win32 driver for the camera with [Zadig](https://zadig.akeo.ie): Options, List All Devices, pick the camera, choose libusb-win32, Replace Driver. The first run switches the camera to service mode, where it shows up as a new device: install the driver for that one too, then run the step again.

## macOS, once

1. Install Python 3.9 or later. The one macOS offers with the Xcode Command Line Tools works (run `xcode-select --install` in Terminal), or install it from python.org.
2. Double-click `macos/setup.command`.
3. Each Windows launcher has a macOS twin with the same name (`macos/open_gate_apply.command` and so on). Each live run asks for your Mac password: it is needed to hand the camera's USB connection to the script.

If macOS refuses to open a .command file, open System Settings > Privacy & Security and click "Open Anyway". Or open Terminal, type `bash` and a space, drag the file into the window, and press Return.

## Android

`android/A1II-OpenGate.apk` (version 5.8) runs the kit from a phone connected by USB-C. It carries the scripts and libraries of kit 5.8 and
runs them unchanged. It has *Setup* and *Log* tabs; *Self-test*, *Dry run*, *USB devices* and *Export logs* are under *Tools*. For the clean
recordings of 26 and 28 December the kit was applied from Android, and kit 5.6's 60p option has run from Android as well.

1. Set **USB Power Supply: Off** on the camera, and its [power saving off](#keep-the-camera-awake).
2. Press **Open gate** ([on a PAL camera](#on-a-pal-camera) with the switch on MOVIE). For 30p, 60p or 50p, choose that under *Frame rates* first. Test 5 is under *If the open gate restarts the camera*, Test 7 under *If its picture has bands or a colour cast*; Test 6
   and Open gate 3x3 are under *Only if we ask*.
3. Leave the cable in until the log asks for the closing Movie check (or, with *Replug between steps* ticked, says unplug and plug in
   again); then do that with the phone cable. Never switch the camera off.
4. After a restart, leave the battery in, do not switch the camera off, and plug in again when the log asks. If nothing is waiting any
   more, press **Dump info**.
5. **Export logs** writes a zip to `Download/A1II-OpenGate/`: send it back.

## Checking a clip

- **MediaInfo:** `mediainfo --Output="Video;%Width%x%Height% original %Width_Original%x%Height_Original%" FILE` gives 3840x2160 after the
  tests, and should give 3840x2560 with no "original" size after `open_gate_apply`. ffprobe cannot show the header change:
  it reads the size from the stream.
- **Field of view:** take a still photo of the same scene from a tripod. It shows how much of the sensor height the clip covers.

## While an open gate is applied

- Use only **24p (23.98p) in XAVC HS 4K, XAVC S 4K or XAVC S-I 4K, or on a PAL camera 25p in XAVC S 4K or XAVC S-I 4K.**
- **A PAL camera stays on MOVIE** until you have your clips ([why](#on-a-pal-camera)). Playback in between changes nothing.
- **30p only after [`open_gate_apply_rate30`](#30p-60p-and-50p)** or `open_gate_apply_rate60`, in XAVC S 4K or XAVC S-I 4K.
- **60p and 50p only after [`open_gate_apply_rate60`](#30p-60p-and-50p),** and not in XAVC HS 4K with a 4:2:2 10bit setting.
- **Anything that is not set up [can freeze the camera](#what-can-freeze-the-camera),** also when the live view shows the picture: a frame rate without its option, 120p, 100p and S&Q.
- HD, the Super 35 crop and Proxy Recording are not set up either. With **APS-C/Super 35 on, a clip comes out 3840 × 2560 but stretched
  vertically**: keep it off. On *Auto*, an APS-C lens switches it on by itself.
- Keep **RAW output over HDMI off**: at full height the camera's raw buffer is too small for it.
- **8K cannot record** while it is applied. A cold boot restores it.
- Keep the A1 II's own **De-Squeeze Display Off**. C3 runs the preview cycle in MOVIE instead of its assigned function.
- The viewfinder is not changed.
- Playback of the 3840 × 2560 clips on the camera is expected to work but has not been tried. Try ONE clip; if it cannot display it, do not retry.
- Sony's XML metadata, in the clip and beside it, still says 3840 × 2160. The MP4 headers say 3840 × 2560.
- Keep the camera on and awake ([how](#keep-the-camera-awake)). After a sleep or the power switch: battery out for 10 seconds, then apply again. A restart
  clears the open gate, and so does taking the battery out for 10 seconds.

## If something stops

Every stop prints a reason and says whether anything was sent. Please send that text.

- *the camera is in service mode but that device has no libusb driver yet*: do the Zadig step for the new device and run again.
- *the camera did not come back as a service device within 5 seconds*: rare. Nothing was written. Take the battery out for 10 seconds before you try again:
  when one A1 was tried again without that, it restarted by itself.
- *DeviceInfo.xml is not the file of the 4.00 update*, or *DIFFERS from the 4.00 update*: not an A1 II on 4.00. Nothing further is sent.
- *The read-only check did not say READY*: cold boot and run again. While one of the tests or `--real-rows` is applied in the same power-on, the check says NOT READY: put it back or cold boot first.
- *the stored records hold neither timing variant*: a PAL camera has changed between STILL and MOVIE since an earlier apply. Nothing was written by this one. Take the battery out for 10 seconds, and
  [apply on MOVIE](#on-a-pal-camera). On an NTSC camera: please send the folder.
- *a libJit.so is already on the service partition*: a session broke half-way. Replug and run the same step with `--remove-only`.

## What is in here

- `windows/`: the launchers, `setup.cmd`, and `tools/`: the scripts, the pinned program files and their source, the patch designs, and the emulations.
- `macos/`: `setup.command` and one `.command` per Windows launcher.
- `desktop/`: the desktop window.
- `android/A1II-OpenGate.apk`: the phone app.
- `PORT_NOTES.md`: how the port was built, the runs so far, the kits up to 5.8, the address map, the pins, and what is not known.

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

Thank you to patrickronaghi (the tripod comparison and two fault reports), jacky5ting-ops (the runs of kits 5.0 to 5.6, the first clean clips, 60p among them, a stock and an open-gate clip of the same wall, the measured bands, the state after a sleep, four faults in the report, and asking for 60p), marcusguacamole (a second A1 II, with a native lens and SteadyShot, and what a PAL camera needs), moonlitkat-beep (test runs on an A1), Maximapple (the start row, the sensor tables, telling a restart in the picture from one in a recording, the gap in the closing check), hehemetaball-stack (asking for 30p, and what it needs, measuring the bright dots, and comparing the real rows with the plain open gate, all on an A1), rrm30008 (30p and 60p on an A1, and finding the freeze), jeromykovatana (the reading of the camera's own stop) and leogenot (macOS layer). Sony-PMCA-RE (MIT, ma1co) is vendored in `windows/tools/third_party`. See NOTICE for every contribution and third-party licence.

Contributors keep the copyright in their own contributions (see NOTICE). Not affiliated with Sony. This kit comes with ABSOLUTELY NO WARRANTY; patching a camera is at your own risk.
