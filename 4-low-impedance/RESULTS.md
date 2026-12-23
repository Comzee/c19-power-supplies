# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## dropout

| Measurement | Value | |
| --- | --- | --- |
| v_c19_min | 6.129 | `MIN(V(c19))` |
| v_raw_min | 11.24 | `MIN(V(raw))` |

## finalfail

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.922 | `MAX(V(c19))` |
| v_c19_min | 6.129 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | 6.922 | `V(c19)` |
| p_final_each | 0.02561 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## finalfail_light

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.977 | `MAX(V(c19))` |
| v_c19_min | 6.151 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | 6.977 | `V(c19)` |
| p_final_each | 0.002327 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## highmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.112 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_pre_min | 7 | `MIN(V(pre))` |
| headroom_pre | 5.04 | `MIN(V(in)-V(pre))` |
| headroom_final | 0.8396 | `MIN(V(pre)-V(o1))` |
| p_pre | 5.967 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.2309 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| i_each | 0.275 | `AVG(I(Rb1))` |

## levels

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.151, 6.129, 6.112 | for iload=0.2, iload=0.7, iload=1.1 |
| v_box | 6.159, 6.157, 6.154 | for iload=0.2, iload=0.7, iload=1.1 |
| v_pre_min | 7, 7, 7 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom_pre | 5.492, 4.82, 4.395 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom_final | 0.8396, 0.8396, 0.8396 | for iload=0.2, iload=0.7, iload=1.1 |
| p_pre | 1.219, 3.62, 5.229 | for iload=0.2, iload=0.7, iload=1.1 |
| p_final_each | 0.04198, 0.1469, 0.2309 | for iload=0.2, iload=0.7, iload=1.1 |
| i_each | 0.05, 0.175, 0.275 | for iload=0.2, iload=0.7, iload=1.1 |

## loadstep

| Measurement | Value | |
| --- | --- | --- |
| v_before | 6.151 | `AVG(V(c19))` |
| v_min | 6.112 | `MIN(V(c19))` |
| v_settled | 6.112 | `AVG(V(c19))` |
| v_max_back | 6.151 | `MAX(V(c19))` |
| v_box_min | 6.154 | `MIN(V(fil))` |
| v_dip_20us | 6.129 | `MIN(V(c19))` |

## loadstep_alone

| Measurement | Value | |
| --- | --- | --- |
| v_before | 6.151 | `AVG(V(c19))` |
| v_min | 6.089 | `MIN(V(c19))` |
| v_settled | 6.112 | `AVG(V(c19))` |
| v_max_back | 6.173 | `MAX(V(c19))` |
| pp_after_100us | 0.001692 | `PP(V(c19))` |
| v_box_min | 6.154 | `MIN(V(fil))` |
| v_box_max | 6.159 | `MAX(V(fil))` |

## lowmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.112 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_pre_min | 7 | `MIN(V(pre))` |
| headroom_pre | 3.107 | `MIN(V(in)-V(pre))` |
| headroom_final | 0.8396 | `MIN(V(pre)-V(o1))` |
| p_pre | 3.756 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.2309 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| i_each | 0.275 | `AVG(I(Rb1))` |

## mainsoff

| Measurement | Value | |
| --- | --- | --- |
| t_57 | 2.1563701 | time when `V(c19)=5.7` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_reverse_max | -0.08785 | `MAX(V(o1)-V(pre))` |

## noise_box

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 3.751e-07 | `INTEG(V(onoise))` |
| vn_20k | 1.739e-07 | `INTEG(V(onoise))` |

## noise_c19

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 1.686e-07 | `INTEG(V(onoise))` |
| vn_20k | 1.35e-07 | `INTEG(V(onoise))` |

## noise_c19_lt3081_only

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 6.719e-06 | `INTEG(V(onoise))` |
| vn_20k | 5.928e-06 | `INTEG(V(onoise))` |

## prefail_120

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_c19_min | 6.129 | `MIN(V(c19))` |
| v_pre_max | 12.03 | `MAX(V(pre))` |
| v_c19_end | 6.129 | `V(c19)` |
| p_final_each | 1.005 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## prefail_126_light

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.151 | `MAX(V(c19))` |
| v_c19_min | 6.151 | `MIN(V(c19))` |
| v_pre_max | 13.22 | `MAX(V(pre))` |
| v_c19_end | 6.151 | `V(c19)` |
| p_final_each | 0.3507 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2521 | `PP(V(raw))` |
| pre_pp | 9.821e-07 | `PP(V(pre))` |
| c19_pp | 3.158e-08 | `PP(V(c19))` |
| 120 Hz in V(raw) | 0.09398 | volts peak |
| 120 Hz in V(pre) | 2.393e-07 | volts peak |
| 120 Hz in V(fil) | 1.371e-09 | volts peak |
| 120 Hz in V(c19) | 1.372e-09 | volts peak |

## set_open

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.828 | `MAX(V(c19))` |
| v_c19_min | 6.129 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | 6.828 | `V(c19)` |
| p_final_each | 0.02465 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## short

| Measurement | Value | |
| --- | --- | --- |
| i_sc | 1.634 | `AVG(I(Rlead))` |
| p_pre | 15.82 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.6677 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| v_max_after | 6.129 | `MAX(V(c19))` |
| v_end | 6.129 | `V(c19)` |

## start

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| t_57 | 0.45929387 | time when `V(c19)=5.7` |
| i_f2_max | 1.164 | `MAX(I(Rf2))` |
| p_pre_max | 6.472 | `MAX(V(in)-V(pre))*I(Rf2)` |
| p_final_max | 0.3246 | `MAX(V(pre)-V(o1))*I(Rb1)` |
| i_each_max | 0.2804 | `MAX(I(Rb1))` |
| v_end | 6.112 | `V(c19)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |

## xfer

| Measurement | Value | |
| --- | --- | --- |
| c19_1 | 2.96e-05 | `mag(V(c19))` |
| c19_10 | 5.672e-06 | `mag(V(c19))` |
| c19_120 | 2.772e-07 | `mag(V(c19))` |
| c19_1k | 7.065e-07 | `mag(V(c19))` |
| c19_10k | 3.532e-06 | `mag(V(c19))` |
| c19_20k | 3.992e-06 | `mag(V(c19))` |
| c19_100k | 2.95e-06 | `mag(V(c19))` |
| c19_300k | 2.637e-06 | `mag(V(c19))` |
| c19_1m | 2.023e-06 | `mag(V(c19))` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.044 | `mag(V(c19))` |
| z_10 | 0.044 | `mag(V(c19))` |
| z_120 | 0.04369 | `mag(V(c19))` |
| z_1k | 0.0336 | `mag(V(c19))` |
| z_10k | 0.0236 | `mag(V(c19))` |
| z_20k | 0.02321 | `mag(V(c19))` |
| z_100k | 0.02414 | `mag(V(c19))` |
| z_300k | 0.03089 | `mag(V(c19))` |
| z_1m | 0.04492 | `mag(V(c19))` |

## zout_1k_check

| Measurement | Value | |
| --- | --- | --- |
| v_pp | 0.00881 | `PP(V(c19))` |
| 1000 Hz in V(c19) | 0.004401 | volts peak |
| 1000 Hz in V(fil) | 0.0004993 | volts peak |

## zout_box

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.005005 | `mag(V(fil))` |
| z_10 | 0.005004 | `mag(V(fil))` |
| z_120 | 0.005004 | `mag(V(fil))` |
| z_1k | 0.004987 | `mag(V(fil))` |
| z_10k | 0.004219 | `mag(V(fil))` |
| z_20k | 0.004605 | `mag(V(fil))` |
| z_100k | 0.006154 | `mag(V(fil))` |
| z_300k | 0.006399 | `mag(V(fil))` |
| z_1m | 0.007086 | `mag(V(fil))` |

## zout_plug

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.044 | `mag(V(c19))` |
| z_10 | 0.044 | `mag(V(c19))` |
| z_120 | 0.044 | `mag(V(c19))` |
| z_1k | 0.04401 | `mag(V(c19))` |
| z_10k | 0.0439 | `mag(V(c19))` |
| z_20k | 0.04304 | `mag(V(c19))` |
| z_100k | 0.04509 | `mag(V(c19))` |
| z_300k | 0.06427 | `mag(V(c19))` |
| z_1m | 0.1674 | `mag(V(c19))` |

## zout_plug_lt3081_only

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.042 | `mag(V(c19))` |
| z_10 | 0.042 | `mag(V(c19))` |
| z_120 | 0.042 | `mag(V(c19))` |
| z_1k | 0.04203 | `mag(V(c19))` |
| z_10k | 0.04338 | `mag(V(c19))` |
| z_20k | 0.04324 | `mag(V(c19))` |
| z_100k | 0.04513 | `mag(V(c19))` |
| z_300k | 0.06427 | `mag(V(c19))` |
| z_1m | 0.1674 | `mag(V(c19))` |

## zout_plug_no_end_cap

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.044 | `mag(V(c19))` |
| z_10 | 0.044 | `mag(V(c19))` |
| z_120 | 0.044 | `mag(V(c19))` |
| z_1k | 0.04402 | `mag(V(c19))` |
| z_10k | 0.04575 | `mag(V(c19))` |
| z_20k | 0.05028 | `mag(V(c19))` |
| z_100k | 0.1221 | `mag(V(c19))` |
| z_300k | 0.3427 | `mag(V(c19))` |
| z_1m | 1.132 | `mag(V(c19))` |
