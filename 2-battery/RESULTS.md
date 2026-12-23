# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## adapter_low

| Measurement | Value | |
| --- | --- | --- |
| i_chg | 3.479 | `I(Rf2)` |
| v_chg | 6.948 | `V(chg)` |
| headroom | 1.532 | `MIN(V(adp)-V(chg))` |
| v_c19 | 6.732 | `V(c19,pm)` |

## days_averaged

| Measurement | Value | |
| --- | --- | --- |
| i_1h | 3.411 | `I(Rf2)` |
| i_4h | 3.104 | `I(Rf2)` |
| i_7h | 2.334 | `I(Rf2)` |
| soc_end | 1.001 | `V(soc)` |
| v_c19_4h | 6.749 | `V(c19,pm)` |

## days_chips

| Measurement | Value | |
| --- | --- | --- |
| i_1h | 3.407 | `I(Rf2)` |
| i_4h | 3.1 | `I(Rf2)` |
| i_7h | 2.336 | `I(Rf2)` |
| soc_end | 1.001 | `V(soc)` |
| v_c19_4h | 6.749 | `V(c19,pm)` |
| p_reg_total_max | 7.56 | `MAX(3*(V(adp)-V(chg))*I(Rb1))` |

## false_trip

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.658 | `MAX(V(c19,pm))` |
| v_chg_max | 6.656 | `MAX(V(chg))` |
| t_fire | 2.0000053 | time when `V(g)=0.7` |
| i_scr_max | 262.7 | `MAX(I(Vscr))` |
| i_f2_max | 0.01431 | `MAX(abs(I(Rf2)))` |
| i2t_scr | 324.1 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | *not reached* | |
| v_c19_min | 6.545 | `MIN(V(c19,pm))` |
| v_c19_end | 6.545 | `V(c19,pm)` |

## false_trip_chips

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.572 | `MAX(V(c19,pm))` |
| v_chg_max | 3.856 | `MAX(V(chg))` |
| t_fire | 2.0000053 | time when `V(g)=0.7` |
| i_scr_max | 280 | `MAX(I(Vscr))` |
| i_f2_max | 37.22 | `MAX(abs(I(Rf2)))` |
| i2t_scr | 395.9 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 2.0490842 | time when `V(f2h)=0.95` |
| v_c19_min | 4.676 | `MIN(V(c19,pm))` |
| v_c19_end | 6.545 | `V(c19,pm)` |

## regfail_bms_open

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 7.293 | `MAX(V(c19,pm))` |
| v_chg_max | 8.433 | `MAX(V(chg))` |
| t_fire | 2.000024 | time when `V(g)=0.7` |
| i_scr_max | 269.7 | `MAX(I(Vscr))` |
| i_f2_max | 16.85 | `MAX(abs(I(Rf2)))` |
| i2t_scr | 317.1 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | *not reached* | |
| v_c19_min | 0.9298 | `MIN(V(c19,pm))` |
| v_c19_end | 0.9299 | `V(c19,pm)` |

## regfail_charging

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.905 | `MAX(V(c19,pm))` |
| v_chg_max | 7.856 | `MAX(V(chg))` |
| t_fire | 2.0000398 | time when `V(g)=0.7` |
| i_scr_max | 283.1 | `MAX(I(Vscr))` |
| i_f2_max | 42.8 | `MAX(abs(I(Rf2)))` |
| i2t_scr | 354.3 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 2.036791 | time when `V(f2h)=0.95` |
| v_c19_min | 4.413 | `MIN(V(c19,pm))` |
| v_c19_end | 6.545 | `V(c19,pm)` |

## relay

| Measurement | Value | |
| --- | --- | --- |
| v_c19_min | 6.536 | `MIN(V(c19,pm))` |
| v_c19_max | 6.731 | `MAX(V(c19,pm))` |
| i_relay_max | 3.508 | `MAX(I(Rf2))` |
| i_relay_min | -0.4051 | `MIN(I(Rf2))` |
| t_close | 1.0096366 | time when `V(kd)=5` |
| t_open | 4.0116964 | time when `V(kd)=5` |
| v_chg_at_close | 0.633 | `V(chg)` |
| i_reverse_after | 2.511e-13 | `I(Rf2)` |
| crowbar_gate | 0.0005519 | `MAX(V(g))` |

## rundown

| Measurement | Value | |
| --- | --- | --- |
| v_24h | 6.51 | `V(c19,pm)` |
| v_48h | 6.405 | `V(c19,pm)` |
| t_alarm_32 | 201439.53 | time when `V(cp,pn)=6.4` |
| t_alarm_30 | 219275.36 | time when `V(cp,pn)=6.0` |
| t_c19_57 | 222297.7 | time when `V(c19,pm)=5.7` |
| t_empty | 221759.98 | time when `V(soc)=0.02` |

## week

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.855 | `MAX(V(c19,pm))` |
| v_c19_min | 6.502 | `MIN(V(c19,pm))` |
| v_pack_max | 6.929 | `MAX(V(cp,pn))` |
| i_chg_max | 3.762 | `MAX(I(Rf2))` |
| soc_morning1 | 1.001 | `V(soc)` |
| soc_evening7 | 0.7469 | `V(soc)` |
| soc_morning7 | 1.001 | `V(soc)` |
| i_end_of_charge | 0.7012 | `I(Rf2)` |
| t_95pct | 549750.94 | time when `V(soc)=0.95` |
| v_c19_before | 6.548 | `V(c19,pm)` |
| v_c19_after | 6.736 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.855 | `V(c19,pm)` |
| v_c19_1h_later | 6.638 | `V(c19,pm)` |

## week_6h

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.849 | `MAX(V(c19,pm))` |
| v_c19_min | 6.496 | `MIN(V(c19,pm))` |
| v_pack_max | 6.916 | `MAX(V(cp,pn))` |
| i_chg_max | 3.815 | `MAX(I(Rf2))` |
| soc_morning1 | 0.9648 | `V(soc)` |
| soc_evening7 | 0.73 | `V(soc)` |
| soc_morning7 | 0.9845 | `V(soc)` |
| i_end_of_charge | -1.275e-11 | `I(Rf2)` |
| t_95pct | 555428.13 | time when `V(soc)=0.95` |
| v_c19_before | 6.546 | `V(c19,pm)` |
| v_c19_after | 6.546 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.639 | `V(c19,pm)` |
| v_c19_1h_later | 6.612 | `V(c19,pm)` |

## week_6h_bms_80m

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.78 | `MAX(V(c19,pm))` |
| v_c19_min | 6.409 | `MIN(V(c19,pm))` |
| v_pack_max | 6.704 | `MAX(V(cp,pn))` |
| i_chg_max | 3.599 | `MAX(I(Rf2))` |
| soc_morning1 | 0.885 | `V(soc)` |
| soc_evening7 | 0.5117 | `V(soc)` |
| soc_morning7 | 0.7541 | `V(soc)` |
| i_end_of_charge | -1.251e-11 | `I(Rf2)` |
| t_95pct | *not reached* | |
| v_c19_before | 6.462 | `V(c19,pm)` |
| v_c19_after | 6.462 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.525 | `V(c19,pm)` |
| v_c19_1h_later | 6.52 | `V(c19,pm)` |

## week_bms_150m

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.804 | `MAX(V(c19,pm))` |
| v_c19_min | 6.328 | `MIN(V(c19,pm))` |
| v_pack_max | 6.695 | `MAX(V(cp,pn))` |
| i_chg_max | 3.204 | `MAX(I(Rf2))` |
| soc_morning1 | 0.8911 | `V(soc)` |
| soc_evening7 | 0.5298 | `V(soc)` |
| soc_morning7 | 0.7728 | `V(soc)` |
| i_end_of_charge | 1.91 | `I(Rf2)` |
| t_95pct | *not reached* | |
| v_c19_before | 6.416 | `V(c19,pm)` |
| v_c19_after | 6.787 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.802 | `V(c19,pm)` |
| v_c19_1h_later | 6.475 | `V(c19,pm)` |

## week_bms_80m

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.854 | `MAX(V(c19,pm))` |
| v_c19_min | 6.454 | `MIN(V(c19,pm))` |
| v_pack_max | 6.926 | `MAX(V(cp,pn))` |
| i_chg_max | 3.284 | `MAX(I(Rf2))` |
| soc_morning1 | 0.9826 | `V(soc)` |
| soc_evening7 | 0.7466 | `V(soc)` |
| soc_morning7 | 1.001 | `V(soc)` |
| i_end_of_charge | 0.7263 | `I(Rf2)` |
| t_95pct | 554927.13 | time when `V(soc)=0.95` |
| v_c19_before | 6.52 | `V(c19,pm)` |
| v_c19_after | 6.77 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.854 | `V(c19,pm)` |
| v_c19_1h_later | 6.61 | `V(c19,pm)` |

## week_from_empty

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.855 | `MAX(V(c19,pm))` |
| v_c19_min | 5.062 | `MIN(V(c19,pm))` |
| v_pack_max | 6.929 | `MAX(V(cp,pn))` |
| i_chg_max | 4.173 | `MAX(I(Rf2))` |
| soc_morning1 | 0.5566 | `V(soc)` |
| soc_evening7 | 0.7469 | `V(soc)` |
| soc_morning7 | 1.001 | `V(soc)` |
| i_end_of_charge | 0.7012 | `I(Rf2)` |
| t_95pct | 549750.94 | time when `V(soc)=0.95` |
| v_c19_before | 6.548 | `V(c19,pm)` |
| v_c19_after | 6.736 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.855 | `V(c19,pm)` |
| v_c19_1h_later | 6.638 | `V(c19,pm)` |

## week_ilim_high

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.855 | `MAX(V(c19,pm))` |
| v_c19_min | 6.502 | `MIN(V(c19,pm))` |
| v_pack_max | 6.929 | `MAX(V(cp,pn))` |
| i_chg_max | 3.846 | `MAX(I(Rf2))` |
| soc_morning1 | 1.001 | `V(soc)` |
| soc_evening7 | 0.7469 | `V(soc)` |
| soc_morning7 | 1.001 | `V(soc)` |
| i_end_of_charge | 0.7012 | `I(Rf2)` |
| t_95pct | 549750.94 | time when `V(soc)=0.95` |
| v_c19_before | 6.548 | `V(c19,pm)` |
| v_c19_after | 6.736 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.855 | `V(c19,pm)` |
| v_c19_1h_later | 6.638 | `V(c19,pm)` |

## week_ilim_low

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.855 | `MAX(V(c19,pm))` |
| v_c19_min | 6.502 | `MIN(V(c19,pm))` |
| v_pack_max | 6.929 | `MAX(V(cp,pn))` |
| i_chg_max | 3.47 | `MAX(I(Rf2))` |
| soc_morning1 | 1.001 | `V(soc)` |
| soc_evening7 | 0.7469 | `V(soc)` |
| soc_morning7 | 1.001 | `V(soc)` |
| i_end_of_charge | 0.7012 | `I(Rf2)` |
| t_95pct | 549750.98 | time when `V(soc)=0.95` |
| v_c19_before | 6.548 | `V(c19,pm)` |
| v_c19_after | 6.736 | `V(c19,pm)` |
| v_c19_end_of_charge | 6.855 | `V(c19,pm)` |
| v_c19_1h_later | 6.638 | `V(c19,pm)` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_001 | 0.1581 | `mag(V(c19,pm))` |
| z_1 | 0.1579 | `mag(V(c19,pm))` |
| z_120 | 0.1511 | `mag(V(c19,pm))` |
| z_1k | 0.06666 | `mag(V(c19,pm))` |
| z_20k | 0.03809 | `mag(V(c19,pm))` |

## zout_alone

| Measurement | Value | |
| --- | --- | --- |
| z_001 | 0.1591 | `mag(V(c19,pm))` |
| z_1 | 0.1589 | `mag(V(c19,pm))` |
| z_120 | 0.1589 | `mag(V(c19,pm))` |
| z_1k | 0.1589 | `mag(V(c19,pm))` |
| z_20k | 0.1743 | `mag(V(c19,pm))` |
| z_100k | 0.3918 | `mag(V(c19,pm))` |
