# Design 4: low-impedance linear supply

![Schematic](build-schematic.png)

Schematic, revision C: [PDF](build-schematic.pdf), [KiCad 9](build-schematic.kicad_sch). Simulated tests: [DATASHEET.md](DATASHEET.md).

The LTspice sheet, [c19-low-impedance-psu.asc](c19-low-impedance-psu.asc) ([picture](schematic.png)), is for running the simulation only. It has stand-ins for the transformer, fuse, cable and C19, and its own part names; [the list below](#names-on-the-ltspice-sheet) matches them up.

```
120 V -> inlet, 2 x 630 mA fuses, switch -> Triad VPM18-1390 (screened, 2 x 9 V)
      -> 2 Schottky -> 20,000 uF (about 12 V) -> F3 3 A -> LT3081 (7.0 V, 1.7 A limit)
      -> 4 x LT3045 in parallel (6.16 V) -> 1 ft of 14 AWG -> 1,000 uF polymer beside the plug -> C19
Cutoff: one TL431 watches the 7.0 V, another the output; either fires SCR1, which blows F3
```

**The goal is tens of milliohms at the C19's plug, like a battery.** The simulation gives 44 mΩ from 1 Hz to 10 kHz and 45 mΩ at 100 kHz.

> **Not built yet.** Everything on paper is settled; what only real hardware can show has a [bench test](#bench-tests) with a pass limit.

## Why it looks like this

- **The quiet regulator goes last.** Four LT3045 together are far quieter than an LT3081, and nothing follows their feedback loops but a 20 mΩ ballast each: 5 mΩ together.
- **The LT3081 in front** takes the heat and the mains ripple and sets the current limit.
- **The lead's inductance decides the impedance at 100 kHz,** not its thickness: about 0.16 µH per foot. C15 at the far end cancels it. Without it the plug sees 122 mΩ at 100 kHz instead of 45.
- **The transformer has an earthed screen** and a guaranteed limit on leakage: 25 µA in operation, tested at 264 V.
- **The cutoff has two eyes and one trigger.** A failed LT3081 shuts the supply off at once, before a second failure can matter. So does a failed LT3045.
- **SCR1 shorts the LT3081's input, not its output.** A healthy LT3081 limits itself to 1.7 A, which F3 would carry forever. On the input side the reservoir opens F3 in 0.3 ms. D4 catches the kick from the wiring when it does.

## Open questions, closed

| Question | Answer |
|---|---|
| What if both regulators fail? | One after the other: the first one already shuts the supply off. In the same instant: 6.4 V, or 7.16 V with every tolerance against us. Only two dead shorts of 10 mΩ, at those limits and with no capacitor in the C19, pass our 7.2 V limit: 7.30 V for 5 µs |
| Can a failure stay hidden? | A failed regulator blows F3 and the C19 goes off. One exception: at the far end of the tolerances a failed LT3045 can leave the output just under the trip point, about 6.75 V, which is safe. **A dead cutoff shows nothing,** so repeat test 4 once a year |
| Can the cutoff trip by itself? | Its trip points stay clear of the normal range with every tolerance against it: 7.32 V against 7.19, and 6.47 V against 6.29. R22 absorbs the TL431s' early conduction |
| What if the SET resistor comes loose? | The output rises to the cutoff's trip point, then off |
| Can the LT3045s ring with 1,000 µF at the end of a lead? | Analog publishes no maximum. By calculation the ballasts and lead give each chip less phase lag than the ceramic alone that its datasheet approves, and no swept combination resonates. Test 9 confirms it |
| Does the C19's unknown capacitance matter? | No: 1 µF to 10,000 µF was swept |
| Is 0.84 V of headroom enough for the LT3045s? | Yes. They need 0.35 V at most at 0.3 A and have 0.52 V at the worst tolerance. Ripple left at the C19 is under 0.05 µV |
| Can current flow backwards when F3 blows? | Not enough to matter: 25 µA at most per LT3045 and 1 mA for the LT3081. No diodes needed |
| Can SCR1 take the surge? | 247 A for 0.3 ms at 70 A/µs, against about 880 A and 125 A/µs in its datasheet |
| How much mains leakage? | 25 µA at most, the transformer's guaranteed limit in operation at 264 V. Test 11 measures it |
| Is U1's heatsink enough? | 96 °C at the junction at 6 W, with the box closed in a 40 °C room (limit 125 °C) |
| Is 0 V earthed? | No. The box and the transformer's screen are; 0 V floats, so that there is no loop through the DAC's earth |
| A resistor between C5 and C6 for less ripple? | Rejected. It would hold back the energy that has to blow F3, and the ripple is already far below the noise |
| LT3042 with an external transistor instead? | Rejected. It needs its own circuit board, and the plug hides the gain |

## Values

| Item | Arithmetic | Result |
|---|---|---|
| Pre-regulator | 50 µA x 140 kΩ | 7.0 V (6.81-7.19 V over tolerance) |
| Final regulator | 4 x 100 µA x 15.4 kΩ | 6.16 V (6.03-6.29 V) |
| Current limit | (5.11 k - 0.45 k) x 0.36 A/kΩ | 1.68 A, set by the LT3081 |
| Cutoff on the 7.0 V | 2.495 x (1 + 20 / 10) + 2 µA x 20 k | 7.53 V (7.32-7.68 V) |
| Cutoff on the output | 2.495 x (1 + 16.5 / 10) + 2 µA x 16.5 k | 6.64 V (6.47-6.77 V) |
| At the plug | 5 (box) + 5 (lead) + 2 (joints) + 30 (plug) + 2 (inductance and the rest) | about 44 mΩ |
| At the C19, 0.7 A | 6.16 - 0.044 x 0.7 | 6.13 V |

## Order list

Prices are US dollars before shipping, tax and tariff, read at DigiKey on 23 December 2026, when every linked line was in stock. The 1 % resistors' stock was not checked. Sources: [PARTS.md](../PARTS.md#design-4-revision-c).

| Ref | Part | Qty | Total |
|---|---|---|---|
| T1 | [Triad VPM18-1390](https://www.digikey.com/en/products/detail/triad-magnetics/VPM18-1390/5721743), 25 VA, 2 x 9 V, screened, medical | 1 | 42.46 |
| J1, S1 | [Qualtek 764-00/002](https://www.digikey.com/en/products/detail/qualtek/764-00-002/417921) inlet, switch, 2-pole fuse drawer | 1 | 11.04 |
| F1, F2 | [Littelfuse 0215.630MXP](https://www.digikey.com/en/products/detail/littelfuse-inc/0215-630MXP/777425), 630 mA slow, ceramic (two spares) | 4 | 11.68 |
| D1, D2, D4 | [Littelfuse MBR1045](https://www.digikey.com/en/products/detail/littelfuse-inc/MBR1045/5877933) | 3 | 8.37 |
| C5, C6 | [Nichicon LGU1E103MELA](https://www.digikey.com/en/products/detail/nichicon/LGU1E103MELA/2540599), 10,000 µF 25 V | 2 | 10.00 |
| F3 | [Littelfuse 0287003.PXCN](https://www.digikey.com/en/products/detail/littelfuse-inc/0287003-PXCN/3102553), 3 A ATOF (each run of test 6 uses one) | 5 | 2.20 |
| F3 holder | [Keystone 3557-2](https://www.digikey.com/en/products/detail/keystone-electronics/3557-2/2137305) | 1 | 1.31 |
| U1 | [LT3081ET7#PBF](https://www.digikey.com/en/products/detail/analog-devices-inc/LT3081ET7-PBF/4156528) | 1 | 10.02 |
| U1 heatsink | [Wakefield 421K](https://www.digikey.com/en/products/detail/wakefield-thermal-solutions/421K/340345); drill one hole | 1 | 21.35 |
| U1 pad, bolt | [Bergquist SPK10-0.006-00-58](https://www.digikey.com/en/products/detail/bergquist/SPK10-0-006-00-58/201920) (2 pads), [Boyd 4880G](https://www.digikey.com/en/products/detail/boyd-laconia-llc/4880G/1625654) kit | 1 | 2.36 |
| U2-U5, R9-R17, C10-C14 | [Analog Devices DC2637A](https://www.digikey.com/en/products/detail/analog-devices-inc/DC2637A/8572369) board; its R7 is R17 here | 1 | 132.30 |
| R17 | 15.4 kΩ 0.1 %: [0805](https://www.digikey.com/en/products/detail/yageo/RT0805BRD0715K4L/1075617) and [0603](https://www.digikey.com/en/products/detail/yageo/RT0603BRD0715K4L/1072263), two of each (the board's manual names both sizes) | 1 | 0.44 |
| R4 | [TE YR1B140KCC](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/YR1B140KCC/2390706), 140 kΩ 0.1 % | 1 | 1.02 |
| R8 | [Yageo MFP-25BRD52-20K](https://www.digikey.com/en/products/detail/yageo/MFP-25BRD52-20K/2058808), 20.0 kΩ 0.1 % | 1 | 0.63 |
| R18, R20 | [Yageo MFP-25BRD52-10K](https://www.digikey.com/en/products/detail/yageo/MFP-25BRD52-10K/2058797), 10.0 kΩ 0.1 % | 2 | 1.34 |
| R19 | [Yageo RT0805BRD0716K5L](https://www.digikey.com/en/products/detail/yageo/RT0805BRD0716K5L/1075632), 16.5 kΩ 0.1 %, surface mount (one spare); solder it across two pads | 2 | 0.24 |
| R1-R3, R5-R7, R21-R24 | Yageo MFR-25FBF52 1 %: 150 Ω x 2, 2.2 kΩ, 5.11 kΩ, 1 kΩ x 3, 680 Ω, 220 Ω, 68 Ω | 10 | 1.00 |
| SCR1 | [Littelfuse SV6025L2QTP](https://www.digikey.com/en/products/detail/littelfuse-inc/SV6025L2QTP/12808117), isolated tab | 1 | 4.73 |
| U6, U7 | [onsemi TL431BILPRAG](https://www.digikey.com/en/products/detail/onsemi/TL431BILPRAG/1485341), B grade | 2 | 0.98 |
| Q1 | [2N3906](https://www.digikey.com/en/products/detail/diotec-semiconductor/2N3906/22191309), TO-92 | 1 | 0.14 |
| C1, C2, C17 | [TDK B32529C1103K000](https://www.digikey.com/en/products/detail/tdk/B32529C1103K000/1089757), 10 nF 100 V film | 3 | 0.93 |
| C16 | [TDK B32529C1102K000](https://www.digikey.com/en/products/detail/tdk/B32529C1102K000/3490227), 1 nF 100 V film | 1 | 0.31 |
| C3, C4 | [KEMET R82EC3680DQ70K](https://www.digikey.com/en/products/detail/kemet/R82EC3680DQ70K/9685241), 680 nF 100 V film | 2 | 1.50 |
| C7 | [KEMET R82EC3100AA70K](https://www.digikey.com/en/products/detail/kemet/R82EC3100AA70K/9685239), 0.1 µF 100 V film | 1 | 0.28 |
| C8 | [WIMA MKS2D041001K00KSSD](https://www.digikey.com/en/products/detail/wima/MKS2D041001K00KSSD/19120053), 1 µF 100 V film | 1 | 1.07 |
| C9 | [KEMET EA750EK107M1CAA](https://www.digikey.com/en/products/detail/kemet/EA750EK107M1CAA/6196443), 100 µF 16 V polymer | 1 | 0.55 |
| C15 | [KEMET A755MS108M1CAAE012](https://www.digikey.com/en/products/detail/kemet/A755MS108M1CAAE012/6196466), 1,000 µF 16 V polymer, 12 mΩ | 1 | 1.66 |
| D3 | [Lite-On LTL-4233](https://www.digikey.com/en/products/detail/liteon/LTL-4233/217580), green | 1 | 0.19 |
| J2 | [Same Sky PP3-002A](https://www.sameskydevices.com/product/resource/pp3-002a.pdf) plug, 5.5 x 2.1 mm, 6 A, 30 mΩ maximum | 1 | 2.05 |
| W1, inside wire | [Tripp Lite P007-003](https://www.digikey.com/en/products/detail/eaton-tripp-lite/P007-003/5359145), 3 ft of 3-core 14 AWG cord, cut up | 1 | 11.76 |
| Mains cord | [Bel PC-ABK006F](https://www.digikey.com/en/products/detail/bel-inc/PC-ABK006F/15777826), 5-15P to C13 | 1 | 5.88 |
| Box | [Hammond 1458G4](https://www.digikey.com/en/products/detail/hammond-manufacturing/1458G4/248074), 254 x 203 x 102 mm (**only 5 in stock**) | 1 | 78.15 |
| C15's box | [Hammond 1551KBK](https://www.digikey.com/en/products/detail/hammond-manufacturing/1551KBK/284763), 80 x 40 x 20 mm | 1 | 3.79 |
| Board | [Vector 8015-1](https://www.digikey.com/en/products/detail/vector-electronics/8015-1/415999), 102 x 102 mm, cut to 70 mm wide | 1 | 11.35 |
| | **Total** | | **about 383** |

Also needed, from a hardware shop: M4 screw, two nuts and toothed washers for the earth stud, #4 or M3 screws and standoffs, ring terminals, heat-shrink, a cable gland, and 2 in of 18 AWG for the tail at the plug.

## Wiring

```
MAINS   J1 -> F1, F2 -> S1 are already joined inside the inlet. S1's two output tabs -> T1: line to WHITE + BROWN,
        neutral to BLUE + VIOLET. Insulate GRAY.
        J1 earth -> earth stud (M4, bare metal) -> every panel of the box, U1's heatsink, and T1 GREEN/YELLOW (the screen)
RAW     T1 BLACK -> D1 anode ; YELLOW -> D2 anode ; RED + ORANGE = 0 V
        10 nF, and 150 ohm + 680 nF, from each of BLACK and YELLOW to 0 V
        D1 and D2 cathodes = VRAW -> C5, C6 (10,000 uF each) and 2.2 k + green LED to 0 V
VIN     VRAW -> F3 -> VIN -> LT3081 IN (6) ; 0.1 uF from IN to 0 V at the pins ; D4 cathode to VIN, anode to 0 V
VPRE    SET (2) -> 140 k and 1 uF film to 0 V ; ILIM (1) -> 5.11 k to OUT, at the pins ; IMON (3) -> 1 k to 0 V
        TEMP (5) -> OUT ; pin 7 open ; OUT (4 and the TAB) = VPRE -> 1 k and 100 uF polymer to 0 V
VOUT    DC2637A: VPRE to turret VIN, 0 V to GND, jumper JP1 at ON, VIOC open ; R7 changed to 15.4 k
CUTOFF  VPRE -> 20 k -> U6 REF -> 10 k and 1 nF to 0 V ; VOUT -> 16.5 k -> U7 REF -> 10 k and 10 nF to 0 V
        U6 and U7 anodes to 0 V, cathodes joined -> 680 ohm -> Q1 base ; 220 ohm base to emitter ; emitter to VIN
        Q1 collector -> 68 ohm -> SCR1 gate ; 1 k gate to 0 V ; SCR1 anode to VIN, cathode to 0 V, by at least 6 in of wire in all
LEAD    DC2637A turrets E3 (VOUT) and E4 (GND) -> 1 ft of 14 AWG, the two wires tight together -> inline box: C15 across the pair -> under 2 in of 18 AWG -> plug, centre positive
```

- **The inlet, seen from behind with L at the top:** the output tabs are on the switch at the right end, the ones without a metal strap; line is the top one, neutral the bottom one. They are not labelled, so meter them (test 1) before soldering. **The L and N tabs at the left end stay live with the switch off:** connect nothing there and cover them.
- **U1's tab is at 7 V.** Mount it with one Sil-Pad and the 4880G kit's insulating shoulder washer around the screw. Leave the kit's own film out. If the kit's 1/2 in screw is too short for the heatsink, use a longer 4-40 one.
- **The cord for W1 has three cores:** white for plus, black for minus. Cut off the third core inside the lead's box. Check the colours with a meter before cutting off the cord's plug; the maker does not state them.
- **Keep the cutoff's sense points short:** solder C16 and R18 straight between U6's REF and anode pins, C17 and R20 the same at U7, away from T1 and the mains wires. Fit R24 at SCR1's gate and cathode. Stray pickup there could blow F3 for nothing.
- **Never run the board's sense connection (OUTS) down the lead.**
- **Join all 0 V wires at C5 and C6's negative terminals,** with one wire from there to the DC2637A's turret E2 (GND). The lead's return goes to E4 on that board, never to the capacitors: their charging pulses would reach the C19. Do not connect 0 V to the box.
- **T1's bolt must touch the box at one end only.** Both ends touching metal make a shorted turn.

| Pins, flat or printed side facing you, leads down | Left | Middle | Right |
|---|---|---|---|
| U6, U7 (TL431BILPRAG) | REF | anode | cathode |
| Q1 (Diotec 2N3906) | emitter | base | collector |
| SCR1 (SV6025L2QTP) | 1, cathode | 2, anode | 3, gate |

**Layout in the box:** T1 behind the inlet, the prototype board (70 mm wide) in the middle, the DC2637A on the far side; the heatsink along the rear beside the inlet. That takes 235 of 250 mm of width, 148 of 200 mm of depth and 76 of 98 mm of height.

## Names on the LTspice sheet

| LTspice | Schematic |
|---|---|
| B1, B2, Rw1, Rw2 | T1 |
| Cx1, Cx2 / Cs1, Cs2x / Rs1, Rs2x | C1, C2 / C3, C4 / R1, R2 |
| D1, D2 / C1, C2 / Rled | D1, D2 / C5, C6 / R3 and D3 |
| Rf2, Sf2 | F3 |
| Cin, XU1, Rset, Cset, Rilim, Rimon, Rmin, Cpre | C7, U1, R4, C8, R5, R6, R7, C9 |
| XR1-XR4 / Co1-Co4 / Rb1-Rb4 | U2-U5 / C10-C13 / R13-R16 |
| Ri1-Ri4 | R9-R12 |
| Rs2, Cs2 | R17, C14 |
| Rlead, Llead / Cend / Rplug, Lplug | W1 / C15 / J2 |
| Rt1, Rt2, Ct1, XU6 | R8, R18, C16, U6 |
| Rt3, Rt4, Ct2, XU7 | R19, R20, C17, U7 |
| Rbk, Reb, Q2, Rg, Rgk | R21, R22, Q1, R23, R24 |
| XSCR1 / Lscr / Dfw | SCR1 / its wiring / D4 |
| Bload, Cc19 | the C19 |

## Bench tests

You need a multimeter, a bench supply that gives 5-8 V, an oscilloscope for test 9, and about $13 of parts, not in the total above:

| Part | Qty | Each |
|---|---|---|
| [TE SQMBW106R2J](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/SQMBW106R2J/22238143), 6.2 Ω 10 W | 1 | 2.43 |
| [Same Sky PJ-102AH](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PJ-102AH/408448) jack | 1 | 0.83 |
| [Murata RDEC71E226K3K1H03B](https://www.digikey.com/en/products/detail/murata-electronics/RDEC71E226K3K1H03B/4906185), 22 µF 25 V ceramic | 5 | 1.54 |
| [Infineon IRLZ44NPBF](https://www.digikey.com/en/products/detail/infineon-technologies/IRLZ44NPBF/811808) MOSFET, with any 100 Ω gate resistor | 1 | 1.80 |

**Do them in order and stop at the first failure.** The C19 stays unplugged until test 12.

**Once a year,** unplug, disconnect the C19 and SCR1's gate, and repeat test 4. Then unplug, reconnect the gate, R8 and R19, and repeat tests 6 and 5 with the C19 still disconnected. That uses one F3.

**Mains can kill.** Unplug the cord, not just the switch, before every change. If you have not wired mains before, have someone qualified check tests 1 and 2 with you.

| # | Test | Pass |
|---|---|---|
| 1 | **Not plugged into the wall.** Fit F1 and F2 and plug the cord into the inlet. Before soldering T1: each pin of the cord's plug to its output tab on the inlet, switch on, then off. After: the cord's earth pin to every panel, the heatsink and T1's screen wire. Live and neutral to the box and to 0 V, switch on. 0 V to the box | Joined with the switch on, open with it off. 0.1 Ω or less, after subtracting the reading with the probes touching. Over 10 MΩ. Over 10 MΩ |
| 2 | T1, rectifier and C5, C6 only, F3 out. **First switch-on through a series-lamp tester with a 40-60 W incandescent bulb** (LED bulbs will not do). Buy one, or have a qualified person build one into a short extension lead; never add a lamp inside the box. Then without it: AC from BLACK to YELLOW, and VRAW | The lamp goes dark after a flash; if it stays lit, a primary half is reversed. 18.5-21 V AC; near 0 V means a secondary half is reversed. VRAW 12.8-14.6 V |
| 3 | U1 on its pad, cutoff wired but **SCR1 left out,** DC2637A not connected. Tab to heatsink, unplugged; then F3 in, measure VPRE | Open circuit. 6.80-7.20 V |
| 4 | Cutoff's sensing. Lift R8's wire from VPRE and feed it from the bench supply (minus to 0 V); then the same with R19 (it has no VOUT yet). Turn up slowly and watch the voltage across R24 | Jumps from 0 to over 5 V at 7.30-7.70 V through R8, at 6.45-6.80 V through R19 |
| 5 | Change R7 on the DC2637A and connect it, R8 and R19. Measure VOUT | 6.03-6.29 V |
| 6 | **Fire the cutoff once.** Fit SCR1. Switch off, lift R19's wire from VOUT and feed it 6.0 V from the bench supply, switch on, then turn it up to 6.9 V | F3 blows and VIN falls to 0. Reconnect R19, fit a new F3, repeat test 5 |
| 7 | Lead, C15 and plug fitted. 6.2 Ω on the jack until the heatsink stops warming, about 45 minutes, box closed | Centre positive; heatsink beside U1 under 75 °C, box under 48 °C |
| 8 | **No false trips.** SCR1 fitted, box closed, 6.2 Ω connected. Switch S1 off and on 20 times, half of them after waiting for the LED to go out. Then switch another appliance on the same outlet strip 20 times | F3 survives |
| 9 | **Ringing.** Oscilloscope at the jack. Switch the 6.2 Ω with the MOSFET, because a hand switch bounces and looks like ringing: jack plus -> 6.2 Ω -> drain; source and the bench supply's minus to jack minus; touch the gate's 100 Ω to +5 V for on, to 0 V for off. Pins, printed side facing you: gate, drain, source. Repeat with the five ceramics, 110 µF, across the jack | After one clean edge, settles within 10 mV of its final value in 0.1 ms, no repeating wave |
| 10 | **Impedance.** Voltage at the jack's own terminals without load and with 6.2 Ω | Falls by 80 mV or less. 44 mV is expected; the plug and jack may add up to 30 mV |
| 11 | **Leakage.** Disconnect the oscilloscope, the bench supply and everything else from the output: their earth would hide the result. **Unplugged,** clip 1 kΩ from 0 V to the earth stud inside the box and the meter across it. Then plug in, switch on and read AC millivolts without touching anything | 25 mV or less (25 µA) |
| 12 | Unplug, remove the 1 kΩ and the meter, close the box and wait until VOUT is 0. Plug in the C19, switch on. Measure at C15 while it plays | 6.0-6.3 V |

If test 9 rings, put 0.1 Ω in series with C15; the plug then sees 98 mΩ at 100 kHz and nothing changes below 1 kHz.

## Safety

- Earthed metal box, fuses in both poles and a two-pole switch ahead of the transformer, every mains joint sleeved, 8 mm between mains and low-voltage wiring.
- After switch-off, wait for the LED to go out before touching anything. C5 and C6 can weld a ring to a wire.
- **If the C19 goes off and the green LED is still on, F3 has blown:** a regulator has failed. Unplug, wait for the LED, disconnect the C19 and the DC2637A, take SCR1 out, fit a new F3 and repeat tests 3 to 7.
- **If the output is shorted, switch off.** F3 does not open at 1.7 A, and U1 runs at about 157 °C until you do, over its 125 °C rating.
