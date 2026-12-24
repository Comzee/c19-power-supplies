# Design 5: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 7.5 V adapter, 0.7 A, 1 ft of 14 AWG with a 1,000 µF polymer capacitor at its end, a 30 mΩ plug. Every measurement is in [RESULTS.md](RESULTS.md).

## Output impedance

| The supply alone, no C19 capacitance | 1 Hz | 1 kHz | 25 kHz | 100 kHz | 1 MHz |
|---|---|---|---|---|---|
| **At the plug** | **44 mΩ** | **44 mΩ** | **43 mΩ** | **45 mΩ** | 167 mΩ |
| At the box | 5.0 mΩ | 5.0 mΩ | 4.9 mΩ | 6.1 mΩ | 7.1 mΩ |

![Output impedance](plots/output-impedance.png)

With the C19's assumed 2,000 µF in place, the plug sees 34 mΩ at 1 kHz and 24 mΩ at 100 kHz (run zout).

## Load steps

| 0.2 A to 1.1 A | With the C19's 2,000 µF, 10 µs edge | Supply alone, 1 µs edge |
|---|---|---|
| Before and after | 6.151 V and 6.112 V | same |
| Lowest point | 6.112 V, no undershoot | 6.090 V, 22 mV below the final level for about 1 µs |

![Load step](plots/loadstep.png)

## Output at the C19's plug

| Condition | Result | Run |
|---|---|---|
| 0.2 / 0.7 / 1.1 A | 6.151 / 6.129 / 6.112 V | levels |
| Adapter at 7.125 V, 1.1 A | 6.112 V, 0.60 V of headroom | adapter_low |
| Adapter at 7.875 V, 1.1 A | 6.112 V, 1.35 V of headroom | adapter_high |
| Plugged in cold, 1.1 A | 5.7 V after 1.9 s, no overshoot; the adapter gives at most 1.4 A | start |
| The same without the soft start | 5.7 V after 0.26 s; the adapter reaches 4.5 A | start_no_softstart |
| Adapter fails or is unplugged | 43 ms above 5.7 V | adapter_off |
| Off for 1 s, then on again | falls to 0 V, back in 1.4 s without overshoot; adapter peak 4.7 A | replug |

![Cold start](plots/start.png)

## Noise and ripple

| Regulator noise | 10 Hz-100 kHz | 20 Hz-20 kHz |
|---|---|---|
| At the C19 | **0.25 µV** | 0.19 µV |
| At the box | 0.42 µV | 0.22 µV |

The adapter's ripple is taken at its sheet's maximum, 80 mV peak to peak; its maker measured 45 mV. Values are peaks of the fundamental.

| Ripple frequency | In front of the LT3045s | At the C19, LT3045 at its datasheet rejection (calculated) | Run |
|---|---|---|---|
| 1 kHz (light-load bursts) | 0.88 mV | about 0.02 µV | ripple_1k_burst |
| 25 kHz | 22 µV | about 0.001 µV | ripple_25k |
| 65 kHz | 4.9 µV | below 0.001 µV | ripple_65k |
| 130 kHz | 2.0 µV | below 0.001 µV | ripple_130k |

![Filter](plots/filter.png)

## Noise on the ground (common mode)

Current through the C19's ground into the HDMI cable for each volt of noise behind the adapter's coupling capacitor (0.5 nF).

| | 60 Hz | 25 kHz | 65 kHz | 100 kHz | 300 kHz | 1 MHz |
|---|---|---|---|---|---|---|
| No choke | 0.19 µA | 79 µA | 204 µA | 314 µA | 944 µA | 3,200 µA |
| Choke | 0.19 µA | 90 µA | **1,930 µA** | 195 µA | 64 µA | 358 µA |
| **Choke with 4.7 kΩ (this design)** | 0.19 µA | 88 µA | 282 µA | 271 µA | 219 µA | 418 µA |

![Common mode](plots/common-mode.png)

- With 0.4-1.1 nF instead of 0.5 nF, this design's highest value below 200 kHz is 250-560 µA per volt (run cm_spread).
- The peaks above 2 MHz come from the assumed 1 µH of the HDMI cable's shield. Their position is not a prediction.

## Heat

| | 0.7 A | 1.1 A | Worst case |
|---|---|---|---|
| Each LT3045 | 0.19 W | 0.27 W | 4.0 W into a shorted output, until its thermal limit acts |
| Whole box | 1.1 W | 1.7 W | 2.1 W with a 7.875 V adapter |
| Q1 | | | 3.6 W peak and 2.1 J at each cold start |

## Faults

| Fault | C19's highest voltage | What happens | Run |
|---|---|---|---|
| One LT3045 fails short, 0.7 A | 6.70 V | crowbar fires after 0.4 ms, F1 opens 0.3 ms later, off | finalfail |
| Same, 7.875 V adapter, 0.2 A | 6.71 V | same | finalfail_high_light |
| Same, 7.125 V adapter, 1.1 A | 6.64 V | stays there: below the crowbar's trip point | finalfail_low |
| Same as the second row, **without the crowbar** | **7.78 V** | stays there | finalfail_no_crowbar |
| Adapter's regulation fails, 10.5 V | 6.13 V | the C19 does not notice | adapter_runaway |
| An LT3045 fails while the adapter is at 10.5 V | 6.87 V | crowbar fires after 0.07 ms, off | adapter_runaway_and_short |
| SET resistor comes loose | 6.73 V | crowbar fires, off | set_open |
| Output shorted for 0.5 s | 6.13 V afterwards | 2.4 A, set by the LT3045s: too little to open F1; recovers | short |

**These peaks depend on the C19's own capacitance, which is a guess (2,000 µF).** C19's highest voltage with less, with the crowbar at its nominal trip point and at the top of its tolerance (6.91 V):

| C19 capacitance | One LT3045 fails, 7.875 V adapter | An LT3045 fails while the adapter is at 10.5 V |
|---|---|---|
| 2,000 µF | 6.71 / 6.86 V | 6.87 / 7.00 V |
| 470 µF | 6.90 / 7.05 V | 7.11 / **7.30 V** |
| none | 7.04 / 7.17 V | **7.46 / 7.66 V** |

- **One failure stays under our 7.2 V limit in every case,** by as little as 0.03 V.
- **Two failures together can pass it,** for well under a millisecond.
- Runs finalfail_c19_* and runaway_short_c19_*. The failed regulator is taken as 50 mΩ; a harder short would peak slightly higher.

SCR stress: up to 307 A and about 3 A²s.

![Regulator failures](plots/failures.png)

## Limits of this data

- **How much common-mode noise the adapter makes is unknown.** The table shows only what the filter does to each volt of it.
- **Assumed adapter details:** switching frequency, 1,000 µF output capacitor, overload limit with 130 ms on and 1 s off. None is published.
- **The overload timer never acted** in any run, so recovery from hiccup is not shown.
- **In RESULTS.md the V(c19) rows of the ripple runs are not ripple:** they are the last microvolts of settling after the fast start, seen as a harmonic.
- **The LT3045 model rejects ripple about 30 dB better than its datasheet,** so the "at the C19" column uses the datasheet instead.
- **The 2 MHz and higher behaviour** depends on layout and stray capacitance and is not modelled.
- **The plug's 30 mΩ** is one maker's rating and the largest part of the impedance, as in design 4.
- **The noise and impedance runs leave out the crowbar** (a 27 kΩ divider when idle) and use a stiff source in place of the adapter.
- **The time runs about faults and steps use a fast start:** ideal sources charge the reservoir in 10 ms and then let go.
- Mains leakage and temperature are not simulated.
