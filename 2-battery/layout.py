#!/usr/bin/env python3
"""Where everything sits on the schematic of design 2. python3 layout.py draws c19-battery-psu.asc (see tools/asc.py)."""
import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
import asc

NETLIST, SCHEMATIC = "netlists/relay.net", "c19-battery-psu.asc"
ADP, CHG, BOT = 0, 112, 1152    # heights of the adapter rail, the charger output rail, and the negative rail
PARTS = {       # ref: (symbol, x, y of pin 1, rotation[, side of the labels])
    # outlet timer, 9 V adapter
    "Vtmr": ("voltage", 0, 480, "R0"), "Badp": ("bi", 496, 560, "R180"), "Cadp": ("polcap", 944, 480, "R0"),
    "Rbleed": ("res", 1120, 480, "R0"), "Cin": ("polcap", 1264, 480, "R0"),
    # charger, below its three regulators
    "Rset": ("res", 1472, 1024, "R0"), "Cset": ("cap", 1616, 1040, "R0"),
    "Cchg": ("polcap", 2464, 480, "R0"), "Rmin": ("res", 2640, 480, "R0"),
    # relay K1: contacts on the two rails, coil supply between them
    "SKa": ("sw", 4208, CHG, "R270", "above"), "SKb": ("sw", 4208, BOT, "M90", "below"),
    "Bcoil": ("bv", 3632, 848, "R0"), "Rca": ("res", 3696, 736, "R270"), "Ccoil": ("cap", 3840, 848, "R0"),
    "Dcoil": ("diode", 3952, 912, "R180"), "Rcoil": ("res", 4080, 768, "R0"), "Lcoil": ("ind", 4080, 896, "R0"),
    # pack, from its positive end down
    "RF1": ("res", 4560, 224, "R180"), "Rp2": ("res", 4560, 352, "R180"), "Cp2": ("cap", 4720, 336, "R180"),
    "Rp1": ("res", 4560, 464, "R180"), "Cp1": ("cap", 4720, 448, "R180"), "R0": ("res", 4560, 576, "R180"),
    "Vbat": ("voltage", 4560, 608, "R0"), "Bocv": ("bv", 4560, 720, "R0"),
    "Rbms": ("res", 4560, 864, "R0"), "Sbms": ("sw", 4560, 976, "R0"),
    # lead and load
    "RF3": ("res", 5248, CHG, "R270"), "Rlead": ("res", 5440, CHG, "R270"),
    "Cc19": ("polcap", 5648, 480, "R0"), "Bload": ("bi", 5840, 480, "R0"),
    # simulation only
    "Bkd": ("bv", 1008, 1744, "R0"), "Rkd": ("res", 1072, 1712, "R270"), "Ckd": ("cap", 1264, 1744, "R0"),
    "Bsoc": ("bi", 1600, 1824, "R180"), "Csoc": ("cap", 1968, 1744, "R0"),
    "Vbms": ("voltage", 2288, 1744, "R0"), "Riso": ("res", 2704, 1744, "R0"),
}
WIRES = [       # polylines
    # outlet timer, 9 V adapter
    [(0, 480), (0, 448), (64, 448)], [(0, 560), (0, BOT)], [(496, 480), (496, ADP), (1872, ADP)], [(496, 560), (496, BOT)],
    [(944, ADP), (944, 480)], [(944, 544), (944, BOT)], [(1120, ADP), (1120, 480)], [(1120, 560), (1120, BOT)],
    [(1264, ADP), (1264, 480)], [(1264, 544), (1264, BOT)], [(0, BOT), (4208, BOT)],
    # charger: the supply bus, the shared SET line, the output bus, and what hangs on it
    [(1872, ADP), (3488, ADP)], [(1424, ADP), (1424, 672)], [(1472, 304), (1472, 1024)], [(1472, 1104), (1472, BOT)],
    [(1472, 1008), (1616, 1008), (1616, 1040)], [(1616, 1104), (1616, BOT)],
    [(2368, 784), (2368, CHG)], [(2368, CHG), (3680, CHG)],
    [(2464, CHG), (2464, 480)], [(2464, 544), (2464, BOT)], [(2640, CHG), (2640, 480)], [(2640, 560), (2640, BOT)],
    # relay K1
    [(3920, CHG), (4208, CHG)], [(4224, 160), (4224, 192)], [(4272, 160), (4272, 192), (4304, 192)],
    [(4224, 1104), (4224, 1072), (4176, 1072), (4176, BOT)], [(4272, 1104), (4272, 1072), (4304, 1072)],
    [(3632, 848), (3632, 736), (3696, 736)], [(3632, 928), (3632, BOT)], [(3776, 736), (4080, 736), (4080, 768)],
    [(3840, 736), (3840, 848)], [(3840, 912), (3840, BOT)], [(3952, 736), (3952, 848)], [(3952, 912), (3952, BOT)],
    [(4080, 848), (4080, 896)], [(4080, 880), (4112, 880)], [(4080, 976), (4080, BOT)],
    # pack
    [(4288, CHG), (5248, CHG)], [(4560, CHG), (4560, 144)], [(4560, 224), (4560, 272)],
    [(4560, 256), (4720, 256), (4720, 272)], [(4560, 352), (4560, 384)], [(4560, 368), (4720, 368)],
    [(4720, 336), (4720, 368)], [(4720, 368), (4720, 384)], [(4560, 464), (4560, 496)],
    [(4560, 480), (4720, 480), (4720, 448)], [(4560, 576), (4560, 608)], [(4560, 592), (4592, 592)],
    [(4560, 688), (4560, 720)], [(4560, 704), (4528, 704)], [(4560, 800), (4560, 864)], [(4560, 832), (4528, 832)],
    [(4560, 944), (4560, 976)], [(4560, 960), (4592, 960)], [(4560, 1056), (4560, BOT)],
    [(4512, 1040), (4480, 1040)], [(4512, 992), (4448, 992), (4448, 1008)], [(4288, BOT), (5840, BOT)],
    # lead and load
    [(5328, CHG), (5440, CHG)], [(5520, CHG), (5840, CHG), (5840, 480)], [(5648, CHG), (5648, 480)],
    [(5648, 544), (5648, BOT)], [(5840, 560), (5840, BOT)],
    # simulation only
    [(1008, 1744), (1008, 1712), (1072, 1712)], [(1152, 1712), (1312, 1712)], [(1264, 1712), (1264, 1744)],
    [(1008, 1824), (1008, 1856)], [(1264, 1808), (1264, 1856)],
    [(1600, 1744), (1600, 1712), (1968, 1712), (1968, 1744)], [(1600, 1824), (1600, 1856)], [(1968, 1808), (1968, 1856)],
    [(2336, 1712), (2288, 1712), (2288, 1744)], [(2288, 1824), (2288, 1856)],
    [(2752, 1712), (2704, 1712), (2704, 1744)], [(2704, 1824), (2704, 1856)],
]
LABELS = [      # net names; "0" is the ground symbol
    (64, 448, "tmr"), (736, ADP, "adp"), (3000, ADP, "adp"), (320, BOT, "0"), (3040, BOT, "0"),
    (1544, 1008, "set"), (2744, CHG, "chg"), (3608, CHG, "chg"), (4056, CHG, "rly"),
    (4224, 192, "0"), (4304, 192, "kd"), (4304, 1072, "kd"), (3664, 736, "ca"), (3896, 736, "cb"), (4112, 880, "k1"),
    (4424, CHG, "pp"), (4432, BOT, "pm"), (4640, 256, "cp"), (4640, 368, "p2"), (4640, 480, "p1"), (4592, 592, "p0"),
    (4528, 704, "ocv"), (4528, 832, "pn"), (4592, 960, "pm1"), (4480, 1040, "bmsc"), (4448, 1008, "0"),
    (5384, CHG, "fo"), (5584, CHG, "c19"),
    (1040, 1712, "kd0"), (1312, 1712, "kd"), (1008, 1856, "0"), (1264, 1856, "0"), (1784, 1712, "soc"), (1600, 1856, "0"),
    (1968, 1856, "0"), (2336, 1712, "bmsc"), (2288, 1856, "0"), (2752, 1712, "pm"), (2704, 1856, "0"),
]
# The three regulators, one above the other: IN from the left, SET shared, each output through its own ballast resistor
for n, (u, y) in enumerate((("XU1", 160), ("XU3", 496), ("XU4", 832)), 1):
    asc.merge(PARTS, WIRES, LABELS, (
        {u: (r"PowerProducts\\LT3081", 2000, y + 48, "R0"), f"Rim{n}": ("res", 1648, y + 48, "R90"),
         f"Ril{n}": ("res", 2112, y + 48, "R180"), f"Rb{n}": ("res", 2224, y - 48, "R270")},
        [[(1872, y - 160), (1872, y - 112)], [(1744, y - 48), (1712, y - 48)], [(1744, y + 48), (1648, y + 48)],
         [(1568, y + 48), (1536, y + 48), (1536, y + 80)], [(1872, y + 112), (1872, y + 144), (1472, y + 144)],
         [(2000, y - 48), (2224, y - 48)], [(2000, y + 48), (2016, y + 48), (2016, y + 96), (2112, y + 96), (2112, y + 48)],
         [(2112, y - 32), (2112, y - 48)], [(2304, y - 48), (2368, y - 48)]]
        + ([[(1424, y - 160), (1872, y - 160)]] if n > 1 else []),
        [(1712, y - 48, f"o{n}"), (1696, y + 48, f"imon{n}"), (1536, y + 80, "0"), (2064, y + 96, f"ilim{n}"),
         (2168, y - 48, f"o{n}")]))
F2 = asc.fuse("f2", 3680, CHG)
asc.merge(PARTS, WIRES, LABELS, F2, asc.crowbar(2816, CHG, ADP, BOT), asc.fuse_heat("f2", 64, 1712))
BOXES = [F2[3], (4384, 128, 5168, 1088), (-96, 1568, 3008, 1904)]
LINKS = [(4248, 160, 4248, 1104)]       # the relay's two contacts move together

TITLES = [(-96, "OUTLET TIMER + 9 V ADAPTER"), (1424, "CHARGER (3 x LT3081 in parallel)"), (2816, "CROWBAR"),
          (3648, "FUSE F2 + RELAY K1\nwith its own coil supply"), (4368, "PACK 2S2P, FUSE F1\n+ PROTECTION BOARD"),
          (5216, "FUSE F3, LEAD + C19 LOAD")]
TITLE_Y = -192
NOTES = [       # which parts are real and what stands in for them, under the block they belong to
    (-96, "Vtmr: the outlet timer, 1 = on. Both adapters hang on it.\n"
          "Badp, Cadp: Mean Well GST60A09, 9 V 6 A, isolated from the mains.\n"
          "Modelled as a voltage source with a current limit; the real one\n"
          "hiccups in overload.\nCin: input capacitor at the regulators."),
    (1424, "XU1, XU3, XU4: three LT3081 with Analog Devices' own model.\nTHEIR TABS ARE OUT: insulate each one.\n"
           "One Rset (0.1 %) sets the voltage of all three; Rb1-Rb3 share the\ncurrent; Ril1-Ril3 set each current limit.\n"
           "There is no diode from chg back to adp, on purpose: the pack\nmust not feed the SCR."),
    (2816, "Watches the charger's OUTPUT, shorts its INPUT.\nA healthy LT3081 limits its own current, so an SCR on\n"
           "the output would never open a fuse.\nXU2 = U2 TL431, 0.5 % grade; Rt1, Rt2: 0.1 %.\n"
           "Q2 = 2N3906. XSCR1 = SCR1 Littelfuse SV6025L2Q,\nisolated tab (fallback 2N6507G: live tab, insulate it).\n"
           "All three are models fitted to datasheet figures\n(2N3906_FIT: not LTspice's own 2N3906).\nVscr: 0 V source, the simulator's ammeter."),
    (3584, "F2: 7.5 A ATOF blade fuse = Rf2 + Sf2 (opens when its\nheat counter f2h reaches the melting I2t).\n"
           "K1: DPDT relay, 8 A, 12 V coil. SKa and SKb are its\ncontacts, Rcoil + Lcoil its coil, Dcoil the diode across\n"
           "it. Bcoil, Rca, Ccoil: a separate 12 V adapter on the\nsame timer. Fed from the charger's input, the pack could\n"
           "hold the relay closed through the regulators."),
    (4368, "Four EVE LF22K cells, 2S2P. Modelled by Bocv (voltage\nagainst charge, a generic LiFePO4 curve), R0 and two\n"
           "RC pairs. Vbat: 0 V, the ammeter.\nRF1 = F1, 10 A ATOF blade fuse, at the cells.\n"
           "Rbms, Sbms: the 2S protection board, in the negative\nlead. The 0 at Sbms is only its control reference.\n"
           "Not drawn: the middle cell tap has a 1 A inline fuse;\nthe board's B+ and the alarm's top lead connect after F1."),
    (5216, "RF3 = F3, 3 A ATOF blade fuse.\nRlead: internal wiring + 3 ft lead + plug.\nThe C19 is Bload, a behavioural current source,\n"
           "plus Cc19: a guess for its input capacitance."),
]
NOTE_Y = 1280
TEXTS = [(1712, 1200, 2, "GROUND SYMBOL = NET 0 = THE CHARGER'S NEGATIVE"), (4368, 1200, 2, "NET pm = NEGATIVE OF THE PACK AND THE C19"),
         (4544, 32, 2, "Isolated from the charger while K1 is open"),
         (-64, 1608, 3, "SIMULATION ONLY: nothing in this box is a real part"),
         (-64, 1648, 2, "Heat counter of fuse F2: at 1 V the fuse opens"), (880, 1648, 2, "Relay K1: delay, coil to contacts"),
         (1504, 1648, 2, "State of charge of the pack, 0 to 1"), (2176, 1648, 2, "Protection board: 1 = on"),
         (2576, 1648, 2, "Leakage across the open K1")]
INTRO = ("C19 BATTERY SUPPLY",
         "A calculated design: nothing here has been built or measured.\n"
         "Drawn by layout.py from netlists/relay.net: same parts, nets and directives.\n \n"
         "THE POINT IS ISOLATION. The C19 runs from the pack. K1 joins the pack to the\n"
         "charger only while the timer is on, and opens both poles for the rest of the day.\n"
         "So there are two negatives: 0 (charger) and pm (pack and C19). Do not join them.\n \n"
         "Default run: {ILOAD} A load, the timer switches on and off once in {seconds:g} s; the relay\n"
         "closes and opens under load.\n"
         "The .meas results are in the log (View > SPICE Output Log).\n"
         "Only the traces in .save are kept: add a net there to plot it.\n \n"
         "Other cases, change:\n"
         "- load current: ILOAD in .param (0.2 standby, 0.7 running, 1.1 start-up)\n"
         "- state of charge at the start: SOC0 in .param (0 to 1)\n"
         "- timer: Vtmr\n"
         "- current limit: Ril1-Ril3 = 3.67k for the low limit, 5.81k for the high one\n"
         "The multi-day runs in netlists/ replace the three regulators by an averaged charger.")
DIR_Y = 1984

if __name__ == "__main__":
    asc.main(globals())
