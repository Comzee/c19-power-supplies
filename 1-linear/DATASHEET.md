# Design 1: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 120 V 60 Hz, 0.7 A, Hammond 186E16, 3 ft lead included. Every measurement is in [RESULTS.md](RESULTS.md).

## Output at the C19's plug

| Condition | Result | Hand calculation | Run |
|---|---|---|---|
| 0.2 / 0.7 / 1.1 A | 6.291 / 6.144 / 6.026 V | 6.291 / 6.144 / 6.027 V | levels |
| 108 V mains, 1.1 A | 6.026 V, 3.79 V of headroom | | lowmains |
| 126 V mains, 1.1 A | 6.026 V, 5.72 V of headroom | | highmains |
| One mains cycle missing | no change (6.144 V) | | dropout |
| Mains off | 0.19 s above 5.7 V | | mainsoff |

The LT3081 needs 1.5 V of headroom at most.

![Cold start](plots/start.png)
![Load step](plots/loadstep.png)

## Start-up and load steps

| | Typical limit | Lowest limit | Highest limit |
|---|---|---|---|
| Current limit seen | 1.68 A | 1.40 A | 1.84 A (the model's own ceiling) |
| Time to 5.7 V into 1.1 A | 0.39 s | 0.41 s | 0.39 s |
| Highest voltage at the C19 | 6.026 V | 6.026 V | 6.026 V |
| Peak regulator heat | 16.4 W | 14.0 W | 17.6 W |

Load step 0.2 to 1.1 A in 10 µs: 6.291 V to 6.255 V after 50 µs, settling at 6.026 V with no undershoot. Back to 0.2 A: no overshoot.

## Noise, ripple and impedance

| | With the output filter | Plain (1,000 µF, no resistor) | Run |
|---|---|---|---|
| Noise at the C19, 10 Hz-100 kHz | **0.68 µV** | 10.1 µV | noise_c19, noise_c19_simple |
| Noise at the C19, 20 Hz-20 kHz | 0.40 µV | 5.1 µV | same |
| Noise at the regulator, 10 Hz-100 kHz | 26.8 µV (datasheet: 27 µV) | same | noise_reg |
| 120 Hz ripple at the C19, peak | 0.031 µV | 0.22 µV | ripple, ripple_simple |
| Impedance at the C19 (its assumed 2,000 µF helping) at 1 / 120 / 1 k / 10 kHz | 0.296 / 0.082 / 0.048 / 0.031 Ω | 0.077 / 0.076 / 0.048 / 0.031 Ω | zout, zout_simple |
| **Impedance of the supply alone** at 1 / 120 / 1 k / 10 k / 100 kHz | 0.297 / 0.088 / 0.078 / 0.086 / 0.369 Ω | 0.078 / 0.078 / 0.078 / 0.086 / 0.367 Ω | zout_alone, zout_alone_simple |

The filter passes 14 % of what the regulator puts out at 120 Hz and 1.4 % at 1 kHz (run xfer). The price is a softer output below about 200 Hz. Above 10 kHz the 3 ft lead's inductance (0.57 µH assumed) takes over; [design 4](../4-low-impedance/) deals with both.

![Noise density](plots/noise.png)
![Output impedance](plots/output-impedance.png)

## Heat and stress

| | 0.7 A | 1.1 A | Rating |
|---|---|---|---|
| Regulator | 4.0 W | 5.8 W (6.5 W at 126 V) | 3 °C/W junction to case |
| Half-winding current, RMS | 1.10 A | 1.60 A | 3.5 A |
| Reservoir ripple current, each | 0.69 A | 0.98 A | 2.61 A |
| Fuse F2 | 0.71 A | 1.11 A | 3 A |

## Faults

| Fault | C19 peaks at | Fuse F2 opens after | Run |
|---|---|---|---|
| Regulator fails short, 120 V, 0.7 A | 6.63 V | 0.25 ms | regfail_120 |
| Regulator fails short, 126 V, 0.2 A | 6.89 V | 0.20 ms | regfail_126_light |
| Same, **without the crowbar** | 11.72 V | never | regfail_no_crowbar |
| SET resistor comes loose, healthy regulator | 6.66 V | 25 ms (0.3 ms after the trip) | set_open |
| SCR fires by itself, healthy regulator | 6.14 V | 0.24 ms | false_trip |
| Output shorted for 1 s | regulator holds 1.68 A at 18.1 W, recovers to 6.144 V | does not open | short |

SCR stress: up to 229 A, I²t up to 11 A²s (SV6025L2Q: 510 A²s). Diode Dr: up to 20 A.

![Regulator failure](plots/regulator-failure.png)

## With the Antek AS-0507 instead

| | 0.7 A, 120 V | 1.1 A, 108 V |
|---|---|---|
| At the C19 | 6.144 V | 6.026 V |
| Headroom | 3.44 V | 2.00 V |
| Regulator heat | 2.5 W | 2.4 W |

## Limits of this data

- **Impedance uses an ideal regulator** (2 mΩ at every frequency). A real LT3081 gets slower above about 10 kHz; there the capacitors and the lead decide.
- **Ripple is optimistic.** At 120 Hz the LT3081 model rejects about 112 dB. The datasheet says 90 dB typical and 75 dB minimum, which would give about 0.4 µV and 2 µV at the C19.
- **Noise uses a stand-in** for the regulator (white noise at the datasheet's typical level plus SET-pin noise). Real 1/f noise, pickup and rectifier hash are not included.
- **Mains leakage is not simulated.** Nothing here tests the reason for the split-bobbin transformer.
- The fuse model opens at 7.4 A²s with no arcing time; a real one takes somewhat longer.
- No temperature effects and no part tolerances, apart from the current limit.
