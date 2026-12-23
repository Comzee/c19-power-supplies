# Design 3: linear supply with a supercapacitor bank as its filter

![Schematic](schematic.png)

LTspice sheet: [c19-supercap-psu.asc](c19-supercap-psu.asc). Simulated tests: [DATASHEET.md](DATASHEET.md).

**Explored, not recommended.** It works in simulation and has the lowest noise of the three designs. But design 1 is already below a microvolt, starts in under a second instead of seven minutes, costs less, and holds under 1 J at its output where this one holds 2,000 J.

## Requirements

| Item | Value |
|---|---|
| Load | Ustars Audio C19 (Raspberry Pi CM4 carrier with an OCXO); it regulates its input again with TPS7A4701 and LT1763 parts |
| Voltage at the C19's jack | 5.7-6.3 V per its manual; the board's parts tolerate up to about 7.2 V |
| Load current | about 0.7 A running, over 1 A at start-up, about 0.2 A standby; runs around the clock |
| Connector | 5.5 x 2.1 mm barrel, centre positive |
| Mains | 120 V, 60 Hz |
| Aims | low noise and ripple; low mains leakage (screened transformer); the bank directly on the output |

## Block diagram

```
120 V -> inlet, switch, 2 fuses -> screened toroid 2 x 7 V -> 2 Schottky (centre-tap full wave)
      -> 20,000 uF (RAW, about 9.5 V) -> LT3081 (6.35 V, limit 1.4 A) -> 0.22 ohm
      -> isolate switch -> fuse -> BANK (4 x 400 F in series = 100 F)
      -> fuse -> P-MOSFET, closed only when the bank is 5.85-6.9 V -> 1000 uF -> C19
```

- **The 0.22 Ω resistor and the bank form the filter.** It also separates the regulator from the farads.
- **The MOSFET keeps the C19 off during the 7.5-minute charge** and disconnects it if the bank is too low or too high.
- **The isolate switch (S2)** lifts both charger poles off the bank. The C19 then runs from the bank alone for about 37 s at 0.7 A. It is a test of whether the mains path matters.
- **0 V is isolated from the box.** The C19 takes its ground reference through its HDMI link to the DAC.

## Design values

Calculated; [DATASHEET.md](DATASHEET.md) compares them with the simulation.

| Item | Arithmetic | Result |
|---|---|---|
| Regulator output | 50 µA x 127 kΩ | 6.35 V |
| Current limit | (4.32 k - 0.45 k) x 0.36 A/kΩ | 1.39 A typical; 1.16-1.93 A over the datasheet range |
| Bank | 4 x 400 F, 3.6 mΩ each, in series | 100 F, 14.4 mΩ, 12 V rating |
| Voltage per cell | 6.35 / 4 | 1.59 V (53 % of the 3.0 V rating) |
| Resistance, regulator to bank | 0.22 + 0.031 (fuse F4) + 0.01 (S2) | 0.261 Ω |
| Filter corner | 1 / (2π x 0.261 x 100) | 0.006 Hz |
| Noise and ripple division | 14.4 / (261 + 14.4) | about 1/19 |
| Regulator noise at the bank | 27 µV / 19 | about 1.4 µV RMS, 10 Hz-100 kHz |
| Bank voltage under load | 6.35 - 0.261 x I | 6.17 V at 0.7 A; 6.30 V at 0.2 A |
| Voltage at the C19 | bank minus 0.137 Ω x I (table below) | about 6.08 V running, 6.27 V standby |
| Charge time, empty to 6.10 V | stepped, at 1.39 A | 7.4 min (5.4-10.6 min over the limit's tolerance) |
| Run time on the bank alone | 100 F x (6.17 - 5.85) / 0.7 | about 44 s (simulated: 37 s) |
| Stored energy | 0.5 x 100 x 6.35² | about 2,000 J |
| Short-circuit current of the bank | 6.35 / 0.0144 | about 440 A |
| Regulator heat while charging | (9.46 - 0.36) x 1.39 at the start | 12.6 W at the start, 8.4 W average |
| Regulator heat, worst-case limit of 1.93 A | | 16.7 W; junction about 107 °C with the case at 40 °C |
| Regulator heat, running at 0.7 A | | about 2.5 W |
| Raw supply at 108 V mains, 1.1 A | 8 % sag, 0.16 Ω source assumed | about 8.4 V, against about 7.6 V needed |
| Raw supply, regulator failed short, no load | 120 V / 126 V mains | about 10.7 V / 11.25 V |

**Why four cells, not three:** with the regulator failed short the bank can rise to about 11 V. That is 2.7 V per cell with four cells (inside the rating) and 3.6 V with three (over it). The MOSFET window disconnects the C19 at 6.9 V in that fault.

**Balancing:** one 100 Ω 1 % resistor across each cell, 16 mA at 1.59 V, about 18 times the cell's leakage (0.9 mA, from its datasheet).

**Output window (ICL7665, A grade, 1.3 V reference):**

| Trip | Arithmetic | Level |
|---|---|---|
| On, bank rising | 1.3 x (130 + 455 + 24.9) / 130 | 6.10 V |
| Off, bank falling | 1.3 x 585 / 130 | 5.85 V |
| Off, bank too high | 1.3 x 690 / 130 | 6.90 V |

The 455 kΩ is the 412 k resistor plus the trimmer set to about 43 k. The output rises in about 33 ms when the MOSFET turns on.

**Output impedance at the C19's plug:**

| Element | mΩ |
|---|---|
| Bank | 14.4 |
| 3 A blade fuse F3 | 31 |
| MOSFET Q1 | about 18 |
| Internal wiring | 5 |
| 3 ft of 18 AWG lead, both conductors | 39 |
| Barrel plug, typical | 30 |
| **Total** | **about 137** |

A 5 A blade fuse (17.85 mΩ) would save 13 mΩ; the lead and plug ratings allow it.

## Schematic

```
MAINS
 IEC inlet + 2-pole switch + 2 x 630 mA slow fuses
   -> AS-0507 primaries in parallel (115 V)
   -> toroid SCREEN wire and box -> EARTH stud
 Secondaries in series; the join = RAW 0V
   outer end A -> MBR1045 anode --+
   outer end B -> MBR1045 anode --+-- cathodes = RAW+
 RAW+ to RAW 0V: 2 x 10,000 uF 25 V, and red LED + 1 k

CHARGER
 RAW+ -> F2 (3 A blade) -> U1 IN (pin 6)
 U1 IN  to RAW 0V : 0.1 uF, at the pins
 U1 SET (pin 2) to RAW 0V : 127 k 1 % in parallel with 1 uF film
 U1 ILIM (pin 1) to U1 OUT : 4.32 k 1 %, soldered at the pins
 U1 IMON (pin 3) to RAW 0V : 1 k  (test point: 0.2 V per amp)
 U1 TEMP (pin 5) to U1 OUT ; pin 7 not connected
 U1 OUT (pin 4 and the TAB) to RAW 0V : 1 k (minimum load)
 U1 OUT -> R1 0.22 ohm 5 W -> S2 pole A -> F4 (3 A blade) -> BANK+
 RAW 0V ------------------> S2 pole B -----------------> BANK-
   S2 closed = RUN, open = ISOLATE (test)

BANK
 BANK+ -[C1]-[C2]-[C3]-[C4]- BANK-    4 x 400 F 3.0 V
   100 ohm 1 % across EACH cell

OUTPUT WINDOW   (everything here refers to BANK- ; FUSED+ is the Q1 side of F3)
 BANK+ -> F3 (3 A blade) -> FUSED+
 U2 ICL7665A: pin 4 = BANK-
   pin 8 (V+) from FUSED+ through 1 k, 0.1 uF from pin 8 to BANK-
   Low trip:  FUSED+ -[24.9 k]-+-[412 k + 100 k trimmer]- pin 3 -[130 k]- BANK-
              pin 2 (HYST1) to the point marked +
   High trip: FUSED+ -[560 k]- pin 6 -[130 k]- BANK-
   pin 5 (HYST2) -> 10 k -> Q1 gate
   pin 1 (OUT1) -> S3 pole B (closed in RUN) -> 220 k -> Q1 gate
   pin 7 not connected
 Q1 SUP53P06: source to FUSED+
   gate to source 1 M ; gate to drain 0.1 uF film ; drain = OUT+
 OUT+ to BANK-: 1000 uF 16 V, 0.1 uF, and green LED + 2.2 k
 S3 DISCHARGE: pole A puts 10 ohm 10 W from FUSED+ to BANK-
               pole B opens the OUT1 line, so the C19 is off

OUT+   -> Belden 8760 -> plug CENTRE
BANK-  -> Belden 8760 -> plug SLEEVE ; cable shield to the box at this end only
```

- **U1 (LT3081, TO-220-7) pins 1 to 7:** ILIM, SET, IMON, OUT, TEMP, IN, NC. The tab is the output, so it needs the insulating kit.
- **How the window works:** below the low trip, OUT1 is off and the 1 M resistor holds Q1 off. Above it, OUT1 pulls the gate down through 220 k. Above the high trip, HYST2 connects the gate to the bank voltage through 10 k and overrides OUT1. The 10 k also protects the pin: a shorted output drags the gate several volts below BANK-.
- **Why the LT3081:** a resistor-set current limit, survives an indefinite output short, thermal shutdown, stable with any output capacitance, and it tolerates its output held above its input, so no protection diode is fitted for mains-off with a charged bank.

## Parts list

Prices are USD on 2026-12-22/23. † marks a price read from a search excerpt, not the product page.

| Ref | Part | Qty | Unit | Total | Source |
|---|---|---|---|---|---|
| T1 | Antek AS-0507 toroid, 50 VA, 2 x 7 V 3.5 A, static screen | 1 | $20.00 | $20.00 | [Antek](https://www.antekinc.com/as-0507-50av-7v-x2-power-transformer/) |
| D1, D2 | MBR1045 Schottky, 45 V 10 A | 2 | $2.43 | $4.86 | [DigiKey](https://www.digikey.com/en/products/detail/smc-diode-solutions/MBR1045/6022109) |
| - | Nichicon LGU1E103MELA, 10,000 µF 25 V (raw reservoir) | 2 | $5.00 | $10.00 | [DigiKey](https://www.digikey.com/en/products/detail/nichicon/LGU1E103MELA/2540599) |
| U1 | LT3081ET7#PBF regulator | 1 | $10.02 | $10.02 | [DigiKey](https://www.digikey.com/en/products/detail/analog-devices-inc/LT3081ET7-PBF/4156528), [datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3081fc.pdf) |
| R1 | Yageo PNP5WVJR-73-0R22, 0.22 Ω 5 W | 1 | $1.27 † | $1.27 | [DigiKey](https://www.digikey.com/en/products/detail/yageo/PNP5WVJR-73-0R22/2168484) |
| C1-C4 | Tecate TPLH-3R0/400SS35X66, 400 F 3.0 V, 35 x 66 mm | 4 | $13.97 | $55.88 | [DigiKey](https://www.digikey.com/en/products/detail/tecate-group/TPLH-3R0-400SS35X66/9930286), [Tecate](https://www.tecategroup.com/products/ultracapacitors/snap-in/tplh-3v-snap-in/) |
| U2 | Analog Devices ICL7665ACPA+ voltage detector, DIP-8 (the Renesas ICL7665SACPAZ is obsolete) | 1 | $10.18 | $10.18 | Newark; [Renesas datasheet](https://www.renesas.com/en/document/dst/icl7665s-datasheet) |
| Q1 | Vishay SUP53P06-20-E3 P-channel MOSFET | 1 | $5.39 | $5.39 | [DigiKey](https://www.digikey.com/en/products/detail/vishay-siliconix/SUP53P06-20-E3/2623103), [datasheet](https://www.vishay.com/docs/68633/sup53p06-20.pdf) |
| S2, S3 | E-Switch 100DP1T1B1M1QEH, DPDT 5 A toggle | 2 | $4.55 † | $9.10 | [DigiKey](https://www.digikey.com/en/products/detail/e-switch/100DP1T1B1M1QEH/378867) |
| F2-F4 | Littelfuse FHAC0001ZXJG blade fuse holder, 16 AWG | 3 | $6.83 † | $20.49 | [DigiKey](https://www.digikey.com/en/products/detail/littelfuse-commercial-vehicle-products/FHAC0001ZXJG/2518650) |
| F2-F4 | Littelfuse 0287003.PXCN, 3 A ATOF blade fuse (3 spare) | 6 | $0.44 † | $2.64 | [DigiKey](https://www.digikey.com/en/products/detail/littelfuse-inc/0287003-PXCN/3102553) |
| - | TE SQMW10S10RJ, 10 Ω 10 W (discharge) | 1 | $1.79 † | $1.79 | [DigiKey](https://www.digikey.com/en/products/detail/te-connectivity-passive-product/SQMW10S10RJ/2365701) |
| - | Bourns 3296W-1-104LF, 100 k trimmer | 1 | $2.47 † | $2.47 | [DigiKey](https://www.digikey.com/en/products/detail/bourns-inc/3296W-1-104LF/1088046) |
| - | WIMA MKS2D041001K00KSSD, 1 µF 100 V film (SET) | 1 | $0.90 † | $0.90 | [DigiKey](https://www.digikey.com/en/products/detail/wima/MKS2D041001K00KSSD/19120053) |
| - | WIMA MKS2 0.1 µF 63 V, 5-pack (4 used) | 1 | $3.20 † | $3.20 | [Small Bear](https://smallbear-electronics.mybigcommerce.com/5-pack-wima-mks2-1uf-63v-5-metallized-polyester-capacitors-100nf/) |
| - | Panasonic EEU-FR1C102, 1000 µF 16 V (output) | 1 | $0.98 † | $0.98 | [DigiKey](https://www.digikey.com/en/products/detail/panasonic-industry/EEU-FR1C102/2433532) |
| - | Yageo MFR-25 1 % resistors: 127 k, 4.32 k, 130 k x2, 412 k, 24.9 k, 560 k, 1 M, 220 k, 10 k, 2.2 k, 1 k x3, 100 Ω x4 | 18 | $0.10 † | $1.80 | [DigiKey](https://www.digikey.com/en/products/detail/yageo/MFR-25FBF52-127K/13494) |
| - | Qualtek 764-00/002 IEC inlet, switch, 2-pole fuse drawer | 1 | $11.04 † | $11.04 | [DigiKey](https://www.digikey.com/en/products/detail/qualtek/764-00-002/417921) |
| F1 | Littelfuse 0218.630MXP, 630 mA slow-blow, 5 x 20 mm (2 + spare) | 3 | $1.56 † | $4.68 | [DigiKey](https://www.digikey.com/en/products/detail/littelfuse-inc/0218-630MXP/777594) |
| - | Boyd 4880G TO-220 insulating kit | 1 | $1.30 † | $1.30 | [DigiKey](https://www.digikey.com/en/products/detail/boyd-laconia-llc/4880G/1625654) |
| - | Twin Industries 8000-45 prototype board (main board, cell board) | 2 | $9.99 † | $19.98 | [DigiKey](https://www.digikey.com/en/products/detail/twin-industries/8000-45/480489) |
| - | Keystone 24342 M3 x 10 mm standoff | 8 | $0.64 † | $5.12 | [DigiKey](https://www.digikey.com/en/products/detail/keystone-electronics/24342/1532143) |
| - | Hammond 1550J die-cast box, about 267 x 167 mm opening, 61.6 mm inside height | 1 | $41.51 † | $41.51 | [Newark](https://www.newark.com/hammond/1550j/box-diecast-66-6x175x275mm/dp/05T6378), [drawing](https://www.hammfg.com/files/parts/pdf/1550J.pdf) |
| - | Belden 8760, 18 AWG shielded pair, 4 ft | 4 | $3.92 † | $15.68 | [DigiKey](https://www.digikey.com/en/products/base-product/belden-inc/135/8760/492051) |
| - | Bud PG7 cable gland + Same Sky PP3-002A plug, 5.5 x 2.1 mm | 1 + 1 | $2.55 | $2.55 | [plug](https://www.digikey.com/en/products/detail/same-sky-formerly-cui-devices/PP3-002A/992136) |
| | **Listed parts** | | | **$262.83** | |
| - | Mains cord, 18 AWG 300 V wire, ring and spade terminals, star washers, M3/M4 screws, heat-shrink, red LED | | | about $18 | any supplier |
| - | 14 AWG copper for cell links, DIP-8 socket, green LED, cell straps, insulating cover sheet | | | about $8 | any supplier |
| - | Shipping, four suppliers | | | about $45 | |
| | **All-in** | | | **about $334** | |

- **Cell substitute:** Eaton XTH3566-3R0407-R, 400 F, 3.5 mΩ, two pins 10 mm apart, $15.19 ([DigiKey](https://www.digikey.com/en/products/detail/eaton-electronics-division/XTH3566-3R0407-R/29242400)). It is easier to wire than the four-pin Tecate.
- **Blade fuses, not glass:** the ATOF is rated to interrupt 1,000 A at 32 V DC; the 5 x 20 mm glass type is rated 35 A.
- **Box layout:** inlet and toroid (92 mm across, 41 mm high) at one end; the four cells lying side by side (140 x 70 mm) and the switches at the other. Standing cells do not fit the height.
- **For the load test:** a 6.2 Ω 10 W resistor (not in the list).

## Assembly order

**Mains side**

1. Drill the box: inlet, toroid bolt, regulator, standoffs, gland, the two toggles, and one dedicated earth stud beside the inlet.
2. Fit the inlet and earth stud. Scrape to bare metal; use a ring terminal, star washer and locking nut.
3. Wire line and neutral through both fuses and the switch to the primaries, in parallel for 115 V, following the Antek label. Tie the toroid's screen wire to the earth stud.
4. Bolt down the toroid with its pads. The bolt must not touch metal at both ends, or it forms a shorted turn.
5. Join the secondaries in series. Check about 14-15 V AC across the outer ends; near 0 V means one winding is reversed.
6. On the main board: outer ends to the two diode anodes; cathodes together to capacitor plus; the join to capacitor minus (RAW 0V). Fit the red LED and 1 k across the capacitors.

**Charger and bank**

7. Mount U1 on the box wall with the insulating kit. Confirm with a meter that the tab is isolated from the box.
8. Build the charger as far as R1. Solder the 4.32 k directly at U1's pins; the datasheet asks for under 1 mV of drop there.
9. Test the charger alone (first power-up, steps 1-3) before any cell is connected.
10. Build the bank on the second board. Check every cell reads near 0 V first. Identify positive and negative on each cell from its marking and datasheet. Link the cells with 14 AWG copper and fit the four 100 Ω resistors.
11. Fit both blade fuse holders within about an inch of BANK+. Leave the fuses out.
12. Lay the cells down and strap them. Keep metal straps off the terminals, leave the vents clear, and cover every bank terminal with insulating sheet.
13. Build the output window on the main board, with U2 in a socket. Wire S2 and S3.
14. Fit the output lead: OUT+ to the plug's centre, shield to the box at the supply end only.

## First power-up

The C19 stays unplugged until step 9.

**Mains checks, unplugged:** under 1 Ω from the plug's earth pin to the box and to the lid; no continuity from line or neutral to the box or to 0 V. Start through a series incandescent lamp or a variac, lid on.

1. **Charger alone, S2 open:** U1 output reads 6.35 V (accept 6.2-6.5 V).
2. **Current limit:** switch off, put a meter's 10 A range from the bank side of R1 to RAW 0V, switch on briefly. Expect 1.2-1.9 A; IMON reads 0.2 V per amp.
3. Switch off. Confirm the raw capacitors have discharged.
4. **Connect the bank:** S3 to RUN, fit F3 and F4, close S2, switch on. The bank should rise about 14 mV per second. **To abort at any time: switch off, open S2, S3 to DISCHARGE.** That works only with F3 fitted and whole.
5. **At about 2 V, check every cell and test DISCHARGE once.** They should be within roughly 20 % of each other. Stop if any cell is reversed or stays near zero.
6. **At full charge** (allow 15 minutes): bank about 6.35 V, each cell 1.4-1.8 V. No cell may pass 3.0 V. The green LED must have come on as the bank passed 6.10 V.
7. **Output window:** S3 to DISCHARGE must turn the green LED off at once. If the turn-on level in step 6 was off, let the bank fall below 5.8 V, turn the trimmer and charge again.
8. **Load test:** S3 back to RUN. Check centre positive and 6.2-6.4 V with no load. Load with 6.2 Ω 10 W (about 1 A) for 15 minutes; expect about 6.0 V at the plug. Then open S2 and confirm the output cuts off near 5.85 V at the bank.
9. **Switch off, discharge, connect the C19, switch on.** It powers up after about 7 minutes. Measure at the plug under load: it must stay between 5.7 and 6.3 V.

## Safety

- **The bank can deliver about 440 A into a short and stays charged for days.** The balance resistors alone take about 20 hours to bring it to 1 V.
- **Discharge before working inside:** S3 to DISCHARGE puts 10 Ω across the bank, about 42 minutes to 0.5 V. Leave it on while working, and measure before touching; the voltage creeps back. **A blown F3 disables it:** the bank then stays charged, with only the balance resistors draining it.
- **Never exceed 3.0 V on any cell or 12 V on the string, and never connect the bank backwards.**
- **Every wire leaving BANK+ has its own blade fuse at the bank.** The detector and the discharge resistor are fed from behind F3 for that reason.
- Remove rings and watches near a charged bank.
- Mains: earthed metal box; fuse and switch ahead of the transformer; sleeve every mains terminal; keep mains wiring at least 8 mm from the low-voltage side and tie it down.
- If the green output light goes out unexpectedly, switch off at once: it may be the 6.9 V trip after a regulator failure.

## Points for the reviewer

1. **After switch-off, the charger can load the bank.** LTspice's LT3081 model draws about 76 mA back from the bank; the datasheet says under 1 mA. Measure it, or open S2 when the supply is off.
2. **The regulator failing short overcharges the bank** to 10.7 V (11.2 V at 126 V mains) and leaves it there. No cell passes its 3.0 V rating, but nothing shuts the charger off. Design 1's crowbar would fit here too.
3. **In that fault the output switches off once, at about 6.9 V, about 20 s after the failure.** The detector is modelled as an ideal comparator, so the real behaviour needs a bench check.
4. **Tecate cell:** four pins, two of them blank. The datasheet does not say whether the blank ones are isolated: leave them on separate pads. The stripe on the sleeve marks negative.
5. **Balancing** is 18 times the cells' leakage. Eaton's guide suggests 50 times, which would be 33 Ω per cell.
6. **Q1's on-resistance** near 6 V of gate drive is interpolated between two datasheet points.
7. **The C19's input capacitance** is a guess (2,000 µF), and it sets the 1.4 A turn-on peak.
8. **The ICL7665ACPA+ was not compared line by line** with the Renesas part this design was drawn around.
