# Part figures and where they come from

Checked 2026-12-23. Prices are US dollars for one piece, before tax and shipping.

**[D]** datasheet or maker's sheet, read directly. **[P]** shop or price listing, read directly. **[S]** search-result excerpt only. **[C]** our calculation or suggestion. "FC" is a Findchips listing.

## LT3081 (T7, TO-220-7)

Source: [LT3081 datasheet, 3081fc](https://www.analog.com/media/en/technical-documentation/data-sheets/3081fc.pdf), read from the [archived copy](https://web.archive.org/web/2018/https://www.analog.com/media/en/technical-documentation/data-sheets/3081fc.pdf). All [D] unless marked.

| Pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Tab |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Name | ILIM | SET | IMON | OUT | TEMP | IN | NC | OUT |

| Item | Value | Conditions | Page |
| --- | --- | --- | --- |
| IN to OUT, absolute maximum | +/-40 V | relative to OUT | 2 |
| SET, absolute maximum | +/-25 mA, +/-10 V to OUT | | 2 |
| ILIM / IMON and TEMP, absolute maximum | +/-0.2 V / +1 V, -40 V | relative to OUT | 2 |
| Output short circuit | indefinite | | 2 |
| Junction limit | 125 degC (E, I grades) | the ET7 part is E grade | 2 |
| SET current | 49.5 / 50 / 50.5 uA | 2 V in, 5 mA, 25 degC | 3 |
| SET current, full range | 48.75 / 50 / 51.25 uA | 2-36 V, 5 mA-1.5 A, over temperature | 3 |
| Offset, OUT to SET | +/-1.5 mV; +/-3.5 mV over temperature | 2 V in, 5 mA | 3 |
| Load regulation of offset, T7 | -1.5 typ, -4 mV max | 5 mA to 1.5 A | 3 |
| Minimum load | 1.1 mA typ, 5 mA max | 2-36 V | 3 |
| Dropout | 1.23 V typ, 1.5 V max | 1.5 A | 3 |
| Internal current limit | 1.5 A min, 2 A typ | 5 V in, OUT at -0.1 V | 3 |
| Current-limit ratio | 300 / 360 / 500 mA per kohm | | 3 |
| Error amplifier noise | 27 uV RMS | 10 Hz-100 kHz, 1.5 A, COUT 10 uF, CSET 0.1 uF | 4 |
| Reference noise | 5.7 nA RMS | 10 Hz-100 kHz | 4 |
| Ripple rejection, 120 Hz | 75 dB min, 90 typ | 0.1 A, 3 V headroom, CSET 0.1 uF, COUT 10 uF | 4 |
| Ripple rejection, 10 kHz / 1 MHz | 75 / 20 dB typ | same | 4 |
| Junction to case, T7 | 3 degC/W | junction to ambient 40 degC/W | 2, 20 |
| Thermal shutdown | 165 degC typ, 5 degC hysteresis | | 21 |

- **Current-limit resistor:** RILIM = ILIMIT / (360 mA per kohm) + 450 ohm. "Tolerance over temperature is +/-15%" (page 13). So 5.11 k gives 1.68 A typical, 1.43-1.93 A at +/-15 %, and 1.40-2.33 A using the table's ratio limits [C]. For 1.4 A use 4.32 k or 4.42 k [C].
- **Limit against voltage:** a minimum is given at one point only (1.5 A, above). The typical TO-220 curve reads about 1.85 A up to 5 V, 1.7 A at 12 V, 1.3 A at 18 V and 0.4 A above 28 V (page 6, read from the chart).
- **Ripple rejection against headroom:** at 100 mA the low-frequency figure is about 90 dB with 5 V, 80 dB with 2 V and 70 dB with 1.5 V (page 8, chart). At 1.5 A and 2 V headroom it falls to about 50 dB at 10 kHz. The worst point is about 10-17 dB near 300-500 kHz.
- **Reverse current, exact wording (page 22):** "The LT3081's IN pin withstands +/-40V voltages with respect to the OUT and SET pins. Reverse current flow, if OUT is greater than IN, is less than 1mA (typically under 100uA), protecting the LT3081 and sensitive loads." It says nothing separately about IN open or grounded. A grounded IN is within that statement; an open IN is not addressed.
- **Extra drain with IN off [C]:** page 4 says 400 ohm resistors and diodes clamp SET to OUT. With the pack on OUT and the shared 46.4 k to ground, expect about 0.13 mA more.
- **SCR shorting OUT:** SET sits at most 7 V above OUT, and the clamp passes about 16 mA, inside the 10 V and 25 mA limits [C].
- **Paralleling (page 17):** "Tie the individual SET pins together and tie the individual IN pins together." Join the outputs through 10 mohm each, which gives "better than 80% equalized sharing" at full current.
- **ILIM when paralleled:** the text gives no rule. Page 22 shows two devices with ILIM pins joined and one 3.01 k to one OUT. Pages 10 and 13 say to connect the resistor directly at that device's OUT pins and keep stray drops below 1 mV. One resistor per device, to its own OUT pin ahead of the ballast, follows that advice [C].
- **Unused pins:** IMON to OUT, TEMP to OUT, ILIM open (page 10).
- **Price:** $9.62, 116 in stock at Newark [P, [FC](https://www.findchips.com/search/LT3081ET7%23PBF)]; DigiKey $9.42, 978 in stock [S].

## ICL7665S voltage detector

Source: [Renesas FN3182 rev 10](https://www.renesas.com/us/en/document/dst/icl7665s-datasheet), pages 1-7 [D].

| Pin | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Name | OUT1 | HYST1 | SET1 | GND | HYST2 | SET2 | OUT2 | V+ |

- **Threshold:** A grade 1.275 / 1.300 / 1.325 V; standard grade 1.20 / 1.30 / 1.40 V (5 V supply, 25 degC). Drift 100 ppm/degC typical for the A grade.
- **Supply:** 1.8-16 V operating (A grade, 0-70 degC); 18 V absolute maximum. Current 10 uA maximum.
- **Outputs:** open-drain N-channel, 25 mA absolute maximum sink; guaranteed 0.3 V maximum at 2 mA with a 5 V supply.
- **Hysteresis pins:** yes, both source from V+ (open-drain P-channel). HYST2 is much weaker: up to 1.0 V drop at 0.5 mA with 5 V, against 0.15 V for HYST1.
- **Logic:** SET1 above 1.3 V turns OUT1 **on** (low). SET2 above 1.3 V turns OUT2 **off**. Both HYST pins are on above threshold.
- **Latch-up:** no pin may go more than 0.3 V beyond V+ or GND. If a SET or OUT pin can be live before V+, limit its current to 0.5 mA.
- **Status:** ICL7665SACPAZ is marked Obsolete on [Renesas' part page](https://www.renesas.com/en/products/icl7665s/part-details/icl7665sacpaz) [P]. Newark still lists 761 at $3.79 [P, [FC](https://www.findchips.com/search/ICL7665SACPAZ)].
- **Replacement:** Analog Devices ICL7665ACPA+, DIP-8, listed as in production [S, [Analog Devices](https://www.analog.com/en/products/ICL7665.html)]; $10.18, 78 at Newark [P, [FC](https://www.findchips.com/search/ICL7665ACPA%2B)]. I did not compare its datasheet line by line.

## Tecate TPLH-3R0/400SS35X66

Source: [Tecate datasheet page](https://ds.tecategroup.com/data_sheet.php?i=TPLH-3R0%2F400SS35X66), dated 2026-04-29 [D]. It was reachable this time.

- **Terminals: four.** One positive, one negative directly opposite on a 22.9 mm circle, and **two blank terminals** beside the positive. The [drawing](https://ds.tecategroup.com/images/datasheet/drawings/PS/TPLH_Snap-in_3V_350-600.png) marks the negative terminal by the sleeve stripe.
- The sheet does not say whether the blank pins are isolated. Leave them unconnected on their own pads [C].
- **ESR:** 3.6 mohm DC, 2.9 mohm AC (1 kHz). **Leakage:** 900 uA after 72 h at 25 degC.
- 3.0 V rated to 65 degC (2.5 V to 85 degC), 3.2 V surge, 400 F guaranteed minimum, 35 x 66 mm, 80 g.
- **Price:** $13.97, 2,457 in stock, active [P, [DigiKey](https://www.digikey.com/en/products/detail/tecate-group/TPLH-3R0-400SS35X66/9930286)].

## SUP53P06-20 P-channel MOSFET

Source: [Vishay 68633 rev C](https://www.vishay.com/docs/68633/sup53p06-20.pdf), pages 1-2 [D].

- **Pins:** gate, drain, source, left to right from the front. The pinout drawing does not label the tab; TO-220AB convention makes it drain.
- **On-resistance:** 16.0 typ / 19.5 mohm max at -10 V, 30 A; 20.0 typ / 25.0 mohm max at -4.5 V, 20 A.
- **Gate limit:** +/-20 V. Threshold -1 to -3 V at 250 uA. Drain -60 V, -53 A (case at 25 degC).
- **Status:** active [S]. $3.45, 1,049 at Newark [P, [FC](https://www.findchips.com/search/SUP53P06-20-E3)].

## SCR: Littelfuse SV6025L2Q

Sources: [SVxx25xxQ datasheet](https://www.farnell.com/datasheets/3154026.pdf), pages 1-7; [2N6504 series datasheet](https://static.mercateo.com/a5/49a13191334c4d0c9ae6f68a2851612c/pdf/datablad-151447-littelfuse-2n6509g-thyristor-scr-to-220ab-800-v-16-a.pdf), pages 2-6 [D]. The 2N650x line is now Littelfuse's.

| | **SV6025L2Q (pick)** | 2N6507G / 2N6509G | S6025L [S] |
| --- | --- | --- | --- |
| Tab | **isolated** | anode (live) | isolated |
| Surge, half cycle 60 Hz | 350 A (300 A at 50 Hz), from 25 degC | 250 A, from 100 degC | 350 A |
| I2t | **510 A2s**, 8.3 ms | not given; 260 A2s from the surge figure [C] | 510 A2s |
| Gate trigger current, 25 degC | 5 min, **10 mA max** | 9 typ, **30 mA max** (75 at -40 degC) | 35 mA max |
| Gate trigger voltage | 1.5 V max | 1.0 typ, 1.5 max at -40 degC | - |
| Holding current | 40 mA max | 18 typ, 40 mA max | 50 mA |
| On-state voltage, 50 A | 1.7 V max | 1.8 V max | 1.6 V |
| Pins 1-2-3 | cathode, anode, gate | cathode, anode, gate | not checked |

- **On-state voltage:** about 1.26 V typical at 20 A (Figure 4). The chart stops at 50 A (1.58 V); about 2.0 V at 100 A is my extrapolation [C].
- **Against the 7.5 A ATOF fuse:** 60 A2s typical [D], so the margin is about 8.5 times. Littelfuse does not say whether that is melting or total clearing I2t; at 7 V on a 32 V fuse the arcing part should be small [C].
- **Longer faults:** Figure 10 allows about 180 A peak for 10 cycles and 95 A for 100. A 1 ms capacitor discharge may peak at about 750 A (Figure 8).
- **Stock is the weak point:** 0 at Newark and RS US; Bristol has 1,050 but sells from 150 [P, [FC](https://www.findchips.com/search/SV6025L2QTP)]. DigiKey's Italian site showed 979 at EUR 4.02 [S].
- **Fallback:** 2N6507G, $5.15, 964 at Newark [P, [FC](https://www.findchips.com/search/2N6507G)]; 2N6509TG, $5.15, 427. Insulate the tab.

## Fuses

| Fuse | Cold resistance | I2t, typical | Interrupt rating | Price and stock [P, FC] |
| --- | --- | --- | --- | --- |
| 218 series 3.15 A, 5 x 20 mm slow | 17.3 mohm | 38.15 A2s melting | 35 A at 250 VAC; **no DC rating given** | $0.67, 3,644 (Newark) |
| ATOF 287, 3 A | 31.1 mohm | 7.4 A2s | 1000 A at 32 VDC | $0.48, 138,284 |
| ATOF 287, 7.5 A | 10.91 mohm | 60 A2s | same | $0.48, 59,722 |
| ATOF 287, 10 A | 7.70 mohm | 115 A2s | same | $0.48, 52,647 |

- **Part number:** the 3.15 A fuse is **02183.15MXP**, not 0218003.15.
- **218 opening times:** 150 %, 60 min minimum; 210 %, 120 s maximum; 400 %, 0.15-3 s; 1000 %, 20-300 ms.
- **ATOF opening times (3 A and up):** 110 %, 100 h minimum; 135 %, 0.75-600 s; 200 %, 0.15-5 s; 350 %, 80-500 ms; 600 %, 100 ms maximum.
- Sources: [218 series](https://web.archive.org/web/20170922174255/http://www.littelfuse.com/~/media/electronics/datasheets/fuses/littelfuse_fuse_218_datasheet.pdf.pdf) (rev 2017, pages 1-2), [ATOF 287](https://littelfusesales.com/assets/content/vendorAssets/pdf/littelfuse_atof_datasheet.pdf) (pages 1-2) [D].

## TL431 and 2N3906

Sources: [TI SLVS543S](https://www.ti.com/lit/ds/symlink/tl431.pdf), pages 4-15; [onsemi TL431/D](https://www.onsemi.com/pdf/datasheet/tl431-d.pdf), page 1; [onsemi 2N3906](https://www.onsemi.com/pdf/datasheet/pzt3906-d.pdf) [D].

- **Reference:** 2.495 V; A grade 1 %, B grade 0.5 % (TI) or 0.4 % (onsemi), at 25 degC.
- **Reference current:** 2 uA typ, 4 uA max. **Minimum cathode current:** 0.4 mA typ, 0.6-1 mA max by grade. **Off-state current:** 0.1 uA typ, 0.5-1 uA max, but only with the reference at 0 V.
- **Design 1 trip:** 7.04 V from the divider, about 7.07 V with typical reference current, 6.91-7.24 V over tolerance (B grade, 1 % resistors). The regulator's own maximum is about 6.58 V, so there is no overlap [C].
- **TL431 TO-92 pins:** reference, anode, cathode, with the flat facing you and leads down. TI and onsemi number them in opposite order, so follow the names.
- **2N3906:** emitter, base, collector (flat facing you). 200 mA, 40 V. Gain 100-300 at 10 mA, 60 minimum at 50 mA, 30 minimum at 100 mA. Saturation 0.4 V max at 50 mA with 5 mA base drive.
- **Price:** TL431BILPRAG $0.50, 1,993 at Newark; 2N3906BU $0.26, 11,678 at Newark [P, FC].

## Transformer: Hammond 186E16

**Verdict: suitable, and split bobbin.** Sources: [Hammond drawing 186E16](https://www.hammfg.com/files/parts/pdf/186E16.pdf) and [186-187 series page](https://www.hammfg.com/electronics/transformers/power/186-187) [D].

- **Windings:** two 115 V primaries (terminals 1-2 and 4-5); one 16 V centre-tapped secondary, 3.5 A, 56 VA (6, 8 = tap, 10).
- **For 115 V:** join 1 to 4 and 2 to 5, mains across 1 and 2.
- **Construction:** "Split bobbin construction eliminates the need for an electrostatic shield." Open channel frame, chassis mount, Class B (130 degC), UL and CSA.
- **Size:** 93.7 mm long, 47.0 mm deep (56.1 mm with terminals), 58.6 mm high. Two 4.75 mm holes at 79.4 mm centres. 0.77 kg shipping weight.
- **Terminals:** combination solder and quick-connect.
- **Insulation test:** 2500 V, 60 Hz, 1 s, primary to secondary (drawing); the series page says 2 kV RMS.
- **No load:** 18.15 V +/-2 % end to end, 9.073 V each half, at 115 V. That is about 13 % regulation [C].
- **Winding resistance:** primaries 17.12 and 20.50 ohm, whole secondary 0.227 ohm (+/-20 %).
- **At 126 V mains, unloaded:** about 14.1 V peak before the diode, so 25 V reservoirs are right and 16 V parts are not [C].
- **Price:** $14.03, "In Stock" [P, [Hammond Store](https://hammond-store.com/products/hammond-manufacturing-186e16/186E16)], about $18.67 shipping shown; $16.56, 11 in stock at Powell; Newark $23.01, none [P, [FC](https://www.findchips.com/search/186E16)].
- **Alternative:** Hammond 185E16, 80 VA dual bobbin (earlier research), $25.94, 18 at Powell [P, [FC](https://www.findchips.com/search/185E16)].

## Capacitors

- **Chemi-Con EKYB160ELL103MMP1S** [D, [KYB series](https://www.chemi-con.co.jp/products/relatedfiles/capacitor/catalog/KYBLL-e.PDF), pages 1-2]: impedance 0.012 ohm max (100 kHz, 20 degC), ripple 4.28 A (105 degC, 100 kHz), 18 x 35.5 mm (up to 37 mm tall), 7.5 mm lead spacing, 0.8 mm leads.
  - About 45 mohm at 120 Hz from its loss factor [C]. Price about $4.60 at Mouser [S]; 109-157 in stock at DigiKey [S].
- **Nichicon LGU1E103MELA** [D, [LGU series](https://www.nichicon.co.jp/english/series_items/catalog_pdf/e-lgu.pdf), dimension table]: 10,000 uF 25 V, **2.61 A** ripple (105 degC, 120 Hz), 25 x 35 mm, at most 53 mohm at 120 Hz [C].
  - LGU1E103MELB is 30 x 30 mm with the same ripple rating. Neither is 35 mm in diameter.
  - DigiKey: 250 (MELA, $6.57) and 192 (MELB, $6.75) [S]. Newark and TME: none [P, FC].

## Relay: TE RT424009

Sources: [TE RT2 sheet, 2022](https://zoro.com/static/cms/enhanced_pdf/Waldom%20Electronics_ENGxxDSxxRT2pbxx1xx6b33d8.pdf) and [2011 issue](https://zoro.com/static/cms/enhanced_pdf/Waldom%20Electronics_engxxdsxxrt2pbxx0411xx29c664.pdf), page 1 [D].

- **DC rating at 8-10 V:** 8 A resistive per contact. The "Max. DC load breaking capacity" chart holds 8 A up to about 30 V. There is no tabulated low-voltage DC figure. 4.2 A of charge current is well inside it.
- **Making current:** 15 A, 4 s maximum, 10 % duty. Contacts AgNi 90/10.
- **Coil:** 9 V, 200 ohm +/-10 %, 400 mW. Pull-in 6.3 V, release 0.9 V, at 23 degC with a cold coil. At 8.55 V it draws about 43 mA [C].
- **Time:** operate 8 ms, release 6 ms, bounce 4 ms (normally open) or 10 ms (normally closed), all maximum.
- **Insulation:** 5000 V coil to contacts, 2500 V between poles, 1000 V across open contacts (RMS).
- **Contact resistance:** not given.
- **Price:** $6.43, 1,123 at Newark; a second listing is $4.24, 1,014 [P, [FC](https://www.findchips.com/search/RT424009)].

## Adapter: Mean Well GST60A09-P1J

Source: [Mean Well GST60A sheet, 2026-04-03](https://www.meanwell.com/Upload/PDF/GST60A/GST60A-SPEC.PDF), pages 2-3 [D].

- **Output:** 9 V, 6 A, 54 W. Tolerance +/-5 % including line and load regulation (8.55-9.45 V), set at the plug at 50 % load.
- **Ripple:** 120 mV peak to peak maximum (20 MHz, 0.1 uF + 47 uF).
- **Overload: hiccup, not constant current,** at 105-150 % of rated power, recovering by itself.
- **Over-voltage:** shuts down at 9.4-12.2 V and needs re-powering.
- **Leakage:** 0.75 mA maximum at 240 VAC. Isolation 3 kVAC input to output. Output negative is not tied to earth.
- **Plug P1J:** 5.5 x 2.1 mm, 11 mm long, **centre positive**.
- **Price:** $19.40, 165 at Sager; $26.27, 209 at Newark [P, [FC](https://www.findchips.com/search/GST60A09-P1J)].

## EVE LF22K cells

Source: EVE's own LF22K specification, version A, 2021-05, in Chinese, [hosted by the seller](https://srikobatteries.com/wp-content/uploads/2024/04/EVE-22Ah-Cells-Data-Sheet-1.pdf) [D]. Page numbers are the printed ones.

| Item | Value | Page |
| --- | --- | --- |
| Charge limit | **3.70 V per cell**, absolute maximum | 1, 8 |
| Overcharge protection, level 1 / 2 | 3.8 / 3.9 V | 10 |
| Standard charge | 22 A to 3.70 V, then hold to 1.1 A | 3 |
| Maximum continuous charge | 4C (88 A) at 25 degC; the temperature table allows 3C at 25-45 degC | 8 |
| Charge at 0 degC | 0.3C (90-100 % charged) to 1C (0-10 %) | 8 |
| Charging temperature | -25 to 60 degC (page 1); 0-65 degC cell temperature, absolute (page 8) | 1, 8 |
| Discharge cut-off | 2.5 V above 0 degC | 1 |
| Resistance | under 0.5 mohm AC (1 kHz, 30 % charged); 3.0 mohm maximum DC, 30 s at 1C | 1, 2 |
| Size and weight | 148.7 x 131.8 x 17.7 mm, 618 +/-20 g | 1, 14 |
| Terminals | flat pads 28.9 x 9.9 mm, 108 mm apart; no thread shown | 14 |
| Terminal torque | **not given** | - |

- **The design's charge level is conservative:** 6.96 V is 3.48 V per cell, and 4.2 A into 44 Ah is about 0.1C [C]. The sheet gives no recommended everyday voltage below 3.70 V and no float guidance.
- EVE's shop page lists 0.43 +/-0.1 mohm and 1C/1C standard [P, [EVE Mall](https://www.evemall.eu/power-battery/prismatic-lfp-cell/lf22k)].
- **Price:** $99.75 for four, 10 in stock [P, [SRIKO](https://srikobatteries.com/product/eve-4pack-3-2v-20c-lifepo4-22ah-battery/)].

**Resting voltage against charge.** The EVE sheet has no table. The best peer-reviewed source found, a 20 Ah Lishen LiFePO4 cell at 25 degC after 3 h rest, states only two plateaus: **3.290-3.298 V** and **3.331-3.334 V** ([Batteries 2023, 9, 43](https://www.mdpi.com/2313-0105/9/1/43), page 13). Its chart places them at about 35-60 % and 70-95 %. I give no other points because that chart's voltage axis disagrees with its own text. Resting voltage cannot tell 40 % from 55 %, or 75 % from 90 %.

## Heatsink, pads and boxes

- **Heatsink:** HeatsinkUSA 5.375 in profile, 25 mm fins, 9.5 mm base, "approximately 1.15" degC/W for 3 in; test conditions not stated [P, [HeatsinkUSA](https://www.heatsinkusa.com/5-375-wide-extruded-aluminum-heatsink/)].
  - A 4 in piece takes three TO-220s and costs about $20 (from $5.02 per inch [C]). It comes undrilled.
- **Pads, TO-220 at 50 psi** [D, [Bergquist guide](https://www.farnell.com/datasheets/57348.pdf)]: Sil-Pad 400 (0.007 in) 5.14 degC/W; **Sil-Pad 900S 2.90 degC/W**, 5500 VAC breakdown.
  - SP900S-0.009-00-58 is $2.82 for ten [S, DigiKey].
- **Result at 12 W:** about 38 degC rise from room to junction, 4 W per device [C].
- **Box, design 1:** Hammond **1458G4**, 254 x 203 x 102 mm, solid steel top and bottom, 1.6 mm aluminium end panels [D, [1458 series](https://www.farnell.com/datasheets/2634194.pdf)]. The parts fit by dimensions [C]. $61.96, 7 at Powell; $78.15, 11 at Newark [P, [FC](https://www.findchips.com/search/1458G4)].
  - It is powder coated: scrape to bare metal at the earth stud and bond each panel. No earth stud is listed.
- **Box, design 2:** Hammond **1458VG4B**, same size, vented. Four cells lying flat make a stack 149 x 132 x 71 mm, leaving about 105 x 203 mm beside it [C]. $66.30, 4 at Powell; $79.30, 7 at Newark [P, [FC](https://www.findchips.com/search/1458VG4)].

## Smaller parts

| Part | Price | Stock | Source |
| --- | --- | --- | --- |
| MBR1045, TO-220-2 | $1.07 | 309, Newark | [P, FC] |
| 0.22 ohm 5 W, Yageo PNP5WVJR-73-0R22 | $1.27 | not seen | earlier research [S] |
| 10 mohm 3 W 1 %, Ohmite 13FR010E | $5.64 | 20, RS US; Newark none | [P, FC] |
| 1 uF film, WIMA MKS2D041001K00KSSD | $0.90 | not seen | earlier research [S] |
| 10 nF 100 V film, TDK B32529C1103K000 | $0.31 | 9,672, DigiKey | [P]. The WIMA FKP2D011001D00HSSD listed here before is 1 nF |
| 680 nF 100 V film, Panasonic ECQ-E1684KF | about EUR 0.59 | 848, DigiKey | [S] |
| 1 % resistors, Yageo MFR-25FBF52 (18K2, 10K, 5K11, 127K, 46K4) | about $0.10 each | only 10K confirmed (22,280, Newark) | [P, FC]; rest unconfirmed |
| 1-8S voltage alarm, 2.7-3.8 V per cell in 0.1 V steps | $5-6 | not seen | [S, [GetFPV](https://www.getfpv.com/batteries/battery-accessories/1-8s-lipo-battery-voltage-tester-low-voltage-buzzer-alarm.html)] |
| BN-LINK 7-day outlet timer | $12.99-13.99 | not confirmed | [S, Best Buy, eBay] |
| IEC inlet, switch, 2-pole fuse: Qualtek 764-00/002 | $7.64 | 139, Sager; 326, RS US at $10.25 | [P, FC] |

- The voltage alarm runs from the cells all the time. Its drain was not found; measure it before leaving it connected [C].

## Not verified (designs 1-3)

- LT3081 reverse current with IN **open**; a guaranteed current limit at any input-output voltage other than the one test point.
- S6025L datasheet (search excerpt only) and any SCR voltage above 50 A.
- RT424009 contact resistance.
- LF22K terminal type as shipped, terminal torque, and a table of resting voltage against charge.
- Whether the Tecate blank pins are isolated.
- US stock of the SV6025L2Q, the 0.22 ohm resistor, the 1 uF capacitor and four of the five resistor values.
- The line-by-line match of Analog Devices' ICL7665ACPA+ to the Renesas part.

# Low-impedance design (4)

### LT3045

Source: [LT3045 datasheet, Rev. D](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3045.pdf), read from an archived copy. All [D] unless marked.

| Pin name | MSOP-12 (MSE) | DFN-10 (DD) |
| --- | --- | --- |
| IN | 1, 2, 3 | 1, 2 |
| EN/UV | 4 | 3 |
| PG | 5 | 4 |
| ILIM | 6 | 5 |
| PGFB | 7 | 6 |
| SET | 8 | 7 |
| GND | 9, pad 13 | 8, pad 11 |
| OUTS | 10 | 9 |
| OUT | 11, 12 | 10 |

(Page 2.) The pad is GND and "must be soldered to PCB".

| Item | Value | Conditions | Page |
| --- | --- | --- | --- |
| SET current | 99 / 100 / 101 uA | 2 V in, 1 mA, 25 degC | 3 |
| SET current, full range | 98 / 100 / 102 uA | 2-20 V, 1-500 mA, over temperature | 3 |
| Offset, OUT to SET | +/-1 mV; +/-2 mV full range | | 3 |
| Dropout, 1 and 50 mA | 220 typ, 275 max; 330 mV max over temperature | 100 mA is not tabulated; 220 typ is implied | 3 |
| Dropout, 300 mA | 220 typ, 280 max; 350 mV max over temperature | output 1 % low | 3 |
| Dropout, 500 mA | 260 typ, 350 max; 450 mV max over temperature | output 1 % low | 3 |
| Load regulation, offset | 0.1 typ, 0.5 mV max | 1-500 mA | 3 |
| Load regulation, SET current | 3 nA typ | 1-500 mA | 3 |
| Noise, 10 Hz-100 kHz | 2.5 uV RMS with 0.47 uF; 0.8 uV with 4.7 uF | 500 mA, COUT 10 uF | 3 |
| Noise density at 10 Hz | 500 nV/rtHz with 0.47 uF; 70 with 4.7 uF | 500 mA | 3 |
| Noise density at 10 kHz | 2 nV/rtHz | 500 mA | 3 |
| Ripple rejection, 120 Hz | 117 dB typ | 2 V headroom, 500 mA, CSET 4.7 uF | 3 |
| Ripple rejection, 10 kHz / 1 MHz | 90 / 76 dB typ | same, CSET 0.47 uF | 3 |
| Internal current limit | 570 / 710 / 850 mA | 2 V in, OUT at 0 V | 4 |
| Current-limit scale | 150 mA x kohm | +/-10 % at 300 ohm and 1.5 kohm | 4 |
| Reverse output current | 14 typ, 25 uA max | IN 0 V, OUT 5 V, **SET open** | 4 |
| Junction to ambient | MSOP 33, DFN 34 degC/W | junction to case 8 / 5.5 | 2 |
| Junction to ambient by copper area | MSOP 33-35, DFN 34-36 degC/W | 4-layer board, 2500 down to 100 mm2 top copper | 22 |

- **Noise against CSET (chart, page 10):** about 8 uV at 0.047 uF, 2.6 at 0.47 uF, 1.5 at 1 uF, 0.8 at 4.7 uF and 0.7-0.75 at 10-22 uF.
- **Rejection against headroom (chart, page 10, 500 mA):** at 0.8 V about 70 dB at 100 kHz and 60 dB at 1 MHz; at 2 V about 78 and 77 dB. No chart gives 120 Hz against headroom.
- **Headroom at 7.0 V in, 6.2 V out:** 0.8 V, against a worst-case dropout of 0.45 V. It holds, but the pre-regulator's own tolerance eats into it [C].
- **Absolute maximum (page 2):** IN +/-22 V; IN to OUT +/-22 V; OUT, OUTS and SET -0.3 to 16 V; OUT to OUTS +/-1.2 V; SET and OUTS current +/-20 mA; ILIM -0.3 to 1 V. Output short circuit is indefinite.
- **OUT held above IN (page 23):** with IN grounded, at an intermediate voltage or open, "the reverse current protection circuitry prevents current flow from output to the input." Unless SET floats, current still drains through the SET resistor, plus up to 15 mA through the overshoot circuit.
- **SET shorted:** the output goes to 0 V; the sheet allows a 0 ohm resistor (page 15).
- **SET open:** the sheet does not describe it. The current source would pull SET up, so expect OUT to rise to about IN minus dropout [C]. With shared SET pins, one open resistor does this to all four.
- **ILIM:** limit = 150 mA x kohm / R, Kelvin-connected to that device's GND. If unused, tie ILIM to GND (page 20). Four at 400 ohm give 375 mA each, 1.5 A in total [C].
- **Fast start-up (pages 19-20):** SET current rises to about 2 mA while PGFB is below 300 mV. If unused, tie PGFB to IN.
  - It fades when IN is less than about 1-1.5 V above SET (chart, page 9). At 7.0 V in it would run out of drive before 6.2 V [C].
  - Four paralleled devices do not need it: 400 uA into 15.4 k and 22 uF reaches 90 % in about 0.8 s [C].

#### Output capacitor and remote sensing

- **Minimum:** 10 uF, ESR below 20 mohm, ESL below 2 nH (pages 13, 16).
- **Maximum: none is stated.** Page 16 says larger values "only marginally" improve performance "because the regulator bandwidth decreases", but "do decrease peak output deviations during a load transient."
- **Load capacitors count:** bypass capacitors on the powered device "increase the effective output capacitance."
- **OUTS:** page 13 says to "Kelvin connect OUTS directly to the output capacitor and the load." Page 16 says it is "very important to avoid adding extra impedance (ESR and ESL) outside the feedback loop." Together: sense at the capacitor beside the chip, **not at the far end of a lead** [C].
- **Safe remote sensing on the ground side:** page 12 says to "Kelvin connect the ground side of the SET pin resistor directly to the load." This cancels the DC drop in the return wire. Keep the SET capacitor's ground at the output capacitor.
- **SET capacitor:** 22 uF maximum (page 23). Ceramics there are microphonic; tantalum, electrolytic or film are allowed (page 18).

#### Paralleling

- Page 21: join all SET pins and all IN pins; join the outputs through small ballasts; tie each OUTS to its own output capacitor. Two devices with 20 mohm each share within 20 % at full load. More than two are allowed, and noise falls by the square root of the number.
- **Cancelling the ballast drop (page 26):** the ILIM pins source 1/500 of the output current into a small resistor under RSET. The formula is RCDC = RBALLAST x 500 / N; with 20 mohm and four devices that is 2.5 ohm [C].
  - With the SET capacitor to ground, as drawn, it corrects only below a few hertz [C]. It would save at most 5 mohm at DC. A seller also warns that it injects ILIM noise into the reference [P, [Audiophile Style](https://audiophilestyle.com/forums/topic/57498-lt3045-paralleling-ilim-circuit-pros-and-cons/)]. I would leave it out.
- **SET resistor for four:** 400 uA, so 15.4 k gives 6.16 V, 15.8 k gives 6.32 V. For one device, 61.9 k gives 6.19 V [C].

#### Output impedance data

The sheet has no impedance chart, only the words "very low output impedance over a wide frequency range" (page 17). Its load step (page 11, 10 to 500 mA, 10 uF) dips about 12 mV for about 1 us and overshoots about 25 mV for about 10 us.

### Alternatives

| Option | For | Against |
| --- | --- | --- |
| **Four LT3045** | about 5 mohm, 0.4 uV RMS [C]; ready-made boards exist | ballast resistors, fine-pitch parts |
| **LT3042 + D45VH10G** | no ballast; 0.8 uV; lowest measured impedance; heat goes into a TO-220 | own board needed; ILIM does not sense the transistor's current |
| **One or two LT3041** | 1 A each, 1.0 uV, load regulation 0.1 typ / 0.8 mV max | DFN only; Newark had none; one alone limits at 1.15 A minimum, against a 1.1 A start |
| **LT3081, no output resistor** | simplest, TO-220, about 1-3 mohm at DC | 27 uV; slow above about 10 kHz |

- **LT3042 + PNP** [D, [LT3042 Rev. C](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3042.pdf), page 27]: 10 ohm from the input to the LT3042's IN, with 0.2 ohm + 22 uF across it; transistor base at that IN pin; 10 uF output; 1.5 A maximum, shown at 5.5 V in and 3.3 V out.
  - It needs roughly 1.2 V of headroom (0.35 V dropout plus a base-emitter drop), so about 8 V in [C]. Dissipation at 0.7 A is then about 1.3 W.
- **LT3041** [D, [Rev. 0](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3041.pdf), pages 3-4, 22, 26]: dropout 310 typ, 480 mV max at 1 A; needs two 10 uF capacitors below 7.5 V out; 10 mohm ballasts for two in parallel.
- **LT3094:** a negative regulator; no advantage here.
- **LT3045-1:** adds a VIOC pin to steer a switching pre-regulator. No use behind an LT3081.
- **Sensing at the plug** with any fast regulator puts the lead's inductance inside the loop. I found no published design at this current that does it, and do not suggest it.

#### LT3081 as the output stage

Source: [3081fc](https://www.analog.com/media/en/technical-documentation/data-sheets/3081fc.pdf) [D].

- **Output impedance chart (page 8) is for the current-source circuit only.** There is none for the voltage regulator.
- **Load steps (page 7):** 100 to 500 mA with 2.2 uF dips about 90 mV and recovers in about 20 us; 0.5 to 1.5 A dips about 170 mV. With no output capacitor, 100 to 500 mA dips about 125 mV, or roughly 0.3 ohm for the first microseconds [C].
- **DC:** offset moves -1.5 mV typ, -4 mV max from 5 mA to 1.5 A (page 3): 1-2.7 mohm [C].
- **Larger SET capacitor:** it removes only the reference and resistor noise. The amplifier's 85 nV/rtHz, 27 uV RMS, remains (page 18). Going from 0.1 to 1 uF changes the total from about 28 to 27 uV [C]. Page 14 allows up to 1 uF. A pair gives about 19 uV.
- **Output capacitor:** none needed for stability; 10 uF with ESR of 0.5 ohm or less is recommended, and larger values help (page 14).
- **Remote sensing:** the sheet says "it is not possible to provide true remote load sensing" (page 18). Only the ground side can be sensed.

### Independent measurements

| What | Result | Source |
| --- | --- | --- |
| LT3042 small board, at the pins | 0.25-0.4 mohm to 1 kHz, about 3.5 at 10 kHz, 15-18 at 100 kHz | [P, [Japanese blog](https://designideas.cocolog-nifty.com/blog/2016/05/lt3042-output-1.html)], read from charts |
| LT3042 larger board with two polymer-type cans | 0.5 mohm at the capacitor, 0.8 at the pins, 18-20 at 100 kHz | same |
| **LT3042 + PNP**, two polymer-type cans, 500 mA | **0.35 mohm to 5 kHz, about 1 at 10 kHz, 6 at 100 kHz** (14 at 100 mA load) | same |
| Pin header and socket | 8 mohm with 3 pins, 4 mohm with 7 | [P, [same blog](https://designideas.cocolog-nifty.com/blog/2016/05/lt3042-output-i.html)] |
| LT3045, one user's board | 0.17 mohm at 80 Hz, 0.25 at 700 Hz | [S, [EngineerZone](https://ez.analog.com/power/f/q-a/110289/lt3045-output-impedance)]; page refused access; the figures are repeated on [diyAudio](https://www.diyaudio.com/community/threads/super-regulator.247281/page-97) [P] |
| Two LT3045 with ILIM cancellation | "down into the 3mOhm (10Hz-100KHz) range" | [P, [UpTone LPS-1.2](https://uptoneaudio.com/products/ultracap-lps-1-2)]; maker's claim, no plot |
| LT3080, the LT3081's older relative | about 60 mohm across the audio band | [S, diyAudio] |

- I found no independent impedance or noise plot for four paralleled LT3045, and none at all for the LT3081.
- The blogger's boards needed care: moving the measuring point from the capacitor to the pins added 0.3 mohm.

### The connection

| Copper at 20 degC [S, [HyperPhysics](https://hyperphysics.gsu.edu/hbase/Tables/wirega.html)] | Per foot | Out and back, per foot of lead [C] | Pair inductance per foot [C] |
| --- | --- | --- | --- |
| 14 AWG | 2.5 mohm | 5.1 mohm | about 160 nH |
| 16 AWG | 4.0 mohm | 8.0 mohm | about 180 nH |
| 18 AWG | 6.4 mohm | 12.8 mohm | about 190 nH |

| Plug | Rating | Contact resistance | Price and stock |
| --- | --- | --- | --- |
| Same Sky **PP3-002A**, 5.5 x 2.1 | 6 A, 20 V | 30 mohm, "between plug and jack" [D, [sheet](https://www.sameskydevices.com/product/resource/pp3-002a.pdf), page 1] | $1.79, none at Newark; $2.00, 908 at TME [P, FC] |
| Switchcraft **S760** | 5 A [D] | not given for the plug; its jacks are 10 mohm max new, 20 after wear, 100 after salt spray [D, [sheet](https://www.farnell.com/datasheets/1245054.pdf), page 71] | $5.76, 2,889 at Newark [P, FC] |
| Oyaide DC-2.1G | none published | none published [S] | not checked |

- **Do not order the Switchcraft 760:** it has a 0.100 in (2.5 mm) hole. The 2.1 mm-class part is the **S760** (0.080 in), or S760K with a locking ring.
- The load's own jack matters as much. Typical board jacks are also 30 mohm and only 2.5 A [D, [PJ-102A](https://www.sameskydevices.com/product/resource/pj-102a.pdf)].
- The sheets do not say whether 30 mohm is per contact or for both. If per contact, add 60 mohm, not 30.
- I found no published measurement of a real barrel plug. Measuring this one, plugged in, at 0.7 A with a millivolt meter, settles the largest unknown in the budget [C].

### Boards and prices

| Board | Regulators | 6.2 V? | Price and stock |
| --- | --- | --- | --- |
| **Analog Devices DC2637A** | 4 x LT3045-1, 2 A, 20 mohm ballasts | yes, change R7 | **$118.17, 2 at Newark** [P, FC] |
| LDOVR LT3045-1A0G | 2 x LT3045, 1 A; "easily parallelable" | "Custom" voltage option | $27.95; page says both "Out of Stock" and "ships in 3 to 5 business days" [P, [LDOVR](https://www.ldovr.com/product-p/lt3045-1a0g.htm)] |
| "4P3045", aluminium base, 50 x 38 mm | 4 x LT3045, 2 A | made for one voltage, 1.2-12 V; tell the seller | about $53-57, eBay [P, [PicClick](https://picclick.com/LT3045-ultra-low-noise-four-parallel-voltage-regulator-module-267068481088.html)] |
| AliExpress board with LCD | 4 x LT3045, 2 A | adjustable 0-15 V | $63.69, 5 left [P, [AliExpress](https://www.aliexpress.us/item/3256810427944842.html)] |

- **DC2637A** [D, [manual](https://www.analog.com/media/en/technical-documentation/user-guides/DC2637A_UG-1359.pdf), pages 1, 6]: R7 is 8.25 k for 3.3 V. Fit 15.4 k for 6.16 V or 15.8 k for 6.32 V [C].
  - Its fast start-up ends at about 3.0 V (R4 453 k over R6 49.9 k), so the rest of the rise is slower. That does no harm [C].
  - Its 249 ohm limit resistors allow about 0.6 A each, 2.4 A in total [C], so the LT3081's 1.7 A limit acts first.
  - Heat is no issue: about 65 degC rise at 4.4 W means about 8 degC at 0.8 V headroom and 0.7 A, or 19 degC at 1.8 V [C].
- **LDOVR:** two boards would make a four-device supply for $55.90. Ask whether they carry ballasts and whether their SET pins can be joined. With separate SET pins, 1 % current spread is up to 124 mV between boards, and one board would carry nearly all the load [C].
- **AliExpress LCD board:** 4.0 from 4 reviews; one buyer's was stuck at 4.65 V. A trimmer on a 24-hour supply is also a fault point. Not recommended.
- **Bare chips:** LT3045EMSE $9.81, 2,639 at Newark; LT3045EDD $9.81, 11,069; LT3042EMSE $8.36, 42; LT3041ADE $11.40, none; D45VH10G $1.06, none at Newark, $1.22, 4 at TME [P, FC].
- **Adapter boards:** Chip Quik MSOP-12 to DIP, IPC0076C, about $8 [S, DigiKey]. Use one only to try the chip out: DIP pins and wires add more inductance than the 2 nH the output capacitor is allowed [C]. A small printed board, with the pad soldered by hot air, is the proper route.

### Bulk capacitor

| Part | ESR | Ripple | Size | Price and stock |
| --- | --- | --- | --- | --- |
| Panasonic **16SEPF1000M**, 1000 uF 16 V | 12 mohm [S] | 5.4 A [S] | 10 x 13 mm | $2.16, 4,055 at Newark [P, FC] |
| Panasonic 16SEPC470M, 470 uF 16 V | 10 mohm [P, FC] | 6.1 A [P, FC] | 10 x 13 mm | $1.96, 413 at Newark [P, FC] |

- **Does the LT3045 tolerate it? Probably, but the sheet gives no guarantee.** It sets no maximum capacitance. Keep the 10 uF ceramic at each chip and put the polymer after the ballasts, so 20 mohm separates it from each loop [C].
- **Evidence for:** the LT3042 boards measured above carry two polymer-type cans each and show no resonant peak to 100 kHz. A diyAudio user reports 2 x 1200 uF on an LT3042 without trouble [P, [thread](https://www.diyaudio.com/community/threads/low-noise-regulator-for-dac-clock.304013/page-9)].
- **Evidence against:** the same thread has a user removing 560 uF for sound quality, with no measurement. EngineerZone has simulated oscillation with capacitor inductance [S].
- **At the board it does little** (about 7 to 5 mohm at 100 kHz). **At the load end of the lead it does a lot** (111 to 32 mohm with a 1 ft lead) [C].
- **Start-up:** with 15.4 k and 22 uF on SET, 1000 uF draws under 20 mA extra [C].
- **Before connecting the load:** step the output 0.2 to 0.7 A and look for ringing on an oscilloscope, with the polymer and the real lead fitted.

# Design 4, revision C

Checked 23 December 2026. This replaces the figures above where they differ. [D] datasheet or maker's document, [P] shop page, [C] calculated.

### Chips

| Question | Evidence |
| --- | --- |
| LT3045: largest output capacitance | None is published [D]. Analog plots its sister, the [LT3041](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3041.pdf), up to 47 µF without added peaking (Fig. 46). From 100 Hz to 1.5 MHz, the ballasts, lead and 1,000 µF give each chip a load with less phase lag than its own ceramic alone [C] |
| LT3045: SET open | The output rises to IN minus dropout, never above IN. The [LT3045-1 sheet](https://www.analog.com/media/en/technical-documentation/data-sheets/30451fa.pdf), page 24, describes it. A second SET resistor in parallel does not protect: losing one doubles the set voltage |
| LT3045: 120 Hz rejection at low headroom | Not charted. The LT3041 gives about 93 dB at 0.6 V of headroom and 1 A (Fig. 48) [D] |
| LT3081: 120 Hz rejection | 75 dB minimum, 90 typical, at 3 V and 100 mA [D, [LT3081 sheet](https://www.analog.com/media/en/technical-documentation/data-sheets/3081fc.pdf), page 4] |
| Output held above the input | LT3045: 25 µA at most. LT3081: under 1 mA [D]. No diodes needed |
| LT3045: output impedance | No first-hand plot found. Four with 20 mΩ ballasts: 5.3 mΩ at DC and at most 12 mΩ at 100 kHz, from a measured LT3042 [C] |
| TL431B | 2.483-2.507 V; 16 mV at most over 0-70 °C; 1.4-2.7 mV lower per volt on the cathode; 2-4 µA into REF [D, [TI](https://www.ti.com/lit/ds/symlink/tl431.pdf)]. Cathodes may be joined. Each may conduct up to 1 mA before it trips, hence 220 Ω across the transistor's base and emitter. No capacitor from cathode to anode. TI's TLV431 stops at 6 V and cannot be used |
| SCR and a charged reservoir | onsemi tested ten 2N6507 at 800 A for 1.5 ms from 22,000 µF; none failed ([DL137](https://www.rsp-italy.it/Electronics/Databooks/ON/_contents/ON%20Thyristor%20device%20data%20TRIACs%20SCRs%20Surge%20Suppressors%20-%20dl137d%20Rev7%202000.pdf), pages 80-83). [SV6025L2Q](https://www.farnell.com/datasheets/3154026.pdf): about 880 A at 0.5 ms, 125 A/µs. No coil needed; keep 6 in of wire in the loop |
| Fuse, 3 A ATOF | 31.1 mΩ cold, 7.4 A²s, 1,000 A at 32 V DC [D] |

### Build details

- **Inlet, Qualtek 764-00/002:** fuses first, then the switch, joined inside ([drawing](https://www.qualtekusa.com/images/AC_Receptacles/pdfs/76400002.pdf)) [D].
- **Cutoff's TL431, onsemi TL431BILPRAG:** 2.475-2.515 V over -40 to 85 °C, 2.7 mV per cathode volt and 4 µA at most ([sheet](https://www.onsemi.com/pdf/datasheet/tl431-d.pdf)) [D]. The trip ranges in the design hold with it.
- **Boyd 4880G kit:** has the insulating shoulder washer, flat and lock washers, 4-40 nut and 1/2 in screw ([catalogue](https://info.boydcorp.com/hubfs/Thermal/Air-Cooling/Boyd-Board-Level-Heatsinks-Catalog.pdf), PDF page 97) [D]. Whether the screw is long enough for the 421K was not found.

### DC2637A board

From its [manual](https://www.analog.com/media/en/technical-documentation/user-guides/DC2637A_UG-1359.pdf) [D]:

- **Change R7 only,** 8.25 kΩ to 15.4 kΩ. It sits just right of C5, beside U2. The parts list says 0805 but gives an 0603 part number, so order both.
- Fitted: 6.1 µF on SET, 10 µF per output, 20 mΩ ballast resistors, 249 Ω current-limit resistors (0.6 A per chip). Highest input 20 V.
- 81.3 x 81.3 mm, holes on 71.1 mm centres (scaled from the drawing).

### Transformer

| | Hammond 186E16 | **Triad VPM18-1390** | Antek AS-0509 |
| --- | --- | --- | --- |
| Type | split bobbin, 56 VA | toroid, screen, medical, 25 VA | toroid, screen, 50 VA |
| Leakage | not published | **25 µA at most in operation, 264 V, 60 Hz;** 10 µA with the primary tied together | 172 µA to secondary at 3,500 V |
| No load, each half, 120 V | 9.5 V | 9.9 V | 9.4 V |
| Listing | UL, CSA | UL 60601-1, 2 MOPP; thermal switch in each primary | none seen |
| Price, stock [P] | $23.99, 3 | $42.46, 19 | $20.00, 24 |

Sheets: [186E16](https://www.hammfg.com/files/parts/pdf/186E16.pdf), [VPM18-1390](https://www.triadmagnetics.com/Asset/VPM18-1390.pdf), [AS-0509](https://www.antekinc.com/content/AS-0509.pdf). The 186E16 may leak just as little; the Triad's limit is guaranteed. Its windings carry about 0.96 A RMS at 0.7 A of load and 1.40 A at 1.1 A, against 1.39 A rated [C].

### Heatsink, box and mains side

- **Wakefield 421K with a Sil-Pad K-10:** LT3081 junction to case 3 °C/W, pad 2.35 °C/W at most, sink about 2 °C/W [D]. At 6 W the junction is at 96 °C with the box closed in a 40 °C room. Into a short, about 157 °C in a 25 °C room: over its 125 °C rating, under its 165 °C shutdown [C].
- **Mains fuse:** the VPM18-1390 draws at most 7 A and 0.21 A²s at switch-on [C], against 0.635 A²s for the ceramic 0215.630. **With the 186E16 use the glass 0218.630:** up to 1.17 A²s could blow the ceramic one.
- **Mains to low voltage at 126 V:** 3.2 mm along a surface, 4.0 mm through air at most ([ECMA-287](https://ecma-international.org/wp-content/uploads/ECMA-287_2nd_edition_december_2002.pdf)). The design keeps 8 mm. Earth: 0.1 Ω or less to every panel.

### Plug

- **Same Sky [PP3-002A](https://www.sameskydevices.com/product/resource/pp3-002a.pdf):** 2.1 mm hole, 6 A, 30 mΩ at most. $2.05, 15,852 at DigiKey [P].
- The Switchcraft S760's hole is 2.0 mm, too tight for a true 2.1 mm pin, and its sheet gives no contact resistance.
- No sheet says whether 30 mΩ covers one contact or both, so a new pair is 30-60 mΩ at most. Bench test 10 measures it.

# Switching-adapter design (5)

Checked December 2026. Same marks as above: [D] datasheet, [M] measured by whoever is named, [E] our estimate, [P] shop page. The LT3045, the DC2637A board, reservoirs, plug, SCR and MOSFET are covered above.

### Adapter: Mean Well GSM25B07-P1J

7.5 V 2.93 A, class II, medical, C8 inlet, 5.5 x 2.1 mm plug, centre positive. $16.20, 1,360 at [DigiKey](https://www.digikey.com/en/products/detail/mean-well-usa-inc/GSM25B07-P1J/7703502) [P].

| | [Datasheet](https://www.meanwell.com/Upload/PDF/GSM25B/GSM25B-SPEC.PDF) | [Mean Well's test report](https://www.meanwell.com/Upload/PDF/GSM25B/GSM25B07-rpt.pdf), one sample, 2013 |
| --- | --- | --- |
| Output tolerance | 5 %, all included | |
| Ripple, 20 MHz | 80 mV peak to peak, maximum | 45 mV |
| Leakage (touch current) | 50 µA at 264 V, maximum | 42 µA |
| Overload | 105-170 % of rated power, hiccup | trips at 143 % |
| Overvoltage | 7.88-10.5 V, latches off | 9.87 V |
| Efficiency | 83 % typical | |

- **Not published:** switching frequency, hiccup timing, largest load capacitance, common-mode noise.
- Mean Well's [FAQ](https://www.meanwell.com/qa.aspx?c=10) says large capacitive loads can make its hiccup supplies fail to start.
- **Earthed alternative:** GSM40A07-P1J, $21.70. Its output minus is joined to mains earth, so leakage returns there instead of through HDMI, but it makes an earth loop with the DAC [E].

### Filter

| Part | Figures | Price |
| --- | --- | --- |
| [Würth 744825510](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/8458/744825510-Datasheets.pdf) common-mode choke | 2 x 10 mH, 55 mΩ per winding; leakage about 45 µH, read from the curve; 30 x 21 x 35 mm [D] | $6.01, 838 at DigiKey [P] |
| [Coilcraft MSS1583-473MED](https://www.coilcraft.com/en-us/products/power/shielded-inductors/ferrite-drum/mss-mos/mss1583/) | 47 µH, 48 mΩ typical, self-resonance 7.3 MHz, 5.9 A at 10 % drop, shielded [D] | $3.17, 1,580 at Mouser [P] |
| [Fair-Rite 0431176451](https://fair-rite.com/product/round-cable-snap-its-431176451/) snap-on ferrite | 145 Ω at 10 MHz, 388 Ω at 100 MHz, one pass; 18 mm hole [D] | $11.53 at DigiKey [P] |

The 10 mH choke resonates with the adapter's coupling capacitance (0.4-1.1 nF [E]) at about 48-80 kHz.

### LT3045 with a switching supply in front

- **Rejection at 1 V of headroom:** 73 dB at 100 kHz and 64 dB at 1 MHz at 500 mA, read from the [datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/lt3045.pdf)'s page 10. At this design's 0.18 A per chip we use 100 dB at 100 Hz, 90 at 10 kHz, 78 at 100 kHz and 68 at 1 MHz [E]. Rejection falls quickly below about 0.6 V.
- **Layout matters more than parts** (pages 18-19): the field of an input capacitor that carries switching current can cost over 30 dB at 1 MHz. Keep the choke, coil and reservoir several centimetres from the regulator board.

### Fuse and small parts

| Part | Figures | Price |
| --- | --- | --- |
| Littelfuse ATOF [0287002](https://littelfusesales.com/assets/content/vendorAssets/pdf/littelfuse_atof_datasheet.pdf), 2 A | 53.5 mΩ cold, melts at 1.4 A²s. The 3 A fuse (7.4 A²s) is marginal with 20,000 µF | $0.44 |
| Keystone 3557-2 fuse holder | | $1.31 |
| Switchcraft 722A jack | 2.0 mm pin, 5 A. **Not the 712A,** whose pin is 2.5 mm | $2.53 |
| Hammond 1590D box | die-cast, inside 179 x 112 x 51 mm | $16.47 |

### Not verified (design 5)

- Everything the adapter's sheet leaves out, listed above.
- Whether the adapter starts into 20,000 µF without the soft start.
- LT3045 rejection at 1 V of headroom below 100 kHz.
- The fit of the 722A jack with the adapter's 11 mm long plug, and of the DC2637A board in the box.
