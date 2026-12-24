# Design 1: linear supply

![Schematic](schematic.png)

**The simple, cheaper one.** It is quiet but not stiff: about 0.3 Ω at low frequency, because a resistor does the filtering. If a battery-like low impedance is the goal, build [design 4](../4-low-impedance/).

LTspice sheet: [c19-linear-psu.asc](c19-linear-psu.asc). Simulated tests: [DATASHEET.md](DATASHEET.md).

```
120 V -> inlet, switch, 2 x 630 mA fuses -> Hammond 186E16 (split bobbin, 2 x 8 V)
      -> 2 Schottky -> 20,000 uF (about 12 V) -> F2 3 A -> LT3081 (6.35 V, 1.7 A limit)
      -> 0.22 ohm -> 4 x 10,000 uF -> lead -> C19
Crowbar: TL431 watches the regulator's output, SCR shorts its input
```

## Why it looks like this

- **Transformer first.** Mains leakage is set by the capacitance between the windings, and this supply feeds a DAC over a grounded link. A split bobbin puts the windings side by side instead of on top of each other.
- **0.22 Ω and 40,000 µF** cut the regulator's noise from 27 µV to 0.7 µV at the C19. The cost is 0.15 V at 0.7 A, which the C19's own regulators absorb.
- **LT3081:** current limit set by a resistor, survives a short, stable with any output capacitance.
- **The crowbar shorts the input, not the output.** A healthy LT3081 limits itself to about 1.7 A, which a 3 A fuse carries forever. An SCR on the output would cook the regulator and never open the fuse. On the input, the reservoir opens the fuse in 0.3 ms.

## Values

| Item | Arithmetic | Result |
|---|---|---|
| Output of the regulator | 50 µA x 127 kΩ | 6.35 V (up to about 6.58 V over tolerance) |
| Current limit | (5.11 k - 0.45 k) x 0.36 A/kΩ | 1.68 A (1.40-2.33 A over the datasheet range) |
| Crowbar trip | 2.495 x (1 + 18.2 / 10) + 2 µA x 18.2 k | 7.07 V (6.91-7.24 V over tolerance) |
| At the C19 | 6.35 - 0.294 Ω x I | 6.14 V at 0.7 A |
| Reservoir ripple, 0.7 A | simulated | 0.24 V peak to peak |
| Unloaded reservoir at 126 V mains | 9.07 V x 126/115 x √2 - 0.3 | about 13.8 V, so 25 V parts |

## Wiring

```
MAINS   inlet (switch, 2 fuses) -> 186E16: join 1 to 4 and 2 to 5, mains across 1 and 2 (115 V)
        inlet earth -> earth stud on the box, transformer frame to the same stud
RAW     terminal 6 -> D1 anode, terminal 10 -> D2 anode, cathodes together = RAW
        terminal 8 (centre tap) = 0 V
        each half to 0 V: 10 nF, and 680 nF in series with 150 ohm (tune on the real transformer)
        RAW to 0 V: 2 x 10,000 uF 25 V, and LED with 2.2 k
REG     RAW -> F2 (3 A blade) -> IN (pin 6) ; 0.1 uF from IN to 0 V at the pins
        SET  (2) -> 127 k and 1 uF film to 0 V
        ILIM (1) -> 5.11 k to OUT, at the pins
        IMON (3) -> 1 k to 0 V (test point, about 0.2 V per amp) ; TEMP (5) -> OUT ; pin 7 open
        OUT  (4 and the TAB) -> 1 k to 0 V
        Dr: MBR1045, anode to OUT, cathode to IN
CROWBAR OUT -> 18.2 k -> TL431 REF -> 10 k -> 0 V ; 10 nF from REF to 0 V ; TL431 anode to 0 V
        TL431 cathode -> 680 ohm -> 2N3906 base ; 1 k base to emitter ; emitter to IN
        collector -> 100 ohm -> SCR gate ; 1 k gate to 0 V ; SCR anode to IN, cathode to 0 V
OUTPUT  OUT -> 0.22 ohm 5 W -> 4 x 10,000 uF 16 V and 0.1 uF to 0 V -> lead, centre positive
```

0 V is not tied to earth: the C19 takes its ground from the DAC. The lead's shield goes to the box at the supply end only.

## Parts

Prices are US dollars for one, December 2026; † means read from a search excerpt, "est." means estimated.

| Ref | Part | Qty | Total |
|---|---|---|---|
| T1 | Hammond 186E16, 56 VA, 16 V centre-tapped, dual 115 V primary | 1 | 14.03 |
| D1, D2, Dr | MBR1045 | 3 | 3.21 |
| C1, C2 | Nichicon LGU1E103MELA, 10,000 µF 25 V | 2 | 13.14 † |
| U1 | LT3081ET7#PBF | 1 | 9.62 |
| Cf1-4 | Chemi-Con EKYB160ELL103MMP1S, 10,000 µF 16 V | 4 | 18.40 † |
| R1 | Yageo PNP5WVJR-73-0R22, 0.22 Ω 5 W | 1 | 1.27 † |
| SCR1 | Littelfuse SV6025L2Q (isolated tab, 10 mA gate), or 2N6507G (**live tab**) | 1 | 5.15 |
| U2, Q2 | TL431B (0.5 %), 2N3906 | 1 + 1 | 0.76 |
| F2 | 3 A ATOF blade fuse, 32 V DC (one spare), and holder | 2 + 1 | 7.79 |
| F1 | Littelfuse 0218.630MXP, 630 mA slow, glass, 5 x 20 mm (a ceramic one could blow at switch-on) | 2 | 3.12 † |
| - | Film capacitors: 1 µF, 2 x 10 nF, 2 x 680 nF, 3 x 0.1 µF | | 7.46 † |
| - | 1 % resistors | 13 | 1.50 |
| - | Inlet with switch and 2-pole fuse drawer, Qualtek 764-00/002 | 1 | 7.64 |
| - | Heatsink, about 1.2 °C/W, and Sil-Pad 900S | 1 | 17.82 est. |
| - | Hammond 1458G4 box, 254 x 203 x 102 mm | 1 | 61.96 |
| - | Belden 8760 lead 4 ft, plug, gland | | 18.23 † |
| - | Prototype board, LED, wire, terminals, cord, hardware | | 24.99 est. |
| | **Total before shipping** | | **about 216** |

- **Transformer alternative:** Antek AS-0507 toroid with a static screen, 2 x 7 V, $20. It runs cooler with less headroom, and is simulated too.
- **Fuse F2 must be the blade type.** The 5 x 20 mm glass fuse carries no DC rating.

## Build and first power-up

The C19 stays unplugged until step 7.

1. Fit the inlet, earth stud and transformer. Scrape the box's powder coat to bare metal at the stud and bond every panel. Meter, unplugged: under 1 Ω from the plug's earth pin to every panel; open circuit from live and neutral to the box and to 0 V.
2. Power up the transformer alone, through a series lamp or variac. Expect about 18 V AC from terminal 6 to 10 and 9 V to the tap.
3. Fit the rectifier and reservoir. Expect about 13 V DC unloaded. Switch off and let it discharge.
4. Fit the regulator on its insulating pad. Check the tab (it is OUT) is isolated from the heatsink. Leave the SCR out, fit F2, and check 6.2-6.5 V at OUT.
5. **Test the crowbar's sensing without the SCR:** feed the 18.2 k from a bench supply instead of OUT. The 100 Ω at the gate goes live between 6.9 and 7.25 V. Then fit the SCR and connect the 18.2 k to OUT.
6. Load the lead with 6.2 Ω 10 W for 30 minutes. Expect about 6.0 V, centre positive. Check the regulator's heat.
7. Connect the C19. Measure at its plug while it runs: 5.9-6.3 V.

## Safety

- Mains is present inside: earthed metal box, fuse and switch ahead of the transformer, sleeved terminals, 8 mm between mains and low-voltage wiring.
- After switch-off, wait for the LED to go out before touching anything.
- If F2 blows, the crowbar fired. Find out why before fitting another.

## Points for the reviewer

1. **Regulator heat in a short:** 18 W simulated, until the user notices. It has thermal shutdown, but is the heatsink choice right?
2. **The SCR passes about 230 A for 0.3 ms** (I²t about 10 A²s against a 510 A²s rating). Is the rate of rise acceptable without a small series inductance?
3. **Snubber values** are a starting point, not tuned.
4. **Transformer resistance (0.2 Ω per half)** is estimated from the maker's winding data, with the primary's share guessed.
5. **The C19's input capacitance and start-up current** are guesses.
6. The SV6025L2Q is poorly stocked in the USA; the drive gives about 95 mA, enough for the 2N6507G's 30 mA.
