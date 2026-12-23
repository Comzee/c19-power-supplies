# Design 4: low-impedance linear supply

![Schematic](build-schematic.png)

Schematic: [PDF](build-schematic.pdf), [KiCad 9](build-schematic.kicad_sch). Simulated tests: [DATASHEET.md](DATASHEET.md).

The LTspice sheet, [c19-low-impedance-psu.asc](c19-low-impedance-psu.asc) ([picture](schematic.png)), is for running the simulation only. It has stand-ins for the transformer, fuse, cable and C19, and its own part names; [the list below](#names-on-the-ltspice-sheet) matches them up.

```
120 V -> inlet, switch, 2 x 630 mA fuses -> Hammond 186E16 (split bobbin, 2 x 8 V)
      -> 2 Schottky -> 20,000 uF (about 12 V) -> F3 3 A -> LT3081 (7.0 V, 1.7 A limit)
      -> 4 x LT3045 in parallel (6.16 V) -> 1 ft of 14 AWG -> 1,000 uF polymer beside the plug -> C19
```

**The goal is tens of milliohms at the C19's plug, like a battery.** Design 1 is about 295 mΩ at low frequency, because it filters its regulator's noise with a series resistor.

## Why it looks like this

- **The quiet regulator goes last.** Four LT3045 replace design 1's resistor and capacitor bank. Together they are far quieter than an LT3081, and nothing follows their feedback loops but a 20 mΩ ballast each: 5 mΩ together.
- **What they buy is low noise and safety, not the impedance.** An LT3081 alone on the same short lead calculates to 42 mΩ, but with 6.7 µV of noise at the C19 instead of 0.17, and it would need design 1's crowbar. That is the cheap way to low impedance.
- **The LT3081 in front** takes the heat and the mains ripple and sets the current limit.
- **The lead's inductance decides the impedance at 100 kHz,** not its thickness: about 0.16 µH per foot. The polymer capacitor at the far end cancels it. Without that capacitor the plug sees 122 mΩ at 100 kHz instead of 45.
- **The plug is now most of what is left:** 30 of the 44 mΩ. That is the rating of one maker's barrel plug (Same Sky PP3-002A), not a measurement; the S760 in the parts list has no published figure.
- **No crowbar.** Any single regulator failing short leaves the C19 inside our 7.2 V limit: if the LT3081 fails, the LT3045s still hold 6.16 V; if an LT3045 fails, it can only pass on the voltage in front of it, 7.0 V nominal and 7.19 V at the worst tolerance. Two failures together are not covered; see point 3 under [Points for the reviewer](#points-for-the-reviewer).

## Values

| Item | Arithmetic | Result |
|---|---|---|
| Pre-regulator | 50 µA x 140 kΩ | 7.0 V (6.8-7.19 V over tolerance) |
| Final regulator | 4 x 100 µA x 15.4 kΩ | 6.16 V |
| Headroom of the LT3045s | 7.0 - 6.16 | 0.84 V (they need 0.45 V at most) |
| Current limit | (5.11 k - 0.45 k) x 0.36 A/kΩ | 1.68 A, set by the LT3081 |
| At the box | 20 mΩ / 4 | 5 mΩ |
| At the plug | 5 + 5 (lead) + 2 (joints) + 30 (plug) + 2 (inductance and the rest) | about 44 mΩ |
| At the C19, 0.7 A | 6.16 - 0.044 x 0.7 | 6.13 V |

## Wiring

```
MAINS, RAW   as design 1 (transformer strapping, snubbers, reservoir, LED)
PRE     RAW -> F3 (3 A ATOF blade) -> LT3081 IN (6) ; 0.1 uF from IN to 0 V at the pins
        SET (2) -> 140 k 0.1 % and 1 uF film to 0 V ; ILIM (1) -> 5.11 k to OUT, at the pins
        IMON (3) -> 1 k to 0 V ; TEMP (5) -> OUT ; pin 7 open
        OUT (4 and the TAB) = PRE -> 1 k to 0 V, 100 uF polymer to 0 V
        failure lamp: PRE -> 6.8 V zener (cathode to PRE) -> 470 ohm -> red LED -> 0 V
FINAL   DC2637A board: PRE to VIN, 0 V to GND ; R7 changed to 15.4 k 0.1 %
        (own board: 4 x LT3045, SET pins joined to 15.4 k 0.1 % and 10 uF ; IN pins joined ; PGFB and EN/UV to IN ; PG open ;
         ILIM through 249 ohm to that chip's GND ; OUTS to that chip's own 10 uF ceramic ; 20 mohm from each OUT to the output)
LEAD    1 ft of 14 AWG, the two wires twisted or tight together
        -> small inline box: 1,000 uF 16 V polymer across the pair -> under 2 in of tail -> plug, centre positive
```

- **Never run the sense connection (OUTS) down the lead.** It would put the lead's inductance inside the regulators' feedback loop.
- **Watch the failure lamp.** If the LT3081 fails short, the C19 notices nothing and the supply is one fault away from 11 V or more.

## Parts

Prices are US dollars for one, December 2026; † search excerpt, "est." estimated.

| Ref | Part | Qty | Total |
|---|---|---|---|
| T1 | Hammond 186E16 | 1 | 14.03 |
| D1, D2 | MBR1045 | 2 | 2.14 |
| C5, C6 | Nichicon LGU1E103MELA, 10,000 µF 25 V | 2 | 13.14 † |
| U1 | LT3081ET7#PBF | 1 | 9.62 |
| U2-U5, R9-R16, C10-C14 | Analog Devices DC2637A board, 4 x LT3045-1; its R7 is R17 here | 1 | 118.17 |
| C15 | Panasonic 16SEPF1000M, 1,000 µF 16 V polymer, 12 mΩ | 1 | 2.16 |
| C9 | 100 µF 16 V polymer | 1 | 1.00 est. |
| F3 | 3 A ATOF blade fuse (one spare), and holder | 2 + 1 | 7.79 |
| F1, F2 | 630 mA slow, 5 x 20 mm | 2 | 3.12 † |
| C1-C4, C7, C8 | Film capacitors: 2 x 10 nF, 2 x 680 nF, 0.1 µF, 1 µF | | 4.90 † |
| R1-R8, R17 | Resistors; R4 and R17 are 0.1 % | | 2.00 est. |
| J2 | Switchcraft **S760** plug (the plain 760 has the wrong, 2.5 mm hole) | 1 | 5.76 |
| W1 | 14 AWG pair, small inline box, gland | | 10.00 est. |
| J1, S1 | Inlet with switch and 2-pole fuse drawer, Qualtek 764-00/002 | 1 | 7.64 |
| - | Heatsink, about 1.2 °C/W, and Sil-Pad 900S | 1 | 17.82 est. |
| - | Hammond 1458G4 box | 1 | 61.96 |
| - | Prototype board, LEDs, zener, wire, terminals, cord, hardware | | 24.99 est. |
| | **Total before shipping** | | **about 306** |

**Cheaper final stage:** ready-made boards with four LT3045 cost about $55 on eBay and are made for the voltage you ask for. Their schematics are not published and the chips could be fakes. The bare chips are $9.81 each but too fine to hand-solder without a proper board.

## Names on the LTspice sheet

| LTspice | Schematic |
|---|---|
| B1, B2, Rw1, Rw2 | T1 |
| Cx1, Cx2 / Cs1, Cs2x / Rs1, Rs2x | C1, C2 / C3, C4 / R1, R2 |
| D1, D2 / C1, C2 / Rled | D1, D2 / C5, C6 / R3 and D3 |
| Rf2, Sf2 | F3 |
| Cin, XU1, Rset, Cset, Rilim, Rimon, Rmin, Cpre | C7, U1, R4, C8, R5, R6, R7, C9 |
| XR1-XR4 / Co1-Co4 / Rb1-Rb4 | U2-U5 / C10-C13 / R13-R16 |
| Ri1-Ri4 | R9-R12 (1 mΩ in the simulation, 249 Ω in the real circuit) |
| Rs2, Cs2 | R17, C14 |
| Rlead, Llead / Cend / Rplug, Lplug | W1 / C15 / J2 |
| Bload, Cc19 | the C19 |

## Build and first power-up

The C19 stays unplugged until step 7. Steps 1-3 (box, earth, transformer, rectifier) are design 1's.

4. Fit the LT3081 on its insulating pad (its tab is OUT), with nothing on PRE but its capacitor and the 1 k. Expect 6.8-7.2 V. Test the failure lamp's parts on a bench supply before connecting them to PRE: dark at 7.2 V, lit at 9.5 V.
5. Change R7, feed the board from PRE and check 6.1-6.2 V at its output. Fit the lead and its capacitor. Load the plug with 6.2 Ω 10 W for 30 minutes; expect about 6.1 V, centre positive.
6. **Look for ringing before connecting the C19:** with an oscilloscope at the plug, switch the load between 0.2 A and 0.7 A.
7. **Switch off and let the output fall to zero,** plug in the C19, then switch on. Plugging in live would dump the 1,000 µF into it. Measure at its plug: 6.0-6.2 V. Then measure the plug's own drop at 0.7 A with a millivolt meter; that settles the largest unknown here.

## Safety

- Mains is present inside: earthed metal box, fuse and switch ahead of the transformer, sleeved terminals, 8 mm between mains and low-voltage wiring.
- After switch-off, wait for the LED to go out before touching anything.

## Points for the reviewer

1. **Stability with 1,000 µF and a real lead** is simulated, not measured. The LT3045 sheet gives no maximum output capacitance and no guarantee.
2. **An open SET connection** puts nearly the full pre-regulator voltage on the C19. The sheet does not describe that case; the figure is the model's.
3. **There is no overvoltage cutoff, on purpose, and that leaves one gap.** If the LT3081 and an LT3045 both fail short, the C19 gets about 12 V. The first failure is easy to miss: the C19 keeps playing and only the failure lamp shows it. Design 1's [crowbar](../1-linear/) could close the gap: its thyristor across the LT3081's input after F3, its sensing at the output. It is **not part of this design and not simulated here.** Two things to settle first: it trips at 7.21-7.38 V, very close to the 7.19 V that a single LT3045 failure can reach at worst tolerance, so it might trip then too; and it does nothing about that single failure itself.
4. **Ripple rejection at 0.84 V of headroom** is not in the datasheet at 120 Hz. Raising the pre-regulator to 7.7-8.0 V would improve it, but then a single failure exceeds our 7.2 V limit.
5. **The C19's own jack** matters as much as the plug, and its resistance is unknown.
6. **LT3042 with a D45VH10G PNP transistor** has the best published impedance measurement found (0.35 mΩ to 5 kHz, 6 mΩ at 100 kHz) and no ballasts. It needs its own circuit board; the plug would hide most of the gain.
