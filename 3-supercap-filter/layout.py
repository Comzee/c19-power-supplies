#!/usr/bin/env python3
"""Where everything sits on the schematic of design 3. python3 layout.py draws c19-supercap-psu.asc (see tools/asc.py)."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import asc

NETLIST, SCHEMATIC = "netlists/charge.net", "c19-supercap-psu.asc"
RAIL, BOT = 112, 752            # regulator output / bank + rail; 0 V and bank - rail
PARTS = {       # ref: (symbol, x, y of pin 1, rotation[, side of the labels])
    "B1": ("bv", 0, 80, "R0"), "B2": ("bv", 0, 400, "R180"), "Rw1": ("res", 112, 0, "R270"),
    "Rw2": ("res", 112, 480, "R270"), "D1": ("schottky", 272, 0, "R270"), "D2": ("schottky", 272, 480, "R270"),
    "C1": ("polcap", 544, 320, "R0"), "Rled": ("res", 736, 320, "R0"), "RF2": ("res", 864, 0, "R270"),
    "Cin": ("cap", 1040, 320, "R0"), "XU1": (r"PowerProducts\\LT3081", 1488, 208, "R0"),
    "Rimon": ("res", 1152, 352, "R0"), "Rset": ("res", 1296, 352, "R0"), "Cset": ("cap", 1424, 368, "R0"),
    "Rilim": ("res", 1600, 208, "R180"), "Rmin": ("res", 1728, 352, "R0"), "R1": ("res", 1776, RAIL, "R270"),
    "S2a": ("sw", 1936, RAIL, "R270", "above"), "S2b": ("sw", 1936, BOT, "M90", "below"),
    "Vs2": ("voltage", 2096, 400, "R0"), "RF4": ("res", 2096, RAIL, "R270"), "Rb1": ("res", 2288, 144, "R0"),
    "Cb1": ("polcap", 2416, 160, "R0"), "Rb2": ("res", 2288, 304, "R0"), "Cb2": ("polcap", 2416, 320, "R0"),
    "Rb3": ("res", 2288, 464, "R0"), "Cb3": ("polcap", 2416, 480, "R0"), "Rb4": ("res", 2288, 624, "R0"),
    "Cb4": ("polcap", 2416, 640, "R0"), "Rvp": ("res", 2816, 128, "R0"), "Cvp": ("cap", 2816, 432, "R0"),
    "Rh1": ("res", 2960, 256, "R0"), "Rh2": ("res", 2960, 400, "R0"), "Rh3": ("res", 2960, 592, "R0"),
    "Shyst1": ("sw", 3216, 256, "M0", "left"), "Shyst2": ("sw", 3488, 256, "M0", "left"),
    "Sout1": ("sw", 3488, 480, "R0"), "Rhy2": ("res", 3680, 384, "R270"), "Rs3": ("res", 3680, 512, "R270"), "Rg1": ("res", 3872, 160, "R0"),
    "Rg2": ("res", 3872, 480, "R0"), "RF3": ("res", 2640, RAIL, "R270"), "Rgs": ("res", 4128, 240, "R180"),
    "M1": ("pmos", 4336, RAIL, "M270", "above"), "Cgd": ("cap", 4288, 272, "R270"),
    "Cout": ("polcap", 4496, 320, "R0"), "Cout2": ("cap", 4688, 320, "R0"), "Rgled": ("res", 4832, 320, "R0"),
    "Rlead": ("res", 4976, RAIL, "R270"), "Cc19": ("polcap", 5168, 320, "R0"), "Bload": ("bi", 5392, 320, "R0"),
}
WIRES = [       # polylines
    # transformer, rectifier
    [(0, 80), (0, 0), (112, 0)], [(192, 0), (272, 0)], [(336, 0), (864, 0)],
    [(0, 160), (0, 320)], [(0, 240), (-96, 240), (-96, BOT), (1936, BOT)],
    [(0, 400), (0, 480), (112, 480)], [(192, 480), (272, 480)], [(336, 480), (464, 480), (464, 0)],
    [(544, 0), (544, 320)], [(544, 384), (544, BOT)], [(736, 0), (736, 320)], [(736, 400), (736, BOT)],
    # charger
    [(944, 0), (1360, 0), (1360, 48)], [(1040, 0), (1040, 320)], [(1040, 384), (1040, BOT)],
    [(1232, 112), (1200, 112)], [(1232, 208), (1152, 208), (1152, 352)], [(1152, 432), (1152, BOT)],
    [(1360, 272), (1360, 320)], [(1296, 352), (1296, 320), (1424, 320), (1424, 368)],
    [(1296, 432), (1296, BOT)], [(1424, 432), (1424, BOT)],
    [(1488, 208), (1504, 208), (1504, 256), (1600, 256), (1600, 208)], [(1600, 128), (1600, RAIL)], [(1488, RAIL), (1776, RAIL)],
    [(1728, RAIL), (1728, 352)], [(1728, 432), (1728, BOT)],
    # isolate switch
    [(1856, RAIL), (1936, RAIL)], [(2016, RAIL), (2096, RAIL)],
    [(2000, 160), (2000, 704)], [(2000, 368), (2096, 368), (2096, 400)], [(2096, 480), (2096, 512)],
    [(1952, 160), (1952, 192)], [(1952, 704), (1952, 672), (1904, 672), (1904, BOT)],
    # bank + rail, bank - rail
    [(2176, RAIL), (2640, RAIL)], [(2720, RAIL), (4240, RAIL)], [(2016, BOT), (5392, BOT)],
    # bank
    [(2288, 112), (2288, 144)], [(2288, 224), (2288, 304)], [(2288, 384), (2288, 464)], [(2288, 544), (2288, 624)],
    [(2288, 704), (2288, BOT)],
    [(2416, 112), (2416, 160)], [(2416, 224), (2416, 320)], [(2416, 384), (2416, 480)], [(2416, 544), (2416, 640)],
    [(2416, 704), (2416, BOT)],
    [(2288, 272), (2416, 272)], [(2288, 432), (2416, 432)], [(2288, 592), (2416, 592)],
    # output window
    [(2816, RAIL), (2816, 128)], [(2816, 208), (2816, 432)], [(2816, 496), (2816, BOT)],
    [(2816, 224), (3488, 224), (3488, 256)], [(3216, 224), (3216, 256)],
    [(2960, RAIL), (2960, 256)], [(2960, 336), (2960, 400)], [(2960, 480), (2960, 592)], [(2960, 672), (2960, BOT)],
    [(3216, 336), (3216, 368), (2960, 368)],
    [(3264, 320), (3312, 320), (3312, 544)], [(2960, 544), (3440, 544)],
    [(3264, 272), (3296, 272)], [(3536, 272), (3568, 272)], [(3440, 496), (3408, 496)],
    [(3536, 320), (3872, 320)], [(3872, RAIL), (3872, 160)], [(3872, 240), (3872, 480)], [(3872, 560), (3872, BOT)],
    [(3488, 336), (3488, 384), (3680, 384)], [(3760, 384), (4256, 384), (4256, 160)],
    [(3488, 480), (3488, 448), (3648, 448), (3648, 512), (3680, 512)], [(3760, 512), (3792, 512), (3792, 384)], [(3488, 560), (3488, BOT)],
    # output switch
    [(4128, RAIL), (4128, 160)], [(4128, 240), (4128, 272), (4256, 272)], [(4256, 272), (4288, 272)],
    [(4352, 272), (4416, 272), (4416, RAIL)], [(4336, RAIL), (4976, RAIL)],
    [(4496, RAIL), (4496, 320)], [(4496, 384), (4496, BOT)], [(4688, RAIL), (4688, 320)], [(4688, 384), (4688, BOT)],
    [(4832, RAIL), (4832, 320)], [(4832, 400), (4832, BOT)],
    # lead and load
    [(5056, RAIL), (5392, RAIL), (5392, 320)], [(5168, RAIL), (5168, 320)], [(5168, 384), (5168, BOT)],
    [(5392, 400), (5392, BOT)],
]
LABELS = [      # net names; "0" is the ground symbol
    (48, 0, "sa0"), (48, 480, "sb0"), (232, 0, "sa"), (232, 480, "sb"), (640, 0, "raw"), (448, BOT, "0"),
    (1120, 0, "in"), (1200, 112, "out"), (1192, 208, "imon"), (1392, 320, "set"), (1552, 256, "ilim"),
    (1664, RAIL, "out"), (1896, RAIL, "n1"), (2056, RAIL, "n2"), (2048, 368, "s2c"), (1952, 192, "0"),
    (2096, 512, "0"), (2224, RAIL, "bp"), (2160, BOT, "bm"), (2352, 272, "c1"), (2352, 432, "c2"), (2352, 592, "c3"),
    (2904, 224, "vp"), (3008, 368, "nh"), (3008, 544, "set1"), (3296, 272, "bm"), (3568, 272, "bm"), (3408, 496, "bm"),
    (3568, 448, "o1"), (3568, 384, "hy2"), (3760, 320, "set2"), (4016, 384, "gate"), (2768, RAIL, "qs"), (4056, RAIL, "qs"), (4456, RAIL, "outp"),
    (5104, RAIL, "c19"),
]
BOXES = [(3056, 176, 3632, 624)]        # dashed outline round the switches that stand for U2

TITLES = [(-96, "MAINS / TRANSFORMER / RECTIFIER"), (1040, "CHARGER (LT3081)"), (1872, "ISOLATE SWITCH S2\n+ FUSE F4"),
          (2288, "BANK (4 x 400 F)"), (2640, "FUSE F3 + OUTPUT WINDOW\n(ICL7665 modelled as ideal comparators)"),
          (4032, "OUTPUT SWITCH Q1"), (4960, "LEAD + C19 LOAD")]
TITLE_Y = -192
NOTES = [       # stand-in notes, under the block they belong to
    (-96, "Mains and transformer: B1 and B2 are behavioural sources,\n"
          "Rw1 and Rw2 the resistance of the 2 x 7 V windings.\n"
          "D1, D2: MBR1045, model fitted to datasheet figures,\nnot a vendor model.\nRled: red LED + 1 k, drawn as the resistor only."),
    (848, "RF2 stands for fuse F2 (3 A ATOF blade, 32 V DC).\n"
          "XU1 is U1, the LT3081 with Analog Devices' own model.\nIts TAB IS OUT: insulate it.\nRilim sets the current limit; Rmin is the minimum load.\n"
          "TEMP is tied to OUT."),
    (1744, "S2a, S2b: the two poles of S2.\nVs2 = 1: closed (RUN),\n0: open (ISOLATE).\n"
           "RF4 stands for fuse F4\n(3 A ATOF blade)."),
    (2288, "Cb1-Cb4: capacitor + series resistance;\nRpar is the leakage resistor.\n"
           "Rb1-Rb4: the 100 ohm balance resistors."),
    (2912, "U2 = ICL7665ACPA+, modelled by three voltage-controlled\nswitches with a 1.3 V threshold:\n"
           "Shyst1 = HYST1, Sout1 = OUT1, Shyst2 = HYST2.\n"
           "Real pins: V+ 8 = vp, GND 4 = bm, SET1 3 = set1, HYST1 2 = nh,\n"
           "OUT1 1 = o1, SET2 6 = set2, HYST2 5 = hy2.\n"
           "RF3 stands for fuse F3 (3 A ATOF blade). The detector\nand its dividers are fed from behind it (qs)."),
    (4000, "M1 is Q1, SUP53P06: model fitted to datasheet\n"
           "figures, not a vendor model.\nRgled: green LED + 2.2 k, drawn as the resistor only."),
    (4768, "Rlead: internal wiring + 3 ft lead + plug.\nThe C19 is Bload, a behavioural current source,\n"
           "plus Cc19, 2000 uF: a guess for its input capacitance."),
]
NOTE_Y = 880
INTRO = ("C19 SUPERCAPACITOR LINEAR SUPPLY",
         "A calculated design: nothing here has been built or measured.\n"
         "Drawn by layout.py from netlists/charge.net: same parts, nets and directives.\n \n"
         "Default run: the bank charges from empty with a {ILOAD} A load, {minutes} minutes of simulated time.\n"
         "The .meas results are in the log (View > SPICE Output Log).\n"
         "Only the traces in .save are kept: add a net there to plot it.\n \n"
         "Other cases, change:\n"
         "- load current: ILOAD in .param (0.2 standby, 0.7 running, 1.1 start-up)\n"
         "- mains voltage: MAINS in .param (108 low, 126 high)\n"
         "- current limit: Rilim = 3.67k for the low limit, 5.81k for the high one\n"
         "- isolate test: Vs2 = PWL(0 1 2 1 2.001 0) opens S2 at 2 s\n"
         "- regulator failed short: delete XU1, put Rfail 0.05 ohm from in to out")
TEXTS = [(3104, 416, 2, "U2 ICL7665"), (864, -80, 2, "fuse F2"), (2096, 32, 2, "fuse F4"), (2640, 32, 2, "fuse F3"),
         (4272, 0, 2, "Q1")]
DIR_Y = 1168

if __name__ == "__main__":
    asc.main(globals())
