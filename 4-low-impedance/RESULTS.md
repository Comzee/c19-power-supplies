# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## bothfail

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 4.916e-07 | `MAX(V(g))` |
| v_box_max | 7.17 | `MAX(V(fil))` |
| t_fire | 2.0000126 | time when `V(g)=0.7` |
| t_fuse | 2.0003458 | time when `V(f2h)=1` |
| i_scr_max | 205 | `MAX(I(Lscr))` |
| v_in_min | -0.6255 | `MIN(V(in))` |
| i2t_scr | 9.033 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.4 | `MAX(V(c19))` |
| v_c19_min | 6.936e-06 | `MIN(V(c19))` |
| v_pre_max | 8.681 | `MAX(V(pre))` |
| v_c19_end | 8.711e-06 | `V(c19)` |
| p_final_each | 1.655e-13 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## bothfail_126_light

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.01e-07 | `MAX(V(g))` |
| v_box_max | 7.454 | `MAX(V(fil))` |
| t_fire | 2.0000112 | time when `V(g)=0.7` |
| t_fuse | 2.0002591 | time when `V(f2h)=1` |
| i_scr_max | 231.9 | `MAX(I(Lscr))` |
| v_in_min | -0.8731 | `MIN(V(in))` |
| i2t_scr | 8.856 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.48 | `MAX(V(c19))` |
| v_c19_min | -0.0004578 | `MIN(V(c19))` |
| v_pre_max | 9.313 | `MAX(V(pre))` |
| v_c19_end | -0.0004578 | `V(c19)` |
| p_final_each | 4.365e-11 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## bothfail_worst

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.037e-07 | `MAX(V(g))` |
| v_box_max | 7.591 | `MAX(V(fil))` |
| t_fire | 2.0000111 | time when `V(g)=0.7` |
| t_fuse | 2.0002582 | time when `V(f2h)=1` |
| i_scr_max | 233.3 | `MAX(I(Lscr))` |
| v_in_min | -0.904 | `MIN(V(in))` |
| i2t_scr | 8.606 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.886 | `MAX(V(c19))` |
| v_c19_min | 2.868e-05 | `MIN(V(c19))` |
| v_pre_max | 9.412 | `MAX(V(pre))` |
| v_c19_end | 2.878e-05 | `V(c19)` |
| p_final_each | 6.635e-14 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## bothfail_worst_10mohm

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.039e-07 | `MAX(V(g))` |
| v_box_max | 8.547 | `MAX(V(fil))` |
| t_fire | 2.0000102 | time when `V(g)=0.7` |
| t_fuse | 2.0002598 | time when `V(f2h)=1` |
| i_scr_max | 246.7 | `MAX(I(Lscr))` |
| v_in_min | -0.6769 | `MIN(V(in))` |
| i2t_scr | 9.119 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 7.304 | `MAX(V(c19))` |
| v_c19_min | -0.0003392 | `MIN(V(c19))` |
| v_pre_max | 9.832 | `MAX(V(pre))` |
| v_c19_end | -0.0003392 | `V(c19)` |
| p_final_each | 7.257e-11 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## bothfail_worst_10mohm_470u

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.039e-07 | `MAX(V(g))` |
| v_box_max | 8.528 | `MAX(V(fil))` |
| t_fire | 2.0000102 | time when `V(g)=0.7` |
| t_fuse | 2.0002617 | time when `V(f2h)=1` |
| i_scr_max | 246.2 | `MAX(I(Lscr))` |
| v_in_min | -0.65 | `MIN(V(in))` |
| i2t_scr | 9.484 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.882 | `MAX(V(c19))` |
| v_c19_min | -0.0002775 | `MIN(V(c19))` |
| v_pre_max | 9.812 | `MAX(V(pre))` |
| v_c19_end | -0.000257 | `V(c19)` |
| p_final_each | 6.776e-11 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## bothfail_worst_20mohm

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.039e-07 | `MAX(V(g))` |
| v_box_max | 8.216 | `MAX(V(fil))` |
| t_fire | 2.0000104 | time when `V(g)=0.7` |
| t_fuse | 2.0002592 | time when `V(f2h)=1` |
| i_scr_max | 240.5 | `MAX(I(Lscr))` |
| v_in_min | -0.7578 | `MIN(V(in))` |
| i2t_scr | 8.955 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 7.16 | `MAX(V(c19))` |
| v_c19_min | -7.302e-05 | `MIN(V(c19))` |
| v_pre_max | 9.699 | `MAX(V(pre))` |
| v_c19_end | 1.367e-05 | `V(c19)` |
| p_final_each | 1.041e-11 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## calm_mains

| Measurement | Value | |
| --- | --- | --- |
| gate_max | 0.0001579 | `MAX(V(g))` |
| v_pre_max | 7.19 | `MAX(V(pre))` |
| v_box_max | 6.289 | `MAX(V(fil))` |
| v_c19_max | 6.261 | `MAX(V(c19))` |
| v_c19_end | 6.261 | `V(c19)` |

## calm_start

| Measurement | Value | |
| --- | --- | --- |
| gate_max | 0.0002014 | `MAX(V(g))` |
| v_pre_max | 7.19 | `MAX(V(pre))` |
| v_box_max | 6.292 | `MAX(V(fil))` |
| v_c19_max | 6.292 | `MAX(V(c19))` |
| v_c19_end | 6.292 | `V(c19)` |

## calm_steps

| Measurement | Value | |
| --- | --- | --- |
| gate_max | 0.000201 | `MAX(V(g))` |
| v_pre_max | 7.195 | `MAX(V(pre))` |
| v_box_max | 6.292 | `MAX(V(fil))` |
| v_c19_max | 6.292 | `MAX(V(c19))` |
| v_c19_end | 6.283 | `V(c19)` |

## dropout

| Measurement | Value | |
| --- | --- | --- |
| v_c19_min | 6.129 | `MIN(V(c19))` |
| v_raw_min | 11.12 | `MIN(V(raw))` |

## finalfail

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 4.916e-07 | `MAX(V(g))` |
| v_box_max | 6.678 | `MAX(V(fil))` |
| t_fire | 2.0015275 | time when `V(g)=0.7` |
| t_fuse | 2.001863 | time when `V(f2h)=1` |
| i_scr_max | 192.7 | `MAX(I(Lscr))` |
| v_in_min | -0.8477 | `MIN(V(in))` |
| i2t_scr | 8.402 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.625 | `MAX(V(c19))` |
| v_c19_min | -0.000934 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | 9.124e-05 | `V(c19)` |
| p_final_each | 1e-11 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## finalfail_126_light

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.01e-07 | `MAX(V(g))` |
| v_box_max | 6.69 | `MAX(V(fil))` |
| t_fire | 2.000973 | time when `V(g)=0.7` |
| t_fuse | 2.0012207 | time when `V(f2h)=1` |
| i_scr_max | 220.6 | `MAX(I(Lscr))` |
| v_in_min | -1.162 | `MIN(V(in))` |
| i2t_scr | 8.255 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.643 | `MAX(V(c19))` |
| v_c19_min | 0.0002793 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | 0.0002793 | `V(c19)` |
| p_final_each | 6.215e-12 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## finalfail_no_cutoff

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 0 | `MAX(V(g))` |
| v_box_max | 7.174 | `MAX(V(fil))` |
| t_fire | *not reached* | |
| t_fuse | *not reached* | |
| i_scr_max | 1.356e-07 | `MAX(I(Lscr))` |
| v_in_min | 13.4 | `MIN(V(in))` |
| i2t_scr | 1.819e-14 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 7.167 | `MAX(V(c19))` |
| v_c19_min | 6.283 | `MIN(V(c19))` |
| v_pre_max | 7.192 | `MAX(V(pre))` |
| v_c19_end | 7.167 | `V(c19)` |
| p_final_each | 0.002327 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## finalfail_worst

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.037e-07 | `MAX(V(g))` |
| v_box_max | 6.874 | `MAX(V(fil))` |
| t_fire | 2.0003872 | time when `V(g)=0.7` |
| t_fuse | 2.0006325 | time when `V(f2h)=1` |
| i_scr_max | 222.2 | `MAX(I(Lscr))` |
| v_in_min | -1.18 | `MIN(V(in))` |
| i2t_scr | 8.128 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.857 | `MAX(V(c19))` |
| v_c19_min | 0.0002777 | `MIN(V(c19))` |
| v_pre_max | 7.19 | `MAX(V(pre))` |
| v_c19_end | 0.0002789 | `V(c19)` |
| p_final_each | 6.236e-12 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## finalfail_worst_10mohm

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.039e-07 | `MAX(V(g))` |
| v_box_max | 6.874 | `MAX(V(fil))` |
| t_fire | 2.000383 | time when `V(g)=0.7` |
| t_fuse | 2.0006288 | time when `V(f2h)=1` |
| i_scr_max | 223.2 | `MAX(I(Lscr))` |
| v_in_min | -1.168 | `MIN(V(in))` |
| i2t_scr | 8.226 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.856 | `MAX(V(c19))` |
| v_c19_min | 0.0002779 | `MIN(V(c19))` |
| v_pre_max | 7.19 | `MAX(V(pre))` |
| v_c19_end | 0.000279 | `V(c19)` |
| p_final_each | 1.248e-12 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## highmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.112 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_pre_min | 7 | `MIN(V(pre))` |
| headroom_pre | 4.684 | `MIN(V(in)-V(pre))` |
| headroom_final | 0.8396 | `MIN(V(pre)-V(o1))` |
| p_pre | 5.542 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.2309 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| i_each | 0.2751 | `AVG(I(Rb1))` |

## levels

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.151, 6.129, 6.112 | for iload=0.2, iload=0.7, iload=1.1 |
| v_box | 6.159, 6.157, 6.154 | for iload=0.2, iload=0.7, iload=1.1 |
| v_pre_min | 7, 7, 7 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom_pre | 5.794, 4.705, 4.025 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom_final | 0.8396, 0.8396, 0.8396 | for iload=0.2, iload=0.7, iload=1.1 |
| p_pre | 1.289, 3.532, 4.787 | for iload=0.2, iload=0.7, iload=1.1 |
| p_final_each | 0.04203, 0.147, 0.2309 | for iload=0.2, iload=0.7, iload=1.1 |
| i_each | 0.05006, 0.1751, 0.2751 | for iload=0.2, iload=0.7, iload=1.1 |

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
| v_min | 6.09 | `MIN(V(c19))` |
| v_settled | 6.112 | `AVG(V(c19))` |
| v_max_back | 6.173 | `MAX(V(c19))` |
| pp_after_100us | 5.039e-06 | `PP(V(c19))` |
| v_box_min | 6.154 | `MIN(V(fil))` |
| v_box_max | 6.159 | `MAX(V(fil))` |

## lowmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.112 | `AVG(V(c19))` |
| v_box | 6.154 | `AVG(V(fil))` |
| v_pre_min | 7 | `MIN(V(pre))` |
| headroom_pre | 2.711 | `MIN(V(in)-V(pre))` |
| headroom_final | 0.8396 | `MIN(V(pre)-V(o1))` |
| p_pre | 3.281 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.2309 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| i_each | 0.2751 | `AVG(I(Rb1))` |

## mainsoff

| Measurement | Value | |
| --- | --- | --- |
| t_57 | 2.1528531 | time when `V(c19)=5.7` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_reverse_max | -0.08784 | `MAX(V(o1)-V(pre))` |

## noise_box

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 4.17e-07 | `INTEG(V(onoise))` |
| vn_20k | 2.237e-07 | `INTEG(V(onoise))` |

## noise_c19

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 2.472e-07 | `INTEG(V(onoise))` |
| vn_20k | 1.936e-07 | `INTEG(V(onoise))` |

## noise_c19_lt3081_only

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 6.719e-06 | `INTEG(V(onoise))` |
| vn_20k | 5.928e-06 | `INTEG(V(onoise))` |

## prefail

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 4.914e-07 | `MAX(V(g))` |
| v_box_max | 6.157 | `MAX(V(fil))` |
| t_fire | 2.000011 | time when `V(g)=0.7` |
| t_fuse | 2.0003319 | time when `V(f2h)=1` |
| i_scr_max | 208.6 | `MAX(I(Lscr))` |
| v_in_min | -0.7998 | `MIN(V(in))` |
| i2t_scr | 7.622 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.129 | `MAX(V(c19))` |
| v_c19_min | 1.527e-10 | `MIN(V(c19))` |
| v_pre_max | 9.691 | `MAX(V(pre))` |
| v_c19_end | 1.527e-10 | `V(c19)` |
| p_final_each | -2.741e-16 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## prefail_126_light

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.024e-07 | `MAX(V(g))` |
| v_box_max | 6.16 | `MAX(V(fil))` |
| t_fire | 2.00001 | time when `V(g)=0.7` |
| t_fuse | 2.0002513 | time when `V(f2h)=1` |
| i_scr_max | 238.7 | `MAX(I(Lscr))` |
| v_in_min | -1.057 | `MIN(V(in))` |
| i2t_scr | 7.709 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.151 | `MAX(V(c19))` |
| v_c19_min | 1.021e-05 | `MIN(V(c19))` |
| v_pre_max | 10.47 | `MAX(V(pre))` |
| v_c19_end | 1.021e-05 | `V(c19)` |
| p_final_each | 5.391e-12 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## prefail_no_cutoff

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 0 | `MAX(V(g))` |
| v_box_max | 6.292 | `MAX(V(fil))` |
| t_fire | *not reached* | |
| t_fuse | *not reached* | |
| i_scr_max | 1.356e-07 | `MAX(I(Lscr))` |
| v_in_min | 9.979 | `MIN(V(in))` |
| i2t_scr | 1.824e-14 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.283 | `MAX(V(c19))` |
| v_c19_min | 6.283 | `MIN(V(c19))` |
| v_pre_max | 13.54 | `MAX(V(pre))` |
| v_c19_end | 6.283 | `V(c19)` |
| p_final_each | 0.3601 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## prefail_worst

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 5.03e-07 | `MAX(V(g))` |
| v_box_max | 6.292 | `MAX(V(fil))` |
| t_fire | 2.0000099 | time when `V(g)=0.7` |
| t_fuse | 2.0002512 | time when `V(f2h)=1` |
| i_scr_max | 238.9 | `MAX(I(Lscr))` |
| v_in_min | -1.058 | `MIN(V(in))` |
| i2t_scr | 7.712 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.283 | `MAX(V(c19))` |
| v_c19_min | 5.398e-10 | `MIN(V(c19))` |
| v_pre_max | 10.52 | `MAX(V(pre))` |
| v_c19_end | 5.398e-10 | `V(c19)` |
| p_final_each | 6.029e-15 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2263 | `PP(V(raw))` |
| pre_pp | 8.057e-07 | `PP(V(pre))` |
| c19_pp | 5.771e-09 | `PP(V(c19))` |
| 120 Hz in V(raw) | 0.09001 | volts peak |
| 120 Hz in V(pre) | 2.311e-07 | volts peak |
| 120 Hz in V(fil) | 1.528e-10 | volts peak |
| 120 Hz in V(c19) | 1.528e-10 | volts peak |

## set_open

| Measurement | Value | |
| --- | --- | --- |
| gate_before | 4.914e-07 | `MAX(V(g))` |
| v_box_max | 6.662 | `MAX(V(fil))` |
| t_fire | 2.0077197 | time when `V(g)=0.7` |
| t_fuse | 2.0080427 | time when `V(f2h)=1` |
| i_scr_max | 192 | `MAX(I(Lscr))` |
| v_in_min | -0.9592 | `MIN(V(in))` |
| i2t_scr | 7.491 | `INTEG(I(Lscr)*I(Lscr))` |
| v_c19_max | 6.629 | `MAX(V(c19))` |
| v_c19_min | -1.117e-08 | `MIN(V(c19))` |
| v_pre_max | 7 | `MAX(V(pre))` |
| v_c19_end | -1.117e-08 | `V(c19)` |
| p_final_each | -3.179e-14 | `AVG(V(pre)-V(o1))*I(Rb1)` |

## short

| Measurement | Value | |
| --- | --- | --- |
| i_sc | 1.634 | `AVG(I(Rlead))` |
| p_pre | 14.68 | `AVG(V(in)-V(pre))*I(Rf2)` |
| p_final_each | 0.6662 | `AVG(V(pre)-V(o1))*I(Rb1)` |
| v_max_after | 6.128 | `MAX(V(c19))` |
| v_end | 6.128 | `V(c19)` |

## start

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| t_57 | 0.29771199 | time when `V(c19)=5.7` |
| i_f2_max | 1.179 | `MAX(I(Rf2))` |
| p_pre_max | 7.272 | `MAX(V(in)-V(pre))*I(Rf2)` |
| p_final_max | 0.2309 | `MAX(V(pre)-V(o1))*I(Rb1)` |
| i_each_max | 0.2839 | `MAX(I(Rb1))` |
| gate_max | 4.914e-07 | `MAX(V(g))` |
| v_end | 6.112 | `V(c19)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |

## start_fast

| Measurement | Value | |
| --- | --- | --- |
| gate_max | 4.914e-07 | `MAX(V(g))` |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| t_57 | 0.29279084 | time when `V(c19)=5.7` |
| i_f2_max | 1.177 | `MAX(I(Rf2))` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |
| v_end | 6.112 | `V(c19)` |

## start_fast_10mF

| Measurement | Value | |
| --- | --- | --- |
| gate_max | 1.625e-06 | `MAX(V(g))` |
| v_c19_max | 6.112 | `MAX(V(c19))` |
| t_57 | 0.29314499 | time when `V(c19)=5.7` |
| i_f2_max | 1.679 | `MAX(I(Rf2))` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |
| v_end | 6.112 | `V(c19)` |

## start_prefailed

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 1.026 | `MAX(V(c19))` |
| v_pre_max | 7.544 | `MAX(V(pre))` |
| i_scr_max | 133 | `MAX(I(Lscr))` |
| t_fire | 0.019314915 | time when `V(g)=0.7` |
| t_fuse | 0.020446879 | time when `V(f2h)=1` |
| v_c19_end | 1.023e-13 | `V(c19)` |

## start_prefailed_108

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 1.113 | `MAX(V(c19))` |
| v_pre_max | 7.543 | `MAX(V(pre))` |
| i_scr_max | 132.9 | `MAX(I(Lscr))` |
| t_fire | 0.021171611 | time when `V(g)=0.7` |
| t_fuse | 0.022355389 | time when `V(f2h)=1` |
| v_c19_end | 1.766e-13 | `V(c19)` |

## start_prefailed_126_10mohm

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 0.7274 | `MAX(V(c19))` |
| v_pre_max | 7.543 | `MAX(V(pre))` |
| i_scr_max | 138.1 | `MAX(I(Lscr))` |
| t_fire | 0.013920144 | time when `V(g)=0.7` |
| t_fuse | 0.015172115 | time when `V(f2h)=1` |
| v_c19_end | 4.128e-13 | `V(c19)` |

## sweep_c19_cap

| Measurement | Value | |
| --- | --- | --- |
| z_max_to_100k | 0.04552, 0.04631, 0.044, 0.044, 0.044, 0.04397 | for cld=1e-06, cld=1e-05, cld=0.0001, cld=0.00047, cld=0.002, cld=0.01 |
| z_box_max | 0.005004, 0.005004, 0.005004, 0.005004, 0.005004, 0.005 | for cld=1e-06, cld=1e-05, cld=0.0001, cld=0.00047, cld=0.002, cld=0.01 |
| z_1k | 0.04401, 0.04401, 0.04398, 0.04334, 0.03539, 0.01706 | for cld=1e-06, cld=1e-05, cld=0.0001, cld=0.00047, cld=0.002, cld=0.01 |
| z_100k | 0.04552, 0.04631, 0.01853, 0.01442, 0.0141, 0.01406 | for cld=1e-06, cld=1e-05, cld=0.0001, cld=0.00047, cld=0.002, cld=0.01 |

## sweep_c19_ceramic

| Measurement | Value | |
| --- | --- | --- |
| z_max_to_100k | 0.04553, 0.04788, 0.04406, 0.044, 0.044 | for cld=1e-06, cld=1e-05, cld=4.7e-05, cld=0.0001, cld=0.00022 |
| z_box_max | 0.005004, 0.005004, 0.005004, 0.005004, 0.005004 | for cld=1e-06, cld=1e-05, cld=4.7e-05, cld=0.0001, cld=0.00022 |
| z_1k | 0.04401, 0.04401, 0.04401, 0.044, 0.04393 | for cld=1e-06, cld=1e-05, cld=4.7e-05, cld=0.0001, cld=0.00022 |
| z_100k | 0.04553, 0.04788, 0.03162, 0.01573, 0.006891 | for cld=1e-06, cld=1e-05, cld=4.7e-05, cld=0.0001, cld=0.00022 |

## sweep_end_cap_esr

| Measurement | Value | |
| --- | --- | --- |
| z_max_to_100k | 0.04692, 0.04561, 0.04509, 0.06076, 0.09846 | for esr=0.002, esr=0.005, esr=0.012, esr=0.03, esr=0.1 |
| z_box_max | 0.00542, 0.005083, 0.005004, 0.005004, 0.005027 | for esr=0.002, esr=0.005, esr=0.012, esr=0.03, esr=0.1 |
| z_1k | 0.04408, 0.04406, 0.04401, 0.0439, 0.04362 | for esr=0.002, esr=0.005, esr=0.012, esr=0.03, esr=0.1 |
| z_100k | 0.03606, 0.03874, 0.04509, 0.06076, 0.09846 | for esr=0.002, esr=0.005, esr=0.012, esr=0.03, esr=0.1 |

## sweep_end_cap_size

| Measurement | Value | |
| --- | --- | --- |
| z_max_to_100k | 0.06557, 0.05088, 0.04509, 0.04521 | for ce=0.00022, ce=0.00047, ce=0.001, ce=0.0022 |
| z_box_max | 0.00713, 0.005464, 0.005004, 0.005004 | for ce=0.00022, ce=0.00047, ce=0.001, ce=0.0022 |
| z_1k | 0.04405, 0.04406, 0.04401, 0.04363 | for ce=0.00022, ce=0.00047, ce=0.001, ce=0.0022 |
| z_100k | 0.04472, 0.04489, 0.04509, 0.04521 | for ce=0.00022, ce=0.00047, ce=0.001, ce=0.0022 |

## xfer

| Measurement | Value | |
| --- | --- | --- |
| c19_1 | 3.549e-05 | `mag(V(c19))` |
| c19_10 | 9.191e-06 | `mag(V(c19))` |
| c19_120 | 3.804e-07 | `mag(V(c19))` |
| c19_1k | 7.154e-07 | `mag(V(c19))` |
| c19_10k | 3.529e-06 | `mag(V(c19))` |
| c19_20k | 3.989e-06 | `mag(V(c19))` |
| c19_100k | 2.949e-06 | `mag(V(c19))` |
| c19_300k | 2.636e-06 | `mag(V(c19))` |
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
| v_pp | 0.008802 | `PP(V(c19))` |
| 1000 Hz in V(c19) | 0.004401 | volts peak |
| 1000 Hz in V(fil) | 0.0004992 | volts peak |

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
