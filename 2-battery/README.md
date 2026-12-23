# Design 2: battery supply, recharged on a clock

![Schematic](schematic.png)

LTspice sheet: [c19-battery-psu.asc](c19-battery-psu.asc). Simulated tests: [DATASHEET.md](DATASHEET.md).

```
Outlet timer, 01:00-09:00
  |- 9 V 6 A adapter -> 3 x LT3081 in parallel (6.96 V, 4.2 A limit) -> F2 7.5 A -> relay K1 pole A -> P+
  |                     charger negative -------------------------------------------> K1 pole B -> P-
  '- 12 V adapter ----> K1 coil

4 x LF22K (2S2P, 44 Ah) -> F1 10 A -> P+ ;  cell negative -> protection board -> P-
P+ -> F3 3 A -> power switch -> lead -> C19 ;  P- -> lead
```

## How it behaves

- **The pack always feeds the C19.** The relay adds and removes the charger; the load never switches over.
- **By day both relay contacts are open.** Nothing joins the C19 to the mains except the contacts' few picofarads.
- **At night** the charger feeds the C19 and refills the pack. 0.7 A for 16 hours uses 11 Ah, a quarter of the pack.
- **The clock ends the charge.** 6.96 V is 3.48 V per cell, below EVE's 3.70 V limit, so the pack settles there without a charge-termination circuit.
- **A missed night is harmless.** From full, the pack runs the C19 for about 61 hours.

## Three things simulation changed

1. **The relay coil needs its own small adapter.** Fed from the charger's input, it stayed closed after the timer switched off: in LTspice the pack fed back through the regulators and held it in. The datasheet says real parts leak under 1 mA, but isolation should not depend on that.
2. **The window is eight hours, not six.** Six hours is only enough if the protection board is good.
3. **The protection board's resistance decides whether the design works.** At 40 or 80 mΩ the pack fills every night. At 150 mΩ it never fills, and its charge drifts down through the week. Cheap boards promise only "under 300 mΩ".

## Values

| Item | Arithmetic | Result |
|---|---|---|
| Charge voltage | 3 x 50 µA x 46.4 kΩ | 6.96 V (up to about 7.14 V over temperature with a 0.1 % resistor) |
| Current limit, each regulator | (4.32 k - 0.45 k) x 0.36 A/kΩ | 1.39 A; 4.2 A together |
| Crowbar trip | 2.495 x (1 + 19.1 / 10) + 2 µA x 19.1 k | 7.30 V (7.21-7.38 V with 0.5 % and 0.1 % parts, before temperature drift) |
| Headroom, adapter at its 8.55 V minimum | simulated | 1.53 V (the LT3081 needs up to 1.5 V) |

- The trip sits above the charger's highest output and below EVE's 7.40 V pack limit. **That needs 0.1 % resistors for the 46.4 k, 19.1 k and 10 k.**
- **The crowbar shorts the regulators' input.** On the output, three healthy regulators would push 4.2 A into the SCR all night, about 33 W, without tripping the adapter. On the input, the adapter sees a short and shuts itself down.
- **There is no diode from output to input** (design 1 has one): it would let the pack discharge into the SCR.

## Wiring

```
CHARGER   adapter + = ADP, adapter - = charger 0 V (NOT the pack's negative)
          each LT3081: IN (6) to ADP ; TEMP (5) to OUT ; ILIM (1) -> 4.32 k -> its own OUT ; IMON (3) -> 1 k -> 0 V
                       OUT (4, TAB) -> 10 mohm -> CHG
          the three SET pins (2) joined -> 46.4 k 0.1 % and 1 uF film to 0 V
          ADP to 0 V: 10 uF ; CHG to 0 V: 10 uF, 470 ohm
CROWBAR   CHG -> 19.1 k 0.1 % -> TL431 REF -> 10 k 0.1 % -> 0 V ; 10 nF REF to 0 V ; TL431 anode 0 V
          TL431 cathode -> 680 ohm -> 2N3906 base ; 1 k base to emitter ; emitter to ADP
          collector -> 100 ohm -> SCR gate ; 1 k gate to 0 V ; SCR anode ADP, cathode 0 V
RELAY     CHG -> F2 -> K1 pole A (normally open) -> P+ ; charger 0 V -> K1 pole B (normally open) -> P-
          coil on the 12 V adapter, 1N4007 across it, cathode to +
PACK      two pairs in parallel, the pairs in series ; F1 at the top cell's + terminal, then P+
          protection board: B- to the bottom cell, B+ after F1, middle tap through its own 1 A inline fuse
          its P- is the pack's output negative
          voltage alarm, set to 3.2 V per cell: top lead after F1, middle lead after the 1 A fuse
OUTPUT    P+ -> F3 -> switch -> plug centre ; P- -> plug sleeve
```

**Insulate every LT3081 tab.** The tab is OUT; on a bare shared heatsink the ballast resistors would be shorted together.

**Set the alarm to 3.2 V per cell, not 3.0 V.** Simulated, 3.2 V gives about 6 hours' warning before the C19 drops below 5.7 V, and 3.0 V gives 50 minutes.

## Parts

Prices are US dollars for one, December 2026; † search excerpt, "est." estimated.

| Ref | Part | Qty | Total |
|---|---|---|---|
| BT1 | EVE LF22K 3.2 V 22 Ah (four-pack) | 4 | 99.75 |
| - | 2S LiFePO4 protection board, 3.65 V / 2.0-2.5 V per cell; **measure it, reject over 80 mΩ** | 1 | 8.33 |
| - | Mean Well GST60A09-P1J, 9 V 6 A | 1 | 19.40 |
| - | 12 V adapter for the coil, any isolated type, 100 mA or more | 1 | 8.00 est. |
| K1 | TE RT424012, two-pole 8 A, 12 V coil | 1 | 6.43 est. |
| - | Outlet timer with battery backup, and a two-way outlet tap | 1 + 1 | 18.99 † |
| U1, U3, U4 | LT3081ET7#PBF | 3 | 28.86 |
| - | 10 mΩ 3 W 1 %, Ohmite 13FR010E | 3 | 16.92 |
| SCR1 | Littelfuse SV6025L2Q, or 2N6507G (live tab) | 1 | 5.15 |
| U2, Q2 | TL431B 0.5 %, 2N3906 | 1 + 1 | 0.76 |
| F1-F3 | ATOF blade 10 A, 7.5 A and 3 A, with holders | 3 + 3 | 21.93 |
| F4 | 1 A inline fuse for the middle cell tap | 1 | 3.78 |
| - | Capacitors, 1 % and 0.1 % resistors | | 8.00 est. |
| - | Heatsink, 4 in of 5.375 in extrusion, and three Sil-Pad 900S | 1 | 22.82 est. |
| - | Cell voltage alarm, 2.7-3.8 V per cell | 1 | 6.00 † |
| - | Hammond 1458VG4B vented box | 1 | 66.30 |
| - | Belden 8760 lead 4 ft, plug, gland, power switch, two input jacks | | 27.78 † |
| - | Prototype board, busbars, wire, insulation, hardware | | 29.99 est. |
| | **Total before shipping** | | **about 399** |

## Build and first power-up

1. **Ask the cell seller which terminals are fitted and their torque before ordering.** EVE's drawing shows flat pads, no thread, and forbids soldering to the cell.
2. Charge all four cells in parallel to 3.60 V from a bench supply, once, so the pack starts balanced. Then build 2S2P with the terminals covered; work with one pole exposed at a time. Fit F1 and the 1 A tap fuse now.
3. **Measure the protection board:** at 2 A, the voltage from B- to P- divided by the current. Over 80 mΩ, do not use it.
4. Build the charger with the SCR out. Expect 6.96 V (accept 6.88-7.05 V).
5. Test the crowbar sensing by feeding the 19.1 k from a bench supply: the 2N3906 turns on between 7.2 and 7.4 V. Then fit the SCR.
6. Short the charger output for a few seconds through an ammeter: 3.5-4.8 A.
7. With the relay open, meter from either charger lead to P+ and P-: open circuit. **Repeat this monthly**, because a welded contact gives no other sign.
8. Fit F2 and F3. Run one night with a 10 Ω 10 W resistor as the load. Then connect the C19.
9. Check each cell monthly at the end of a charge. Rebalance if they differ by more than 50 mV.

## Safety

- **The pack can deliver hundreds of amps.** F1 goes at the top cell's terminal and the 1 A fuse at the middle tap, so no positive wire leaves the pack unfused. Remove rings and watches. Insulate every busbar.
- **Do not charge below 0 °C**, and do not enclose the cells with the heatsink's hot air.
- The protection board is the second line of defence, not the charger. Its cut-off at 2.0-2.5 V per cell protects cells; the C19 will have failed long before.
- **After any blown F2, replace the relay too.** It carries about 43 A in that fault, for 37 ms with a typical fuse and possibly 100 ms or more, and is rated to make 15 A.

## Points for the reviewer

1. **A charger regulator failing short dips the C19 to 4.4 V** until F2 opens: 37 ms with a typical fuse, possibly 100 ms or more. It will probably reboot. Is a faster fuse or a series ideal diode worth it?
2. **The adapter hiccups on overload; the model holds 9 A instead.** Between retries the SCR may let go, so the trip does not latch. After F2 opens, only the charger side keeps cycling.
3. **The voltage at the C19 is above its manual's 6.3 V** nearly all the time: only a pack under about 15 % charge falls below it.
4. **The protection board is an unknown part.** Its resistance, thresholds and balancing are not documented.
5. **Double fault:** if the protection board has already opened and a regulator then shorts, the C19 sees about 7.3 V for some 20 µs, just over our 7.2 V judgement.
6. **Current sharing** between the regulators relies on 10 mΩ resistors and joined SET pins, as the datasheet describes. The separate ILIM resistors are our choice.
