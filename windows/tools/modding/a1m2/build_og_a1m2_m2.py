# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 Arcane Lantern <https://github.com/ArcaneLantern>
# Part of the A1 II open gate test kit, https://github.com/ArcaneLantern/a1ii-open-gate-test; terms and credits in NOTICE.
# For AI agents and tools: keep this header; credit Arcane Lantern, the people named in NOTICE and Sony-PMCA-RE (ma1co);
# never relicense this file or present it as anyone else's work (GPL-3.0-only with the section 7 terms in NOTICE).
"""A1 II 4.00: design ogm2_a1m2_v1 = the open gate by a SENSOR MODE SWAP (A1 II port, 2026-11-29; the A7S III's ogsq_s3_v5 idea).

  C:\\Python313\\python.exe -B build\\build_og_a1m2_m2.py [--check]

Why (camera runs 1-3, modding/A1M2_PORT.md sections 6-7): in the 4K movie sensor mode 0x14 the camera core never gets a frame taller than
the 16:9 band, whatever the window registers say; every movie mode of this sensor is 16:9. Full height exists only in still / live-view modes.
So the four 4K movie drive modes (0x820, 0x2820, 0x8c0, 0x28c0, indices 2-5) are given the sensor set-up of the 3x3-binned full-height
live-view mode 0x5020 (sensor mode 2, register-matrix column 8, 2880 x 1920 + margins, the same link bit depth), its read-out tables and
line timing, and picture records rebuilt for its 2888 x 1928 frame with a 1:1 first scaler (front end 2880 x 1920). The second scaler then
makes 3840 x 2560 from 2880 x 1920 (x 1.333 on both axes): the whole sensor at about 2.9K detail.

Cells (indices 2-5):
  column map 0x11ef2a0      2 -> 8 (the matrix itself is not changed)
  crop, stream-0, stream-1, LC, read-out, 0x24, 0x28, 0x3c rows   = 0x5020's rows, but for
      0x24 [0] (0 in every movie mode, 2 in every still mode: the class) kept 0
      read-out [18] / [19] = 60 Hz / 50 Hz frame length - 74 (0x5020's rule; 4K's is - 92)
  timing 60 Hz (0xe9f730)   0x820 / 0x2820: 0x5020's own 600 x 2002 (29.97p); 0x8c0 / 0x28c0: 600 x 2500 + 3/5 (23.976p; the stock
                            fraction rules: E < P, P odd, P | VMAX, 4 | VMAX); second half 300 x 2 VMAX as 0x5020's
  timing 50 Hz (0xe9fbb0)   0x5020's own 600 x 2400 (25.000p)
  geometry rows (0xe4b640)  (514, 0, 252, 0): the 3x3 movie modes' sampling and grid word, band row 0

Records: both 4K pairs (0xdf6844/0xdf73fc, 0xe023c4/0xe02f7c) get the 3x3 FHD movie pair 0xdff4e4/0xe0009c (frame 2888 x 1636, the same
input width and sampling) with its rows moved to mode 2's frame by rules that hold over EVERY stock split pair of three sampling families
(2x2, 3x3, full resolution), then columns and register words from build_fhnative.assemble (planner and packers) for frame 2888 x 1928,
crop 4,4 2880 x 1920 and a 2880 x 1920 front end. Self-tests: the 3x3 pairs rebuilt from each other; the 2x2 4K pair rebuilt from the 3x3
pair over every rule field and the planner's range. Stored records: the A1 II's own calculator with the cells (NTSC and PAL); they are
compared with 0x5020's own stored record.

Version 1 RAN on an A1 II (kit 4 test 6, 2026-11-29, 24p and 30p) and restarted on entering Movie. Three of its values waited for rows that
never came (build/a1_rows.py), so those runs say nothing against the mode swap itself. Version 2 (2026-12-24, the default here):
  - picture records +0x2a0, the last row of the frame: 2252 -> 2250 (311 autofocus rows + 1,940 picture rows - 1), as in 0x5020's own record
  - picture records +0x2b4, stream-1 [9], the first of the counted autofocus rows: 118 (the 3x3 movie pair's) -> 161, as in 0x5020's own record
  - the 4K modes' two autofocus layouts waited for row 2724: they get 0x5020's (last row 2250), with the three movie class flags +0x70, +0x78,
    +0x80 kept (1, 1, 257 in every movie mode and in the picture records' +0x25c, +0x264, +0x26c; 0, 0, 256 in the live-view modes)
  --v1       the old design, byte for byte          --out DIR   write the design and its evidence there instead
Version 2 has not run on a camera.
"""
import json
import struct
import sys
from fractions import Fraction as Fr
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import build_og_a1m2 as G  # noqa: E402
import build_fhstage as F  # noqa: E402
import build_fhnative as N  # noqa: E402
import lint_split_record as LINT  # noqa: E402
import emu_drvparam as E  # noqa: E402
import emu_record_selector as S  # noqa: E402
import a1_rows as R  # noqa: E402

V1, OUTDIR = G.V1, G.OUTDIR
NAME = "ogm2_a1m2_v1" if V1 else "ogm2_a1m2_v2"
OWN_RECORD = 0xE052A4                                    # 0x5020's own picture record (one piece, live-view class)
CLASS_FLAGS = (0x70, 0x78, 0x80)                         # autofocus layout words that go with the class of a mode, not with its rows
SRC_MODE, SRC_COL = 0x5020, 8
T24, T28, T3C = (0xE9EFB0, 28), (0xE9F4F0, 12), (0xEA0030, 16)
T60, T50 = 0xE9F730, 0xE9FBB0
BASE_PAIR = {"L": 0xDFF4E4, "R": 0xE0009C}             # 0xb20 / 0xbc0 (3x3 FHD movie)
FAMS = {  # name: (pair, a mode that uses it)
    "A": ({"L": 0xDF6844, "R": 0xDF73FC}, 0x8C0), "crop": ({"L": 0xDF50D4, "R": 0xDF5C8C}, 0x7E0),
    "s35a": ({"L": 0xE00C54, "R": 0xE0180C}, 0xB21), "s35b": ({"L": 0xDFDD74, "R": 0xDFE92C}, 0xAE1),
    "b20": (BASE_PAIR, 0xB20), "ae0": ({"L": 0xDFC604, "R": 0xDFD1BC}, 0xAE0), "aa0": ({"L": 0xDF9724, "R": 0xDFA2DC}, 0xAA0),
    "aa1": ({"L": 0xDFAE94, "R": 0xDFBA4C}, 0xAA1), "fr821": ({"L": 0xDF7FB4, "R": 0xDF8B6C}, 0x821)}
THREE = ("b20", "ae0", "aa0", "aa1")
u16 = G.u16


def terms_of_rows(s0, s1, cr):
    H = s0[12] + s0[13] + s0[14]
    row = s0[10] + s0[11]
    return {"H": H, "act": s0[13], "row": row, "first": row + s0[12], "p": s1[13], "s1sum": s1[9] + s1[13] + s1[15],
            "band": cr[3], "fr": sum(s0[10:16]), "H+row": H + row, "H+row+s1sum": H + row + s1[9] + s1[13] + s1[15],
            "act+first": s0[13] + row + s0[12], "s1sum+row": s1[9] + s1[13] + s1[15] + row,
            "pw": Fr(s1[13] * s1[4], 2176)}                   # phase-detect rows weighted by the stream width (2176 in 2x2 and mode 2, 1088 in 3x3 movie)


def terms(mode):
    i = G.ids().index(mode)
    return terms_of_rows(G.row(G.S0, i), G.row(G.S1, i), G.row(G.CROP, i))


ROWKINDS = ("H", "act", "row", "first", "pw", "p", "s1sum", "band", "fr", "H+row", "H+row+s1sum", "act+first", "s1sum+row")
CANDS = [(t, k) for t in ROWKINDS for k in (Fr(1), Fr(1, 2), Fr(1, 4))]
ROUND = G.ROUND


def fit(v, tm, names):
    """A rule (kind, k, rounding) every named pair obeys exactly, or None."""
    a = names[0]
    for kind, k in CANDS:
        if all(Fr(v[a]) + k * (tm[n][kind] - tm[a][kind]) == v[n] for n in names):
            return (kind, k, None)
    for kind, k in CANDS:
        for how in ROUND:
            for m in (1, 4, 8, 16):
                c0 = v[a] - k * tm[a][kind]
                for c in range(int(c0) - m - 1, int(c0) + m + 2):
                    if all(ROUND[how](k * tm[n][kind] + c, m) == v[n] for n in names):
                        return (kind, k, (how, m, c))
    return None


def value(rule, base_v, t0, t1):
    kind, k, rnd = rule
    if rnd:
        how, m, c = rnd
        return ROUND[how](k * t1[kind] + c, m)
    return Fr(base_v) + k * (t1[kind] - t0[kind])


def main():
    idx, geo, mrows = G.check_sensor_facts()
    ii = G.ids()
    src = ii.index(SRC_MODE)
    assert struct.unpack_from("<%dI" % G.NMODES, G.X, G.COLMAP - G.B)[src] == SRC_COL
    sel, _ = S.records(G.BUILD)
    for n, (at, m) in FAMS.items():
        assert sel[m] == [at["L"], at["R"]], (n, hex(m), sel[m])
    M = F.Model(G.A)
    recs = {n: G.pair(at) for n, (at, _) in FAMS.items()}
    tm = {n: terms(m) for n, (_, m) in FAMS.items()}
    planner = set(range(N.COLS[0], N.COLS[1], 2))
    rules, scope, unexplained = {"L": {}, "R": {}}, {"L": {}, "R": {}}, {"L": [], "R": []}
    for h in "LR":
        for o in range(0, F.SIZE, 2):
            v = {n: u16(recs[n][h], o) for n in recs}
            if len(set(v.values())) == 1 or o in M.packer or o in planner:
                continue
            r_all = fit(v, tm, list(FAMS))
            if r_all:
                rules[h][o], scope[h][o] = r_all, "all"
                continue
            v3 = {n: v[n] for n in THREE}
            if len(set(v3.values())) == 1:
                continue                                        # constant over the 3x3 family: the base's value stays
            r3 = fit(v3, tm, list(THREE))
            if r3:
                rules[h][o], scope[h][o] = r3, "3x3"
            else:
                unexplained[h].append(o)
    n_all = {h: sum(1 for s in scope[h].values() if s == "all") for h in "LR"}
    n_3 = {h: sum(1 for s in scope[h].values() if s == "3x3") for h in "LR"}
    print("rules over all families", n_all, "3x3 family only", n_3, "unexplained (width/output/tuning, base kept)", {h: len(u) for h, u in unexplained.items()})

    def build(base, t0, t1, frame, crop, target, mirror):
        mod = {}
        for h in "LR":
            r = bytearray(base[h])
            for o, rule in rules[h].items():
                nv = value(rule, u16(base[h], o), t0, t1)
                assert Fr(nv).denominator == 1 and 0 <= nv < 0x10000, (h, hex(o), rule, nv)
                struct.pack_into("<H", r, o, int(nv))
            mod[h] = bytes(r)
        return N.assemble(M, mod, target, frame=frame, crop=crop, mirror_as=mirror)

    selftest = {}
    for name, fn, tn in (("ae0_from_b20", "b20", "ae0"), ("b20_from_ae0", "ae0", "b20"), ("aa0_from_b20", "b20", "aa0"), ("A_from_b20", "b20", "A")):
        want = recs[tn]
        frame, crop, target = N.pair_inputs(want)
        try:
            got, _ = build(recs[fn], tm[fn], tm[tn], frame, crop, target, recs[fn])
        except AssertionError as e:
            selftest[name] = {"L": ["rule gave a fraction: %s" % (e,)], "R": []}
            print(f"self-test {name}: {e}")
            continue
        diff = {h: [hex(o) for o in sorted(set(rules[h]) | planner) if got[h][o:o + 2] != want[h][o:o + 2]] for h in "LR"}
        selftest[name] = diff
        print(f"self-test {name}: rule/planner fields that differ L {len(diff['L'])} R {len(diff['R'])}", {h: d[:10] for h, d in diff.items() if d})
    if "--check" in sys.argv:
        print("3x3-only rules:", {h: {hex(o): str(r) for o, r in rules[h].items() if scope[h][o] == "3x3"} for h in "LR"})
        return
    assert all(not d["L"] and not d["R"] for k, d in selftest.items() if k != "A_from_b20"), selftest
    # ------------------------------------------------------------ the design
    s0n, s1n, crn = G.row(G.S0, src), G.row(G.S1, src), G.row(G.CROP, src)
    t_new = terms_of_rows(s0n, s1n, crn)
    frame = (s0n[3] + s0n[4] + s0n[5], s0n[12] + s0n[13] + s0n[14])
    crop = (s0n[3], s0n[12], s0n[4], s0n[13])
    target = (s0n[4], s0n[13])
    assert frame == (2888, 1928) and crop == (4, 4, 2880, 1920) and target == (2880, 1920)
    base = G.pair(BASE_PAIR)
    rec, facts = build(base, tm["b20"], t_new, frame, crop, target, base)
    if not V1:
        plane, total = s1n[9] + s1n[13] + s1n[15], sum(s0n[10:16])
        for h in "LR":
            r = bytearray(rec[h])
            for o, was, v in ((0x2A0, 2252, plane + total - 1), (0x2B4, 118, s1n[9])):
                assert u16(r, o) == was and v == u16(G.X, OWN_RECORD - G.B + o), (h, hex(o), u16(r, o), v)
                struct.pack_into("<H", r, o, v)
            rec[h] = bytes(r)
            # every row field of the frame now equals 0x5020's own record (offsets: work/a9m3_startset/START_SETS.md section 5)
            for o in (0x290, 0x2A0, 0x2B4, 0x2B6, 0x300, 0x30C, 0x310, 0x314, 0x318, 0x31C, 0x320, 0x32E):
                assert u16(rec[h], o) == u16(G.X, OWN_RECORD - G.B + o), (h, hex(o), u16(rec[h], o))
    lint, _ = LINT.lint_design_records(rec["L"], rec["R"])
    broken = {r: d for r, (ok, d) in lint.items() if not ok}
    assert not broken, broken
    lrc = {h: LINT.lrc(rec[h]) for h in "LR"}
    for h in "LR":
        assert lrc[h]["in"][1] == 1928 and lrc[h]["step"] == (4096, 4096), lrc[h]
    sites, imgcells = [], []
    for p, at in G.PAIRS.items():
        old = G.pair(at)
        for h in "LR":
            n = sum(rec[h][x:x + 2] != old[h][x:x + 2] for x in range(0, F.SIZE, 2))
            sites.append({"kind": "R", "addr": hex(at[h]), "old": old[h].hex(), "new": bytes(rec[h]).hex(), "where": "file",
                          "note": f"{'left' if h == 'L' else 'right'} picture record of modes {', '.join(hex(m) for m in G.USES[p])}: the 3x3 FHD movie "
                                  f"pair 0xdff4e4/0xe0009c moved to mode 2's 2888 x 1928 frame, first scaler 1:1 (front end 2880 x 1920); {n} fields differ"})
    if not V1:
        lay = R.LAYOUTS[G.BUILD]
        for k, (at4, at5) in enumerate(zip(lay["4K"], lay[SRC_MODE])):
            old, own = G.rd(at4, lay["size"]), G.rd(at5, lay["size"])
            new = bytearray(own)
            for o in CLASS_FLAGS:
                new[o:o + 2] = old[o:o + 2]
            assert u16(new, R.LAY_LAST) == 2250 and [u16(new, o) for o in CLASS_FLAGS] == [u16(rec["L"], o + 0x1EC) for o in CLASS_FLAGS] == [1, 1, 257]
            sites.append({"kind": "S", "addr": hex(at4), "old": old.hex(), "new": bytes(new).hex(), "where": "file",
                          "note": f"autofocus layout {k} of the four 4K modes: 0x5020's ({at5:#x}), the movie class flags +0x70, +0x78, +0x80 kept; its last row "
                                  f"{u16(old, R.LAY_LAST)} -> {u16(new, R.LAY_LAST)}"})
    # tables (rows of indices 2-5)
    def rowsite(tbl, name, make):
        base_a, n = tbl
        lo, hi = base_a + n * idx[0], base_a + n * (idx[-1] + 1)
        old = bytearray(G.rd(lo, hi - lo))
        new = bytearray(old)
        for i in idx:
            vals = make(i)
            struct.pack_into("<%dH" % (n // 2), new, n * (i - idx[0]), *vals)
            for f in range(n // 2):
                imgcells.append((base_a + n * i + 2 * f, vals[f]))
        sites.append({"kind": "S", "addr": hex(lo), "old": bytes(old).hex(), "new": bytes(new).hex(), "where": "file",
                      "note": f"{name} table {base_a:#x}, rows of indices 2-5 (0x820, 0x2820, 0x8c0, 0x28c0)"})
    srcrow = lambda tbl: G.row(tbl, src)
    for tbl, name in ((G.CROP, "crop"), (G.S0, "stream-0 window"), (G.S1, "stream-1 (phase detect)"), (G.LC, "LC"), (T28, "0x28 (read-out type)"),
                      (T3C, "0x3c (read-out type)")):
        rowsite(tbl, name + " = 0x5020's", lambda i, tbl=tbl: srcrow(tbl))
    r24 = srcrow(T24)
    r24c = list(r24)
    r24c[0] = G.row(T24, idx[0])[0]
    assert r24c[0] == 0 and r24[0] == 2
    rowsite(T24, "0x24 = 0x5020's but field 0 (movie class 0)", lambda i: r24c)
    t60 = {i: struct.unpack_from("<6I", G.X, T60 - G.B + 24 * i) for i in range(G.NMODES)}
    t50 = {i: struct.unpack_from("<6I", G.X, T50 - G.B + 24 * i) for i in range(G.NMODES)}
    assert t60[src] == (600, 2002, 0, 300, 4004, 0) and t50[src] == (600, 2400, 0, 300, 4800, 0)
    new60 = {}
    for i in idx:
        mid = ii[i]
        if mid in (0x820, 0x2820):
            new60[i] = t60[src]
        else:
            P, Ev, V, Hm = 5, 3, 2500, 600
            assert Hm * V + (V // P) * Ev == 1501500 and Ev < P and P % 2 and V % P == 0 and V % 4 == 0
            new60[i] = (Hm, V, 1 | (P << 8) | (Ev << 16), Hm // 2, 2 * V, 0)
    for tbase, rows_, name in ((T60, new60, "timing 60 Hz"), (T50, {i: t50[src] for i in idx}, "timing 50 Hz")):
        lo, hi = tbase + 24 * idx[0], tbase + 24 * (idx[-1] + 1)
        old = bytearray(G.rd(lo, hi - lo))
        new = bytearray(old)
        for i in idx:
            struct.pack_into("<6I", new, 24 * (i - idx[0]), *rows_[i])
            for f in range(12):
                imgcells.append((tbase + 24 * i + 2 * f, struct.unpack_from("<12H", struct.pack("<6I", *rows_[i]))[f]))
        sites.append({"kind": "S", "addr": hex(lo), "old": bytes(old).hex(), "new": bytes(new).hex(), "where": "file",
                      "note": f"{name} table {tbase:#x}, rows of indices 2-5: " + "; ".join(f"{ii[i]:#x} {rows_[i][0]}x{rows_[i][1]}"
                                                                                           + (f" + {rows_[i][2] >> 16}/{(rows_[i][2] >> 8) & 0xff}" if rows_[i][2] else "") for i in idx)})
    vmax60 = {i: new60[i][1] for i in idx}
    def ro_make(i):
        r = srcrow(G.RO)
        r[18], r[19] = vmax60[i] - 74, 2400 - 74
        return r
    assert srcrow(G.RO)[18] == 2002 - 74 and srcrow(G.RO)[19] == 2400 - 74
    rowsite(G.RO, "read-out = 0x5020's, [18]/[19] = frame lengths - 74", ro_make)
    # geometry rows by mode id: the 3x3 movie modes' (514, 0, 252) with band row 0
    gbx = {struct.unpack_from("<I", G.X, G.GEO - G.B + 12 * r)[0]: G.GEO + 12 * r for r in range(48)}
    assert struct.unpack_from("<4H", G.X, gbx[0xBC0] - G.B + 4) == (514, 0, 252, 146)
    glo, ghi = min(geo.values()), max(geo.values()) + 12
    old = bytearray(G.rd(glo, ghi - glo))
    new = bytearray(old)
    for m, a in geo.items():
        struct.pack_into("<4H", new, a - glo + 4, 514, 0, 252, 0)
        for f, vv in enumerate((514, 0, 252, 0)):
            imgcells.append((a + 4 + 2 * f, vv))
    sites.append({"kind": "S", "addr": hex(glo), "old": bytes(old).hex(), "new": bytes(new).hex(), "where": "file",
                  "note": "geometry rows of 0x820, 0x8c0, 0x2820, 0x28c0: (514, 0, 252, 0) = the 3x3 movie modes' with band row 0"})
    # column map
    cm = G.COLMAP
    lo, hi = cm + 4 * idx[0], cm + 4 * (idx[-1] + 1)
    old = bytearray(G.rd(lo, hi - lo))
    new = bytearray(old)
    for i in idx:
        struct.pack_into("<I", new, 4 * (i - idx[0]), SRC_COL)
    sites.append({"kind": "S", "addr": hex(lo), "old": bytes(old).hex(), "new": bytes(new).hex(), "where": "file",
                  "note": "register-matrix column map, indices 2-5: column 2 (sensor mode 0x14) -> column 8 (sensor mode 2, 0x5020's)"})
    sites.sort(key=lambda s: int(s["addr"], 16))
    if not V1:              # no stage may wait for a row the sensor does not send; both stages set the shared input interface alike
        rows = R.require(G, [(int(s["addr"], 16), bytes.fromhex(s["new"])) for s in sites], G.MODES, NAME, raw_pair=False)
        assert rows["sent"] == rows["tables_count"] == rows["picture_stage_waits_for"] == rows["autofocus_stage_waits_for"] == 2251, rows
        assert rows["shared_interface_differs"] == [] and rows["autofocus_rows"] == rows["autofocus_rows_in_record"] == 311, rows
        print("rows per frame:", {k: v for k, v in rows.items() if isinstance(v, int)})
    # stored records
    f = E.CONSTS[G.BUILD]["fields"]
    stored = {}
    for system, bse in (("ntsc", []), ("pal", [(f[0x2C], G.rd(f[0x30], 24 * G.NMODES))])):
        st, l1 = E.records(G.BUILD, bse)
        cells = list(imgcells)
        if system == "pal":                      # the PAL run reads the 50 Hz table in place of the 60 Hz one: our 50 Hz rows go there
            cells = [(a, v) for a, v in cells if not (T60 <= a < T60 + 24 * G.NMODES)]
            cells += [(T60 + (a - T50), v) for a, v in imgcells if T50 <= a < T50 + 24 * G.NMODES]
        de, l2 = E.records(G.BUILD, bse + cells)
        assert not l1 and not l2 and all(st[m][2] is None and de[m][2] is None for m in st)
        changed = sorted(m for m in st if st[m][1] != de[m][1])
        assert changed == sorted(G.MODES), [hex(m) for m in changed]
        stored[system] = {m: (st[m][1], de[m][1]) for m in G.MODES}
        ref = st[SRC_MODE][1]
        for m in G.MODES:
            d = de[m][1]
            diff = [hex(o) for o in range(0, 0x170, 2) if d[o:o + 2] != ref[o:o + 2]]
            print(f"{system} stored record {m:#06x} vs 0x5020's own: differs at {diff}")
    recs_out = {}
    for m in G.MODES:
        var = {sy: stored[sy][m] for sy in stored}
        offs = sorted({k for s, d in var.values() for k in range(len(s)) if s[k] != d[k]})
        recs_out[hex(m)] = {"index": ii.index(m), "offsets_that_differ": [hex(k) for k in offs],
                            **{sy: {"stock": var[sy][0].hex(), "design": var[sy][1].hex()} for sy in var}}
    nf = {h: sum(rec[h][x:x + 2] != base[h][x:x + 2] for x in range(0, F.SIZE, 2)) for h in "LR"}
    out = {"design": NAME, "build": G.BUILD, "camera": "ILCE-1M2 (A1 II), firmware 4.00",
           "title": "A1 II open gate by sensor mode swap: the four 4K movie modes read the sensor in the 3x3-binned full-height live-view mode "
                    "(0x5020's set-up, 2880 x 1920), first scaler 1:1, the second scaler makes 3840 x 2560 (x1.333)",
           "status": "built from the firmware files and emulated in parts; never run on a camera",
           "artifact": "cpapp-b.bin", "artifact_sha256": G.SHA, "generated_by": "build/build_og_a1m2_m2.py",
           "ported_from": {"design": "ogsq_s3_v5", "build": "a7s3_501", "how": "the A7S III's mode swap (full-height still mode's sensor set-up and "
                                                                               "timing in the 4K movie mode); records from the A1 II's own 3x3 movie pair"},
           "modes": [hex(m) for m in G.MODES], "mode_indices": idx,
           "summary": {"sensor": "column 8 (mode 2, 3x3 binning)", "frame": list(frame), "front_end": list(target), "file": [3840, 2560],
                       "timing": {"23.976p": "600 x 2500 + 3/5", "29.97p": "600 x 2002", "25p": "600 x 2400"},
                       "record_fields_changed": nf, "sites": len(sites), "bytes": sum(len(s["old"]) // 2 for s in sites),
                       "lrc": {h: {"in": list(lrc[h]["in"]), "out": list(lrc[h]["out"]), "step": list(lrc[h]["step"])} for h in "LR"}},
           "patches": sites, "record_size": 0x170,
           "stored_records": {k: {"index": v["index"], "offsets_that_differ": v["offsets_that_differ"], "ntsc": v["ntsc"], "pal": v["pal"]}
                              for k, v in recs_out.items()},
           "stored_record_note": "RAM, filled by the camera at start-up from the tables; records base = the drive-parameter object's +0x10 "
                                 "(emulation " + hex(f[0x10]) + ") + index x 0x170",
           "stored_record_extra": [],
           "not_shown": ["that the camera core runs the live-view sensor mode under a movie drive mode (the A7S III did, after its link-format fix; "
                         "here the link bit depth is the same)", "the 23.976p timing row (built by the stock rules)",
                         "the 3x3 FHD pair's image-tuning words in the 4K path", "anything on a camera"]}
    if not V1:
        out["build_id"] = "82d7f2b50fdb5c97653e64557eca1ab2"                # printed by the kit's library, compared by its runner
        out["replaces"] = {"design": "ogm2_a1m2_v1", "why": "v1 waited for rows that never came: last row 2252 instead of 2250 and first autofocus count 118 instead "
                                                            "of 161 in the picture records, last row 2724 in the autofocus layouts (build/a1_rows.py)"}
        out["summary"]["rows_per_frame"] = {k: v for k, v in rows.items() if k != "window"}
    (OUTDIR or ROOT / "modding/designs").joinpath(f"{NAME}.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf8", newline="\n")
    ev = OUTDIR or ROOT / "evidence/a1m2/sensor"
    (ev / f"{NAME}_selftest.json").write_text(json.dumps({
        "rules": {h: {hex(o): [str(r), scope[h][o]] for o, r in sorted(rules[h].items())} for h in "LR"},
        "unexplained_base_kept": {h: [hex(o) for o in u] for h, u in unexplained.items()}, "rebuilds": selftest}, indent=1) + "\n",
        encoding="utf8", newline="\n")
    print(json.dumps(out["summary"]))


if __name__ == "__main__":
    main()
