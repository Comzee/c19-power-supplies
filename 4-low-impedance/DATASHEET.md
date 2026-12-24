# Design 4: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 120 V 60 Hz, 0.7 A, Triad VPM18-1390, 1 ft of 14 AWG with a 1,000 µF polymer capacitor at its end, a 30 mΩ plug, 2,000 µF assumed inside the C19. Every measurement is in [RESULTS.md](RESULTS.md).

## Output impedance

| The supply alone, no C19 capacitance | 1 Hz | 1 kHz | 20 kHz | 100 kHz | 1 MHz |
|---|---|---|---|---|---|
| **At the plug** | **44 mΩ** | **44 mΩ** | **43 mΩ** | **45 mΩ** | 167 mΩ |
| At the plug, without the end capacitor | 44 mΩ | 44 mΩ | 50 mΩ | 122 mΩ | 1,132 mΩ |
| At the box | 5.0 mΩ | 5.0 mΩ | 4.6 mΩ | 6.2 mΩ | 7.1 mΩ |
| At the plug, LT3081 alone without the LT3045s | 42 mΩ | 42 mΩ | 43 mΩ | 45 mΩ | 167 mΩ |

![Output impedance](plots/output-impedance.png)

**Cross-check:** with every chip model running in the time domain, 0.1 A at 1 kHz moves the plug by 4.40 mV, which is 44.0 mΩ (run zout_1k_check).

## What we cannot know about the C19 and the parts

Each unknown was swept over more than its plausible range. A resonance would show as a peak in the impedance.

| Swept | Range | Highest impedance at the plug, 10 Hz-100 kHz |
|---|---|---|
| C19 capacitance, 20 mΩ of ESR | 1 µF to 10,000 µF | 44-46 mΩ |
| C19 capacitance, all ceramic (2 mΩ) | 1 µF to 220 µF | 44-48 mΩ |
| End capacitor's ESR | 2 mΩ to 100 mΩ | 45-47 mΩ up to 12 mΩ; 98 mΩ at 100 mΩ |
| End capacitor's size | 220 µF to 2,200 µF | 66 mΩ at 220 µF, 45 mΩ from 1,000 µF |

**No combination resonates.** The plug and jack simply add their own resistance: 10 mΩ more in the C19's jack is 10 mΩ more here, and 7 mV less at 0.7 A.

## Load steps

| 0.2 A to 1.1 A | With the C19's 2,000 µF, 10 µs edge | Supply alone, 1 µs edge |
|---|---|---|
| Before and after | 6.151 V and 6.112 V | same |
| Lowest point | 6.112 V, no undershoot | 6.090 V, 22 mV below the final level for about 1 µs |
| Ringing | none | none; steady to 5 µV after 100 µs |

![Load step](plots/loadstep.png)

## Output at the C19's plug

| Condition | Result | Run |
|---|---|---|
| 0.2 / 0.7 / 1.1 A | 6.151 / 6.129 / 6.112 V | levels |
| 108 V mains, 1.1 A | 6.112 V; 2.71 V of headroom on the LT3081, 0.84 V on the LT3045s | lowmains |
| 126 V mains, 1.1 A | 6.112 V | highmains |
| One mains cycle missing | no change | dropout |
| Mains off | 0.15 s above 5.7 V; no regulator sees its output above its input | mainsoff |
| Cold start into 1.1 A | 5.7 V after 0.30 s, no overshoot | start |
| Same, with the DC2637A's fast start | 0.29 s, no overshoot | start_fast |
| Same, with 10,000 µF in the C19 | 0.29 s, 1.7 A at most, no overshoot | start_fast_10mF |

![Cold start](plots/start.png)

## Noise and ripple

| | This design | LT3081 alone on the same lead |
|---|---|---|
| Noise at the C19, 10 Hz-100 kHz | **0.25 µV** | 6.7 µV |
| Noise at the C19, 20 Hz-20 kHz | 0.19 µV | 5.9 µV |

![Noise density](plots/noise.png)

**120 Hz ripple, calculated from datasheet figures, not from the optimistic models:** the reservoir's 0.23 V peak to peak at 0.7 A, less 75 dB (the LT3081's minimum), less 60 dB (a pessimistic figure for the LT3045s), leaves **0.05 µV peak to peak.** The likely figure is a few nanovolts.

## Overvoltage cutoff

The cutoff watches the LT3081's output and the supply's output. Either one shuts the supply down by blowing F3.

| Fault | C19's highest voltage | What happens | Run |
|---|---|---|---|
| LT3081 fails short | 6.13 V | off after 0.01 ms; the C19 sees only the voltage falling away | prefail |
| One LT3045 fails short | 6.63 V | off after 1.5 ms | finalfail |
| SET resistor comes loose | 6.63 V | off after 8 ms | set_open |
| Both fail in the same instant | 6.40 V | off after 0.01 ms | bothfail |
| Switched on with the LT3081 already failed | 1.1 V | F3 opens within 23 ms, at 108 to 126 V mains | start_prefailed* |

Now with everything against us: 126 V mains, 0.2 A, LT3081 at 7.19 V, output at 6.29 V, both trip points late, and **no capacitance in the C19.** The failed regulator is a 50, 20 or 10 mΩ short.

| Fault | 50 mΩ | 20 mΩ | 10 mΩ | If the cutoff itself were dead |
|---|---|---|---|---|
| LT3081 fails short | 6.28 V | | | 6.28 V |
| One LT3045 fails short | 6.86 V | | 6.86 V | 7.17 V |
| Both in the same instant | 6.89 V | 7.16 V | **7.30 V** | not protected |
| Same, 470 µF in the C19 | | | 6.88 V | |

- **Any single failure, or one after the other, stays under our 7.2 V limit,** by 0.3 V or more with the cutoff working.
- **Only one case passes it:** both regulators failing as 10 mΩ shorts in the same instant, every tolerance at its limit, and a C19 without any capacitors. It is above 7.2 V for 5 µs and peaks at 7.30 V. A board like the C19 always has some at its input.
- **It does not trip by itself.** With both outputs at the top of their tolerance, both trip points at the bottom, and 1 mA of early conduction in each TL431, the SCR's gate stays under 0.3 mV through cold starts, 0-1.6 A load steps, mains sags and short interruptions (runs calm_*).
- **When F3 opens,** D4 holds the LT3081's input within 1.2 V below 0 V.
- SCR stress: up to 247 A and 9.5 A²s, rising at about 70 A/µs.

![Regulator failures](plots/failures.png)

## Tolerances

Worst cases of the datasheet limits over temperature, all added in the same direction.

| | Lowest | Nominal | Highest |
|---|---|---|---|
| Output at the box | 6.03 V | 6.16 V | 6.29 V |
| LT3081's output | 6.81 V | 7.00 V | 7.19 V |
| Cutoff, LT3081's output | 7.32 V | 7.53 V | 7.68 V |
| Cutoff, supply's output | 6.47 V | 6.64 V | 6.77 V |
| Headroom of the LT3045s | 0.52 V | 0.84 V | they need 0.35 V at 0.3 A |

## Heat

| | 0.7 A | 1.1 A | Worst case |
|---|---|---|---|
| LT3081 | 3.5 W | 4.8 W (5.5 W at 126 V) | 14.7 W into a shorted output |
| Each LT3045 | 0.15 W | 0.23 W | 0.7 W into a shorted output |

Shorting the output for 0.2 s gives 1.63 A, and the supply recovers to 6.13 V without overshoot (run short).

## Limits of this data

- **It is a simulation.** The bench tests in [README.md](README.md#bench-tests) have pass and fail limits for everything it cannot prove.
- **The plug's 30 mΩ is the largest part of the impedance** and is one maker's rating.
- **The noise and impedance runs replace the LT3081** by a 7 V source with its datasheet noise, and leave out the idle cutoff.
- **The LT3045 model is nearly ideal at low frequency.** A bound from published measurements of its relative, the LT3042, is 12 mΩ at 100 kHz for four chips with their ballasts, against 6 mΩ here.
- **The "LT3081 alone" column uses an ideal 2 mΩ regulator.**
- **The fault and false-trip runs assume the TL431s answer 3 µs late;** their sheet gives no figure. The fuse is modelled as opening at its typical 7.4 A²s, and the SCR's wiring as 0.2 µH.
- Mains leakage is not simulated.
