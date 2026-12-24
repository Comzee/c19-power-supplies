#!/usr/bin/env python3
"""Draws the datasheet plots from LTspice .raw files.  plots.py <design folder> <folder with the .raw files>
plots.py <comparison.png> <folder with 1.raw to 5.raw, the supply-alone impedance runs>"""
import pathlib, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.figsize": (8, 3.6), "figure.dpi": 130, "axes.grid": True, "grid.alpha": .3, "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})

def raw(path):
    """(names, records) of a real-valued LTspice .raw, memory-mapped: the long runs are several GB"""
    b = open(path, "rb").read(200000)
    mark = "Binary:\n".encode("utf-16le"); i = b.index(mark)
    head = b[:i].decode("utf-16le")
    h = dict(l.split(":", 1) for l in head.splitlines() if ":" in l and not l.startswith("\t"))
    nv = int(h["No. Variables"])
    names = [l.split("\t")[2] for l in head[head.index("Variables:\n"):].splitlines()[1:nv + 1]]
    cplx = "complex" in h["Flags"]
    kind = "<c16" if cplx else "<f8" if "double" in h["Flags"] else "<f4"
    t = np.dtype([(n, "<c16" if cplx else "<f8" if k == 0 else kind) for k, n in enumerate(names)])
    size = pathlib.Path(path).stat().st_size - i - len(mark)
    return np.memmap(path, dtype=t, mode="r", offset=i + len(mark), shape=(size // t.itemsize,))

def pick(d, a=None, b=None, n=4000):
    t = np.abs(d["time"]) if len(d) < 3e6 else None
    if t is None:                       # bisect on the mapped file instead of loading the whole time column
        def at(x):
            lo, hi = 0, len(d) - 1
            while lo < hi:
                m = (lo + hi) // 2
                lo, hi = (m + 1, hi) if abs(d["time"][m]) < x else (lo, m)
            return lo
        i, j = at(a) if a is not None else 0, at(b) if b is not None else len(d)
    else:
        i, j = np.searchsorted(t, a) if a is not None else 0, np.searchsorted(t, b) if b is not None else len(d)
    s = np.array(d[i:j:max(1, (j - i) // n)])
    return np.abs(s["time"]), s

def fig(out, title, xlabel, ylabel):
    f, ax = plt.subplots(); ax.set_title(title, loc="left"); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
    def done():
        if ax.get_legend_handles_labels()[0]: ax.legend()
        out.parent.mkdir(exist_ok=True); f.tight_layout(); f.savefig(out); plt.close(f); print(out.name)
    return ax, done

def linear(d, r):
    p = d / "plots"
    ax, done = fig(p / "start.png", "Cold start into 1.1 A, 120 V", "seconds", "volts")
    t, s = pick(raw(r / "start.raw"), 0, 1.0)
    ax.plot(t, s["V(raw)"], label="reservoir"); ax.plot(t, s["V(out)"], label="regulator"); ax.plot(t, s["V(c19)"], label="at the C19"); done()
    ax, done = fig(p / "loadstep.png", "Load step 0.2 A to 1.1 A and back", "seconds", "volts at the C19")
    t, s = pick(raw(r / "loadstep.raw"), 2.9, 4.6); ax.plot(t, s["V(c19)"]); done()
    ax, done = fig(p / "regulator-failure.png", "Regulator fails short at 3.000 s, 120 V, 0.7 A", "milliseconds after the failure", "volts")
    t, s = pick(raw(r / "regfail_120.raw"), 2.98, 3.12)
    ax.plot((t - 3) * 1e3, s["V(out)"], label="regulator output"); ax.plot((t - 3) * 1e3, s["V(c19)"], label="at the C19, with crowbar")
    t, s = pick(raw(r / "regfail_no_crowbar.raw"), 2.98, 3.12)
    ax.plot((t - 3) * 1e3, s["V(c19)"], "--", label="at the C19, without crowbar"); ax.axhline(7.2, color="k", lw=.8, ls=":", label="7.2 V limit"); done()
    ax, done = fig(p / "output-impedance.png", "Output impedance at the C19's plug", "Hz", "ohm")
    for f, l in (("zout", "0.22 ohm + 4 x 10,000 uF"), ("zout_simple", "plain: 1,000 uF, no resistor")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["V(c19)"]), label=l)
    done()
    ax, done = fig(p / "noise.png", "Noise density at the C19", "Hz", "nV per root Hz")
    for f, l in (("noise_c19", "with the output filter"), ("noise_c19_simple", "plain"), ("noise_reg", "regulator output")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["v(onoise)"]) * 1e9, label=l)
    done()

def battery(d, r):
    p = d / "plots"; H = 3600
    ax, done = fig(p / "week-voltage.png", "A week at the C19's plug, charger on 01:00-09:00", "days", "volts at the C19")
    t, s = pick(raw(r / "week.raw"), 60, 7 * 24 * H, 20000); ax.plot(t / 86400, s["V(c19)"] - s["V(pm)"], lw=1); done()
    ax, done = fig(p / "week-charge.png", "Pack charge over a week, against the protection board's resistance", "days", "% of 44 Ah")
    for f, l in (("week", "40 mohm"), ("week_bms_80m", "80 mohm"), ("week_bms_150m", "150 mohm"), ("week_from_empty", "40 mohm, from empty")):
        t, s = pick(raw(r / f"{f}.raw"), 60, 7 * 24 * H); ax.plot(t / 86400, s["V(soc)"] * 100, label=l, lw=1.2)
    done()
    ax, done = fig(p / "charge-current.png", "One night: charger current and pack charge", "hours after the charger switches on", "amps")
    t, s = pick(raw(r / "week.raw"), (6 * 24 + 4) * H, (6 * 24 + 14) * H); x = t / H - 6 * 24 - 5
    ax.plot(x, s["I(Rf2)"], label="charger current"); a2 = ax.twinx(); a2.plot(x, s["V(soc)"] * 100, "C1"); a2.set_ylabel("% (orange)"); a2.grid(False); done()
    ax, done = fig(p / "relay.png", "Charger connects at 1 s and disconnects at 4 s, 0.7 A load", "seconds", "volts at the C19")
    t, s = pick(raw(r / "relay.raw"), .5, 6, 20000); ax.plot(t, s["V(c19)"] - s["V(pm)"]); ax.set_ylim(6, 7); done()
    ax, done = fig(p / "regulator-failure.png", "One charger regulator fails short at 2.000 s while charging", "milliseconds after the failure", "volts")
    t, s = pick(raw(r / "regfail_charging.raw"), 1.98, 2.1, 20000)
    ax.plot((t - 2) * 1e3, s["V(chg)"], label="charger output"); ax.plot((t - 2) * 1e3, s["V(c19)"] - s["V(pm)"], label="at the C19"); done()
    ax, done = fig(p / "rundown.png", "No charging at all, 0.7 A, from full", "hours", "volts at the C19")
    t, s = pick(raw(r / "rundown.raw"), 60, 63 * H); ax.plot(t / H, s["V(c19)"] - s["V(pm)"]); done()
    ax, done = fig(p / "output-impedance.png", "Output impedance at the C19's plug, on battery", "Hz", "ohm")
    s = raw(r / "zout.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["V(c19)"] - s["V(pm)"])); done()

def supercap(d, r):
    p = d / "plots"
    ax, done = fig(p / "charge.png", "Charge from empty, then 1.1 A load", "seconds", "volts")
    t, s = pick(raw(r / "charge.raw")); ax.plot(t, s["V(raw)"], lw=.8, label="reservoir"); ax.plot(t, s["V(bp)"] - s["V(bm)"], label="bank"); ax.plot(t, s["V(c19)"] - s["V(bm)"], label="at the C19"); done()
    ax, done = fig(p / "regulator-failure.png", "Regulator failed short: bank and C19, 120 V", "seconds", "volts")
    t, s = pick(raw(r / "regfail_120.raw")); ax.plot(t, s["V(bp)"] - s["V(bm)"], label="bank"); ax.plot(t, s["V(c19)"] - s["V(bm)"], label="at the C19"); ax.axhline(12, color="k", lw=.8, ls=":", label="bank rating 12 V"); done()

def lowz(d, r):
    p = d / "plots"
    ax, done = fig(p / "output-impedance.png", "Output impedance of the supply alone (no C19 capacitance)", "Hz", "ohm")
    for f, v, l in (("zout_plug_no_end_cap", "V(c19)", "at the plug, without the end capacitor"), ("zout_plug", "V(c19)", "at the plug"), ("zout_box", "V(fil)", "at the box")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s[v]), label=l)
    done()
    ax, done = fig(p / "noise.png", "Noise density at the C19", "Hz", "nV per root Hz")
    for f, l in (("noise_c19", "this design"), ("noise_c19_lt3081_only", "LT3081 alone on the same lead")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["v(onoise)"]) * 1e9, label=l)
    done()
    ax, done = fig(p / "start.png", "Cold start into 1.1 A, 120 V", "seconds", "volts")
    t, s = pick(raw(r / "start.raw"), 0, 1.5)
    for v, l in (("V(raw)", "reservoir"), ("V(pre)", "pre-regulator"), ("V(c19)", "at the C19")): ax.plot(t, s[v], label=l)
    done()
    ax, done = fig(p / "loadstep.png", "Load step 0.2 A to 1.1 A in 1 us, supply alone (no C19 capacitance)", "microseconds after the step", "volts")
    t, s = pick(raw(r / "loadstep_alone.raw"), 1.99995, 2.0004, 10**7)
    ax.plot((t - 2) * 1e6, s["V(c19)"], label="at the plug"); ax.plot((t - 2) * 1e6, s["V(fil)"], label="at the box"); done()
    ax, done = fig(p / "failures.png", "A regulator fails short at 2.000 s", "milliseconds after the failure", "volts at the C19")
    for f, l in (("prefail", "LT3081 fails"), ("finalfail", "one LT3045 fails"), ("bothfail_worst_10mohm", "both at once, the very worst case")):
        t, s = pick(raw(r / f"{f}.raw"), 1.999, 2.006, 10**6); ax.plot((t - 2) * 1e3, s["V(c19)"], label=l)
    ax.axhline(7.2, color="k", lw=.8, ls=":", label="7.2 V limit"); ax.set_ylim(0, 11); done()

def switching(d, r):
    p = d / "plots"
    ax, done = fig(p / "output-impedance.png", "Output impedance of the supply alone (no C19 capacitance)", "Hz", "ohm")
    for f, v, l in (("zout_plug", "V(c19)", "at the plug"), ("zout_box", "V(fil)", "at the box")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s[v]), label=l)
    done()
    ax, done = fig(p / "filter.png", "What is left of the adapter's ripple in front of the LT3045s", "Hz", "volts per volt")
    s = raw(r / "filter.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["V(in)"])); done()
    ax, done = fig(p / "common-mode.png", "Common-mode current through the C19's ground, per volt behind 0.5 nF", "Hz", "amps per volt")
    for f, l in (("cm_no_choke", "no choke"), ("cm_undamped", "choke"), ("cm", "choke with 4.7 kohm across one winding")):
        s = raw(r / f"{f}.raw"); ax.loglog(np.abs(s["frequency"]), np.abs(s["I(Lh)"]), label=l)
    done()
    ax, done = fig(p / "start.png", "Plugged in cold, 1.1 A load", "seconds", "volts")
    t, s = pick(raw(r / "start.raw"), 0, 4)
    for v, l in (("V(raw)", "reservoir"), ("V(c19)", "at the C19")): ax.plot(t, s[v], label=l)
    done()
    ax, done = fig(p / "loadstep.png", "Load step 0.2 A to 1.1 A in 1 us, supply alone (no C19 capacitance)", "microseconds after the step", "volts")
    t, s = pick(raw(r / "loadstep_alone.raw"), .09995, .1004, 10**7)
    ax.plot((t - .1) * 1e6, s["V(c19)"], label="at the plug"); ax.plot((t - .1) * 1e6, s["V(fil)"], label="at the box"); done()
    ax, done = fig(p / "failures.png", "One LT3045 fails short", "milliseconds after the failure", "volts at the C19")
    for f, t0, l in (("finalfail", .1, "7.5 V adapter, 0.7 A"), ("adapter_runaway_and_short", .4, "adapter stuck at 10.5 V, 0.7 A"), ("finalfail_no_crowbar", .1, "no crowbar, 7.875 V adapter, 0.2 A")):
        t, s = pick(raw(r / f"{f}.raw"), t0 - .001, t0 + .006, 10**6); ax.plot((t - t0) * 1e3, s["V(c19)"], label=l)
    ax.axhline(7.2, color="k", lw=.8, ls=":", label="7.2 V limit"); done()

def compare(out, r):
    """All five designs, supply alone. r holds <design number>.raw"""
    ax, done = fig(out, "Output impedance at the C19's plug, each supply alone with its own lead", "Hz", "ohm")
    for n, l in ((1, "1 linear"), (2, "2 battery"), (3, "3 supercapacitor filter"), (4, "4 low impedance"), (5, "5 switching adapter")):
        s = raw(r / f"{n}.raw"); m = np.abs(s["frequency"]) <= 1.001e5; v = s["V(c19)"] - (s["V(pm)"] if n == 2 else s["V(bm)"] if n == 3 else 0)
        ax.loglog(np.abs(s["frequency"])[m], np.abs(v)[m], "--" if n == 5 else "-", label=l)
    ax.set_xlim(1, 1e5); done()

if __name__ == "__main__":
    d, r = map(pathlib.Path, sys.argv[1:3])
    if d.suffix == ".png":
        compare(d.resolve(), r)
    else:
        {"1": linear, "2": battery, "3": supercap, "4": lowz, "5": switching}[d.resolve().name[0]](d.resolve(), r)
