# Five power supplies for a Ustars Audio C19

Designs for a quiet supply of about 6.2 V for one load: the Ustars Audio C19, a digital audio interface built around a Raspberry Pi CM4 and an oven-controlled clock. Each design has an LTspice schematic, runnable netlists and a datasheet of simulated tests.

> **Nothing here has been built.** Every figure is calculated or simulated. This is published so an engineer can review it before anyone solders it. Mains wiring and lithium cells can kill or burn; see each design's safety section.

| | [1. Linear](1-linear/) | [2. Battery](2-battery/) | [3. Supercapacitor filter](3-supercap-filter/) | [4. Low impedance](4-low-impedance/) | [5. Switching adapter](5-switching-adapter/) |
|---|---|---|---|---|---|
| **Idea** | LT3081, then 0.22 Ω + 40,000 µF | LiFePO4 pack; a relay connects a charger at night | LT3081, then a 100 F bank as the filter | LT3081, then 4 x LT3045 and a short, thick lead | 7.5 V adapter, ferrite filter, then design 4's output stage |
| **Output impedance, 1 Hz** | 297 mΩ | 159 mΩ | 140 mΩ | **44 mΩ** | **44 mΩ** |
| **Output impedance, 1 kHz** | 78 mΩ | 159 mΩ | 129 mΩ | **44 mΩ** | **44 mΩ** |
| **Output impedance, 100 kHz** | 369 mΩ | 392 mΩ | 370 mΩ | **45 mΩ** | **45 mΩ** |
| **Noise at the C19, 10 Hz-100 kHz** | 0.68 µV | not simulated; no regulator in the path by day | 0.19 µV | **0.17 µV** | **0.17 µV**, plus switching noise on the ground (not known) |
| **At the C19, 0.7 A** | 6.14 V | 6.50-6.86 V over a week | 6.07 V | 6.13 V | 6.13 V |
| **Path to the mains** | transformer capacitance | open relay contacts by day; adapter at night | transformer capacitance | transformer capacitance | adapter's internal capacitor; about 19 µA at 60 Hz |
| **If a regulator fails short** | C19 peaks at 6.89 V, then off | peaks at 6.91 V, dips to 4.4 V until a fuse opens (37 ms or more) | C19 peaks at 6.84 V, then off after about 20 s | stays at 6.13 V, or rises to 6.98 V | C19 peaks at 6.7-7.2 V, then off |
| **Ready after switch-on** | 0.4 s | at once | 7.4 minutes | 0.5 s | 2 s |
| **Parts, before shipping** | about $216 | about $399 | about $289 | about $306 | about $242 |
| **Verdict** | The simple, cheaper one | Only if mains isolation is the goal | Explored; not worth it | **Build this one** | Easiest to build, no mains wiring; measure its ground noise first |

![Output impedance of all five](output-impedance.png)

**Impedance is of each supply alone, at the plug, with its own lead** and no help from the C19's capacitors. Designs 1-3 have 3 ft of 18 AWG, designs 4 and 5 have 1 ft of 14 AWG with a capacitor at its end. That difference does much of the work: above 10 kHz the lead's inductance is all that counts, and any of the others would gain from that lead. 30 mΩ in every design is the barrel plug's rating.

Ripple figures are optimistic: the LT3081 model rejects ripple better than its datasheet promises (see "Limits" in each datasheet). The C19 also regulates its input again with its own low-noise regulators, so differences below a microvolt are unlikely to matter.

## The load

| | |
|---|---|
| Voltage | 5.7-6.3 V in its manual; the parts on the board look safe to about 7.2 V (judged from their markings) |
| Current | about 0.2 A standby, 0.7 A running, over 1 A at start-up; runs around the clock |
| Plug | 5.5 x 2.1 mm, centre positive |
| Input capacitance | unknown; 2,000 µF assumed |

Designs 1, 3, 4 and 5 give 5.9-6.3 V at the C19 with typical parts and at least 0.2 A of load; with worst-case parts design 1 could reach about 6.5 V on standby. **Design 2 runs above the manual's range**, inside the 7.2 V judgement.

## Ideas rejected

- **Running 12 hours on supercapacitors.** 0.7 A for 12 hours is 30,240 coulombs. Over a usable swing of 1.4 V that needs 21,600 F at the output: about 65 cells of 3,000 F, about $3,000 and over 30 kg. Four LiFePO4 cells do more for $100.
- **Two supercapacitor banks taking turns.** It works, but with relays the banks swap every few minutes, which wears the contacts out. MOSFETs large enough for the job couple about 780 pF from drain to source, as much as a decent transformer, so the isolation is mostly lost.
- **Supercapacitors as the better filter.** Half true. Below about 300 Hz the 100 F string has the lower impedance. Above that, four ordinary low-impedance electrolytics win, for a third of the price.

## Reference: SystemDump's power supplies

[SystemDump](https://systemdump.co/#lps) publishes DIY headphone-amplifier boards and their power supplies. Notes from their three power circuits, read December 2026. The site gives no noise, ripple or impedance figures, so these are design ideas, not a comparison.

| Board | Circuit |
|---|---|
| [Executive supply](https://systemdump.co/#lps), ±15 V | Antek AN-0215 toroid, 2 x 15 V; one bridge of 4 SiC diodes across the centre-tapped winding, 100 nF across each; 2,200 µF - 4.7 Ω - 2,200 µF per rail; LM317 / LM337 with protection diodes |
| [Rectum Fryer 4.0](https://systemdump.co/#rectifier) | Rectifier only: 4 SiC diodes (STPSC6H065D), 0.1 µF across each, 4.7 Ω 10 W in both output legs |
| [Associate](https://systemdump.co/#associate) | 24 V DC in; 33 Ω and 100 µF ahead of an LM7818 on the amplifier board |

- **Worth trying in design 4: a resistor between the two reservoir capacitors,** as in the Executive. Calculated, 1 Ω between C5 and C6 would cut the 120 Hz ripple ahead of the LT3081 about 7 times and take 0.5 W at 0.7 A out of it, for 0.7 V of its headroom. Not in the design and not simulated.
- **Four diodes or two:** the Executive needs a bridge because it makes a positive and a negative rail. Design 4 makes one positive rail, so two diodes and the centre tap already give full-wave rectification.
- **Shielded toroid:** the static screen of Antek's toroids reduces the mains leakage that the Hammond transformer in designs 1 and 4 lets through. Design 1 lists the AS-0507 as an alternative; its 7 V windings leave design 4 too little headroom at low mains.

## Using the files

- **Schematic to build from:** designs 4 and 5 have one as PDF and KiCad 9 file, `build-schematic.*`.
- **LTspice sheets:** open the `.asc` in each folder with [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html) (free; 26.x used here) and press Run. `schematic.png` is a picture of the same sheet.
- **One netlist per test:** `netlists/*.net`. Open one in LTspice and run it; the measurements appear in the log. Most runs in designs 1, 2, 4 and 5 take under a minute or two; the supercapacitor charges take many minutes.
- **Change a value:** edit the design's `gen.py`, run it, and all its netlists are rewritten. Shared blocks (crowbar, fuse, models) are in `tools/blocks.py`. `layout.py` draws the `.asc` from the netlist, and `tools/check_asc.py` compares the two.
- **Results:** `DATASHEET.md` is the readable summary, `RESULTS.md` lists every measurement, `logs/` holds LTspice's logs with file paths removed. `tools/results.py` and `tools/plots.py` rebuild the tables and plots.

## Modelling notes

- Analog's LT3081 and LT3045 models come with LTspice and are not copied here. In a DC solution (`.op`, `.ac`, `.noise`) the LT3081's holds its SET pin at ground, as if off. The noise and impedance runs therefore use a linear stand-in with the datasheet's typical noise.
- That model also conducts from OUT to IN when IN is lower: tens of amps into a grounded IN. The datasheet says under 1 mA. Where it matters, both cases are run or the difference is stated.
- The diode, MOSFET, thyristor, TL431, fuse and battery models are simple ones fitted to datasheet figures.
- If LTspice crawls when several runs share a few cores, add `.options threads=1`, as design 5 does: one test went from over two minutes to 14 seconds.
- Sources for the part figures: [PARTS.md](PARTS.md).
