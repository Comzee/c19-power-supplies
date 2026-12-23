#!/usr/bin/env python3
"""Where everything sits on the LTspice sheet of design 5. python3 layout.py draws c19-switching-adapter-psu.asc (see tools/asc.py)."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import asc

NETLIST, SCHEMATIC = "netlists/start.net", "c19-switching-adapter-psu.asc"
IN, OUT, BOT = 0, 112, 720      # heights of the input rail, the output rail, and 0 V
PARTS = {       # ref: (symbol, x, y of pin 1, rotation[, side of the labels])
    # adapter and its cable
    "Bad": ("bi", -160, 400, "R180"), "Cad": ("polcap", 432, 128, "R0"),
    "Rcab": ("res", 528, IN, "R270"), "Rcabm": ("res", 608, 560, "R90"),
    # common-mode choke, series inductor, soft start
    "L1a": ("ind", 768, IN, "R270"), "L1b": ("ind", 768, 560, "R270"), "Rd": ("res", 768, -144, "R270"),
    "L2": ("ind", 1056, IN, "R270", "above"), "MQ1": ("pmos", 1456, IN, "M270", "above"),
    "Cgs": ("cap", 1232, 240, "R180"), "Rg1": ("res", 1376, 368, "R0"), "Cgd": ("cap", 1440, 272, "R270"), "Rgd": ("res", 1568, 208, "R180"),
    # reservoir
    "C1": ("polcap", 1760, 320, "R0"), "C2": ("polcap", 1968, 320, "R0"), "Cf": ("cap", 2176, 320, "R0"), "Rled": ("res", 2368, 320, "R0"),
    "Cin": ("polcap", 2880, 320, "R0"),
    # the SET network all four regulators share
    "Rs2": ("res", 4032, 2112, "R0"), "Cs2": ("cap", 4176, 2128, "R0"),
    # lead, end capacitor, plug, load
    "Rlead": ("res", 5296, OUT, "R270"), "Llead": ("ind", 5456, OUT, "R270"), "Cend": ("polcap", 5664, 320, "R0"),
    "Rplug": ("res", 5840, OUT, "R270"), "Lplug": ("ind", 6000, OUT, "R270"),
    "Cc19": ("polcap", 6208, 320, "R0"), "Bload": ("bi", 6416, 320, "R0"),
    # simulation only: load current, hiccup timer
    "Vil": ("voltage", 976, 1264, "R0"),
    "Bhc": ("bi", 64, 1696, "R180"), "Chc": ("cap", 784, 1600, "R0"), "Vhs": ("voltage", 976, 1600, "R0"),
    "Shs": ("sw", 1264, 1584, "R0"), "Rhs": ("res", 1264, 1712, "R0"),
}
WIRES = [       # polylines
    [(-160, 320), (-160, IN), (528, IN)], [(432, IN), (432, 128)], [(432, 192), (432, 560)], [(-160, 400), (-160, 560), (528, 560)],
    [(608, IN), (768, IN)], [(608, 560), (768, 560)], [(704, IN), (704, -144), (768, -144)], [(848, -144), (864, -144), (864, IN)],
    [(848, IN), (1056, IN)], [(848, 560), (912, 560), (912, BOT), (3808, BOT)],
    [(1136, IN), (1360, IN)], [(1232, IN), (1232, 176)], [(1232, 240), (1232, 272), (1440, 272)], [(1376, 48), (1376, 272)], [(1376, 272), (1376, 368)],
    [(1376, 448), (1376, BOT)], [(1504, 272), (1568, 272), (1568, 208)], [(1568, 128), (1568, IN)], [(1456, IN), (2512, IN)],
    [(1760, IN), (1760, 320)], [(1760, 384), (1760, BOT)], [(1968, IN), (1968, 320)], [(1968, 384), (1968, BOT)],
    [(2176, IN), (2176, 320)], [(2176, 384), (2176, BOT)], [(2368, IN), (2368, 320)], [(2368, 400), (2368, BOT)],
    [(2752, IN), (3968, IN), (3968, 1696)], [(2880, IN), (2880, 320)], [(2880, 384), (2880, BOT)], [(3072, OUT), (3136, OUT)],
    # regulators: the shared SET line, the output bus
    [(4032, 480), (4032, 2112)], [(4032, 2096), (4176, 2096), (4176, 2128)], [(4032, 2192), (4032, 2224)], [(4176, 2192), (4176, 2224)],
    [(5168, 1840), (5168, OUT), (5296, OUT)],
    # lead, end capacitor, plug, load
    [(5376, OUT), (5456, OUT)], [(5536, OUT), (5840, OUT)], [(5664, OUT), (5664, 320)], [(5920, OUT), (6000, OUT)],
    [(6080, OUT), (6416, OUT), (6416, 320)], [(6208, OUT), (6208, 320)], [(6208, 384), (6208, BOT)],
    [(5664, 384), (5664, BOT), (6416, BOT), (6416, 400)],
    # simulation only
    [(1040, 1232), (976, 1232), (976, 1264)], [(976, 1344), (976, 1376)],
    [(64, 1616), (64, 1568), (784, 1568), (784, 1600)], [(64, 1696), (64, 1728)], [(784, 1664), (784, 1696)],
    [(976, 1600), (976, 1552), (1264, 1552), (1264, 1584)], [(976, 1680), (976, 1712)],
    [(1216, 1648), (1184, 1648)], [(1216, 1600), (1184, 1600)], [(1264, 1664), (1264, 1712)], [(1264, 1680), (1312, 1680)], [(1264, 1792), (1264, 1808)],
]
LABELS = [      # net names; "0" is the ground symbol
    (240, IN, "spi"), (240, 560, "0m"), (656, IN, "sp"), (656, 560, "sm"), (880, IN, "a"), (1312, IN, "b"), (1304, 272, "gate"), (1544, 272, "gd"),
    (1664, IN, "raw"), (1120, BOT, "0"), (2816, IN, "in"), (3072, OUT, "fil"), (4104, 2096, "s2"), (4032, 2224, "0"), (4176, 2224, "0"),
    (5232, OUT, "fil"), (5416, OUT, "ld"), (5600, OUT, "tip"), (5960, OUT, "pl"), (6144, OUT, "c19"), (5936, BOT, "0"),
    (1040, 1232, "il"), (976, 1376, "0"), (368, 1568, "hc"), (64, 1728, "0"), (784, 1696, "0"), (1120, 1552, "hv"), (976, 1712, "0"),
    (1184, 1648, "hc"), (1184, 1600, "0"), (1312, 1680, "hs"), (1264, 1808, "0"),
]
# The four LT3045, one above the other: IN, EN and PGFB on in, SET shared, each output through its own ballast resistor
X = 4512
for n, y in enumerate((256, 784, 1312, 1840), 1):
    asc.merge(PARTS, WIRES, LABELS, (
        {f"XR{n}": (r"PowerProducts\\LT3045", X - 240, y - 144, "R0"), f"Rp{n}": ("res", X - 320, y + 112, "R90"),
         f"Ri{n}": ("res", X + 96, y + 192, "R0"), f"Co{n}": ("cap", X + 416, y + 64, "R0"),
         f"Rb{n}": ("res", X + 512, y, "R270")},
        [[(X - 240, y), (X - 272, y), (X - 272, y - 144)], [(X - 240, y + 112), (X - 320, y + 112)],
         [(X - 400, y + 112), (X - 432, y + 112), (X - 432, y + 144)],
         [(X - 128, y + 160), (X - 128, y + 224), (X - 480, y + 224)], [(X, y + 160), (X, y + 192)],
         [(X + 96, y + 160), (X + 96, y + 192)], [(X + 96, y + 176), (X + 64, y + 176)], [(X + 96, y + 272), (X + 96, y + 288)],
         [(X + 224, y + 160), (X + 224, y + 192), (X + 256, y + 192)],
         [(X + 304, y), (X + 512, y)], [(X + 304, y + 80), (X + 336, y + 80), (X + 336, y)],
         [(X + 416, y), (X + 416, y + 64)], [(X + 416, y + 128), (X + 416, y + 160)], [(X + 592, y), (X + 656, y)],
         [(X - 544, y - 144), (X - 240, y - 144)]],
        [(X - 280, y + 112, f"pg{n}"), (X - 432, y + 144, "0"), (X, y + 192, "0"), (X + 64, y + 176, f"il{n}"),
         (X + 96, y + 288, "0"), (X + 256, y + 192, "in"), (X + 376, y, f"o{n}"), (X + 416, y + 160, "0")]))
F1 = asc.fuse("f1", 2512, IN)
asc.merge(PARTS, WIRES, LABELS, F1, asc.crowbar(3136, OUT, IN, BOT), asc.fuse_heat("f1", 64, 1232))
BOXES = [F1[3], (-96, 1088, 1520, 1872)]

TITLES = [(-192, "ADAPTER AND ITS CABLE"), (704, "FERRITE FILTER"), (1200, "SOFT START"), (1712, "RESERVOIR"), (2480, "FUSE F1"),
          (3136, "CROWBAR"), (4000, "4 x LT3045 IN PARALLEL"), (5280, "LEAD, END CAPACITOR, PLUG, C19")]
TITLE_Y = -288
NOTES, NOTE_Y = [], 832
TEXTS = [(-64, 1128, 3, "SIMULATION ONLY: nothing in this box is a real part")]
INTRO = ("C19 SUPPLY FED BY A SWITCHING ADAPTER",
         "For running the simulation. To build, use build-schematic.pdf.\n"
         "Drawn by layout.py from netlists/start.net: same parts, nets and directives.\n \n"
         "Default run: plugged in cold with a {ILOAD} A load, {seconds:g} s.\n"
         "Load current: ILOAD. Adapter voltage: VAD (7.125 to 7.875).")
DIR_Y = 1984
DIR_AT = {"Measurements": (2576, 1984), "Models": (5280, 1488)}

if __name__ == "__main__":
    asc.main(globals())
