# Design 5: switching adapter, ferrite filter, parallel regulators

![Schematic](build-schematic.png)

Schematic: [PDF](build-schematic.pdf), [KiCad 9](build-schematic.kicad_sch). Simulated tests: [DATASHEET.md](DATASHEET.md).

The LTspice sheet, [c19-switching-adapter-psu.asc](c19-switching-adapter-psu.asc) ([picture](schematic.png)), is for running the simulation only. It has stand-ins for the adapter, fuse, cable and C19, and its own part names; [the list below](#names-on-the-ltspice-sheet) matches them up.

```
Mean Well GSM25B07 (7.5 V, 2.93 A) -> 10 mH common-mode choke -> 47 uH -> soft start
  -> 20,000 uF -> F1 2 A -> 4 x LT3045 in parallel (6.16 V) -> 1 ft of 14 AWG -> 1,000 uF polymer beside the plug -> C19
Crowbar: TL431 watches the output, SCR shorts the regulators' input
```

**The idea:** keep design 4's quiet, low-impedance output and replace its transformer, rectifier and LT3081 with a bought adapter and a filter box. It is easier and cheaper to build, wastes less power, and has **no mains wiring inside the box**.

## How it compares with design 4

| | Design 4 | Design 5 |
|---|---|---|
| Output impedance at the plug, 1 Hz to 100 kHz | 43-45 mΩ | 43-45 mΩ |
| Noise at the C19, 10 Hz-100 kHz | 0.25 µV | 0.25 µV, without what the adapter puts on the ground |
| Mains wiring to do yourself | yes | none |
| Power from the wall at 0.7 A | about 10 W (estimate) | about 6.6 W (adapter at its typical 83 %) |
| Parts | about $382 | about $252 |
| If an LT3045 fails short | peaks at 6.6-6.9 V, then off until a fuse is replaced | peaks at 6.7-7.2 V, depending on the C19's own capacitance, then off until a fuse is replaced |
| Current through the C19's ground into the HDMI cable | 60 Hz, through the transformer's capacitance | 60 Hz (about 19 µA) **and switching noise** |

**The last row is the reason to hesitate.** The adapter's noise between its two output wires is easy to filter. The noise that appears on both wires together is not, and it returns to earth through the HDMI cable.

## What the heavy ferrite does

The choke's 10 mH and the adapter's internal coupling capacitor (0.4-1.1 nF) resonate near 50-80 kHz, about where such adapters switch.

| Simulated current into the HDMI ground, against no choke | 60 Hz | 25 kHz | 65 kHz | 100 kHz | 300 kHz | 1 MHz |
|---|---|---|---|---|---|---|
| Choke alone | same | 1.1 x | **9.4 x more** | 0.6 x | 0.07 x | 0.11 x |
| Choke with R1, 4.7 kΩ across one winding | same | 1.1 x | 1.4 x more | 0.9 x | 0.23 x | 0.13 x |

- **R1 is required.** Without it the choke amplifies noise at its resonance.
- **The choke helps above 100 kHz,** on the switching harmonics. It does nothing at 60 Hz and slightly harms the switching frequency itself.
- **The adapter's switching frequency is not published.** Measure before trusting the table.

## Why it looks like this

- **The crowbar is required here.** The adapter gives up to 7.9 V, so a shorted LT3045 alone would take the C19 to 7.8 V, over our 7.2 V limit. Design 4 avoids that with its 7.0 V pre-regulator.
- **The crowbar shorts the regulators' input,** not the output, so that the reservoir opens the fuse. It trips at 6.75 V (6.59-6.91 V over tolerance).
- **Q1 is a soft start.** Mean Well warns that its adapters may fail to start into large capacitors. In the model the adapter also starts without Q1, but that rests on an assumed overload timer. Q1, C1, C2, R2 and R3 can go if the real adapter starts reliably.
- **7.5 V, not 9 V.** The LT3045s get about 1.1 V of headroom, enough for good rejection, and stay nearly cold.

## Values

| Item | Arithmetic | Result |
|---|---|---|
| Output | 4 x 100 µA x 15.4 kΩ | 6.16 V; 6.13 V at the C19 at 0.7 A |
| In front of the LT3045s | 7.5 V less about 0.33 Ω of cable, choke, coil, Q1 and fuse | 7.27 V at 0.7 A |
| Headroom of the LT3045s | 7.125 V adapter, 1.1 A | 0.60 V; about 0.47 V if the output is also at the top of its tolerance |
| Crowbar trip | 2.495 x (1 + 16.9 / 10) + 2 µA x 16.9 k | 6.75 V |
| Rise of the reservoir | about 1 µA / 0.1 µF | about 10 V/s |

## Parts

Prices are US dollars for one, December 2026; † search excerpt, "est." estimated. Sources: [PARTS.md](../PARTS.md#switching-adapter-design-5).

| Ref | Part | Qty | Total |
|---|---|---|---|
| - | Mean Well GSM25B07-P1J adapter, and a C7 mains cord | 1 + 1 | 21.20 est. |
| - | Fair-Rite 0431176451 snap-on ferrite, on the adapter's cable | 1 | 11.53 |
| J1 | Switchcraft **722A** jack (the 712A has the wrong, 2.5 mm pin) | 1 | 2.53 |
| L1 | Würth 744825510, 2 x 10 mH common-mode choke | 1 | 6.01 |
| L2 | Coilcraft MSS1583-473MED, 47 µH | 1 | 3.17 |
| Q1 | SUP53P06-20 P-channel MOSFET | 1 | 3.45 |
| C3, C4 | Nichicon LGU1E103MELA, 10,000 µF 25 V | 2 | 13.14 † |
| F1 | Littelfuse 0287002, 2 A ATOF (one spare), Keystone 3557-2 holder | 2 + 1 | 2.19 |
| U2-U5, R11-R19, C8-C12 | Analog Devices DC2637A board, 4 x LT3045-1; its R7 is R19 here | 1 | 132.30 |
| SCR1 | Littelfuse SV6025L2Q | 1 | 5.15 |
| U1, Q2 | TL431B (0.5 %), 2N3906 | 1 + 1 | 0.76 |
| C6 | 100 µF 16 V polymer | 1 | 1.00 est. |
| C13 | KEMET A755MS108M1CAAE012, 1,000 µF 16 V polymer, 12 mΩ | 1 | 1.66 |
| J2 | Same Sky PP3-002A plug, 2.1 mm hole | 1 | 2.05 |
| W1 | 14 AWG pair, small inline box, gland | | 10.00 est. |
| R1-R10, C1, C2, C5, C7 | Resistors (R5, R6 and R19 0.1 %), film capacitors | | 4.00 est. |
| - | Hammond 1590D die-cast box | 1 | 16.47 |
| - | Prototype board, LED, wire, terminals, hardware | | 15.00 est. |
| | **Total before shipping** | | **about 252** |

## Names on the LTspice sheet

| LTspice | Schematic |
|---|---|
| Bad, Cad, Rcab, Rcabm, and the hiccup timer Bhc, Chc, Shs, Vhs, Rhs | the adapter and its cable |
| L1a, L1b, K1 / Rd / L2 | L1 / R1 / L2 |
| MQ1 / Cgs, Cgd / Rg1, Rgd | Q1 / C1, C2 / R2, R3 |
| C1, C2, Cf / Rled | C3, C4, C5 / R4 and D1 |
| Rf1, Sf1, Bf1h, Cf1h / Cin | F1 / C6 |
| Rt1, Rt2, Ct / XU2 / Rbk, Reb | R5, R6, C7 / U1 / R7, R8 |
| Q2 / Rg, Rgk / XSCR1 | Q2 / R9, R10 / SCR1 |
| XR1-XR4 / Co1-Co4 / Rb1-Rb4 | U2-U5 / C8-C11 / R15-R18 |
| Ri1-Ri4 | R11-R14 |
| Rs2, Cs2 | R19, C12 |
| Rlead, Llead / Cend / Rplug, Lplug | W1 / C13 / J2 |
| Bload, Cc19 | the C19 |

## Build and first power-up

The C19 stays unplugged until step 6.

1. **Insulate J1 from the box** with a plastic washer and sleeve, or use a plastic jack. Its metal bushing is probably joined to the plug's sleeve, and touching the box would bypass half of L1. Meter: open circuit from J1's sleeve to the box before L1 is wired. Check L1's winding pins and dots against its datasheet.
2. Build J1 to C5. Join the box to 0 V at one point, after L1. Plug in the adapter: VRAW stays near zero for about a second, then climbs for about a second to about 7.5 V.
3. **Test the crowbar's sensing with SCR1 left out,** F1 fitted and the adapter plugged in: feed R5 from a bench supply. The junction of R9 and R10 goes live between 6.55 and 6.95 V. Then fit SCR1 and connect R5 to VOUT.
4. Keep L1, L2 and the reservoir several centimetres from the DC2637A board and join them with a tight twisted pair. Change R7 on the board to 15.4 kΩ, feed the board from VIN and check 6.1-6.2 V at its output. Fit the lead and C13. Load the plug with 6.2 Ω 10 W for 30 minutes; expect about 6.1 V, centre positive.
5. With an oscilloscope at the plug, switch the load between 0.2 A and 0.7 A and look for ringing. Unplug the adapter, wait 30 seconds and plug it in again, ten times; it must start every time.
6. **Unplug the adapter and let the output fall to zero,** plug in the C19, then the adapter.
7. **Settle the open question:** measure the AC current from the output's minus to mains earth, then look at the same point with an oscilloscope across 50 Ω, with and without L1.

After unplugging, always wait about 30 seconds before plugging in again: the soft start's 5-second time constant has to run out.

## Safety

- The mains stays inside a certified adapter. Do not open it.
- 20,000 µF at 7.5 V can weld a ring to a wire. Wait for the LED to go out before working inside.
- **If the output is shorted, unplug the adapter.** The regulators limit the current to less than F1 needs to open.
- If F1 blows, the crowbar fired: an LT3045 has probably failed. Find out why before fitting another fuse.

## Points for the reviewer

1. **Common-mode noise is the open question.** The model shows what the filter does to it, not how much the adapter makes; nobody publishes that.
2. **About 19 µA at 60 Hz reaches the HDMI ground whatever the filter is,** scaled from Mean Well's own 42 µA at 264 V. Only disconnecting from the mains removes it.
3. **The hiccup timer** (130 ms on, 1 s off) and the adapter's output capacitor (1,000 µF) are assumptions. They decide whether Q1 is needed.
4. **Q1's gate network** is simulated with a fitted MOSFET model. A replug after 1 s bypasses the soft start: the adapter reached 4.7 A and still recovered.
5. **The margin on a single failure is thin.** With no capacitance in the C19 and the crowbar at the top of its tolerance, the peak is 7.17 V against our 7.2 V limit. If the adapter's regulation has failed too, it can reach 7.3-7.7 V for a fraction of a millisecond.
6. **A hidden fault is possible.** With the adapter at the bottom of its tolerance, a shorted LT3045 leaves the C19 at 6.64 V, below the crowbar's trip point. It is within our limit, but nothing shows it.
7. **Stability with 1,000 µF and a real lead** is simulated, not measured, as in design 4.
