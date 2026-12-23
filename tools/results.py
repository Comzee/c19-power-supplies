#!/usr/bin/env python3
"""Turns LTspice logs into <design>/logs/ (no machine paths) and <design>/RESULTS.md, every measurement of every run.
results.py <design folder> [folder with the raw logs, to import them first]"""
import pathlib, re, sys
d = pathlib.Path(sys.argv[1]); logs = d / "logs"; logs.mkdir(exist_ok=True)
runs = sorted(p.stem for p in (d / "netlists").glob("*.net"))
def text(p):
    b = p.read_bytes()
    return b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.replace(b"\0", b"").decode("latin-1")
if len(sys.argv) > 2:
    for old in logs.glob("*.log"): old.unlink()
    for n in runs:
        t = text(pathlib.Path(sys.argv[2]) / f"{n}.log").replace("\r", "")
        t = "\n".join(l for l in t.splitlines() if not re.search(r"[A-Za-z]:[\\/]|/(home|var|tmp|root|work)/|^Files loaded", l))
        (logs / f"{n}.log").write_text(t + "\n")
def num(x, digits=4):
    m = re.match(r"\((-?[\d.e+-]+)dB", x)
    v = 10 ** (float(m[1]) / 20) if m else float(x)
    return f"{v:.{digits}g}"
out = ["# Every measurement", "", "Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.",
       "A measurement marked *not reached* looks for an event that did not happen in that run.", ""]
for n in runs:
    t = (logs / f"{n}.log").read_text(); out += [f"## {n}", "", "| Measurement | Value | |", "| --- | --- | --- |"]
    steps = re.findall(r"^\.step (.+)$", t, re.M)
    for l in t.splitlines():
        if m := re.match(r'Measurement "(\w+)" FAIL', l): out.append(f"| {m[1]} | *not reached* | |")
        elif m := re.match(r"(\w+): (.+?)=(\([^)]*\)|-?[\d.]+(?:e[+-]?\d+)?)(?: (FROM|at) (.+))?$", l):
            if " AT " in l and not m[4]: m2 = re.match(r"(\w+): (.+) AT (-?[\d.e+-]+)$", l); out.append(f"| {m2[1]} | {num(m2[3], 8)} | time when `{m2[2]}` |")
            else: out.append(f"| {m[1]} | {num(m[3])} | `{m[2]}` |")
        elif m := re.match(r"(\w+): (.+) AT (-?[\d.e+-]+)$", l): out.append(f"| {m[1]} | {num(m[3], 8)} | time when `{m[2]}` |")
    for m in re.finditer(r"Measurement: (\w+)\n[^\n]*\n((?:\s+\d+\t[^\n]*\n?)+)", t):
        v = [r.split("\t")[1] for r in m[2].strip().splitlines()]
        out.append(f"| {m[1]} | {', '.join(map(num, v))} | for {', '.join(steps)} |")
    for m in re.finditer(r"Fourier components of (V\([^)]*\)).*?\n\s+1\s+(\S+)\s+(\S+)", t, re.S): out.append(f"| {float(m[2]):g} Hz in {m[1]} | {num(m[3])} | volts peak |")
    out.append("")
(d / "RESULTS.md").write_text("\n".join(out)); print(d, len(runs), "runs")
