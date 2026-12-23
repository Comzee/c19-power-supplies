# Design 3: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 120 V 60 Hz, 0.7 A, Antek AS-0507, 3 ft lead included. Every measurement is in [RESULTS.md](RESULTS.md).

## Charging from empty, 1.1 A load waiting

![Charge](plots/charge.png)

| | Typical limit | Lowest limit | Highest limit |
|---|---|---|---|
| Current limit seen (calculated) | 1.394 A (1.39) | 1.160 A (1.16) | 1.930 A (1.93) |
| C19 powered after | 441 s | 530 s | 322 s |
| Calculated charge time | 7.4 min | 10.6 min with cells 20 % over nominal | 5.4 min |
| Peak regulator heat | 12.9 W (12.6) | 10.9 W | 17.0 W (16.7) |
| Half-winding current, RMS (rating 3.5 A) | 1.94 A | 1.66 A | 2.54 A |
| Highest cell voltage | 1.52 V | 1.52 V | 1.52 V |

The output switches on once, at 6.08 V on the bank, rises in 33 ms (10-90 %) and does not chatter. The current in the lead peaks at 1.40 A, load included.

## Output at the C19's plug

| Condition | Simulated | Calculated | Run |
|---|---|---|---|
| 0.2 A | 6.267 V | 6.27 V | levels |
| 0.7 A | 6.073 V | 6.08 V | levels |
| 1.1 A | 5.918 V | 5.91 V | levels |
| 108 V mains, 1.1 A | 5.928 V, 2.01 V of regulator headroom | | lowmains |

## Noise, ripple and impedance

| | Result | Calculated | Run |
|---|---|---|---|
| Regulator noise, 10 Hz-100 kHz | 26.8 µV | 27 µV | noise_reg |
| Noise at the bank | 1.19 µV | 1.4 µV | noise_bank |
| **Noise at the C19** | **0.19 µV** (0.13 µV, 20 Hz-20 kHz) | | noise_c19 |
| Division by the bank at 120 Hz | 19.4 times | 19 | xfer |
| 120 Hz ripple at the C19, peak | 0.013 µV | about 0.15 µV with the regulator's datasheet 90 dB | ripple |
| **Impedance of the supply alone** at 1 / 100 / 1 k / 20 k / 100 kHz | 0.140 / 0.140 / 0.129 / 0.117 / 0.370 Ω | 0.137 Ω at low frequency | zout_alone |
| Impedance at the C19 (its assumed 2,000 µF helping) at 1 / 100 / 1 k / 20 kHz | 0.139 / 0.135 / 0.060 / 0.033 Ω | | zout |

## Running on the bank, and faults

| Test | Result | Run |
|---|---|---|
| S2 opened, 0.7 A | output off after 37 s, at 5.907 V on the bank; does not come back on | isolate |
| Mains off, S2 closed | output off after 34 s; the regulator model draws 76-82 mA back from the bank | mainsoff |
| Regulator fails short, 120 V | C19 peaks at 6.84 V and is off after 22 s; bank settles at 10.65 V, highest cell 2.74 V | regfail_120 |
| Regulator fails short, 126 V | C19 peaks at 6.84 V and is off after 18 s; bank 11.19 V, highest cell 2.88 V | regfail_126 |

The cells were given unequal capacitance in the fault runs. Their rating is 3.0 V.

![Regulator failure](plots/regulator-failure.png)

## Limits of this data

- **Ripple is optimistic.** The LT3081 model rejects 120 Hz ripple better than the datasheet's typical 90 dB.
- **Noise uses a stand-in** for the regulator: white noise at the datasheet's typical level. Real 1/f noise and pickup are not included.
- **Fuses F2 and F4 are plain resistors here** and never open. In the 120 V regulator-short run they carry about 4 A at first and more than their 3 A rating for over a minute. They may open in that time, so the final bank voltage is a worst case.
- The bank is an ideal 100 F with one resistance. Real cells respond more slowly and drift upward after a discharge.
- The voltage detector is an ideal comparator with the datasheet's thresholds.
- Mains leakage and temperature are not simulated.
