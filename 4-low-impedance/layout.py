#!/usr/bin/env python3
"""Where everything sits on the schematic of design 4. python3 layout.py draws c19-low-impedance-psu.asc (see tools/asc.py)."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import asc

NETLIST, SCHEMATIC = "netlists/start.net", "c19-low-impedance-psu.asc"
IN, OUT, BOT = 0, 112, 720      # heights of the raw / pre-regulator input rail, the pre and fil rails, and 0 V
PARTS = {       # ref: (symbol, x, y of pin 1, rotation[, side of the labels])
    "B1": ("bv", 0, 80, "R0"), "B2": ("bv", 0, 400, "R180"),
    "Rw1": ("res", 112, IN, "R270"), "Rw2": ("res", 112, 480, "R270"),
    "Cx1": ("cap", 416, 80, "R0"), "Cs1": ("cap", 592, 32, "R0"), "Rs1": ("res", 592, 128, "R0"),
    "Cx2": ("cap", 416, 400, "R180"), "Cs2x": ("cap", 592, 448, "R180"), "Rs2x": ("res", 592, 352, "R180"),
    "D1": ("schottky", 704, IN, "R270"), "D2": ("schottky", 704, 480, "R270"),
    "C1": ("polcap", 896, 320, "R0"), "C2": ("polcap", 1072, 320, "R0"), "Rled": ("res", 1248, 320, "R0"),
    # pre-regulator
    "Cin": ("cap", 1808, 320, "R0"), "XU1": (r"PowerProducts\\LT3081", 2256, 208, "R0"),
    "Rimon": ("res", 1920, 352, "R0"), "Rset": ("res", 2064, 352, "R0"), "Cset": ("cap", 2192, 368, "R0"),
    "Rilim": ("res", 2368, 208, "R180"), "Rmin": ("res", 2496, 352, "R0"), "Cpre": ("polcap", 2640, 320, "R0"),
    # the SET network all four final regulators share
    "Rs2": ("res", 2928, 2112, "R0"), "Cs2": ("cap", 3072, 2128, "R0"),
    # lead, end capacitor, plug, load
    "Rlead": ("res", 4192, OUT, "R270"), "Llead": ("ind", 4352, OUT, "R270"), "Cend": ("polcap", 4560, 320, "R0"),
    "Rplug": ("res", 4736, OUT, "R270"), "Lplug": ("ind", 4896, OUT, "R270"),
    "Cc19": ("polcap", 5104, 320, "R0"), "Bload": ("bi", 5312, 320, "R0"),
    "Vil": ("voltage", 976, 1264, "R0"),
}
WIRES = [       # polylines
    # transformer; its centre tap is 0 V
    [(0, 80), (0, IN), (112, IN)], [(0, 160), (0, 240)], [(0, 240), (0, 320)], [(0, 400), (0, 480), (112, 480)],
    [(592, 240), (-96, 240), (-96, BOT), (2640, BOT), (2640, 384)],
    # snubbers, rectifier
    [(192, IN), (704, IN)], [(416, IN), (416, 80)], [(416, 144), (416, 240)], [(416, 240), (416, 336)], [(592, IN), (592, 32)],
    [(592, 96), (592, 128)], [(592, 112), (560, 112)], [(592, 208), (592, 272)],
    [(192, 480), (704, 480)], [(416, 400), (416, 480)], [(592, 448), (592, 480)], [(592, 352), (592, 384)],
    [(592, 368), (560, 368)], [(768, IN), (1392, IN)], [(768, 480), (800, 480), (800, IN)],
    # reservoir
    [(896, IN), (896, 320)], [(896, 384), (896, BOT)], [(1072, IN), (1072, 320)], [(1072, 384), (1072, BOT)],
    [(1248, IN), (1248, 320)], [(1248, 400), (1248, BOT)],
    # pre-regulator
    [(1632, IN), (2128, IN), (2128, 48)], [(1808, IN), (1808, 320)], [(1808, 384), (1808, BOT)],
    [(2000, 112), (1968, 112)], [(2000, 208), (1920, 208), (1920, 352)], [(1920, 432), (1920, BOT)],
    [(2128, 272), (2128, 320)], [(2064, 352), (2064, 320), (2192, 320), (2192, 368)],
    [(2064, 432), (2064, BOT)], [(2192, 432), (2192, BOT)],
    [(2256, 208), (2272, 208), (2272, 256), (2368, 256), (2368, 208)], [(2368, 128), (2368, OUT)],
    [(2256, OUT), (3168, OUT)], [(2496, OUT), (2496, 352)], [(2496, 432), (2496, BOT)], [(2640, OUT), (2640, 320)],
    # final regulator: the supply bus, the shared SET line, the output bus
    [(2864, OUT), (2864, 1696)], [(2928, 480), (2928, 2112)], [(2928, 2096), (3072, 2096), (3072, 2128)],
    [(2928, 2192), (2928, 2224)], [(3072, 2192), (3072, 2224)], [(4064, 1840), (4064, OUT), (4192, OUT)],
    # lead, end capacitor, plug, load
    [(4272, OUT), (4352, OUT)], [(4432, OUT), (4736, OUT)], [(4560, OUT), (4560, 320)], [(4816, OUT), (4896, OUT)],
    [(4976, OUT), (5312, OUT), (5312, 320)], [(5104, OUT), (5104, 320)], [(5104, 384), (5104, BOT)],
    [(4560, 384), (4560, BOT), (5312, BOT), (5312, 400)],
    # simulation only: the load current
    [(1040, 1232), (976, 1232), (976, 1264)], [(976, 1344), (976, 1376)],
]
LABELS = [      # net names; "0" is the ground symbol
    (48, IN, "sa0"), (48, 480, "sb0"), (256, IN, "sa"), (256, 480, "sb"), (560, 112, "sn1"), (560, 368, "sn2"),
    (1160, IN, "raw"), (640, BOT, "0"), (1728, IN, "in"), (1968, 112, "pre"), (1960, 208, "imon"),
    (2160, 320, "set"), (2320, 256, "ilim"), (2752, OUT, "pre"), (3000, 2096, "s2"), (2928, 2224, "0"), (3072, 2224, "0"),
    (4128, OUT, "fil"), (4312, OUT, "ld"), (4496, OUT, "tip"), (4856, OUT, "pl"), (5040, OUT, "c19"), (4832, BOT, "0"),
    (1040, 1232, "il"), (976, 1376, "0"),
]
# The four LT3045, one above the other: IN, EN and PGFB on pre, SET shared, each output through its own ballast resistor
X = 3408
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
         [(X + 416, y), (X + 416, y + 64)], [(X + 416, y + 128), (X + 416, y + 160)], [(X + 592, y), (X + 656, y)]]
        + ([[(X - 544, y - 144), (X - 240, y - 144)]] if n > 1 else []),
        [(X - 280, y + 112, f"pg{n}"), (X - 432, y + 144, "0"), (X, y + 192, "0"), (X + 64, y + 176, f"il{n}"),
         (X + 96, y + 288, "0"), (X + 256, y + 192, "pre"), (X + 376, y, f"o{n}"), (X + 416, y + 160, "0")]))
F2 = asc.fuse("f2", 1392, IN)
asc.merge(PARTS, WIRES, LABELS, F2, asc.fuse_heat("f2", 64, 1232))
BOXES = [F2[3], (2896, 16, 4032, 2272), (-96, 1088, 1520, 1424)]

TITLES = [(-96, "TRANSFORMER, SNUBBERS, RECTIFIER"), (848, "RESERVOIR"), (1360, "FUSE F2"), (1856, "PRE-REGULATOR (LT3081)"),
          (2896, "FINAL REGULATOR (4 x LT3045 in parallel)"), (4176, "LEAD, END CAPACITOR, PLUG, C19")]
TITLE_Y = -192
NOTES = [       # which parts are real and what stands in for them, under the block they belong to
    (-96, "Transformer: Hammond 186E16, 2 x 8 V. Modelled by two\nbehavioural sources (B1, B2) with the winding resistance\n"
          "Rw1, Rw2 (assumed).\nCx, Cs, Rs: one snubber per half-winding; tune Rs1, Rs2x on\nthe real transformer.\n"
          "D1, D2: MBR1045, model fitted to datasheet figures."),
    (848, "C1, C2: capacitor + series resistance. Rled: LED and its resistor,\ndrawn as the resistor only.\n"
          "F2: 3 A ATOF blade fuse, 32 V DC. Modelled by its cold resistance Rf2\nand the switch Sf2, which opens for good when "
          "the heat counter f2h\n(simulation-only box below) reaches the fuse's melting I2t."),
    (1856, "XU1 is U1, the LT3081 with Analog Devices' own model.\nITS TAB IS OUT: insulate it from the heatsink.\n"
           "It carries the heat; the noise work is done by the LT3045s.\n"
           "NOT DRAWN, not in the simulation: 6.8 V zener + 470 ohm +\nred LED from pre to 0 V. Lit = the pre-regulator has failed.\n"
           "No crowbar: any single regulator failing short leaves the\nC19 below 7.2 V."),
    (4176, "Rlead + Llead: the lead and its joints. Cend: Panasonic 16SEPF1000M polymer\ncapacitor, beside the plug.\n"
           "Rplug + Lplug: Switchcraft S760 plug (not 760) and its tail.\n"
           "The C19 is Bload, a behavioural current source, plus Cc19: a guess for\nits input capacitance."),
]
NOTE_Y = 832
TEXTS = [(-64, 1128, 3, "SIMULATION ONLY: nothing in this box is a real part"),
         (-64, 1168, 2, "Heat counter of fuse F2: at 1 V the fuse opens"), (880, 1168, 2, "Load current of the C19 (1 V = 1 A), read by Bload"),
         (4176, 1072, 3, "Notes on the final regulator"),
         (4176, 1136, 2, "XR1-XR4: LT3045 with Analog Devices' own model. In reality either the\n"
          "DC2637A board (LT3045-1) with R7 changed to 15.4 k 0.1 %, or an own PCB\nwith four LT3045.\n"
          "The SET pins are joined: Rs2 sets the voltage of all four. Rb1-Rb4 are the\nballasts that share the current.\n"
          "OUTS senses at each chip's own 10 uF (Co1-Co4), never down the lead.\n"
          "ILIM goes to 0 V through 1 mohm in the model (Ri1-Ri4); the board's own\nlimit is about 0.6 A each.\n"
          "PGFB is tied to IN: no fast start.")]
INTRO = ("C19 LOW-IMPEDANCE LINEAR SUPPLY",
         "A calculated design: nothing here has been built or measured.\n"
         "Drawn by layout.py from netlists/start.net: same parts, nets and directives.\n \n"
         "THE GOAL IS TENS OF MILLIOHMS AT THE PLUG, so there is no filter resistor\n"
         "after the regulator: the four LT3045 do the noise work.\n \n"
         "Default run: switch-on into a {ILOAD} A load, {seconds:g} s of simulated time.\n"
         "The .meas results are in the log (View > SPICE Output Log).\n"
         "Only the traces in .save are kept: add a net there to plot it.\n \n"
         "Other cases, change:\n"
         "- load current: ILOAD in .param (0.2 standby, 0.7 running, 1.1 start-up)\n"
         "- mains voltage: MAINS in .param (108 low, 126 high)\n"
         "- pre-regulator failed short: 0.05 ohm from in to pre\n"
         "- a final regulator failed short: 0.05 ohm from pre to o1\n"
         "The other files in netlists/ hold these and the remaining tests.")
DIR_Y = 1504
DIR_AT = {"Measurements": (1168, 1824), "Models": (4176, 1488)}

if __name__ == "__main__":
    asc.main(globals())
