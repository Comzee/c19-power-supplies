# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## adapter_high

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.432e-09 | `MAX(V(g))` |
| v_c19 | 6.111 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_in | 7.51 | `AVG(V(in))` |
| headroom | 1.35 | `MIN(V(in)-V(o1))` |
| p_each | 0.3713 | `AVG(V(in)-V(o1))*I(Rb1)` |
| i_each | 0.2751 | `AVG(I(Rb1))` |
| i_adapter | 1.14 | `AVG(I(Rcab))` |
| p_box | 2.139 | `AVG(V(sp,sm)*I(Rcab)-V(c19)*I(Rlead))` |

## adapter_low

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 6.163e-08 | `MAX(V(g))` |
| v_c19 | 6.111 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_in | 6.76 | `AVG(V(in))` |
| headroom | 0.5998 | `MIN(V(in)-V(o1))` |
| p_each | 0.165 | `AVG(V(in)-V(o1))*I(Rb1)` |
| i_each | 0.2751 | `AVG(I(Rb1))` |
| i_adapter | 1.14 | `AVG(I(Rcab))` |
| p_box | 1.28 | `AVG(V(sp,sm)*I(Rcab)-V(c19)*I(Rlead))` |

## adapter_off

| Measurement | Value | |
| --- | --- | --- |
| t_57 | 0.14257964 | time when `V(c19)=5.7` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_reverse_max | 1.55e-08 | `MAX(V(o1)-V(in))` |

## adapter_runaway

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.781e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_box_max | 6.157 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | *not reached* | |
| i_scr_max | 1.251e-10 | `MAX(I(Vscr))` |
| i2t_scr | 2.061e-20 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | *not reached* | |
| v_c19_end | 6.129 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 0.7187 | `AVG(V(in)-V(o1))*I(Rb1)` |

## adapter_runaway_and_short

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.771e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 6.874 | `MAX(V(c19))` |
| v_box_max | 7.881 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.40006567 | time when `V(g)=0.7` |
| i_scr_max | 299.2 | `MAX(I(Vscr))` |
| i2t_scr | 2.853 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40022798 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## cm

| Measurement | Value | |
| --- | --- | --- |
| i_60 | 1.885e-07 | `mag(I(Lh))` |
| i_120 | 3.77e-07 | `mag(I(Lh))` |
| i_10k | 3.204e-05 | `mag(I(Lh))` |
| i_25k | 8.82e-05 | `mag(I(Lh))` |
| i_65k | 0.000282 | `mag(I(Lh))` |
| i_100k | 0.0002712 | `mag(I(Lh))` |
| i_130k | 0.0002416 | `mag(I(Lh))` |
| i_300k | 0.0002195 | `mag(I(Lh))` |
| i_1m | 0.0004182 | `mag(I(Lh))` |
| i_10m | 0.0001212 | `mag(I(Lh))` |
| i_peak_below_200k | 0.000294 | `MAX(mag(I(Lh)))` |

## cm_no_choke

| Measurement | Value | |
| --- | --- | --- |
| i_60 | 1.885e-07 | `mag(I(Lh))` |
| i_120 | 3.77e-07 | `mag(I(Lh))` |
| i_10k | 3.142e-05 | `mag(I(Lh))` |
| i_25k | 7.854e-05 | `mag(I(Lh))` |
| i_65k | 0.0002042 | `mag(I(Lh))` |
| i_100k | 0.0003142 | `mag(I(Lh))` |
| i_130k | 0.0004085 | `mag(I(Lh))` |
| i_300k | 0.0009442 | `mag(I(Lh))` |
| i_1m | 0.003205 | `mag(I(Lh))` |
| i_10m | 0.03236 | `mag(I(Lh))` |
| i_peak_below_200k | 0.0006288 | `MAX(mag(I(Lh)))` |

## cm_spread

| Measurement | Value | |
| --- | --- | --- |
| i_60 | 1.508e-07, 4.147e-07 | for cy=4e-10, cy=1.1e-09 |
| i_120 | 3.016e-07, 8.294e-07 | for cy=4e-10, cy=1.1e-09 |
| i_10k | 2.553e-05, 7.219e-05 | for cy=4e-10, cy=1.1e-09 |
| i_25k | 6.888e-05, 0.0002267 | for cy=4e-10, cy=1.1e-09 |
| i_65k | 0.0002196, 0.0004399 | for cy=4e-10, cy=1.1e-09 |
| i_100k | 0.0002466, 0.0002914 | for cy=4e-10, cy=1.1e-09 |
| i_130k | 0.0002295, 0.0002524 | for cy=4e-10, cy=1.1e-09 |
| i_300k | 0.0002133, 0.0002319 | for cy=4e-10, cy=1.1e-09 |
| i_1m | 0.0004063, 0.0004461 | for cy=4e-10, cy=1.1e-09 |
| i_10m | 0.0001213, 0.0001211 | for cy=4e-10, cy=1.1e-09 |
| i_peak_below_200k | 0.0002498, 0.0005593 | for cy=4e-10, cy=1.1e-09 |

## cm_undamped

| Measurement | Value | |
| --- | --- | --- |
| i_60 | 1.885e-07 | `mag(I(Lh))` |
| i_120 | 3.77e-07 | `mag(I(Lh))` |
| i_10k | 3.205e-05 | `mag(I(Lh))` |
| i_25k | 8.978e-05 | `mag(I(Lh))` |
| i_65k | 0.001928 | `mag(I(Lh))` |
| i_100k | 0.0001947 | `mag(I(Lh))` |
| i_130k | 8.853e-05 | `mag(I(Lh))` |
| i_300k | 6.377e-05 | `mag(I(Lh))` |
| i_1m | 0.0003585 | `mag(I(Lh))` |
| i_10m | 0.0001214 | `mag(I(Lh))` |
| i_peak_below_200k | 0.002531 | `MAX(mag(I(Lh)))` |

## filter

| Measurement | Value | |
| --- | --- | --- |
| in_1 | 0.9993 | `mag(V(in))` |
| in_10 | 0.952 | `mag(V(in))` |
| in_120 | 0.2493 | `mag(V(in))` |
| in_1k | 0.02668 | `mag(V(in))` |
| in_10k | 0.00228 | `mag(V(in))` |
| in_25k | 0.0006353 | `mag(V(in))` |
| in_65k | 0.0001357 | `mag(V(in))` |
| in_100k | 7.266e-05 | `mag(V(in))` |
| in_130k | 5.289e-05 | `mag(V(in))` |
| in_300k | 2.736e-05 | `mag(V(in))` |
| in_1m | 3.176e-05 | `mag(V(in))` |
| c19_1 | 3.533e-05 | `mag(V(c19))` |
| c19_10 | 8.714e-06 | `mag(V(c19))` |
| c19_120 | 9.419e-08 | `mag(V(c19))` |
| c19_1k | 1.875e-08 | `mag(V(c19))` |
| c19_10k | 7.883e-09 | `mag(V(c19))` |
| c19_25k | 2.413e-09 | `mag(V(c19))` |
| c19_65k | 4.22e-10 | `mag(V(c19))` |
| c19_100k | 2.092e-10 | `mag(V(c19))` |
| c19_130k | 1.469e-10 | `mag(V(c19))` |
| c19_300k | 7.179e-11 | `mag(V(c19))` |
| c19_1m | 6.421e-11 | `mag(V(c19))` |

## finalfail

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.771e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 6.696 | `MAX(V(c19))` |
| v_box_max | 6.798 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.10040321 | time when `V(g)=0.7` |
| i_scr_max | 231.3 | `MAX(I(Vscr))` |
| i2t_scr | 3.037 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10073735 | time when `V(f1h)=1` |
| v_c19_end | 3.512e-06 | `V(c19)` |
| v_in_max | 7.545 | `MAX(V(in))` |
| p_each_end | 1.21e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_c19_2000u_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.817e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 6.861 | `MAX(V(c19))` |
| v_box_max | 7.015 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.10027615 | time when `V(g)=0.7` |
| i_scr_max | 244.7 | `MAX(I(Vscr))` |
| i2t_scr | 3.064 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.1005643 | time when `V(f1h)=1` |
| v_c19_end | 1.323e-05 | `V(c19)` |
| v_in_max | 7.805 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_c19_470u

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.685e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 6.898 | `MAX(V(c19))` |
| v_box_max | 6.993 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.10014814 | time when `V(g)=0.7` |
| i_scr_max | 244.9 | `MAX(I(Vscr))` |
| i2t_scr | 2.715 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10042988 | time when `V(f1h)=1` |
| v_c19_end | 1.322e-05 | `V(c19)` |
| v_in_max | 7.805 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_c19_470u_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.871e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 7.045 | `MAX(V(c19))` |
| v_box_max | 7.124 | `MAX(V(fil))` |
| t_fire | 0.1001959 | time when `V(g)=0.7` |
| i_scr_max | 247.3 | `MAX(I(Vscr))` |
| i2t_scr | 2.756 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10047893 | time when `V(f1h)=1` |
| v_c19_end | 1.322e-05 | `V(c19)` |
| v_in_max | 7.827 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_c19_none

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.989e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 7.038 | `MAX(V(c19))` |
| v_box_max | 7.072 | `MAX(V(fil))` |
| t_fire | 0.10012212 | time when `V(g)=0.7` |
| i_scr_max | 246.7 | `MAX(I(Vscr))` |
| i2t_scr | 2.472 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10039937 | time when `V(f1h)=1` |
| v_c19_end | 1.322e-05 | `V(c19)` |
| v_in_max | 7.815 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_c19_none_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.729e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 7.173 | `MAX(V(c19))` |
| v_box_max | 7.201 | `MAX(V(fil))` |
| t_fire | 0.10015751 | time when `V(g)=0.7` |
| i_scr_max | 248.9 | `MAX(I(Vscr))` |
| i2t_scr | 2.503 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10043566 | time when `V(f1h)=1` |
| v_c19_end | 1.322e-05 | `V(c19)` |
| v_in_max | 7.805 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_high_light

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 9.896e-09 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 6.714 | `MAX(V(c19))` |
| v_box_max | 6.893 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.10018504 | time when `V(g)=0.7` |
| i_scr_max | 242.8 | `MAX(I(Vscr))` |
| i2t_scr | 3.004 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.10047081 | time when `V(f1h)=1` |
| v_c19_end | 1.323e-05 | `V(c19)` |
| v_in_max | 7.81 | `MAX(V(in))` |
| p_each_end | 1.401e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_low

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 4.581e-08 | `MAX(V(g))` |
| v_c19_before | 6.111 | `AVG(V(c19))` |
| v_c19_max | 6.641 | `MAX(V(c19))` |
| v_box_max | 6.684 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | *not reached* | |
| i_scr_max | 8.629e-11 | `MAX(I(Vscr))` |
| i2t_scr | 9.008e-21 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | *not reached* | |
| v_c19_end | 6.641 | `V(c19)` |
| v_in_max | 7.758 | `MAX(V(in))` |
| p_each_end | 0.06227 | `AVG(V(in)-V(o1))*I(Rb1)` |

## finalfail_no_crowbar

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 0 | `MAX(V(g))` |
| v_c19_before | 6.151 | `AVG(V(c19))` |
| v_c19_max | 7.778 | `MAX(V(c19))` |
| v_box_max | 7.786 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | *not reached* | |
| i_scr_max | 7.81e-06 | `MAX(I(Vscr))` |
| i2t_scr | 8.517e-11 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | *not reached* | |
| v_c19_end | 7.778 | `V(c19)` |
| v_in_max | 7.81 | `MAX(V(in))` |
| p_each_end | 0.002327 | `AVG(V(in)-V(o1))*I(Rb1)` |

## levels

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.816e-09, 8.754e-09, 2.361e-08 | for iload=0.2, iload=0.7, iload=1.1 |
| v_c19 | 6.151, 6.129, 6.111 | for iload=0.2, iload=0.7, iload=1.1 |
| v_box | 6.159, 6.156, 6.154 | for iload=0.2, iload=0.7, iload=1.1 |
| v_in | 7.43, 7.266, 7.135 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom | 1.27, 1.106, 0.9748 | for iload=0.2, iload=0.7, iload=1.1 |
| p_each | 0.06359, 0.1936, 0.2681 | for iload=0.2, iload=0.7, iload=1.1 |
| i_each | 0.05006, 0.1751, 0.2751 | for iload=0.2, iload=0.7, iload=1.1 |
| i_adapter | 0.2184, 0.7303, 1.14 | for iload=0.2, iload=0.7, iload=1.1 |
| p_box | 0.4033, 1.139, 1.709 | for iload=0.2, iload=0.7, iload=1.1 |

## loadstep

| Measurement | Value | |
| --- | --- | --- |
| v_before | 6.151 | `AVG(V(c19))` |
| v_min | 6.111 | `MIN(V(c19))` |
| v_settled | 6.112 | `AVG(V(c19))` |
| v_max_back | 6.151 | `MAX(V(c19))` |
| v_box_min | 6.154 | `MIN(V(fil))` |
| v_in_min | 7.135 | `MIN(V(in))` |

## loadstep_alone

| Measurement | Value | |
| --- | --- | --- |
| v_before | 6.151 | `AVG(V(c19))` |
| v_min | 6.09 | `MIN(V(c19))` |
| v_settled | 6.112 | `AVG(V(c19))` |
| v_max_back | 6.173 | `MAX(V(c19))` |
| v_box_min | 6.154 | `MIN(V(fil))` |
| v_in_min | 7.135 | `MIN(V(in))` |
| pp_after_100us | 4.318e-05 | `PP(V(c19))` |

## noise_box

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 4.171e-07 | `INTEG(V(onoise))` |
| vn_20k | 2.237e-07 | `INTEG(V(onoise))` |

## noise_c19

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 2.472e-07 | `INTEG(V(onoise))` |
| vn_20k | 1.936e-07 | `INTEG(V(onoise))` |

## replug

| Measurement | Value | |
| --- | --- | --- |
| i_adapter_max | 4.75 | `MAX(I(Rcab))` |
| hiccup | 1e-05 | `MAX(V(hs))` |
| t_57 | 1.8849865 | time when `V(c19)=5.7` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| p_q1_max | 2.713 | `MAX(V(b,raw)*I(L2))` |
| e_q1 | 1.593 | `INTEG(V(b,raw)*I(L2))` |
| f1_melt_fraction | 0 | `MAX(V(f1h))` |
| crowbar_gate | 6.12e-05 | `MAX(V(g))` |
| v_c19_min | 9.98e-08 | `MIN(V(c19))` |
| v_end | 6.129 | `V(c19)` |
| t_back | 6.2509579 | time when `V(c19)=5.7` |

## ripple_130k

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.0003751 | `PP(V(raw))` |
| in_pp | 0.0003674 | `PP(V(in))` |
| c19_pp | 3.973e-06 | `PP(V(c19))` |
| 130000 Hz in V(raw) | 6.316e-06 | volts peak |
| 130000 Hz in V(in) | 2.109e-06 | volts peak |
| 130000 Hz in V(c19) | 4.833e-09 | volts peak |

## ripple_1k_burst

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.001713 | `PP(V(raw))` |
| in_pp | 0.00171 | `PP(V(in))` |
| c19_pp | 7.76e-06 | `PP(V(c19))` |
| 1000 Hz in V(raw) | 0.0008819 | volts peak |
| 1000 Hz in V(in) | 0.0008811 | volts peak |
| 1000 Hz in V(c19) | 1.232e-07 | volts peak |

## ripple_25k

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.0004204 | `PP(V(raw))` |
| in_pp | 0.0004025 | `PP(V(in))` |
| c19_pp | 3.973e-06 | `PP(V(c19))` |
| 25000 Hz in V(raw) | 3.278e-05 | volts peak |
| 25000 Hz in V(in) | 2.271e-05 | volts peak |
| 25000 Hz in V(c19) | 2.514e-08 | volts peak |

## ripple_65k

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.000385 | `PP(V(raw))` |
| in_pp | 0.0003722 | `PP(V(in))` |
| c19_pp | 3.974e-06 | `PP(V(c19))` |
| 65000 Hz in V(raw) | 1.215e-05 | volts peak |
| 65000 Hz in V(in) | 5.153e-06 | volts peak |
| 65000 Hz in V(c19) | 9.67e-09 | volts peak |

## runaway_short_c19_2000u_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.811e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 6.999 | `MAX(V(c19))` |
| v_box_max | 7.881 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.40008425 | time when `V(g)=0.7` |
| i_scr_max | 301.4 | `MAX(I(Vscr))` |
| i2t_scr | 2.888 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40024659 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## runaway_short_c19_470u

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.547e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 7.114 | `MAX(V(c19))` |
| v_box_max | 7.881 | `MAX(V(fil))` |
| t_fire | 0.40006236 | time when `V(g)=0.7` |
| i_scr_max | 300.9 | `MAX(I(Vscr))` |
| i2t_scr | 2.713 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40022456 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## runaway_short_c19_470u_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.593e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 7.3 | `MAX(V(c19))` |
| v_box_max | 7.881 | `MAX(V(fil))` |
| t_fire | 0.40007814 | time when `V(g)=0.7` |
| i_scr_max | 303.9 | `MAX(I(Vscr))` |
| i2t_scr | 2.761 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40024063 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## runaway_short_c19_none

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.58e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 7.462 | `MAX(V(c19))` |
| v_box_max | 7.889 | `MAX(V(fil))` |
| t_fire | 0.40005495 | time when `V(g)=0.7` |
| i_scr_max | 303.8 | `MAX(I(Vscr))` |
| i2t_scr | 2.579 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40021654 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## runaway_short_c19_none_late

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.592e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 7.661 | `MAX(V(c19))` |
| v_box_max | 7.889 | `MAX(V(fil))` |
| t_fire | 0.40006784 | time when `V(g)=0.7` |
| i_scr_max | 307.2 | `MAX(I(Vscr))` |
| i2t_scr | 2.624 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.40022973 | time when `V(f1h)=1` |
| v_c19_end | 5.654e-06 | `V(c19)` |
| v_in_max | 10.27 | `MAX(V(in))` |
| p_each_end | 3.135e-14 | `AVG(V(in)-V(o1))*I(Rb1)` |

## set_open

| Measurement | Value | |
| --- | --- | --- |
| v_gate_before | 8.826e-09 | `MAX(V(g))` |
| v_c19_before | 6.129 | `AVG(V(c19))` |
| v_c19_max | 6.726 | `MAX(V(c19))` |
| v_box_max | 6.759 | `MAX(V(fil))` |
| t_over_7 | *not reached* | |
| t_fire | 0.1092076 | time when `V(g)=0.7` |
| i_scr_max | 212.1 | `MAX(I(Vscr))` |
| i2t_scr | 1.512 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 0.1095101 | time when `V(f1h)=1` |
| v_c19_end | 2.029e-05 | `V(c19)` |
| v_in_max | 7.506 | `MAX(V(in))` |
| p_each_end | 4.062e-07 | `AVG(V(in)-V(o1))*I(Rb1)` |

## short

| Measurement | Value | |
| --- | --- | --- |
| i_sc_100ms | 2.428 | `AVG(I(Rlead))` |
| i_sc_avg | 2.428 | `AVG(I(Rlead))` |
| p_each | 3.975 | `AVG(V(in)-V(o1))*I(Rb1)` |
| f1_melt_fraction | 0.0007449 | `MAX(V(f1h))` |
| hiccup | 1e-05 | `MAX(V(hs))` |
| crowbar_gate | 0.007808 | `MAX(V(g))` |
| v_max_after | 6.129 | `MAX(V(c19))` |
| v_end | 6.129 | `V(c19)` |

## start

| Measurement | Value | |
| --- | --- | --- |
| i_adapter_max | 1.368 | `MAX(I(Rcab))` |
| hiccup | 1e-05 | `MAX(V(hs))` |
| t_57 | 1.9445465 | time when `V(c19)=5.7` |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| p_q1_max | 3.582 | `MAX(V(b,raw)*I(L2))` |
| e_q1 | 2.156 | `INTEG(V(b,raw)*I(L2))` |
| f1_melt_fraction | 0 | `MAX(V(f1h))` |
| crowbar_gate | 0.00291 | `MAX(V(g))` |
| v_end | 6.112 | `V(c19)` |

## start_no_softstart

| Measurement | Value | |
| --- | --- | --- |
| i_adapter_max | 4.533 | `MAX(I(Rcab))` |
| hiccup | 1e-05 | `MAX(V(hs))` |
| t_57 | 0.26344997 | time when `V(c19)=5.7` |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| p_q1_max | 0.5138 | `MAX(V(b,raw)*I(L2))` |
| e_q1 | 0.2075 | `INTEG(V(b,raw)*I(L2))` |
| f1_melt_fraction | 0 | `MAX(V(f1h))` |
| crowbar_gate | 5.187e-06 | `MAX(V(g))` |
| v_end | 6.112 | `V(c19)` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.044 | `mag(V(c19))` |
| z_10 | 0.044 | `mag(V(c19))` |
| z_120 | 0.04369 | `mag(V(c19))` |
| z_1k | 0.0336 | `mag(V(c19))` |
| z_10k | 0.0236 | `mag(V(c19))` |
| z_25k | 0.02314 | `mag(V(c19))` |
| z_65k | 0.02344 | `mag(V(c19))` |
| z_100k | 0.02414 | `mag(V(c19))` |
| z_130k | 0.02493 | `mag(V(c19))` |
| z_300k | 0.03089 | `mag(V(c19))` |
| z_1m | 0.04492 | `mag(V(c19))` |

## zout_box

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.004996 | `mag(V(fil))` |
| z_10 | 0.005006 | `mag(V(fil))` |
| z_120 | 0.005004 | `mag(V(fil))` |
| z_1k | 0.004986 | `mag(V(fil))` |
| z_10k | 0.004218 | `mag(V(fil))` |
| z_25k | 0.004914 | `mag(V(fil))` |
| z_65k | 0.005961 | `mag(V(fil))` |
| z_100k | 0.006144 | `mag(V(fil))` |
| z_130k | 0.006201 | `mag(V(fil))` |
| z_300k | 0.006391 | `mag(V(fil))` |
| z_1m | 0.00709 | `mag(V(fil))` |

## zout_plug

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.044 | `mag(V(c19))` |
| z_10 | 0.04401 | `mag(V(c19))` |
| z_120 | 0.044 | `mag(V(c19))` |
| z_1k | 0.04401 | `mag(V(c19))` |
| z_10k | 0.0439 | `mag(V(c19))` |
| z_25k | 0.04283 | `mag(V(c19))` |
| z_65k | 0.04343 | `mag(V(c19))` |
| z_100k | 0.04509 | `mag(V(c19))` |
| z_130k | 0.04705 | `mag(V(c19))` |
| z_300k | 0.06427 | `mag(V(c19))` |
| z_1m | 0.1674 | `mag(V(c19))` |
