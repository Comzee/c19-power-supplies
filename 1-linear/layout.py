#!/usr/bin/env python3
"""Where everything sits on the schematic of design 1. python3 layout.py draws c19-linear-psu.asc (see tools/asc.py)."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import asc

NETLIST, SCHEMATIC = "netlists/start.net", "c19-linear-psu.asc"
IN, OUT, BOT = 0, 112, 720      # heights of the raw / regulator input rail, the regulator output rail, and 0 V
PARTS = {       # ref: (symbol, x, y of pin 1, rotation[, side of the labels])
    "B1": ("bv", 0, 80, "R0"), "B2": ("bv", 0, 400, "R180"),
    "Rw1": ("res", 112, IN, "R270"), "Rw2": ("res", 112, 480, "R270"),
    "Cx1": ("cap", 416, 80, "R0"), "Cs1": ("cap", 592, 32, "R0"), "Rs1": ("res", 592, 128, "R0"),
    "Cx2": ("cap", 416, 400, "R180"), "Cs2": ("cap", 592, 448, "R180"), "Rs2": ("res", 592, 352, "R180"),
    "D1": ("schottky", 704, IN, "R270"), "D2": ("schottky", 704, 480, "R270"),
    "C1": ("polcap", 896, 320, "R0"), "C2": ("polcap", 1072, 320, "R0"), "Rled": ("res", 1248, 320, "R0"),
    "Cin": ("cap", 1808, 320, "R0"), "XU1": (r"PowerProducts\\LT3081", 2256, 208, "R0"),
    "Rimon": ("res", 1920, 352, "R0"), "Rset": ("res", 2064, 352, "R0"), "Cset": ("cap", 2192, 368, "R0"),
    "Rilim": ("res", 2368, 208, "R180"), "Rmin": ("res", 2496, 352, "R0"), "Dr": ("schottky", 2640, 96, "R180"),
    "R1": ("res", 3696, OUT, "R270"),
    "Cf1": ("polcap", 3920, 320, "R0"), "Cf2": ("polcap", 4096, 320, "R0"), "Cf3": ("polcap", 4272, 320, "R0"),
    "Cf4": ("polcap", 4448, 320, "R0"), "Cf5": ("cap", 4624, 320, "R0"),
    "Rlead": ("res", 4768, OUT, "R270"), "Cc19": ("polcap", 4976, 320, "R0"), "Bload": ("bi", 5184, 320, "R0"),
    "Vil": ("voltage", 976, 1264, "R0"),
}
WIRES = [       # polylines
    # transformer; its centre tap is 0 V
    [(0, 80), (0, IN), (112, IN)], [(0, 160), (0, 240)], [(0, 240), (0, 320)], [(0, 400), (0, 480), (112, 480)],
    [(592, 240), (-96, 240), (-96, BOT), (5184, BOT), (5184, 400)],
    # snubbers, rectifier
    [(192, IN), (704, IN)], [(416, IN), (416, 80)], [(416, 144), (416, 240)], [(416, 240), (416, 336)], [(592, IN), (592, 32)],
    [(592, 96), (592, 128)], [(592, 112), (560, 112)], [(592, 208), (592, 272)],
    [(192, 480), (704, 480)], [(416, 400), (416, 480)], [(592, 448), (592, 480)], [(592, 352), (592, 384)],
    [(592, 368), (560, 368)], [(768, IN), (1392, IN)], [(768, 480), (800, 480), (800, IN)],
    # reservoir
    [(896, IN), (896, 320)], [(896, 384), (896, BOT)], [(1072, IN), (1072, 320)], [(1072, 384), (1072, BOT)],
    [(1248, IN), (1248, 320)], [(1248, 400), (1248, BOT)],
    # regulator
    [(1632, IN), (3488, IN)], [(1808, IN), (1808, 320)], [(1808, 384), (1808, BOT)], [(2128, IN), (2128, 48)],
    [(2000, 112), (1968, 112)], [(2000, 208), (1920, 208), (1920, 352)], [(1920, 432), (1920, BOT)],
    [(2128, 272), (2128, 320)], [(2064, 352), (2064, 320), (2192, 320), (2192, 368)],
    [(2064, 432), (2064, BOT)], [(2192, 432), (2192, BOT)],
    [(2256, 208), (2272, 208), (2272, 256), (2368, 256), (2368, 208)], [(2368, 128), (2368, OUT)],
    [(2256, OUT), (3696, OUT)], [(2496, OUT), (2496, 352)], [(2496, 432), (2496, BOT)],
    [(2640, OUT), (2640, 96)], [(2640, 32), (2640, IN)],
    # output filter
    [(3776, OUT), (4768, OUT)], [(3920, OUT), (3920, 320)], [(3920, 384), (3920, BOT)],
    [(4096, OUT), (4096, 320)], [(4096, 384), (4096, BOT)], [(4272, OUT), (4272, 320)], [(4272, 384), (4272, BOT)],
    [(4448, OUT), (4448, 320)], [(4448, 384), (4448, BOT)], [(4624, OUT), (4624, 320)], [(4624, 384), (4624, BOT)],
    # lead and load
    [(4848, OUT), (5184, OUT), (5184, 320)], [(4976, OUT), (4976, 320)], [(4976, 384), (4976, BOT)],
    # simulation only: the load current
    [(1040, 1232), (976, 1232), (976, 1264)], [(976, 1344), (976, 1376)],
]
LABELS = [      # net names; "0" is the ground symbol
    (48, IN, "sa0"), (48, 480, "sb0"), (256, IN, "sa"), (256, 480, "sb"), (560, 112, "sn1"), (560, 368, "sn2"),
    (1160, IN, "raw"), (640, BOT, "0"), (1728, IN, "in"), (2912, IN, "in"), (1968, 112, "out"), (1960, 208, "imon"),
    (2160, 320, "set"), (2320, 256, "ilim"), (2432, OUT, "out"), (3584, OUT, "out"), (3840, OUT, "fil"),
    (4912, OUT, "c19"), (1040, 1232, "il"), (976, 1376, "0"),
]
F2 = asc.fuse("f2", 1392, IN)
asc.merge(PARTS, WIRES, LABELS, F2, asc.crowbar(2816, OUT, IN, BOT), asc.fuse_heat("f2", 64, 1232))
BOXES = [F2[3], (-96, 1088, 1520, 1424)]

TITLES = [(-96, "TRANSFORMER, SNUBBERS, RECTIFIER"), (848, "RESERVOIR"), (1360, "FUSE F2"), (1856, "REGULATOR (LT3081)"),
          (2816, "CROWBAR"), (3696, "OUTPUT FILTER"), (4768, "LEAD + C19 LOAD")]
TITLE_Y = -192
NOTES = [       # which parts are real and what stands in for them, under the block they belong to
    (-96, "Transformer: Hammond 186E16, 2 x 8 V. Modelled by two\nbehavioural sources (B1, B2) with the winding resistance\n"
          "Rw1, Rw2 (assumed).\nCx, Cs, Rs: one snubber per half-winding; tune Rs1, Rs2 on\nthe real transformer.\n"
          "D1, D2: MBR1045, model fitted to datasheet figures."),
    (848, "C1, C2: capacitor + series resistance. Rled: LED and its resistor,\ndrawn as the resistor only.\n"
          "F2: 3 A ATOF blade fuse, 32 V DC. Modelled by its cold resistance Rf2\nand the switch Sf2, which opens for good when "
          "the heat counter f2h\n(simulation-only box below) reaches the fuse's melting I2t."),
    (1856, "XU1 is U1, the LT3081 with Analog Devices' own model.\nITS TAB IS OUT: insulate it from the heatsink.\n"
           "Rset sets the voltage, Rilim the current limit. Rmin is the\nminimum load. TEMP is tied to OUT.\n"
           "Dr: MBR1045. It pulls the output capacitors down with the\ninput when the crowbar fires."),
    (2816, "Watches the regulator's OUTPUT, shorts its INPUT after F2.\nA healthy LT3081 limits its own current, so an SCR on\n"
           "the output would never open the fuse.\nXU2 = U2 TL431; Q2 = 2N3906;\n"
           "XSCR1 = SCR1 Littelfuse SV6025L2Q, isolated tab (fallback\n2N6507G: live tab, insulate it).\n"
           "All three are models fitted to datasheet figures (2N3906_FIT:\nnot LTspice's own 2N3906).\nVscr: 0 V source, the simulator's ammeter."),
    (3696, "Cf1-Cf4: Chemi-Con EKYB160ELL103MMP1S, modelled as capacitor\n+ series resistance + lead inductance.\n"
           "R1 and these four are the filter after the regulator."),
    (4768, "Rlead: internal wiring + 3 ft lead + plug.\nThe C19 is Bload, a behavioural current source,\n"
           "plus Cc19: a guess for its input capacitance."),
]
NOTE_Y = 832
TEXTS = [(-64, 1128, 3, "SIMULATION ONLY: nothing in this box is a real part"),
         (-64, 1168, 2, "Heat counter of fuse F2: at 1 V the fuse opens"), (880, 1168, 2, "Load current of the C19 (1 V = 1 A), read by Bload")]
INTRO = ("C19 LINEAR SUPPLY",
         "A calculated design: nothing here has been built or measured.\n"
         "Drawn by layout.py from netlists/start.net: same parts, nets and directives.\n \n"
         "Default run: switch-on into a {ILOAD} A load, {seconds:g} s of simulated time.\n"
         "The .meas results are in the log (View > SPICE Output Log).\n"
         "Only the traces in .save are kept: add a net there to plot it.\n \n"
         "Other cases, change:\n"
         "- load current: ILOAD in .param (0.2 standby, 0.7 running, 1.1 start-up)\n"
         "- mains voltage: MAINS in .param (108 low, 126 high)\n"
         "- current limit: Rilim = 4.34k for the low limit, 6.95k for the high one\n"
         "- regulator failed short: 0.05 ohm from in to out\n"
         "The other files in netlists/ hold these and the remaining tests.")
DIR_Y = 1504

if __name__ == "__main__":
    asc.main(globals())
