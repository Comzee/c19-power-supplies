# Design 4: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 120 V 60 Hz, 0.7 A, Hammond 186E16, 1 ft of 14 AWG with a 1,000 µF polymer capacitor at its end, a 30 mΩ plug. Every measurement is in [RESULTS.md](RESULTS.md).

## Output impedance

| The supply alone, no C19 capacitance | 1 Hz | 1 kHz | 20 kHz | 100 kHz | 1 MHz |
|---|---|---|---|---|---|
| **At the plug** | **44 mΩ** | **44 mΩ** | **43 mΩ** | **45 mΩ** | 167 mΩ |
| At the plug, without the end capacitor | 44 mΩ | 44 mΩ | 50 mΩ | 122 mΩ | 1,132 mΩ |
| At the box | 5.0 mΩ | 5.0 mΩ | 4.6 mΩ | 6.2 mΩ | 7.1 mΩ |
| At the plug, LT3081 alone without the LT3045s | 42 mΩ | 42 mΩ | 43 mΩ | 45 mΩ | 167 mΩ |

![Output impedance](plots/output-impedance.png)

- **Cross-check:** with every chip model running in the time domain, 0.1 A at 1 kHz moves the plug by 4.40 mV, which is 44.0 mΩ (run zout_1k_check).
- With the C19's assumed 2,000 µF in place, the plug sees 34 mΩ at 1 kHz and 24 mΩ at 100 kHz (run zout).

## Load steps

| 0.2 A to 1.1 A | With the C19's 2,000 µF, 10 µs edge | Supply alone, 1 µs edge |
|---|---|---|
| Before and after | 6.151 V and 6.112 V | same |
| Lowest point | 6.112 V, no undershoot | 6.090 V, 22 mV below the final level for about 1 µs |
| Ringing | none | none; within 2 mV of the final level after 2 µs, and steady to 13 µV after 100 µs |

![Load step](plots/loadstep.png)

## Output at the C19's plug

| Condition | Result | Run |
|---|---|---|
| 0.2 / 0.7 / 1.1 A | 6.151 / 6.129 / 6.112 V | levels |
| 108 V mains, 1.1 A | 6.112 V; 3.11 V of headroom on the LT3081, 0.84 V on the LT3045s | lowmains |
| 126 V mains, 1.1 A | 6.112 V | highmains |
| One mains cycle missing | no change | dropout |
| Mains off | 0.16 s above 5.7 V; no regulator sees its output above its input | mainsoff |
| Cold start into 1.1 A | 5.7 V after 0.46 s, no overshoot | start |

![Cold start](plots/start.png)

## Noise and ripple

| | This design | LT3081 alone on the same lead |
|---|---|---|
| Noise at the C19, 10 Hz-100 kHz | **0.17 µV** | 6.7 µV |
| Noise at the C19, 20 Hz-20 kHz | 0.13 µV | 5.9 µV |
| Noise at the box, 10 Hz-100 kHz | 0.38 µV | |
| 120 Hz ripple at the C19, peak | about 0.001 µV | |

![Noise density](plots/noise.png)

## Heat

| | 0.7 A | 1.1 A | Worst case |
|---|---|---|---|
| LT3081 | 3.6 W | 5.2 W (6.0 W at 126 V) | 15.8 W into a shorted output |
| Each LT3045 | 0.15 W | 0.23 W | 1.0 W after the LT3081 has failed short |

## Faults

| Fault | C19 lowest and highest | Run |
|---|---|---|
| LT3081 fails short, 120 V, 0.7 A | 6.129-6.129 V: it does not notice | prefail_120 |
| LT3081 fails short, 126 V, 0.2 A | 6.151-6.151 V, with 13.2 V in front of the LT3045s (rated 22 V) | prefail_126_light |
| One LT3045 fails short, 0.7 A | rises to 6.92 V | finalfail |
| One LT3045 fails short, 0.2 A | rises to 6.98 V | finalfail_light |
| SET resistor comes loose | rises to 6.83 V | set_open |
| Output shorted for 0.5 s | 1.63 A, recovers to 6.129 V without overshoot | short |

With the LT3081 at the top of its tolerance (7.19 V instead of 7.0 V) the last-stage faults would end about 0.19 V higher, just under our 7.2 V limit.

![Regulator failures](plots/failures.png)

## Limits of this data

- **The plug's 30 mΩ is the largest part of the result and is not measured.** It is the rating of one maker's plug, and it may be per contact rather than for both.
- **The noise and impedance runs replace the LT3081** by a 7 V source with its datasheet noise. The LT3045s use Analog's own model there; that model gives 0.38 µV at the box, close to the 0.4 µV its datasheet suggests for four in parallel.
- **The LT3045 model is nearly ideal at low frequency** (tens of microohms). Published measurements of its relative, the LT3042, show 0.25-0.4 mΩ to 1 kHz and 15-18 mΩ at 100 kHz per chip. Behind the ballasts and the plug that changes the result by a few milliohms at most.
- **The "LT3081 alone" column uses an ideal 2 mΩ regulator.** A real one is slower above about 10 kHz.
- **The DC2637A board differs slightly from the model:** its current limit is about 0.6 A per chip where the model uses the chip's own 0.71 A, and it starts faster.
- **Stability is the model's.** Check a load step with an oscilloscope before connecting the C19.
- Mains leakage and temperature are not simulated.
