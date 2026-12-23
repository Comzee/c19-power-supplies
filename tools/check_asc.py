#!/usr/bin/env python3
"""Compares LTspice's own netlist of a schematic with the netlist it was drawn from, and optionally two logs.

In LTspice:  LTspice.exe -netlist c19-linear-psu.asc     (writes c19-linear-psu.net)
Then:  python3 check_asc.py c19-linear-psu.net ../1-linear/netlists/start.net
       python3 check_asc.py --logs c19-linear-psu.log start.log     (.meas results, 1e-6 relative)"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import asc

# lines LTspice adds to every schematic that holds a diode, a transistor or a MOSFET
ADDED = re.compile(r"\.model (d d|nmos nmos|pmos pmos|npn npn|pnp pnp)$|\.lib .*\\standard\.(dio|mos|bjt)$")


def read(path):
    data = pathlib.Path(path).read_bytes()
    if data[:2] == b"\xff\xfe" or data[1:2] == b"\0":
        return data.decode("utf-16")
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        return data.decode("latin-1")


def load(path):
    text = read(path).replace("\u00b5", "u").replace("\u03bc", "u")
    text = re.sub(r"(?m)^\w\u00a7", "", text)               # LTspice writes the instance XU1 as X§XU1
    text = re.sub(r"(?m) ;\u00a7.*$", "", text)             # and appends its pin names
    text = re.sub(r"(?m)^(Q\S* \S+ \S+ \S+) 0 (?=\S+\s*$)", r"\1 ", text)     # and the substrate of a transistor
    parts, directives = asc.parse(text)
    asc.rename(parts, directives)                           # a model name LTspice's own library also has
    asc.unused_pins(parts)
    for ref, (nodes, rest) in parts.items():
        if ref[0] == "B":                                   # an expression may be drawn on several lines
            parts[ref] = nodes, re.sub(r"\s", "", rest)
    squeeze = lambda d: "\n".join(" ".join(line.split()) for line in d.splitlines() if not line.startswith("*"))
    return parts, {squeeze(d) for d in directives if not ADDED.match(d.lower())}


def netlists(got_path, want_path):
    (got, got_d), (want, want_d) = load(got_path), load(want_path)
    bad = [f"{r}: only in {'the schematic' if r in got else 'the netlist'}" for r in sorted(set(got) ^ set(want))]
    bad += [f"{r}: schematic {got[r]}, netlist {want[r]}" for r in want if r in got and got[r] != want[r]]
    bad += [f"directive only in the schematic: {d}" for d in sorted(got_d - want_d)]
    bad += [f"directive only in the netlist: {d}" for d in sorted(want_d - got_d)]
    return bad, f"{len(want)} elements, {sum(len(n) for n, _ in want.values())} nodes, {len(want_d)} directives compared"


def meas(path):
    """{name: number, or None where the measurement failed}; a WHEN result is the time after AT"""
    out, num = {}, r"(-?[\d.]+(?:e[-+]?\d+)?)"
    for line in read(path).splitlines():
        if m := re.match(r'Measurement "(\w+)" FAIL', line):
            out[m[1]] = None
        elif m := re.match(rf"(\w+): .*=\S+ AT {num}\s*$", line):
            out[m[1]] = float(m[2])
        elif m := re.match(rf"(\w+): .*={num}(?= FROM| at|\s*$)", line, re.I):
            out[m[1]] = float(m[2])
    return out


def logs(got_path, want_path):
    got, want = meas(got_path), meas(want_path)
    bad = [] if want else ["no .meas results in the reference log"]
    for k in dict.fromkeys([*want, *got]):
        a, b = got.get(k, "missing"), want.get(k, "missing")
        both = isinstance(a, float) and isinstance(b, float)
        rel = abs(a - b) / max(abs(a), abs(b), 1e-12) if both else None
        print(f"      {k:18} {a!s:>18} {b!s:>18}" + (f"  {rel:.1e}" if both else ""))
        if not (rel <= 1e-6 if both else a == b):
            bad.append(f"{k}: schematic {a}, netlist {b}")
    return bad, f"{len(want)} .meas results compared"


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "--logs":
        bad, what = logs(a[1], a[2])
    elif len(a) == 2:
        bad, what = netlists(*a)
    else:
        sys.exit(__doc__)
    print(f"{'FAIL' if bad else 'PASS'}  {what}" + "".join(f"\n      {b}" for b in bad))
    sys.exit(bool(bad))
