# Design 2: simulated test data

**Synthetic data.** LTspice 26.2.1 on the netlists in this folder; no hardware exists. Conditions unless stated: 0.7 A load, 40 mΩ protection board, 44 Ah pack, charger on 01:00-09:00. Every measurement is in [RESULTS.md](RESULTS.md).

## A week of use

![Voltage over a week](plots/week-voltage.png)

| | Voltage at the C19 |
|---|---|
| Lowest and highest in the week | 6.50 V and 6.86 V |
| Just before the charger connects | 6.55 V |
| Two minutes after | 6.74 V |
| End of the charge | 6.86 V |
| An hour after it disconnects | 6.64 V |

## Does the pack keep up?

| Run | Charge on day 7, evening to morning | Verdict |
|---|---|---|
| 40 mΩ board | 75 % to 100 % | full every night |
| 80 mΩ board | 75 % to 100 % | full every night from the second |
| **150 mΩ board** | 53 % to 77 % | **losing ground** |
| 40 mΩ, lowest or highest current limit | 75 % to 100 % | no difference |
| 40 mΩ, six-hour window | 73 % to 98 % | just enough |
| **80 mΩ, six-hour window** | 51 % to 75 % | **losing ground** |
| 40 mΩ, starting nearly empty (3 %) | full by the third night | recovers |

![Charge over a week](plots/week-charge.png)
![One night](plots/charge-current.png)

- Highest charger current 3.8 A; the pack takes at most 6.93 V (3.46 V per cell).
- Peak regulator heat 7.6 W, all three together.
- The week runs use an averaged charger. Against the full three-chip circuit over one night it agrees within 0.3 % in current at 1, 4 and 7 hours (runs `days_averaged`, `days_chips`).

## No charging at all

![Run-down](plots/rundown.png)

| Event, from full at 0.7 A | Time |
|---|---|
| 24 h | 6.51 V at the C19 |
| 48 h | 6.41 V |
| Alarm at 3.2 V per cell | 56.0 h |
| Alarm at 3.0 V per cell | 60.9 h |
| C19 falls below 5.7 V | 61.7 h |

## Connecting and disconnecting the charger

![Relay](plots/relay.png)

The C19 moves smoothly between 6.54 V and 6.73 V, with no gap. The relay opens 12 ms after the timer, and the current through it is then zero.

## Output impedance on battery

| | 1 Hz | 120 Hz | 1 kHz | 20 kHz | 100 kHz |
|---|---|---|---|---|---|
| The supply alone | 0.159 Ω | 0.159 Ω | 0.159 Ω | 0.174 Ω | 0.392 Ω |
| With the C19's assumed 2,000 µF | 0.158 Ω | 0.151 Ω | 0.067 Ω | 0.038 Ω | |

Most of the 0.16 Ω is the lead (74 mΩ), the protection board (40 mΩ) and fuse F3 (31 mΩ). [Design 4](../4-low-impedance/)'s short lead with a capacitor at the plug would help here too.

## Faults while charging

| Fault | C19 highest | C19 lowest | Then | Run |
|---|---|---|---|---|
| One regulator fails short | 6.91 V | 4.41 V for 37 ms | F2 opens, the pack carries on at 6.55 V | regfail_charging |
| Same, with the protection board already open (a double fault) | **7.29 V, above 7.2 V for 21 µs** | 0.9 V | the SCR holds the C19 off | regfail_bms_open |
| Crowbar fires by itself, regulators block as the datasheet says | 6.66 V | 6.55 V | the C19 does not notice | false_trip |
| Same, with LTspice's regulator model, which does not block | 6.57 V | 4.68 V | F2 opens after 49 ms | false_trip_chips |

SCR: peaks at 283 A from the 2,000 µF assumed inside the adapter, then the adapter's 9 A. F2 and the relay carry up to 43 A.

![Regulator failure](plots/regulator-failure.png)

## Limits of this data

- **Fuse times are typical ones.** The model opens F2 at its typical 60 A²s, which gives 37 ms at 43 A. The maker's limits allow 100 ms or more at that current, so the C19's dip and the relay's stress may last that long.
- **The coil's 12 V adapter is ideal.** A real one keeps its output up for a while after the timer cuts it, so the relay may open up to about a second late.
- **Two fault runs use a stand-in for the regulators** (regfail_bms_open, false_trip): constant voltage, current limit, no reverse current. LTspice's own model stalls the solver when the pack is disconnected.
- **The battery is a generic LiFePO4 curve**, not measured LF22K data. Published plateaus (3.29-3.30 V and 3.33 V) agree with it; the steep ends are guesses, so the last hours of the run-down are the least certain.
- **The pack model lets charge pass 100 % slightly** (100.1 %) and has no ageing, temperature or cell mismatch.
- **Noise is not simulated.** The cells' own noise is not in any datasheet found.
- **Isolation by day is not simulated;** it is the relay's contact capacitance and insulation.
- **The protection board is a resistor and a switch.** Its real thresholds and delays are unknown.
