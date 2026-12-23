# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## charge

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.394 | `MAX(I(R1))` |
| p_reg_max | 12.81 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 5.859 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.919 | `V(c19,bm)` |
| t_on1 | 441.32941 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.071 | `V(bp,bm)` |
| t_rise10 | 441.32248 | time when `V(outp,bm)=0.6` |
| t_rise90 | 441.33647 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.786 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.919 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.394 | `RMS(I(RF2))` |
| i_winding_rms | 1.936 | `RMS(I(Rw1))` |
| v_raw_min | 9.217 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## charge_ilim_high

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.93 | `MAX(I(R1))` |
| p_reg_max | 16.92 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 6.702 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.919 | `V(c19,bm)` |
| t_on1 | 322.05799 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.071 | `V(bp,bm)` |
| t_rise10 | 322.05106 | time when `V(outp,bm)=0.6` |
| t_rise90 | 322.06506 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.786 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.919 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.931 | `RMS(I(RF2))` |
| i_winding_rms | 2.537 | `RMS(I(Rw1))` |
| v_raw_min | 8.836 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## charge_ilim_low

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.16 | `MAX(I(R1))` |
| p_reg_max | 10.9 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 5.286 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.919 | `V(c19,bm)` |
| t_on1 | 529.74343 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.071 | `V(bp,bm)` |
| t_rise10 | 529.7365 | time when `V(outp,bm)=0.6` |
| t_rise90 | 529.7505 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.786 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.919 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.16 | `RMS(I(RF2))` |
| i_winding_rms | 1.661 | `RMS(I(Rw1))` |
| v_raw_min | 9.401 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## isolate

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 0.7139 | `MAX(I(R1))` |
| p_reg_max | 2.595 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 0.05551 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 5.882 | `V(bp,bm)` |
| v_c19_end | 0 | `V(c19,bm)` |
| t_off1 | 39.979671 | time when `V(outp,bm)=3` |
| v_bank_at_off | 5.885 | `V(bp,bm)` |
| t_on2 | *not reached* | |

## levels

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 0.5585, 0.719, 1.118 | for iload=0.2, iload=0.7, iload=1.1 |
| p_reg_max | 2.092, 2.612, 3.79 | for iload=0.2, iload=0.7, iload=1.1 |
| p_reg_avg | 1.045, 2.465, 3.405 | for iload=0.2, iload=0.7, iload=1.1 |
| v_bank_end | 6.292, 6.162, 6.058 | for iload=0.2, iload=0.7, iload=1.1 |
| v_c19_end | 6.267, 6.074, 5.919 | for iload=0.2, iload=0.7, iload=1.1 |
| v_out_end | 6.35, 6.35, 6.35 | for iload=0.2, iload=0.7, iload=1.1 |
| v_outp_end | 6.282, 6.126, 6 | for iload=0.2, iload=0.7, iload=1.1 |

## lowmains

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.083 | `MAX(I(R1))` |
| p_reg_max | 2.535 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 2.207 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.067 | `V(bp,bm)` |
| v_c19_end | 5.928 | `V(c19,bm)` |
| v_raw_min | 8.395 | `MIN(V(raw))` |
| headroom_min | 1.991 | `MIN(V(in)-V(out))` |
| v_out_min | 6.35 | `MIN(V(out))` |
| v_out_max | 6.35 | `MAX(V(out))` |
| t_off1 | *not reached* | |

## mainsoff

| Measurement | Value | |
| --- | --- | --- |
| t_off1 | 36.319809 | time when `V(outp,bm)=3` |
| i_r1_min | -0.08145 | `MIN(I(R1))` |
| i_r1_end | -0.07621 | `I(R1)` |
| v_raw_end | 5.727 | `V(raw)` |
| v_bank_end | 5.813 | `V(bp,bm)` |
| v_c19_min | 6.075 | `MIN(V(c19,bm))` |

## noise_bank

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 1.19e-06 | `INTEG(V(onoise))` |
| vn_20k | 5.391e-07 | `INTEG(V(onoise))` |

## noise_c19

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 1.924e-07 | `INTEG(V(onoise))` |
| vn_20k | 1.33e-07 | `INTEG(V(onoise))` |

## noise_reg

| Measurement | Value | |
| --- | --- | --- |
| vn_100k | 2.681e-05 | `INTEG(V(onoise))` |
| vn_20k | 1.198e-05 | `INTEG(V(onoise))` |

## regfail_120

| Measurement | Value | |
| --- | --- | --- |
| t_off1 | 21.984341 | time when `V(outp,bm)=3` |
| t_on2 | 21.986795 | time when `V(outp,bm)=3` |
| v_c19_max | 6.817 | `MAX(V(c19,bm))` |
| v_bank_max | 10.65 | `MAX(V(bp,bm))` |
| v_cell1_max | 2.737 | `MAX(V(bp,c1))` |
| v_cell2_max | 2.544 | `MAX(V(c1,c2))` |
| v_cell3_max | 2.737 | `MAX(V(c2,c3))` |
| v_cell4_max | 2.628 | `MAX(V(c3,bm))` |
| i_fail_max | 10.07 | `MAX(I(R1))` |

## regfail_126

| Measurement | Value | |
| --- | --- | --- |
| t_off1 | 18.160496 | time when `V(outp,bm)=3` |
| t_on2 | 18.160837 | time when `V(outp,bm)=3` |
| v_c19_max | 6.817 | `MAX(V(c19,bm))` |
| v_bank_max | 11.19 | `MAX(V(bp,bm))` |
| v_cell1_max | 2.883 | `MAX(V(bp,c1))` |
| v_cell2_max | 2.666 | `MAX(V(c1,c2))` |
| v_cell3_max | 2.883 | `MAX(V(c2,c3))` |
| v_cell4_max | 2.762 | `MAX(V(c3,bm))` |
| i_fail_max | 10.07 | `MAX(I(R1))` |

## ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2494 | `PP(V(raw))` |
| out_pp | 5.407e-06 | `PP(V(out))` |
| bank_pp | 4.429e-06 | `PP(V(bp,bm))` |
| c19_pp | 4.266e-06 | `PP(V(c19,bm))` |
| 120 Hz in V(raw) | 0.09311 | volts peak |
| 120 Hz in V(out) | 2.606e-07 | volts peak |
| 120 Hz in V(bp,bm) | 1.118e-07 | volts peak |
| 120 Hz in V(c19,bm) | 1.091e-07 | volts peak |

## xfer

| Measurement | Value | |
| --- | --- | --- |
| bank_001 | 0.4994 | `mag(V(bp,bm))` |
| bank_120 | 0.0515 | `mag(V(bp,bm))` |
| bank_1k | 0.04739 | `mag(V(bp,bm))` |
| bank_20k | 0.04397 | `mag(V(bp,bm))` |
| bank_100k | 0.04392 | `mag(V(bp,bm))` |
| c19_001 | 0.4997 | `mag(V(c19,bm))` |
| c19_120 | 0.04974 | `mag(V(c19,bm))` |
| c19_1k | 0.02101 | `mag(V(c19,bm))` |
| c19_20k | 0.005858 | `mag(V(c19,bm))` |
| c19_100k | 0.005691 | `mag(V(c19,bm))` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_001 | 0.2277 | `mag(V(c19,bm))` |
| z_1 | 0.1388 | `mag(V(c19,bm))` |
| z_100 | 0.1348 | `mag(V(c19,bm))` |
| z_1k | 0.05957 | `mag(V(c19,bm))` |
| z_20k | 0.03282 | `mag(V(c19,bm))` |
