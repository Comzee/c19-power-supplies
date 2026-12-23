# Every measurement

Written by `tools/results.py` from `logs/`. SI units: volts, amps, watts, seconds, ohms, A²s; `soc` is charge as a fraction.
A measurement marked *not reached* looks for an event that did not happen in that run.

## charge

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.394 | `MAX(I(R1))` |
| p_reg_max | 12.85 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 5.888 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.918 | `V(c19,bm)` |
| t_on1 | 441.34334 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.079 | `V(bp,bm)` |
| t_rise10 | 441.32724 | time when `V(outp,bm)=0.6` |
| t_rise90 | 441.35981 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.395 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.918 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.394 | `RMS(I(RF2))` |
| i_winding_rms | 1.936 | `RMS(I(Rw1))` |
| v_raw_min | 9.217 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## charge_ilim_high

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.93 | `MAX(I(R1))` |
| p_reg_max | 16.99 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 6.746 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.918 | `V(c19,bm)` |
| t_on1 | 322.07194 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.079 | `V(bp,bm)` |
| t_rise10 | 322.05584 | time when `V(outp,bm)=0.6` |
| t_rise90 | 322.08841 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.395 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.918 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.931 | `RMS(I(RF2))` |
| i_winding_rms | 2.537 | `RMS(I(Rw1))` |
| v_raw_min | 8.836 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## charge_ilim_low

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.16 | `MAX(I(R1))` |
| p_reg_max | 10.92 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 5.31 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.058 | `V(bp,bm)` |
| v_c19_end | 5.918 | `V(c19,bm)` |
| t_on1 | 529.75735 | time when `V(outp,bm)=3` |
| t_on2 | *not reached* | |
| t_off1 | *not reached* | |
| v_bank_at_on | 6.079 | `V(bp,bm)` |
| t_rise10 | 529.74125 | time when `V(outp,bm)=0.6` |
| t_rise90 | 529.77382 | time when `V(outp,bm)=5.4` |
| i_inrush_max | 1.395 | `MAX(I(Rlead))` |
| v_c19_min_after | 5.918 | `MIN(V(c19,bm))` |
| v_bank_min_after | 6.058 | `MIN(V(bp,bm))` |
| i_f2_rms | 1.16 | `RMS(I(RF2))` |
| i_winding_rms | 1.661 | `RMS(I(Rw1))` |
| v_raw_min | 9.401 | `MIN(V(raw))` |
| v_cell_max | 1.523 | `MAX(max(max(V(bp,c1),V(c1,c2)),max(V(c2,c3),V(c3,bm))))` |

## isolate

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 0.7018 | `MAX(I(R1))` |
| p_reg_max | 2.565 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 0.05491 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 5.904 | `V(bp,bm)` |
| v_c19_end | -1.49e-08 | `V(c19,bm)` |
| t_off1 | 37.394957 | time when `V(outp,bm)=3` |
| v_bank_at_off | 5.907 | `V(bp,bm)` |
| t_on2 | 4.8379379e-10 | time when `V(outp,bm)=3` |

## levels

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 0.5546, 0.719, 1.118 | for iload=0.2, iload=0.7, iload=1.1 |
| p_reg_max | 2.084, 2.621, 3.814 | for iload=0.2, iload=0.7, iload=1.1 |
| p_reg_avg | 1.045, 2.469, 3.419 | for iload=0.2, iload=0.7, iload=1.1 |
| v_bank_end | 6.292, 6.162, 6.058 | for iload=0.2, iload=0.7, iload=1.1 |
| v_c19_end | 6.267, 6.073, 5.918 | for iload=0.2, iload=0.7, iload=1.1 |
| v_out_end | 6.35, 6.35, 6.35 | for iload=0.2, iload=0.7, iload=1.1 |
| v_outp_end | 6.282, 6.125, 5.999 | for iload=0.2, iload=0.7, iload=1.1 |

## lowmains

| Measurement | Value | |
| --- | --- | --- |
| i_reg_max | 1.081 | `MAX(I(R1))` |
| p_reg_max | 2.553 | `MAX(V(in)-V(out))*I(R1)` |
| p_reg_avg | 2.212 | `AVG(V(in)-V(out))*I(R1)` |
| v_bank_end | 6.067 | `V(bp,bm)` |
| v_c19_end | 5.928 | `V(c19,bm)` |
| v_raw_min | 8.397 | `MIN(V(raw))` |
| headroom_min | 2.014 | `MIN(V(in)-V(out))` |
| v_out_min | 6.35 | `MIN(V(out))` |
| v_out_max | 6.35 | `MAX(V(out))` |
| t_off1 | *not reached* | |

## mainsoff

| Measurement | Value | |
| --- | --- | --- |
| t_off1 | 33.97548 | time when `V(outp,bm)=3` |
| i_r1_min | -0.08175 | `MIN(I(R1))` |
| i_r1_end | -0.07642 | `I(R1)` |
| v_raw_end | 5.746 | `V(raw)` |
| v_bank_end | 5.832 | `V(bp,bm)` |
| v_c19_min | 0 | `MIN(V(c19,bm))` |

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
| t_off1 | 21.558357 | time when `V(outp,bm)=3` |
| t_on2 | 4.836581e-10 | time when `V(outp,bm)=3` |
| v_c19_max | 6.837 | `MAX(V(c19,bm))` |
| v_bank_max | 10.65 | `MAX(V(bp,bm))` |
| v_cell1_max | 2.736 | `MAX(V(bp,c1))` |
| v_cell2_max | 2.543 | `MAX(V(c1,c2))` |
| v_cell3_max | 2.736 | `MAX(V(c2,c3))` |
| v_cell4_max | 2.631 | `MAX(V(c3,bm))` |
| i_fail_max | 10.18 | `MAX(I(R1))` |

## regfail_126

| Measurement | Value | |
| --- | --- | --- |
| t_off1 | 17.758288 | time when `V(outp,bm)=3` |
| t_on2 | 4.836581e-10 | time when `V(outp,bm)=3` |
| v_c19_max | 6.837 | `MAX(V(c19,bm))` |
| v_bank_max | 11.19 | `MAX(V(bp,bm))` |
| v_cell1_max | 2.882 | `MAX(V(bp,c1))` |
| v_cell2_max | 2.666 | `MAX(V(c1,c2))` |
| v_cell3_max | 2.882 | `MAX(V(c2,c3))` |
| v_cell4_max | 2.764 | `MAX(V(c3,bm))` |
| i_fail_max | 10.18 | `MAX(I(R1))` |

## ripple

| Measurement | Value | |
| --- | --- | --- |
| raw_pp | 0.2464 | `PP(V(raw))` |
| out_pp | 9.382e-07 | `PP(V(out))` |
| bank_pp | 5.042e-08 | `PP(V(hb,bm))` |
| c19_pp | 4.58e-08 | `PP(V(hc,bm))` |
| 120 Hz in V(raw) | 0.09182 | volts peak |
| 120 Hz in V(out) | 2.56e-07 | volts peak |
| 120 Hz in V(hb,bm) | 1.318e-08 | volts peak |
| 120 Hz in V(hc,bm) | 1.274e-08 | volts peak |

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
| c19_20k | 0.005857 | `mag(V(c19,bm))` |
| c19_100k | 0.005691 | `mag(V(c19,bm))` |

## zout

| Measurement | Value | |
| --- | --- | --- |
| z_001 | 0.2277 | `mag(V(c19,bm))` |
| z_1 | 0.1388 | `mag(V(c19,bm))` |
| z_100 | 0.1348 | `mag(V(c19,bm))` |
| z_1k | 0.05957 | `mag(V(c19,bm))` |
| z_20k | 0.03282 | `mag(V(c19,bm))` |

## zout_alone

| Measurement | Value | |
| --- | --- | --- |
| z_001 | 0.2286 | `mag(V(c19,bm))` |
| z_1 | 0.1398 | `mag(V(c19,bm))` |
| z_100 | 0.1397 | `mag(V(c19,bm))` |
| z_1k | 0.1292 | `mag(V(c19,bm))` |
| z_20k | 0.1174 | `mag(V(c19,bm))` |
| z_100k | 0.3699 | `mag(V(c19,bm))` |
