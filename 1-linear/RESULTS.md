# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## antek_levels

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.144 | `AVG(V(c19))` |
| v_raw_min | 9.81 | `MIN(V(raw))` |
| v_raw_avg | 9.93 | `AVG(V(raw))` |
| headroom_min | 3.438 | `MIN(V(in)-V(out))` |
| p_reg | 2.515 | `AVG(V(in)-V(out))*I(Rf2)` |
| i_winding_rms | 1.094 | `RMS(I(Rw1))` |
| i_res_rms | 0.6871 | `RMS(I(C1))` |
| i_f2 | 0.7069 | `RMS(I(Rf2))` |

## antek_lowmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.026 | `AVG(V(c19))` |
| v_raw_min | 8.388 | `MIN(V(raw))` |
| v_raw_avg | 8.564 | `AVG(V(raw))` |
| headroom_min | 2.004 | `MIN(V(in)-V(out))` |
| p_reg | 2.413 | `AVG(V(in)-V(out))*I(Rf2)` |
| i_winding_rms | 1.563 | `RMS(I(Rw1))` |
| i_res_rms | 0.9555 | `RMS(I(C1))` |
| i_f2 | 1.107 | `RMS(I(Rf2))` |

## antek_ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2435 | `PP(V(raw))` |
| out_pp | 9.204e-07 | `PP(V(out))` |
| c19_pp | 8.793e-08 | `PP(V(c19))` |
| 120 Hz in V(raw) | 0.09073 | volts peak |
| 120 Hz in V(out) | 2.526e-07 | volts peak |
| 120 Hz in V(fil) | 3.559e-08 | volts peak |
| 120 Hz in V(c19) | 3.508e-08 | volts peak |

## dropout

| Measurement | Value | |
| --- | --- | --- |
| v_c19_min | 6.144 | `MIN(V(c19))` |
| v_raw_min | 11.29 | `MIN(V(raw))` |

## false_trip

| Measurement | Value | |
| --- | --- | --- |
| v_out_max | 6.35 | `MAX(V(out))` |
| v_c19_max | 6.144 | `MAX(V(c19))` |
| t_fire | 3.0000053 | time when `V(g)=0.7` |
| i_scr_max | 206.4 | `MAX(I(Vscr))` |
| i2t_scr | 10.06 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 3.0002352 | time when `V(f2h)=0.95` |
| i_f2_max | 193.8 | `MAX(I(Rf2))` |
| i_dr_max | 18.54 | `MAX(I(Dr))` |
| v_c19_end | 0.0001976 | `V(c19)` |

## highmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.026 | `AVG(V(c19))` |
| v_raw_min | 12.11 | `MIN(V(raw))` |
| v_raw_avg | 12.29 | `AVG(V(raw))` |
| headroom_min | 5.724 | `MIN(V(in)-V(out))` |
| p_reg | 6.536 | `AVG(V(in)-V(out))*I(Rf2)` |
| i_winding_rms | 1.608 | `RMS(I(Rw1))` |
| i_res_rms | 0.9919 | `RMS(I(C1))` |
| i_f2 | 1.107 | `RMS(I(Rf2))` |

## levels

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.291, 6.144, 6.026 | for iload=0.2, iload=0.7, iload=1.1 |
| v_raw_min | 12.52, 11.87, 11.46 | for iload=0.2, iload=0.7, iload=1.1 |
| v_raw_avg | 12.56, 11.99, 11.64 | for iload=0.2, iload=0.7, iload=1.1 |
| headroom_min | 6.165, 5.498, 5.079 | for iload=0.2, iload=0.7, iload=1.1 |
| p_reg | 1.283, 3.972, 5.821 | for iload=0.2, iload=0.7, iload=1.1 |
| i_winding_rms | 0.3941, 1.097, 1.595 | for iload=0.2, iload=0.7, iload=1.1 |
| i_res_rms | 0.2576, 0.6889, 0.9808 | for iload=0.2, iload=0.7, iload=1.1 |
| i_f2 | 0.2068, 0.7069, 1.107 | for iload=0.2, iload=0.7, iload=1.1 |

## loadstep

| Measurement | Value | |
| --- | --- | --- |
| v_before | 6.291 | `AVG(V(c19))` |
| v_dip_50us | 6.255 | `V(c19)` |
| v_min | 6.026 | `MIN(V(c19))` |
| v_settled | 6.026 | `AVG(V(c19))` |
| v_max_back | 6.291 | `MAX(V(c19))` |

## lowmains

| Measurement | Value | |
| --- | --- | --- |
| v_c19 | 6.026 | `AVG(V(c19))` |
| v_raw_min | 10.17 | `MIN(V(raw))` |
| v_raw_avg | 10.35 | `AVG(V(raw))` |
| headroom_min | 3.791 | `MIN(V(in)-V(out))` |
| p_reg | 4.392 | `AVG(V(in)-V(out))*I(Rf2)` |
| i_winding_rms | 1.565 | `RMS(I(Rw1))` |
| i_res_rms | 0.9569 | `RMS(I(C1))` |
| i_f2 | 1.107 | `RMS(I(Rf2))` |

## mainsoff

| Measurement | Value | |
| --- | --- | --- |
| t_57 | 3.1919389 | time when `V(c19)=5.7` |
| t_30 | 3.4814679 | time when `V(c19)=3` |
| v_end | 0.004787 | `V(c19)` |
| v_raw_end | 0.7923 | `V(raw)` |

## noise_c19

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 6.802e-07 | `INTEG(V(onoise))` |
| vn_20k | 3.952e-07 | `INTEG(V(onoise))` |

## noise_c19_simple

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 1.01e-05 | `INTEG(V(onoise))` |
| vn_20k | 5.103e-06 | `INTEG(V(onoise))` |

## noise_reg

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 2.678e-05 | `INTEG(V(onoise))` |
| vn_20k | 1.198e-05 | `INTEG(V(onoise))` |

## regfail_120

| Measurement | Value | |
| --- | --- | --- |
| v_out_max | 10.72 | `MAX(V(out))` |
| v_c19_max | 6.628 | `MAX(V(c19))` |
| t_fire | 3.0000187 | time when `V(g)=0.7` |
| i_scr_max | 206.8 | `MAX(I(Vscr))` |
| i2t_scr | 10.35 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 3.0002496 | time when `V(f2h)=0.95` |
| i_f2_max | 193.4 | `MAX(I(Rf2))` |
| i_dr_max | 8.227 | `MAX(I(Dr))` |
| v_c19_end | 0.001181 | `V(c19)` |

## regfail_126_light

| Measurement | Value | |
| --- | --- | --- |
| v_out_max | 11.74 | `MAX(V(out))` |
| v_c19_max | 6.887 | `MAX(V(c19))` |
| t_fire | 3.000016 | time when `V(g)=0.7` |
| i_scr_max | 228.8 | `MAX(I(Vscr))` |
| i2t_scr | 10.35 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 3.0001951 | time when `V(f2h)=0.95` |
| i_f2_max | 215.5 | `MAX(I(Rf2))` |
| i_dr_max | 8.636 | `MAX(I(Dr))` |
| v_c19_end | 0.1113 | `V(c19)` |

## regfail_no_crowbar

| Measurement | Value | |
| --- | --- | --- |
| v_out_max | 12.01 | `MAX(V(out))` |
| v_c19_max | 11.72 | `MAX(V(c19))` |

## ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2444 | `PP(V(raw))` |
| out_pp | 8.036e-07 | `PP(V(out))` |
| c19_pp | 7.563e-08 | `PP(V(c19))` |
| 120 Hz in V(raw) | 0.09088 | volts peak |
| 120 Hz in V(out) | 2.208e-07 | volts peak |
| 120 Hz in V(fil) | 3.111e-08 | volts peak |
| 120 Hz in V(c19) | 3.066e-08 | volts peak |

## ripple_simple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2444 | `PP(V(raw))` |
| out_pp | 3.801e-06 | `PP(V(out))` |
| c19_pp | 8.944e-07 | `PP(V(c19))` |
| 120 Hz in V(raw) | 0.09088 | volts peak |
| 120 Hz in V(out) | 2.208e-07 | volts peak |
| 120 Hz in V(fil) | 2.208e-07 | volts peak |
| 120 Hz in V(c19) | 2.176e-07 | volts peak |

## set_open

| Measurement | Value | |
| --- | --- | --- |
| v_out_max | 7.084 | `MAX(V(out))` |
| v_c19_max | 6.661 | `MAX(V(c19))` |
| t_fire | 3.0249982 | time when `V(g)=0.7` |
| i_scr_max | 198.7 | `MAX(I(Vscr))` |
| i2t_scr | 10.77 | `INTEG(I(Vscr)*I(Vscr))` |
| t_fuse | 3.025265 | time when `V(f2h)=0.95` |
| i_f2_max | 182.6 | `MAX(I(Rf2))` |
| i_dr_max | 20.46 | `MAX(I(Dr))` |
| v_c19_end | 0.003002 | `V(c19)` |

## short

| Measurement | Value | |
| --- | --- | --- |
| i_sc_peak | 296.7 | `MAX(I(Vssh))` |
| i_reg_sc | 1.678 | `AVG(I(R1))` |
| p_reg_sc | 18.07 | `AVG(V(in)-V(out))*I(Rf2)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |
| v_recovered | 6.144 | `V(c19)` |
| v_max_after | 6.144 | `MAX(V(c19))` |

## start

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.026 | `MAX(V(c19))` |
| t_10 | 0.023345843 | time when `V(c19)=0.6` |
| t_57 | 0.38817062 | time when `V(c19)=5.7` |
| i_reg_max | 1.678 | `MAX(I(R1))` |
| i_lead_max | 1.115 | `MAX(I(Rlead))` |
| p_reg_max | 16.37 | `MAX(V(in)-V(out))*I(Rf2)` |
| crowbar_gate | 6.551e-07 | `MAX(V(g))` |
| v_end | 6.026 | `V(c19)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |

## start_ilim_high

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.026 | `MAX(V(c19))` |
| t_10 | 0.023231003 | time when `V(c19)=0.6` |
| t_57 | 0.38817064 | time when `V(c19)=5.7` |
| i_reg_max | 1.835 | `MAX(I(R1))` |
| i_lead_max | 1.115 | `MAX(I(Rlead))` |
| p_reg_max | 17.63 | `MAX(V(in)-V(out))*I(Rf2)` |
| crowbar_gate | 6.227e-07 | `MAX(V(g))` |
| v_end | 6.026 | `V(c19)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |

## start_ilim_low

| Measurement | Value | |
| --- | --- | --- |
| v_c19_max | 6.026 | `MAX(V(c19))` |
| t_10 | 0.025032779 | time when `V(c19)=0.6` |
| t_57 | 0.40569016 | time when `V(c19)=5.7` |
| i_reg_max | 1.401 | `MAX(I(R1))` |
| i_lead_max | 1.114 | `MAX(I(Rlead))` |
| p_reg_max | 14.03 | `MAX(V(in)-V(out))*I(Rf2)` |
| crowbar_gate | 6.427e-07 | `MAX(V(g))` |
| v_end | 6.026 | `V(c19)` |
| f2_melt_fraction | 0 | `MAX(V(f2h))` |

## xfer

| Measurement | Value | |
| --- | --- | --- |
| c19_1 | 0.9982 | `mag(V(c19))` |
| c19_10 | 0.8598 | `mag(V(c19))` |
| c19_120 | 0.1381 | `mag(V(c19))` |
| c19_1k | 0.01364 | `mag(V(c19))` |
| c19_10k | 0.005314 | `mag(V(c19))` |
| c19_100k | 0.006634 | `mag(V(c19))` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.2955 | `mag(V(c19))` |
| z_10 | 0.2572 | `mag(V(c19))` |
| z_120 | 0.08238 | `mag(V(c19))` |
| z_1k | 0.04769 | `mag(V(c19))` |
| z_10k | 0.03063 | `mag(V(c19))` |
| z_100k | 0.03033 | `mag(V(c19))` |

## zout_alone

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.2966 | `mag(V(c19))` |
| z_10 | 0.2613 | `mag(V(c19))` |
| z_120 | 0.08837 | `mag(V(c19))` |
| z_1k | 0.07803 | `mag(V(c19))` |
| z_10k | 0.08573 | `mag(V(c19))` |
| z_100k | 0.3687 | `mag(V(c19))` |

## zout_alone_simple

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.078 | `mag(V(c19))` |
| z_10 | 0.078 | `mag(V(c19))` |
| z_120 | 0.078 | `mag(V(c19))` |
| z_1k | 0.07807 | `mag(V(c19))` |
| z_10k | 0.08558 | `mag(V(c19))` |
| z_100k | 0.3665 | `mag(V(c19))` |

## zout_simple

| Measurement | Value | |
| --- | --- | --- |
| z_1 | 0.077 | `mag(V(c19))` |
| z_10 | 0.07699 | `mag(V(c19))` |
| z_120 | 0.07583 | `mag(V(c19))` |
| z_1k | 0.04827 | `mag(V(c19))` |
| z_10k | 0.0306 | `mag(V(c19))` |
| z_100k | 0.03028 | `mag(V(c19))` |
