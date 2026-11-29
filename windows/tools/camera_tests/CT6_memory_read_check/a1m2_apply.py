"""A1 II (ILCE-1M2) firmware 4.00: apply, or put back, the open-gate state in the camera's MEMORY.

  python a1m2_apply.py apply    [--no-screen] [--no-meta] [--no-si] [--real-rows] [--dry-run]
  python a1m2_apply.py test5 | test0 | test1 | test2 | test3 | test4  [--dry-run]     (kit v2/v3: the bisection after the first A1 II run)
  python a1m2_apply.py putback-test5 | putback-test0  [--dry-run]                  (T6 / B6: put back test5 or test0 only)
  (kits v2 and v3: `apply` refuses and points to the tests; test3 / test4 are the full state)
  python a1m2_apply.py putback  [--no-screen] [--no-si] [--real-rows] [--dry-run]
  python a1m2_apply.py screen | screen-putback  [--dry-run]
  every one also takes --selftest (each step's self-test, nothing sent), --replug and --movie-check (below)

ONE USB SESSION (2026-11-29): every step of a run goes to the camera in ONE service session (one_session.py): one wait for the camera as a
USB drive, no unplugging between steps. A run that writes (apply, screen, the tests) starts that session with the kit's READ-ONLY check
(check_readonly's library): nothing is written unless it says VERDICT READY, so no separate check_readonly run is needed first. Each step is
still the pinned library, run by a1m2_run.py's own per-library code; the session stops at the first step that does not end in DONE or NOTHING
TO DO. Before the camera, the whole plan runs on the simulated camera. NOT RUN ON AN A1 II YET (it ran on an A7 IV and an FX2).
  --replug       the old way: each step in its own USB session, with an unplug and replug in between (and the newest saved
                 check_readonly must say READY first)
  --movie-check  after apply, screen or a test: the closing read-only dump in Movie (a second connection; see below). Off by default;
                 the test launchers pass it: on this camera a restart is quick and easy to miss, and that dump reads the logs that show one.
  --dry-run / --selftest also run the whole plan as ONE simulated session (not with --replug).

The A1 II port (2026-11-26) of the open-gate state that works on the A7 IV, A7S III and FX3: a true 3840x2560 file of the whole 3:2 sensor,
shown at 3:2 on the rear screen, with the C3 button cycling an anamorphic preview. NOTHING OF THIS KIT HAS RUN ON AN A1 II. How it is built
(modding/A1M2_PORT.md and its part notes):
  - The A1 II reads its full-frame 4K picture 2x2-binned from a 16:9 band of the sensor (4320x2430). The sensor sets that band with two
    register-matrix cells (start block, half-height); L5 sets them to the full height in the 4K modes' own sensor setting (4320x2880, 3:2),
    keeps the 4K mode's line timing, and squeezes the taller picture into the stock 4320x2430 first-stage picture (the A7 IV's ogsq_v3 method),
    in the four drive modes that share the 4K picture records (0x820, 0x2820, 0x8c0, 0x28c0).
    --real-rows uses R5 instead: the same window, and the first scaler keeps all 2,880 rows (the second scaler then makes 3840x2560 at 1.125 on
    both axes: more vertical detail, less proven: the A7 IV ran it only after its squeezed form worked).
  - L16 makes the 4K output 3840x2560; L19 sets up the XAVC HS 4K and XAVC S 4K encoders and the MP4 headers for it; I19 does the same for
    XAVC S-I 4K (--no-si leaves it out).
  - S16 fills the 3:2 rear screen with the picture (and moves the focus-frame rectangles with it); C19 makes C3, in movie mode, cycle the
    preview 3:2 -> 2:1 -> 2.25:1 -> 2.4:1 -> 3:2 (de-squeeze for 1.33x, 1.5x and 1.6x anamorphic lenses; the file does not change).
  - No raw-write-buffer step: the A1 II's stock buffer already holds the taller first stage.

  KIT v2 (2026-11-26), after the first A1 II run (every step applied; the live view showed the picture moved up with a purple/black band at
  the bottom; ~15 s later or at record start the camera restarted with the forced 'S-Ele Refresh ng' exception: the stage after the first
  scaler never finished). The cause is not known yet: the targets below take the state apart, from the sensor step alone upwards.
    test5  (kit v3, the FIRST test) T5 only (ogbb_a1m2_v1): the full design's sensor side (window at full height, read-out, matrix cells)
           with the four picture records taking the stock-size 2,446-row stage from active row 450, i.e. from the bottom of the frame:
           a normal 16:9 picture framed ~9% LOWER than stock if the sensor delivers its full height; a purple/black band at the bottom
           (~18%) and a restart if only ~2,462 lines arrive -> then the closing dump
    test0  B5 only: the sensor's window registers at full height and the read-out length, every other table and the picture records stock
           (fhband_a1m2_v1): the framing moves UP by ~9% if the sensor reads beyond its band, stays as stock if not -> then the closing dump
    test1  L5 only (the squeezed full-height sensor step, nothing else)                  -> then the closing dump
    test2  R5 only (the same window, the first scaler keeps every row)                   -> then the closing dump
    test3  L5, F16, L16, L19, I19, S16, C19 = apply (F16: the resize set-up keeps the records' first-scaler size, the A7 IV's behaviour)
    test4  R5, L16, L19, I19, S16, C19 = apply --real-rows
  F16 (fehold_a1m2_v1) is one code word of the resize set-up 0x521438: the A1 II's first-scaler override is never applied. In emulation the
  override does not fire in the first run's state (evidence/a1m2/rcinput_emu_a1m2.json); F16 removes the dependence on the margin.

  apply    seven steps, each its own USB session (= test3): L5 sensor side (ogsq_a1m2_v1), L16 output size (outsz2560_a1m2_v1), L19 encoder side
           (ogfile2560_hs_s_a1m2_v2) after F16 (fehold_a1m2_v1), I19 XAVC S-I 4K (ogfilesi2560_a1m2_v1), S16 rear screen at 3:2 with the focus frames (lcdfill_a1m2_v1),
           C19 the C3 preview routine (lcdcycle_a1m2_v1). --no-screen leaves out S16 and C19; --no-meta uses N19 (the MP4 headers keep
           3840x2160); --no-si leaves out I19; --real-rows uses R5 for L5. A step that finds its bytes already applied says NOTHING TO DO
           and counts as passed.
  putback  the reverse: C20, S17, I20, L20, L17, F17, L6 (R6 and no F17 with --real-rows; steps that find stock say NOTHING TO DO). A cold boot (battery out for 10 seconds) also undoes everything.
  screen / screen-putback   only the screen steps (S16, C19) or their put back (C20, S17).

The closing session (apply and screen): the script asks for Movie and an unplug and replug and runs the read-only dump itself, which reads
what the four stored records program (the window), the register matrix's window cells, the panel type, and the screen state. Nothing is
written in that session.

Rules it keeps:
- It writes only after the read-only check of this kit says VERDICT READY: in the same session (the default), or, with --replug, the
  newest saved check_readonly.
- It stops at the first step that does not end in DONE or NOTHING TO DO, and says what state that leaves.
- Each step is one pinned library; the runner (a1m2_run.py) refuses any other bytes (in one session: each write must be that step's
  pinned library, in the planned order).
Nothing is written to a firmware file or to the camera's settings. What is written lives in the running camera's memory. A cold
boot (battery out for 10 seconds) removes it. Whether the power switch alone removes it on the A1 II is not known (it did on the A7S III,
not on the A7 IV), so keep the A1 II switched on from the first step to the last.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "CT1_usb_first_contact"))
sys.path.insert(0, str(HERE))
import ct1_common as c  # noqa: E402
import a1m2_run  # noqa: E402

FIRMWARE = a1m2_run.FIRMWARE
STEPS = {"apply": ("L5", "F16", "L16", "L19", "I19"), "putback": ("I20", "L20", "L17", "F17", "L6"), "screen": ("S16", "C19"), "screen-putback": ("C20", "S17"),
         # kit v2: the bisection (README.md): the sensor step alone, the real-rows sensor step alone, the default state, the real-rows state
         "test1": ("L5",), "test2": ("R5",), "test3": ("L5", "F16", "L16", "L19", "I19"), "test4": ("R5", "L16", "L19", "I19"),
         "test0": ("B5",), "putback-test0": ("B6",),
         # kit v3: test5 = the bottom band (T5): does the sensor deliver rows below the stock band's end?
         "test5": ("T5",), "putback-test5": ("T6",)}
# kit v2: the full apply is not offered. The first run's restart is not explained (the resize override, which F16 holds, is ruled out in
# emulation), so the full state (test3) is expected to fail the same way until test0 and test1 are reported.
APPLY_REFUSED = ("This kit (v3) does not run the full apply: the first A1 II run restarted the camera and the cause is not known yet (the\n"
                 "resize-size override that F16 holds is not the cause in emulation; test0 showed the sensor's read-out start moves), so the\n"
                 "full state is expected to fail the same way until test5 is reported.\n"
                 "Run test5_bottom_band first, from a cold boot, SteadyShot OFF, and report (README.md). The full open gate with C3 waits for\n"
                 "test5's answer. Nothing was sent.")
WHOLE = ("apply", "putback", "test3", "test4")
RUNNER = HERE / "a1m2_run.py"
LISTER = HERE.parent / "CT1_usb_first_contact" / "ct1_stage2_service.py"
STILL = "still images (the Still/Movie/S&Q switch under the mode dial on Still; the mode dial on P, A, S or M)"
MOVIE = ("Movie (the Still/Movie/S&Q switch on Movie; File Format XAVC HS 4K, XAVC S 4K or XAVC S-I 4K at 24p (23.98p), or 25p on a PAL camera; "
         "Proxy Recording off)")


def say(text=""):
    print(text, flush=True)


def sessions():
    """Saved sessions of this kit, newest first: (folder, manifest)."""
    root = c.PRIVATE_ROOT
    out = []
    if root.is_dir():
        for folder in sorted((p for p in root.iterdir() if p.is_dir() and p.name.startswith("CT6_")), reverse=True):
            try:
                out.append((folder, json.loads((folder / "manifest.json").read_text(encoding="utf8"))))
            except (OSError, ValueError):
                continue
    return out


def last_check():
    """The newest saved read-only check of this kit that fetched a result: (folder name, ready?) or None. A check that stopped before the
    camera answered says nothing and is skipped. A check made with another kit does not count: its header is not this helper's."""
    for folder, man in sessions():
        res = man.get("results", {})
        f = (res.get("ct6", {}).get("result") or {}).get("s3")
        if res.get("which") in ("check", "dump") and f:       # a dump makes every check the check makes, and gives the same verdict
            current = "a1m2read_v3 " in f.get("header", "") and "ILCE-1M2 4.00" in f.get("header", "")      # kit v3's helper only
            return folder.name, current and bool(f.get("ready")) and not f.get("identity_differs")
    return None


def last_result_sha():
    """The SHA-256 of the result the newest session fetched: the runner deletes a result left on the RAM disk only if it has this hash."""
    for _, man in sessions():
        try:
            return man["results"]["ct6"]["result"]["sha256"]
        except (KeyError, TypeError):
            continue
    return None


def usb_state():
    r = subprocess.run([sys.executable, "-I", "-B", str(LISTER), "--list"], capture_output=True, text=True, encoding="utf8", errors="replace", cwd=str(LISTER.parent))
    import re
    m = re.search(r"libusb sees: (\d+) Sony mass-storage device\(s\).*?, (\d+) Sony service device\(s\)", r.stdout)
    if not m:
        return "other"
    return "drive" if int(m.group(1)) == 1 and int(m.group(2)) == 0 else "service" if int(m.group(2)) else "other"


def wait_for_drive(first, timeout=600):
    asked, end = False, time.time() + timeout
    while usb_state() != "drive":
        if not asked:
            say()
            if first:
                say("The camera is not showing as a USB drive. Turn it on, set %s, connect USB (USB Connection Mode: Mass Storage (MSC))." % STILL)
            else:
                say(">>> Unplug the USB cable from the camera and plug it in again.")
                say(">>> Do NOT power the camera off or pull the battery: that would leave the steps half done.")
            say("Waiting for the camera (Ctrl+C to stop) ...")
            asked = True
        if time.time() > end:
            return False
        time.sleep(2)
    return True


def wait_for_replug(timeout=900):
    """Wait until the camera has been unplugged and shows up as a USB drive again. False on timeout."""
    end = time.time() + timeout
    while usb_state() != "other":                    # still plugged in, as a drive or in service mode
        if time.time() > end:
            return False
        time.sleep(1)
    while usb_state() != "drive":
        if time.time() > end:
            return False
        time.sleep(2)
    return True


def movie_session():
    """The closing read-only session, taken in movie mode."""
    say()
    say("=" * 78)
    say("One more session, and it only READS: it records what the camera holds after the apply, for the report.")
    say(">>> 1. Unplug the USB cable.")
    say(">>> 2. Set %s." % MOVIE)
    say("       Look at the rear screen for five seconds and remember it: the whole 3:2 picture, or anything odd (lines, colours, black parts)?")
    say("       Press C3 a few times: the picture should get narrower bands (2:1, 2.25:1, 2.4:1) and come back to 3:2.")
    say(">>> 3. Plug the USB cable in again, still in Movie.")
    say(">>> Do NOT switch the camera off: whether the power switch removes the patch on the A1 II is not known.")
    say("Waiting for the unplug and the replug (Ctrl+C to stop; the patch stays applied either way) ...")
    if not wait_for_replug():
        say("The camera did not come back as a USB drive. The steps are applied all the same.")
        return
    cmd = [sys.executable, "-I", "-B", str(RUNNER), "dump", "--go", "--firmware-shown", FIRMWARE]
    clear = last_result_sha()
    if clear:
        cmd += ["--clear-result", clear]
    rc = subprocess.run(cmd).returncode
    which, f = step_outcome()
    say()
    if rc or which != "dump" or not f:
        say("The read-only session did not finish. The steps are applied all the same.")
        return
    decoded = f.get("decoded") or {}
    w = (decoded.get("design_mode_windows") or {}).get("0x8c0")
    if w:
        say("The 4K 24p mode's stored record programs a %d-row window, band row %d (%s; stock 2430 rows from band row 222)." % (w["height"], w["band_row"], w["state"]))
    mc = decoded.get("matrix_column_2_window_cells")
    if mc:
        say("The sensor's window cells in the 4K setting: start block %s, half-height %s (%s; open gate 1 and 30)." % (mc["start_block"], mc["half_height"], mc["state"]))
    panel = (decoded.get("display") or {}).get("panel_types")
    if panel:
        say("The rear panel reports type %d (%s). Please send this folder: it settles the A1 II's panel shape." % (panel["rear"], panel["rear_aspect"]))
    say("(After --real-rows the read-only check counts the four picture records as OTHER and says NOT READY: that is expected, they hold R5's bytes.)")
    say(">>> Unplug USB now.")


def step_outcome():
    for _, man in sessions():
        f = man.get("results", {}).get("ct6", {}).get("result", {}).get("s3")
        return (man.get("results", {}).get("which"), f) if f else (None, None)
    return None, None


def plan(a):
    """The steps of one run, in order."""
    steps = STEPS["test4" if a.what == "apply" and a.real_rows else a.what]
    if a.what == "putback" and a.real_rows:
        steps = tuple(k for k in steps if k != "F17")
    if a.no_meta:
        steps = tuple("N19" if k == "L19" else k for k in steps)
    if a.no_si:
        steps = tuple(k for k in steps if k not in ("I19", "I20"))
    if a.real_rows:
        steps = tuple({"L5": "R5", "L6": "R6"}.get(k, k) for k in steps)
    if a.what in ("apply", "putback", "test3", "test4") and not a.no_screen:
        steps = steps + STEPS["screen"] if a.what != "putback" else STEPS["screen-putback"] + steps
    return steps


# ------------------------------------------------------------ one USB session (one_session.py, 2026-11-29)

HELPER_LABEL = 'a1m2read_v3 '                  # the read-only helper last_check() accepts

NOT_READY_TEXT = b"a1m2read a1m2read_v3 check for ILCE-1M2 4.00; read-only\n== summary\nVERDICT NOT READY (simulated)\n== done\n"


def check_ready(facts):
    """The read-only check as last_check() reads a saved one: this kit's helper, this camera's software, VERDICT READY. (ok, text)"""
    f = facts.get("s3") or {}
    head = f.get("header", "")
    current = HELPER_LABEL in head and "ILCE-1M2 4.00" in head
    ok = bool(facts.get("header_ok")) and current and bool(f.get("ready")) and not f.get("identity_differs")
    return ok, "%s%s" % (f.get("verdict", "no verdict line"), "" if ok else ": nothing is written unless the read-only check says READY")


def one_session_plan(steps, applying):
    """The read-only check first for a run that writes (nothing is written unless it says READY), then the steps."""
    return (("check",) if applying else ()) + tuple(steps)


def kit_adapter(plan):
    import one_session as osn
    return osn, osn.KitAdapter(a1m2_run.R, a1m2_run.c, a1m2_run, check_ok=check_ready, name="a1m2_one_session_%dsteps" % len(plan))


def one_session_selftest(plan):
    """The whole plan as ONE session on the simulated camera (one_session.selftest). Nothing is sent to any device."""
    osn, ad = kit_adapter(plan)
    libs = osn.libraries(plan, ad)
    good, bad = osn.selftest(plan, libs, ad)
    if plan[0] == "check":                                         # this kit's gate: a check that says NOT READY stops before any write
        keep = a1m2_run.run_helper
        a1m2_run.run_helper = lambda data: (NOT_READY_TEXT, "canned") if a1m2_run.WHICH == "check" else keep(data)   # use() puts it in the runner
        try:
            s, sim, stopped = osn.simulate(plan, libs, ad)
        finally:
            a1m2_run.run_helper = keep
        writes = [e["name"] for e in s.events if e["kind"] == "service_out"].count("SET_FILE2")
        (good if stopped and writes == 1 else bad).append("the read-only check says NOT READY: the session stops after it, no write step is sent")
    for line in good:
        say("PASS  one session: " + line)
    for line in bad:
        say("FAIL  one session: " + line)
    if bad:
        raise SystemExit("STOP: the one-session self-test failed. Nothing was sent to any device.")
    say("The %d steps in ONE session on the simulated camera: every check passed. Nothing was sent to any device." % len(plan))


def one_session_apply(what, plan, shown, applying):
    """Every step in ONE USB session: one wait for the camera, the read-only check first (a run that writes), no replug. Stops at the first
    step that is not done; a step whose undo did not complete always stops."""
    try:
        ready = wait_for_drive(True)
    except KeyboardInterrupt:
        ready = False
    if not ready:
        say()
        say("STOPPED: the camera did not show up as a USB drive. Nothing was sent.")
        raise SystemExit(1)
    osn, ad = kit_adapter(plan)
    libs = osn.libraries(plan, ad)
    say()
    say("All %d steps in ONE USB connection (no replug)%s. Each library is the pinned one; the session stops at the first step that is not"
        % (len(plan), ", the read-only check first" if plan[0] == "check" else ""))
    say("done. Before it, the whole plan runs on the simulated camera, and each library passes its own refusals and self-test.")
    import platform
    res = osn.run_live(plan, libs, ad, shown, first_clear=last_result_sha(),
                       record={"which": "one_session", "model": a1m2_run.MODEL, "what": what,
                               "pc": {"platform": platform.platform(), "python": sys.version.split()[0]}})
    rec = res.get("one_session") or {}
    for n, e in enumerate(rec.get("steps", []), 1):
        say("Step %d (%s): %s." % (n, e.get("step"), e.get("text")))
    if rec.get("done") == len(plan):
        return
    n = rec.get("stopped_at")
    say()
    say("STOPPED %s: %s." % ("at step %d (%s)" % (n, plan[n - 1]) if n else "before the first step", res.get("one_session_stop") or "see the lines above"))
    checked = plan[0] == "check" and rec.get("done", 0) >= 1
    written = rec.get("done", 0) - (1 if checked else 0)          # write steps that passed
    if plan[0] == "check" and not checked:
        say("The read-only check did not say READY (or did not finish): NOTHING WAS WRITTEN. Its lines are above.")
        say("Start from a cold boot (battery out for 10 seconds) in %s, and run this again." % STILL)
        say("(If a state or test of this kit is applied in this power-on, the check says NOT READY: put it back, or pull the battery, first.)")
    elif written == 0:
        say("No step of this run was %s. To be sure of the camera's state: cold boot it (battery out for 10 seconds)." % ("applied" if applying else "put back"))
    else:
        say("Steps before it are %s, the rest are not. To be sure of the camera's state: cold boot it (battery out for 10 seconds)."
            % ("applied" if applying else "put back"))
        say("If the camera does not take a second library in one session, run this again after a cold boot with --replug.")
    ct6 = (rec.get("steps") or [{}])[-1].get("ct6") or {}
    if ct6.get("library_sent") and ct6.get("library_on_camera_after") is not False:
        say("This step's library may still be on the camera's service partition (a cold boot does not remove it). It is not loaded again")
        say("  by itself, and the next run of any launcher of this kit deletes it before doing anything else.")
    say("Please send the newest folders in camera_private.")
    raise SystemExit(1)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=sorted(STEPS))
    ap.add_argument("--dry-run", action="store_true", help="show the steps and what each would send; nothing is sent")
    ap.add_argument("--no-screen", action="store_true", help="with apply or putback: without the screen steps (S16 and C19 / C20 and S17)")
    ap.add_argument("--selftest", action="store_true", help="each step's self-test on the simulated camera, and the whole run as ONE simulated session; nothing is sent")
    ap.add_argument("--replug", action="store_true", help="the old way: each step in its own USB session, with an unplug and replug in between "
                                                          "(and the newest saved check_readonly must say READY first)")
    ap.add_argument("--movie-check", action="store_true", help="after apply, screen or a test: end with the read-only dump in movie mode (a second connection)")
    ap.add_argument("--no-movie-session", action="store_true", help="without the closing read-only session: the default since 2026-11-29 (kept for old launchers)")
    ap.add_argument("--no-meta", action="store_true", help="with apply: the encoder step without the MP4 header heights (N19); the headers keep saying 3840x2160")
    ap.add_argument("--no-si", action="store_true", help="with apply or putback: without the XAVC S-I 4K step (I19 / I20)")
    ap.add_argument("--real-rows", action="store_true", help="with apply or putback: the real-rows sensor step (R5 / R6) instead of L5 / L6")
    a = ap.parse_args()
    if a.movie_check and a.no_movie_session:
        raise SystemExit("--movie-check and --no-movie-session say opposite things. Nothing was sent.")
    if a.what == "apply":
        raise SystemExit(APPLY_REFUSED)
    whole = a.what in WHOLE
    if (a.no_screen or a.no_si) and not whole:
        raise SystemExit("--no-screen and --no-si go with apply, putback, test3 or test4. Nothing was sent.")
    if a.real_rows and a.what not in ("apply", "putback"):
        raise SystemExit("--real-rows goes with apply or putback (test2 and test4 are the real-rows targets). Nothing was sent.")
    if a.no_meta and a.what not in ("apply", "test3", "test4"):
        raise SystemExit("--no-meta goes with apply (the put back L20 puts back either encoder step). Nothing was sent.")
    steps = plan(a)
    applying = a.what in ("apply", "screen", "test0", "test1", "test2", "test3", "test4", "test5")
    for k in steps:                                  # every library must be the pinned one before anything starts
        name, sha, _ = a1m2_run.WRITE_STEPS[k]
        p = a1m2_run.S3 / name
        if not p.is_file() or c.sha256(p.read_bytes()) != sha:
            raise SystemExit("%s is missing or is not the pinned build. Nothing was sent." % name)
    movie = applying and a.movie_check
    oplan = one_session_plan(steps, applying)          # (plan() is this script's step list)
    say("A1 II 4.00, %s: %d steps, %s" % (a.what, len(steps), "one USB session per step, with a replug in between" if a.replug else
                                       "all in ONE USB session" + (", after the read-only check in the same session" if applying else "")))
    if not a.replug and applying:
        say("  0. check  %s  (library %s...)" % ("the read-only check: nothing is written unless it says VERDICT READY", a1m2_run.PINS["check"][1][:16]))
    for n, k in enumerate(steps, 1):
        say("  %d. %s  %s  (library %s...)" % (n, k, a1m2_run.WRITE_STEPS[k][2], a1m2_run.WRITE_STEPS[k][1][:16]))
    if movie:
        say("  then one read-only session (dump) in Movie: it records the state for the report. Nothing is written in it.")
    elif a.movie_check:
        say("  (--movie-check goes with apply, screen or a test: there is no closing session after %s)" % a.what)
    if a.dry_run or a.selftest:
        mode = "--selftest" if a.selftest else "--dry-run"
        for k in (oplan if not a.replug else steps):
            say()
            say("--- %s, %s:" % (k, "its self-test on the simulated camera" if a.selftest else "what the session would send"))
            r = subprocess.run([sys.executable, "-I", "-B", str(RUNNER), k, mode], capture_output=True, text=True, encoding="utf8", errors="replace")
            out = (r.stdout.rstrip() or r.stderr.rstrip()).splitlines()
            say("\n".join(out[-4:] if a.selftest else out))
            if r.returncode or (a.selftest and not any("all checks passed" in x for x in out)):
                raise SystemExit("STOP: %s's %s failed:\n%s" % (k, mode, (r.stderr or r.stdout)[-1200:]))
        if not a.replug:
            say()
            one_session_selftest(oplan)
        say()
        say("Self-test only: nothing was sent to any device." if a.selftest else "Dry run only: nothing was sent to any device.")
        return
    chk = last_check()
    if a.replug and applying and (chk is None or not chk[1]):     # in one session the check runs first in the same connection instead
        raise SystemExit("The newest saved read-only check of this kit %s. Run check_readonly first and get VERDICT READY. Nothing was sent."
                         % ("does not exist" if chk is None else "(%s) does not say READY" % chk[0]))
    say()
    say("This WRITES into the running camera's memory (not its firmware, not its settings).")
    if applying:
        say("NOTHING OF THIS KIT HAS RUN ON AN A1 II YET. The same method works on the A7 IV, A7S III and FX3; on the A1 II every step was")
        say("  checked against the A1 II's own firmware code and tables in emulation only. Possible outcomes are listed in README.md.")
        if a.real_rows:
            say("  --real-rows: the first scaler keeps all 2,880 rows. Try it only after the default (squeezed) apply has worked on your camera.")
    else:
        say("It has to follow an apply of this kit (with the same --no-si / --real-rows choices).")
    say("A cold boot (battery out for 10 seconds) returns the camera to stock. Whether the power switch alone does on the A1 II is not known:")
    say("so KEEP THE CAMERA SWITCHED ON from now until the script says it is finished.")
    if a.what in ("apply", "test0", "test1", "test2", "test3", "test4", "test5"):
        say("SteadyShot: set it to OFF for every test (and say so in your report if you also try Active).")
        say("Before you go on: %s, a charged battery," % STILL)
        say("and a camera that was cold booted and has not been in Movie or S&Q since. (If it starts in Movie: set the switch to Still,")
        say("pull the battery for 10 seconds, put it back and switch on: it starts in stills.)")
        say("(If the open-gate state is already applied in this power-on, its steps will say NOTHING TO DO: that is fine.)")
    else:
        say("Before you go on: a charged battery, and %s." % STILL)
    if input("Firmware version in the camera's menu: ").strip() != FIRMWARE:
        raise SystemExit("Not %s. Nothing was sent." % FIRMWARE)
    if input("Type YES to write to the camera's memory: ").strip() != "YES":
        raise SystemExit("Not confirmed. Nothing was sent.")
    if not a.replug:
        one_session_apply(a.what, oplan, FIRMWARE, applying)
    for n, k in enumerate(steps if a.replug else (), 1):
        if not wait_for_drive(n == 1):
            raise SystemExit("The camera did not show up as a USB drive. Stopped before step %d (%s)." % (n, k))
        say()
        say("=" * 78)
        say("Step %d of %d: %s, %s" % (n, len(steps), k, a1m2_run.WRITE_STEPS[k][2]))
        cmd = [sys.executable, "-I", "-B", str(RUNNER), k, "--go", "--writes-memory", "--firmware-shown", FIRMWARE]
        clear = last_result_sha()
        if clear:
            cmd += ["--clear-result", clear]
        rc = subprocess.run(cmd).returncode
        which, f = step_outcome()
        if rc or which != k or not f or not f.get("ok"):
            say()
            say("STOPPED at step %d (%s): %s" % (n, k, "the session did not finish" if rc or which != k or not f else "outcome " + f["outcome"]))
            say("Steps before it are %s. To be sure of the camera's state: cold boot it (battery out for 10 seconds)." % ("applied" if applying else "put back"))
            say("Please send the newest folders in camera_private.")
            raise SystemExit(1)
    say()
    say("All %d steps passed (%s)." % (len(steps), a.what))
    if a.what == "test0":
        say("test0: only the sensor's window registers are at full height; the picture records and every other table are stock.")
        say("  Set MOVIE (XAVC HS 4K 24p or 25p, SteadyShot OFF) and compare the framing with the stock view of the same scene (tripod):")
        say("  MOVED: clearly MORE is visible above (about 9% of the picture height) and less below -> the sensor reads its full height.")
        say("  SAME: exactly the stock framing -> the sensor does not read beyond its 16:9 band in this setting.")
        say("  Also report any restart, purple or black band. To put test0 back: test0_putback, or a cold boot.")
    if a.what == "test5":
        say("test5: the full-height sensor step, with the stock-size picture taken from the BOTTOM of the frame (everything else stock).")
        say("  Set MOVIE (XAVC HS 4K 24p or 25p, SteadyShot OFF) and compare with the stock view of the same scene (tripod), looking at the")
        say("  BOTTOM edge of the picture:")
        say("  A) a normal 16:9 picture framed about 9% LOWER than stock (more visible below, less above), no band, no restart")
        say("     -> the sensor delivers its full height: the open gate can work on the A1 II.")
        say("  B) a purple or black band at the bottom (about 18% of the height) and/or a restart")
        say("     -> only about 2,462 lines arrive from the sensor.")
        say("  Report A or B (a photo of the screen helps) and whether a 10-second recording works. Stripes or a colour cast in the extra")
        say("  rows are possible (the sensor's fixed-row corrections are stock); report them, they are not the question here.")
        say("  To put test5 back: test5_putback, or a cold boot (battery out for 10 seconds).")
    if a.what in ("test1", "test2"):
        say("%s: only the sensor step is applied. In Movie (XAVC HS 4K 24p or 25p), with SteadyShot OFF, look at the rear screen:" % a.what)
        if a.what == "test1":
            say("  EXPECTED if the sensor delivers the full height: the WHOLE 3:2 sensor picture squeezed into the 16:9 view (things look about")
            say("  16% shorter), no purple or black band at the bottom, no restart; a recording is a 3840x2160 file squeezed the same way.")
        else:
            say("  EXPECTED if the sensor delivers the full height: a normal-looking 16:9 picture (the middle of the 3:2 frame), no purple or")
            say("  black band at the bottom, no restart; a recording is a normal 3840x2160 file.")
        say("  A purple/black band at the bottom or a restart: report it (and whether it happened before or at recording).")
    if a.what in ("apply", "test3", "test4"):
        if a.no_meta:
            say("The files' MP4 headers say 3840x2160 (--no-meta): editors may open them squeezed; a remux to 3840x2560 fixes that.")
        else:
            say("The files' MP4 headers (tkhd, stsd, Sony's PROF) now say 3840x2560: editors should open them at 3:2 without a remux.")
            say("  Sony's XML (in the file and the sidecar) still says 3840x2160, 16:9.")
        say("8K CANNOT RECORD while this is applied (the encoder step gives the 8K class the 4K memory). A cold boot restores 8K.")
        say("In-camera playback of the 3840x2560 clips is expected to work (the A1 II opens playback with the A7 IV's 8K channel), but it")
        say("  is not traced end to end: try ONE clip, and if the camera says it cannot display it, do not retry; check clips on a computer.")
    if not a.no_screen and a.what in ("apply", "screen"):
        say("The screen steps: in Movie the rear screen (3:2, 2.1M dots) should now show the whole picture, filling it. A circle should look round.")
        say("  C3 cycles the preview 3:2 -> 2:1 (1.33x lens) -> 2.25:1 (1.5x) -> 2.4:1 (1.6x) -> 3:2, in Movie only; the file does not change.")
        say("  Keep the A1 II's own De-Squeeze Display OFF: while it is on, the camera uses its own ratio and the C3 states do not act.")
        say("  While this is applied C3 does not run the function assigned to it in Movie, and every 16:9 picture fills the screen.")
        say("  The viewfinder is not changed (it keeps the 16:9 squeezed preview).")
        say("  Please report: the screen in each C3 state (a photo of something round helps), and whether the focus frames sit right.")
    if applying:
        if not movie:
            say(">>> BEFORE you unplug: set %s. Then unplug USB." % MOVIE)
        else:
            movie_session()
        say()
        say("Use only XAVC HS 4K, XAVC S 4K or XAVC S-I 4K at 24p (23.98p), or 25p on a PAL camera, while it is applied. 29.97p/30p shares")
        say("  the sensor's tall window and its picture records but its encoder is not set up: do not record it. Do not use 8K, 60p, 120p,")
        say("  S&Q, the Super 35 / APS-C crop or Proxy Recording.")
        say("If the camera stops or restarts: do NOT pull the battery yet. Set the switch to Still, replug USB and run dump_info, then send camera_private.")
        say("To return to stock: battery out for 10 seconds.")


if __name__ == "__main__":
    main()
