# Phase 3 analysis report

Seeds: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19] (n = 20); bootstrap resamples: 10000. Categories: confirmatory / prespecified-estimation / core-post-plan / exploratory (docs/DESIGN.md §1). Positive differences favour C (or the probe arm).

**Reporting revision R2** (2026-11-29; researcher's explicit instruction of 2026-11-29 (strict rubric audit; reporting-only fixes; no new experiments)). Figure readability after the strict grader audit (docs/RUBRIC_AUDIT.md): plain-language cell labels, no internal category tags inside final figures, figures drawn near print width, legend placement, and the simulator illustration's title spacing. analysis.py is byte-identical to R1, so every analysis number is unchanged. New exploratory, post hoc reporting computations from saved data: experiments/mechanism_diagnostics.py (logit-scale belief drift; support of Delta above the assumed cost) and additional manuscript macros in experiments/paper_numbers.py (neither script is in the freeze hash). Original freeze: `configs/FROZEN.json` (sha256 aea6cd05668b, code 6e36e6764938, commit 94b0462fb2f8); experimental (data/fit) code hash 11be612ba671, unchanged. Every section below without an R1 tag is the frozen analysis, number for number (verified by experiments/verify_reporting_revision.py); R1 caveats are placed next to the results they qualify, and the R1 sections are listed at the end.


## [confirmatory] H1 decision (primary cell only)

Cell `betabern-s2-m00.5-Binf-P0`. Rule: both 95% percentile lower bounds > 0. Result: **PASS** (percentile); BCa yes, t yes; fragile no. Non-converged fits: A 0, C 0.


**endpoints**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | positive_pct | positive_bca | positive_t | fragile | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nll | 0.0063 | 0.0034 | 0.0095 | 0.0036 | 0.0099 | 0.003 | 0.0097 | yes | yes | yes | no | 18 |
| cos | 0.000468 | 0.000184 | 0.000783 | 0.000211 | 0.000827 | 0.000138 | 0.000798 | yes | yes | yes | no | 16 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0063 | 0.8764 |  |  |  |  |  |  | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P0 | cos | 0.000468 | 0.6644 |  |  |  |  |  |  | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P0 | angle_A_minus_C_deg | 0.7468 | 0.7132 | 0.2871 | 1.1822 | 0.2729 | 1.1633 | 0.2567 | 1.2368 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.8625 | 0.8995 | 1.0079 | 2.7511 | 1.0845 | 2.8783 | 0.8934 | 2.8316 | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0064 | 1.952 | 0.0051 | 0.0079 | 0.0052 | 0.008 | 0.0049 | 0.0079 | 0.95 | 20 |


**per_seed**

| seed | nll_A | nll_C | d_nll | cos_A | cos_C | d_cos | angle_A | angle_C |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.3277 | 0.3264 | 0.0014 | 0.9997 | 0.9999 | 0.000219 | 1.4682 | 0.8455 |
| 1 | 0.3255 | 0.3184 | 0.0072 | 0.9995 | 0.9996 | 0.000112 | 1.7645 | 1.5411 |
| 2 | 0.3296 | 0.3208 | 0.0088 | 0.9998 | 0.9999 | 0.000164 | 1.2385 | 0.6755 |
| 3 | 0.3407 | 0.3353 | 0.0054 | 0.9999 | 0.9999 | -2.39e-05 | 0.7448 | 0.8438 |
| 4 | 0.3371 | 0.3398 | -0.0027 | 0.9998 | 0.9999 | 0.000128 | 1.1292 | 0.6608 |
| 5 | 0.3367 | 0.3189 | 0.0177 | 0.9999 | 1 | 0.000101 | 0.9762 | 0.5393 |
| 6 | 0.3133 | 0.3125 | 0.000749 | 0.9989 | 0.9995 | 0.000606 | 2.6527 | 1.7478 |
| 7 | 0.3022 | 0.3032 | -0.001 | 0.9992 | 1 | 0.000763 | 2.2951 | 0.5072 |
| 8 | 0.3025 | 0.2998 | 0.0027 | 1 | 0.9996 | -0.000347 | 0.2528 | 1.5301 |
| 9 | 0.3793 | 0.3592 | 0.0201 | 0.9975 | 0.9996 | 0.0021 | 4.0183 | 1.5642 |
| 10 | 0.3216 | 0.3069 | 0.0147 | 0.9985 | 0.9997 | 0.0012 | 3.1573 | 1.5096 |
| 11 | 0.359 | 0.3446 | 0.0144 | 0.9998 | 0.9999 | 9.12e-05 | 1.1421 | 0.8401 |
| 12 | 0.3254 | 0.3249 | 0.000504 | 0.9993 | 1 | 0.00069 | 2.1958 | 0.5402 |
| 13 | 0.2761 | 0.2757 | 0.000338 | 0.9972 | 0.9992 | 0.0021 | 4.3208 | 2.2267 |
| 14 | 0.2979 | 0.2963 | 0.0016 | 0.9999 | 0.9999 | -1.92e-05 | 0.8464 | 0.9177 |
| 15 | 0.3074 | 0.3013 | 0.0061 | 0.9999 | 0.9993 | -0.000608 | 0.5921 | 2.0832 |
| 16 | 0.3995 | 0.3993 | 0.000248 | 0.9997 | 1 | 0.000249 | 1.3403 | 0.4052 |
| 17 | 0.3176 | 0.3147 | 0.0029 | 0.9988 | 0.9998 | 0.000972 | 2.8274 | 1.2701 |
| 18 | 0.3429 | 0.3229 | 0.02 | 0.9991 | 1 | 0.000828 | 2.3828 | 0.4935 |
| 19 | 0.3531 | 0.3472 | 0.0059 | 0.9998 | 0.9999 | 9.31e-05 | 1.0877 | 0.7561 |


## [prespecified-estimation] H1 rule on the probe arm (secondary; NOT the H1 decision)

Cell `betabern-s2-m00.5-Binf-P1`. Rule: both 95% percentile lower bounds > 0. Result: **(rule would pass; not a decision)** (percentile); BCa yes, t yes; fragile no. Non-converged fits: A 0, C 0.


**endpoints**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | positive_pct | positive_bca | positive_t | fragile | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nll | 0.0058 | 0.0029 | 0.0089 | 0.0031 | 0.0092 | 0.0025 | 0.009 | yes | yes | yes | no | 16 |
| cos | 0.000531 | 0.000207 | 0.000892 | 0.000235 | 0.000943 | 0.000151 | 0.00091 | yes | yes | yes | no | 15 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P1 | nll | 0.0058 | 0.8293 |  |  |  |  |  |  | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P1 | cos | 0.000531 | 0.6545 |  |  |  |  |  |  | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | angle_A_minus_C_deg | 0.7441 | 0.6547 | 0.246 | 1.2214 | 0.2174 | 1.1978 | 0.2122 | 1.2761 | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | rel_nll_improvement_pct | 1.7142 | 0.8581 | 0.8729 | 2.6079 | 0.929 | 2.6765 | 0.7792 | 2.6492 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P1 | excess_nll_A_minus_C | 0.0059 | 1.7444 | 0.0045 | 0.0075 | 0.0047 | 0.0077 | 0.0043 | 0.0074 | 0.95 | 20 |


**per_seed**

| seed | nll_A | nll_C | d_nll | cos_A | cos_C | d_cos | angle_A | angle_C |
|---|---|---|---|---|---|---|---|---|
| 0 | 0.3243 | 0.3231 | 0.0012 | 0.9998 | 1 | 0.000189 | 1.2341 | 0.5309 |
| 1 | 0.3208 | 0.3136 | 0.0072 | 0.9993 | 0.9996 | 0.000261 | 2.1062 | 1.6492 |
| 2 | 0.3287 | 0.3189 | 0.0098 | 0.9999 | 0.9996 | -0.000277 | 0.8778 | 1.609 |
| 3 | 0.3396 | 0.3339 | 0.0057 | 1 | 0.9999 | -3.65e-06 | 0.5615 | 0.5824 |
| 4 | 0.3366 | 0.3409 | -0.0043 | 0.9999 | 1 | 9.79e-05 | 0.9713 | 0.5485 |
| 5 | 0.3317 | 0.3167 | 0.015 | 0.9995 | 0.9999 | 0.000343 | 1.7207 | 0.8425 |
| 6 | 0.3099 | 0.3075 | 0.0024 | 0.9988 | 0.9996 | 0.000822 | 2.8197 | 1.5975 |
| 7 | 0.2959 | 0.2969 | -0.001 | 0.9997 | 1 | 0.000333 | 1.4843 | 0.1374 |
| 8 | 0.304 | 0.3019 | 0.002 | 1 | 0.9996 | -0.000325 | 0.5101 | 1.5466 |
| 9 | 0.3758 | 0.3561 | 0.0197 | 0.9976 | 0.9996 | 0.002 | 3.956 | 1.6435 |
| 10 | 0.3151 | 0.302 | 0.013 | 0.998 | 0.9993 | 0.0013 | 3.603 | 2.0871 |
| 11 | 0.3581 | 0.3456 | 0.0125 | 0.9996 | 0.9999 | 0.000313 | 1.5695 | 0.6389 |
| 12 | 0.3293 | 0.3298 | -0.000513 | 0.9996 | 1 | 0.000423 | 1.7051 | 0.3626 |
| 13 | 0.2763 | 0.2759 | 0.000368 | 0.9973 | 0.9993 | 0.002 | 4.2392 | 2.176 |
| 14 | 0.2971 | 0.2948 | 0.0023 | 0.9999 | 0.9999 | -7.34e-05 | 0.597 | 0.9155 |
| 15 | 0.3045 | 0.2988 | 0.0058 | 1 | 0.9995 | -0.000541 | 0.1679 | 1.893 |
| 16 | 0.3951 | 0.3968 | -0.0017 | 0.9988 | 0.9992 | 0.000379 | 2.7833 | 2.2926 |
| 17 | 0.3146 | 0.312 | 0.0026 | 0.999 | 0.9998 | 0.000851 | 2.624 | 1.1378 |
| 18 | 0.3424 | 0.3233 | 0.0192 | 0.9974 | 0.9998 | 0.0024 | 4.1622 | 1.2343 |
| 19 | 0.3466 | 0.3425 | 0.0041 | 0.9999 | 1 | 0.000114 | 0.9158 | 0.3011 |


## [prespecified-estimation] H2: C probe vs no-probe (estimation, no threshold)

**H2 held-out label artifact (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The raw held-out NLL of the two H2 arms is computed on DIFFERENT label sets: each arm's held-out labels are drawn from its own true belief path, and the arms' belief paths differ when beliefs drift. A raw-NLL difference is a probe benefit only if the oracle NLL (true generator probabilities, same labels) does not move. Excess NLL (raw minus oracle) removes the label-set difference. Positive = probe arm lower; 95% percentile intervals over seeds:

- `betabern-s2-m00.5-Binf`: C raw 0.0019 [0.00061, 0.003]; oracle 0.0023 [0.001, 0.0034]; A raw 0.0024 [0.0012, 0.0036]; D raw 0.0021 [0.00087, 0.0033]; C excess -1.6e-05 [-0.00016, 0.00013]; identical oracle NLL in 0/20 seeds.
- `recency-a0-b00.2-Binf`: C raw -8.2e-05 [-0.00031, 0.00014]; oracle 0 [0, 0]; A raw -7.8e-06 [-0.00017, 0.00017]; D raw 2.3e-05 [-6.7e-05, 0.00014]; C excess -4.6e-05 [-0.00014, 4.3e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0-b00.8-Binf`: C raw -2.4e-05 [-0.00017, 0.00011]; oracle 0 [0, 0]; A raw -5.7e-05 [-0.00018, 5.3e-05]; D raw 2.3e-05 [-4.4e-05, 8.5e-05]; C excess -2.8e-05 [-8.9e-05, 3.1e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0.05-b00.2-Binf`: C raw -0.00032 [-0.0021, 0.0013]; oracle -0.00017 [-0.002, 0.0016]; A raw 0.00093 [-0.00067, 0.0025]; D raw -0.00024 [-0.0021, 0.0015]; C excess -3.7e-05 [-0.00013, 5.2e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.05-b00.8-Binf`: C raw 0.00047 [-0.001, 0.0019]; oracle 0.00058 [-0.0009, 0.002]; A raw 0.0018 [0.0005, 0.0031]; D raw 0.00053 [-0.00094, 0.002]; C excess -3.9e-05 [-9.8e-05, 2.7e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.2-Binf`: C raw 0.00056 [-0.0023, 0.0032]; oracle 0.00067 [-0.0022, 0.0033]; A raw 0.0033 [0.00062, 0.0058]; D raw 0.00053 [-0.0023, 0.0032]; C excess -1.4e-05 [-0.00011, 8.6e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.8-Binf`: C raw 0.00024 [-0.0025, 0.0028]; oracle 0.00033 [-0.0025, 0.0029]; A raw 0.0028 [0.00016, 0.0052]; D raw 0.00019 [-0.0026, 0.0028]; C excess 9.6e-06 [-8.9e-05, 0.00011]; identical oracle NLL in 0/20 seeds.

Where the oracle and every estimator shift together and C's excess-NLL difference includes 0, the raw-NLL interval reflects the label sets, not estimation. H2 is reported as null on every estimation endpoint; the prespecified raw-NLL intervals above are unchanged.


**intervals**

| cell_noprobe | endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0019 | 0.000652 | 0.003 | 0.00056 | 0.0029 | 0.000545 | 0.0032 |
| betabern-s2-m00.5-Binf-P0 | cos | -5.88e-05 | -0.000158 | 1.64e-05 | -0.000196 | 4.42e-06 | -0.000156 | 3.86e-05 |
| betabern-s2-m00.5-Binf-P0 | excess_nll | -1.62e-05 | -0.000163 | 0.000129 | -0.00016 | 0.000133 | -0.000175 | 0.000143 |
| betabern-s2-m00.5-Binf-P0 | eligible_probe_minus_noprobe | 7.6 | -0.9 | 15.55 | -1.45 | 15.05 | -1.394 | 16.594 |
| betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 0.0093 | 0.004 | 0.0148 | 0.0042 | 0.0151 | 0.0034 | 0.0151 |
| betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 0.0138 | 0.01 | 0.0181 | 0.0104 | 0.0186 | 0.0095 | 0.0182 |
| betabern-s2-m00.5-Binf-P0 | se_alpha_noprobe_minus_probe | -4.25e-05 | -0.000172 | 8.34e-05 | -0.000177 | 7.94e-05 | -0.000183 | 9.84e-05 |
| betabern-s2-m00.5-Binf-P0 | se_b0_noprobe_minus_probe | -0.00055 | -0.0012 | 0.000118 | -0.0012 | 0.000104 | -0.0013 | 0.000176 |
| betabern-s2-m00.5-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0081 | -0.0246 | 0.0053 | -0.028 | 0.0036 | -0.0245 | 0.0082 |
| recency-a0-b00.2-Binf-P0 | nll | -8.16e-05 | -0.000315 | 0.000137 | -0.000324 | 0.00013 | -0.000328 | 0.000165 |
| recency-a0-b00.2-Binf-P0 | cos | -1.69e-05 | -4.8e-05 | 1.23e-05 | -4.84e-05 | 1.2e-05 | -5.02e-05 | 1.64e-05 |
| recency-a0-b00.2-Binf-P0 | excess_nll | -4.55e-05 | -0.00014 | 4.11e-05 | -0.000144 | 3.61e-05 | -0.000144 | 5.34e-05 |
| recency-a0-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 3.4 | -4.5512 | 10.95 | -5.05 | 10.65 | -5.097 | 11.897 |
| recency-a0-b00.2-Binf-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 6.57e-06 | 1.01e-06 | 1.23e-05 | 1.18e-06 | 1.26e-05 | 3.17e-07 | 1.28e-05 |
| recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.000474 | -0.000792 | -0.000195 | -0.000837 | -0.000222 | -0.000807 | -0.000142 |
| recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0081 | -0.0175 | 0.0015 | -0.0169 | 0.0022 | -0.0187 | 0.0024 |
| recency-a0-b00.8-Binf-P0 | nll | -2.38e-05 | -0.000168 | 0.000114 | -0.000176 | 0.000109 | -0.000177 | 0.000129 |
| recency-a0-b00.8-Binf-P0 | cos | 2.53e-05 | -5.02e-05 | 0.000123 | -3.78e-05 | 0.000153 | -7.03e-05 | 0.000121 |
| recency-a0-b00.8-Binf-P0 | excess_nll | -2.76e-05 | -8.75e-05 | 3.15e-05 | -9e-05 | 2.99e-05 | -9.37e-05 | 3.84e-05 |
| recency-a0-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 4.3 | -4.35 | 12.4 | -4.9155 | 11.961 | -4.8713 | 13.4713 |
| recency-a0-b00.8-Binf-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000134 | -0.000177 | -9.25e-05 | -0.000181 | -9.56e-05 | -0.000181 | -8.68e-05 |
| recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | -0.000963 | -0.0019 | 0.000109 | -0.0018 | 0.000224 | -0.0021 | 0.000139 |
| recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.000927 | -0.0148 | 0.0126 | -0.0143 | 0.0131 | -0.016 | 0.0142 |
| recency-a0.05-b00.2-Binf-P0 | nll | -0.000317 | -0.0021 | 0.0014 | -0.0022 | 0.0013 | -0.0022 | 0.0016 |
| recency-a0.05-b00.2-Binf-P0 | cos | -2.55e-05 | -0.000103 | 4.65e-05 | -0.000108 | 4.33e-05 | -0.000107 | 5.64e-05 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll | -3.65e-05 | -0.000124 | 4.93e-05 | -0.000127 | 4.78e-05 | -0.000134 | 6.06e-05 |
| recency-a0.05-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 5.65 | -2.55 | 13.65 | -2.8 | 13.35 | -3.1638 | 14.4638 |
| recency-a0.05-b00.2-Binf-P0 | belief_path_mean_diff | 0.0031 | -0.0016 | 0.0077 | -0.0018 | 0.0076 | -0.0019 | 0.0082 |
| recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 0.0171 | 0.0146 | 0.0196 | 0.0147 | 0.0196 | 0.0144 | 0.0198 |
| recency-a0.05-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 0.000128 | -0.000451 | 0.000757 | -0.000421 | 0.000795 | -0.000532 | 0.000787 |
| recency-a0.05-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.000858 | -0.0028 | 0.0012 | -0.0027 | 0.0014 | -0.0031 | 0.0014 |
| recency-a0.05-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0051 | -0.0196 | 0.0116 | -0.0176 | 0.0153 | -0.0224 | 0.0123 |
| recency-a0.05-b00.8-Binf-P0 | nll | 0.000472 | -0.000979 | 0.0019 | -0.001 | 0.0019 | -0.0011 | 0.0021 |
| recency-a0.05-b00.8-Binf-P0 | cos | -6.22e-05 | -0.000145 | 6.21e-06 | -0.000164 | -2.93e-06 | -0.000145 | 2.05e-05 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll | -3.87e-05 | -9.91e-05 | 2.81e-05 | -9.37e-05 | 3.54e-05 | -0.000108 | 3.04e-05 |
| recency-a0.05-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 5.7 | -2.7 | 13.7 | -3.45 | 13.1 | -3.2782 | 14.6782 |
| recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 0.0041 | 2.46e-05 | 0.008 | -0.000229 | 0.0078 | -0.000247 | 0.0085 |
| recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 0.0181 | 0.0159 | 0.0203 | 0.0158 | 0.0202 | 0.0156 | 0.0205 |
| recency-a0.05-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000368 | -0.000959 | 0.000167 | -0.000992 | 0.00014 | -0.000975 | 0.00024 |
| recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | -0.00075 | -0.0034 | 0.0014 | -0.0042 | 0.0011 | -0.0034 | 0.0019 |
| recency-a0.05-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0095 | -0.0221 | 0.0036 | -0.0213 | 0.0047 | -0.0236 | 0.0047 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.000557 | -0.0023 | 0.0032 | -0.0024 | 0.003 | -0.0025 | 0.0036 |
| recency-a0.3-b00.2-Binf-P0 | cos | -1.29e-05 | -7.07e-05 | 4.22e-05 | -7.16e-05 | 4.16e-05 | -7.61e-05 | 5.04e-05 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll | -1.4e-05 | -0.000114 | 8.67e-05 | -0.000112 | 8.95e-05 | -0.000124 | 9.57e-05 |
| recency-a0.3-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 6.8 | -2.3 | 15.25 | -3.15 | 14.55 | -2.8006 | 16.4006 |
| recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 0.0032 | -0.0021 | 0.0083 | -0.0024 | 0.008 | -0.0025 | 0.0089 |
| recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 0.0287 | 0.0252 | 0.0324 | 0.0253 | 0.0326 | 0.0247 | 0.0327 |
| recency-a0.3-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000313 | -0.000869 | 0.000239 | -0.000889 | 0.00022 | -0.000922 | 0.000296 |
| recency-a0.3-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.0016 | -0.0055 | 0.0018 | -0.0061 | 0.0015 | -0.0056 | 0.0024 |
| recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0172 | -0.0364 | 0.0044 | -0.0343 | 0.0083 | -0.0401 | 0.0056 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.000239 | -0.0025 | 0.0028 | -0.0026 | 0.0027 | -0.0027 | 0.0032 |
| recency-a0.3-b00.8-Binf-P0 | cos | -1.5e-05 | -6.71e-05 | 3.9e-05 | -6.41e-05 | 4.21e-05 | -7.35e-05 | 4.35e-05 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll | 9.59e-06 | -9e-05 | 0.000112 | -8.64e-05 | 0.000115 | -0.0001 | 0.00012 |
| recency-a0.3-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 7.2 | -2.05 | 15.85 | -3 | 15.2 | -2.6261 | 17.0261 |
| recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 0.003 | -0.0026 | 0.0082 | -0.0029 | 0.0079 | -0.0029 | 0.0089 |
| recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 0.0284 | 0.0246 | 0.0322 | 0.0249 | 0.0325 | 0.0242 | 0.0325 |
| recency-a0.3-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000287 | -0.000934 | 0.00036 | -0.000934 | 0.000361 | -0.000998 | 0.000423 |
| recency-a0.3-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 0.0015 | -0.003 | 0.0068 | -0.0024 | 0.008 | -0.004 | 0.0069 |
| recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0158 | -0.0356 | 0.0062 | -0.0331 | 0.0101 | -0.0391 | 0.0074 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell_noprobe | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0019 | 0.6628 |  |  |  |  |  |  | 0.95 | 14 |
| betabern-s2-m00.5-Binf-P0 | cos | -5.88e-05 | -0.2825 |  |  |  |  |  |  | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | angle_noprobe_minus_probe_deg | -0.1114 | -0.2008 | -0.3702 | 0.0979 | -0.4352 | 0.0641 | -0.3712 | 0.1483 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 0.5753 | 0.6538 | 0.1986 | 0.9443 | 0.1786 | 0.9262 | 0.1634 | 0.9871 | 0.95 | 14 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_noprobe_minus_probe | -1.62e-05 | -0.0478 | -0.000163 | 0.000129 | -0.00016 | 0.000133 | -0.000175 | 0.000143 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | nll | -8.16e-05 | -0.1549 |  |  |  |  |  |  | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | cos | -1.69e-05 | -0.2371 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0339 | -0.1438 | -0.1337 | 0.0674 | -0.1309 | 0.0698 | -0.144 | 0.0763 | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | rel_nll_improvement_pct | -0.019 | -0.1469 | -0.0762 | 0.0351 | -0.0782 | 0.0331 | -0.0796 | 0.0416 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | -4.55e-05 | -0.2154 | -0.00014 | 4.11e-05 | -0.000144 | 3.61e-05 | -0.000144 | 5.34e-05 | 0.95 | 7 |
| recency-a0-b00.8-Binf-P0 | nll | -2.38e-05 | -0.073 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.8-Binf-P0 | cos | 2.53e-05 | 0.1237 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0032 | -0.0079 | -0.1787 | 0.1658 | -0.1826 | 0.1625 | -0.1919 | 0.1856 | 0.95 | 10 |
| recency-a0-b00.8-Binf-P0 | rel_nll_improvement_pct | -0.0088 | -0.0682 | -0.0658 | 0.0461 | -0.0694 | 0.0431 | -0.0692 | 0.0516 | 0.95 | 10 |
| recency-a0-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | -2.76e-05 | -0.196 | -8.75e-05 | 3.15e-05 | -9e-05 | 2.99e-05 | -9.37e-05 | 3.84e-05 | 0.95 | 9 |
| recency-a0.05-b00.2-Binf-P0 | nll | -0.000317 | -0.0793 |  |  |  |  |  |  | 0.95 | 9 |
| recency-a0.05-b00.2-Binf-P0 | cos | -2.55e-05 | -0.1455 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0351 | -0.0668 | -0.2616 | 0.1855 | -0.264 | 0.1843 | -0.2807 | 0.2106 | 0.95 | 10 |
| recency-a0.05-b00.2-Binf-P0 | rel_nll_improvement_pct | -0.1203 | -0.0931 | -0.6784 | 0.4195 | -0.7029 | 0.3954 | -0.7249 | 0.4843 | 0.95 | 9 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | -3.65e-05 | -0.176 | -0.000124 | 4.93e-05 | -0.000127 | 4.78e-05 | -0.000134 | 6.06e-05 | 0.95 | 10 |
| recency-a0.05-b00.8-Binf-P0 | nll | 0.000472 | 0.1377 |  |  |  |  |  |  | 0.95 | 11 |
| recency-a0.05-b00.8-Binf-P0 | cos | -6.22e-05 | -0.3519 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0.05-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | -0.1339 | -0.3143 | -0.3232 | 0.0436 | -0.3295 | 0.0393 | -0.3333 | 0.0655 | 0.95 | 8 |
| recency-a0.05-b00.8-Binf-P0 | rel_nll_improvement_pct | 0.1618 | 0.1406 | -0.3232 | 0.6542 | -0.3362 | 0.6424 | -0.3766 | 0.7001 | 0.95 | 11 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | -3.87e-05 | -0.2621 | -9.91e-05 | 2.81e-05 | -9.37e-05 | 3.54e-05 | -0.000108 | 3.04e-05 | 0.95 | 7 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.000557 | 0.0858 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0.3-b00.2-Binf-P0 | cos | -1.29e-05 | -0.0951 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.3-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0322 | -0.0669 | -0.2372 | 0.169 | -0.2352 | 0.1709 | -0.2576 | 0.1932 | 0.95 | 10 |
| recency-a0.3-b00.2-Binf-P0 | rel_nll_improvement_pct | 0.1466 | 0.0655 | -0.8312 | 1.0646 | -0.8967 | 1.0036 | -0.9007 | 1.1938 | 0.95 | 12 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | -1.4e-05 | -0.0599 | -0.000114 | 8.67e-05 | -0.000112 | 8.95e-05 | -0.000124 | 9.57e-05 | 0.95 | 8 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.000239 | 0.0383 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0.3-b00.8-Binf-P0 | cos | -1.5e-05 | -0.1202 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0.3-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0342 | -0.0778 | -0.2169 | 0.158 | -0.2036 | 0.1737 | -0.2397 | 0.1714 | 0.95 | 8 |
| recency-a0.3-b00.8-Binf-P0 | rel_nll_improvement_pct | 0.0205 | 0.0095 | -0.9141 | 0.9081 | -0.9603 | 0.8574 | -0.9852 | 1.0261 | 0.95 | 12 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | 9.59e-06 | 0.0408 | -9e-05 | 0.000112 | -8.64e-05 | 0.000115 | -0.0001 | 0.00012 | 0.95 | 8 |


## [prespecified-estimation] H2 companion: likelihood profiles over (b0, alpha) and observed-Fisher SEs (C; noprobe - probe, positive = probes tighter)

**Profile edge and optimisation flags** (280 profiles): 0 TRUNCATED by grid (1-D 95% interval, joint 95% region or minimum at the alpha = 0.6 grid edge; width is then a lower bound), 153 at parameter boundary (alpha = 0, b0 = 0 or 1), 80 with the minimum on a grid edge; nuisance check: 14 profiles with a theta-restart improvement > 0.001 nats (0 at contour / minimum points; 0 95%-membership changes), 0 with a prior-corrected grid value below the fit (< -1e-06), 0 without optimisation checks. Multi-start refinement (fitted theta + Fibonacci seeding + neighbour continuation): 0 not converged, 0 missing; largest lowering vs the single warm start 477 nats (0.108 where 2dNLL <= 20), 2 joint-95% membership changes vs the warm start. The nuisance check above is the independent final check on the refined surface. Counts per cell and arm: tables `profile_checks` and `edge_flags`.

**Limitations of the likelihood-ratio thresholds:**

- The chi-square thresholds (3.84 for the 1-D intervals, 5.99 for the joint (b0, alpha) region) are large-sample approximations, applied to a grid; they are not exact.
- They are invalid at boundary truths: at alpha* = 0 (the H3 cells) the limiting distribution of the likelihood-ratio statistic is a chi-square mixture (e.g. 0.5 chi2_0 + 0.5 chi2_1 for one boundary parameter), and b0* near 0 or 1 is likewise a boundary case; the nominal 95% does not apply there.
- They are invalid under misspecification: in the Beta-Bernoulli cells (the H1 cells) estimator C's recency model is misspecified, so the profile concerns the pseudo-true (b0, alpha) of the recency model, not a true parameter, and nominal coverage is not guaranteed. No sandwich (robust) correction is applied.
- Hence profile widths, the joint-region area and their noprobe - probe differences are reported descriptively, as relative comparisons between the two arms on identical grids, NOT as calibrated confidence sets.
- A profile whose interval or region reaches a grid edge is flagged: at alpha = 0, b0 = 0 or b0 = 1 the set ends at the parameter boundary (the width is then the width inside the parameter space); at the alpha = 0.6 upper grid edge it is TRUNCATED by the grid and its width is only a lower bound.
- Theta is re-optimised at each grid point from several starts (the fitted theta; 6 Fibonacci starts at the contour, interval-end, lattice and minimum points; then the theta of each grid neighbour until no untried start is left). An independent final check re-optimises theta from 11 other deterministic starts at a subset of points of the final surface and reports (does not replace) any remaining improvement. This is a multi-start local search: it cannot certify the global theta optimum.

**Profile grid-resolution caveat (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The approved alpha grid has a smallest step of 0.0025. In the alpha* = 0 cells this step is 1.7-5.1 median Fisher SEs of alpha, and the 1-D 95% alpha interval is a single grid point (width 0) in 58 of 80 profiles there: alpha widths in these cells are below grid resolution and NOT interpretable (cells/arms flagged unreliable: 4). The grid minimum lies > 0.1 nats above the fitted NLL in 67 of 280 profiles (max 1.94 nats), so 2dNLL relative to the grid minimum is understated there. Widths are descriptive, arm-relative comparisons on identical grids.


**intervals**

| cell_noprobe | quantity | mean_noprobe | mean_probe | d_mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | n | bootstrapped | n_edge_noprobe | n_edge_probe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | width95_alpha | 0.0071 | 0.0073 | -0.000125 | -0.000875 | 0.00075 | -0.000875 | 0.000875 | -0.001 | 0.000763 | 20 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | width95_b0 | 0.0887 | 0.0925 | -0.0038 | -0.01 | 0.0025 | -0.01 | 0.0025 | -0.0106 | 0.0031 | 20 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | region95_area | 0.0014 | 0.0014 | -1.25e-05 | -0.000141 | 0.000119 | -0.000134 | 0.000125 | -0.000151 | 0.000126 | 20 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | se_alpha | 0.0024 | 0.0024 | -4.25e-05 | -0.000174 | 8.67e-05 | -0.000176 | 8.47e-05 | -0.000183 | 9.84e-05 | 20 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | se_b0 | 0.0291 | 0.0296 | -0.00055 | -0.0012 | 0.000116 | -0.0012 | 0.000109 | -0.0013 | 0.000176 | 20 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | theta_se_deg | 1.415 | 1.4231 | -0.0081 | -0.0246 | 0.0053 | -0.0285 | 0.0035 | -0.0245 | 0.0082 | 20 | yes | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | width95_alpha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20 | yes | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | width95_b0 | 0.0438 | 0.0413 | 0.0025 | -0.0037 | 0.0088 | -0.0037 | 0.0088 | -0.004 | 0.009 | 20 | yes | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | region95_area | 0.000111 | 0.000113 | -1.56e-06 | -9.38e-06 | 6.25e-06 | -9.38e-06 | 6.25e-06 | -1.04e-05 | 7.28e-06 | 20 | yes | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | se_alpha | 0.000494 | 0.000487 | 6.57e-06 | 9.28e-07 | 1.22e-05 | 1.09e-06 | 1.24e-05 | 3.17e-07 | 1.28e-05 | 20 | yes | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | se_b0 | 0.0276 | 0.0281 | -0.000474 | -0.000797 | -0.000191 | -0.000857 | -0.000223 | -0.000807 | -0.000142 | 20 | yes | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | theta_se_deg | 1.3653 | 1.3734 | -0.0081 | -0.0175 | 0.0019 | -0.0169 | 0.0027 | -0.0187 | 0.0024 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | width95_alpha | 0.0016 | 0.0021 | -0.0005 | -0.001 | -0.000125 | -0.0011 | -0.000125 | -0.00098 | -1.98e-05 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | width95_b0 | 0.0812 | 0.0925 | -0.0112 | -0.0212 | -0.0038 | -0.0237 | -0.005 | -0.0209 | -0.0016 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | region95_area | 0.000288 | 0.000345 | -5.78e-05 | -9.69e-05 | -2.34e-05 | -0.000103 | -2.66e-05 | -9.79e-05 | -1.78e-05 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | se_alpha | 0.0014 | 0.0016 | -0.000134 | -0.000178 | -9.33e-05 | -0.000182 | -9.6e-05 | -0.000181 | -8.68e-05 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | se_b0 | 0.0437 | 0.0446 | -0.000963 | -0.0019 | 8.58e-05 | -0.0019 | 0.000185 | -0.0021 | 0.000139 | 20 | yes | 20 | 20 |
| recency-a0-b00.8-Binf-P0 | theta_se_deg | 1.5549 | 1.5558 | -0.000927 | -0.0149 | 0.0126 | -0.0149 | 0.0126 | -0.016 | 0.0142 | 20 | yes | 20 | 20 |
| recency-a0.05-b00.2-Binf-P0 | width95_alpha | 0.0326 | 0.0323 | 0.000375 | -0.0016 | 0.0025 | -0.0015 | 0.0026 | -0.0019 | 0.0026 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.2-Binf-P0 | width95_b0 | 0.2175 | 0.2213 | -0.0038 | -0.0137 | 0.005 | -0.0138 | 0.005 | -0.014 | 0.0065 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.2-Binf-P0 | region95_area | 0.0099 | 0.0098 | 9.45e-05 | -0.000691 | 0.000888 | -0.000675 | 0.000899 | -0.000757 | 0.000946 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.2-Binf-P0 | se_alpha | 0.009 | 0.0089 | 0.000128 | -0.000452 | 0.000752 | -0.000406 | 0.000812 | -0.000532 | 0.000787 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.2-Binf-P0 | se_b0 | 0.0615 | 0.0623 | -0.000858 | -0.0028 | 0.0013 | -0.0027 | 0.0015 | -0.0031 | 0.0014 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.2-Binf-P0 | theta_se_deg | 1.4337 | 1.4388 | -0.0051 | -0.0197 | 0.0117 | -0.0182 | 0.0145 | -0.0224 | 0.0123 | 20 | yes | 2 | 2 |
| recency-a0.05-b00.8-Binf-P0 | width95_alpha | 0.0365 | 0.038 | -0.0015 | -0.0041 | 0.000875 | -0.0042 | 0.00075 | -0.0042 | 0.0012 | 20 | yes | 5 | 5 |
| recency-a0.05-b00.8-Binf-P0 | width95_b0 | 0.2363 | 0.2475 | -0.0113 | -0.0238 | -0.0013 | -0.0275 | -0.0025 | -0.0235 | 0.001 | 20 | yes | 5 | 5 |
| recency-a0.05-b00.8-Binf-P0 | region95_area | 0.01 | 0.0107 | -0.000717 | -0.0017 | 5.16e-05 | -0.0019 | -5.78e-05 | -0.0016 | 0.000214 | 20 | yes | 5 | 5 |
| recency-a0.05-b00.8-Binf-P0 | se_alpha | 0.0102 | 0.0106 | -0.000368 | -0.000963 | 0.000163 | -0.001 | 0.000127 | -0.000975 | 0.00024 | 20 | yes | 5 | 5 |
| recency-a0.05-b00.8-Binf-P0 | se_b0 | 0.0715 | 0.0723 | -0.00075 | -0.0035 | 0.0014 | -0.0043 | 0.001 | -0.0034 | 0.0019 | 20 | yes | 5 | 5 |
| recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 1.4496 | 1.4591 | -0.0095 | -0.0224 | 0.0037 | -0.0221 | 0.004 | -0.0236 | 0.0047 | 20 | yes | 5 | 5 |
| recency-a0.3-b00.2-Binf-P0 | width95_alpha | 0.111 | 0.1125 | -0.0015 | -0.007 | 0.004 | -0.007 | 0.004 | -0.0074 | 0.0044 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.2-Binf-P0 | width95_b0 | 0.435 | 0.435 | -5.55e-18 | -0.0137 | 0.0137 | -0.0138 | 0.0137 | -0.0147 | 0.0147 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.2-Binf-P0 | region95_area | 0.0703 | 0.0712 | -0.000897 | -0.0032 | 0.0016 | -0.0031 | 0.0016 | -0.0035 | 0.0017 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.2-Binf-P0 | se_alpha | 0.0321 | 0.0324 | -0.000313 | -0.000877 | 0.000228 | -0.000896 | 0.000212 | -0.000922 | 0.000296 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.2-Binf-P0 | se_b0 | 0.1347 | 0.1363 | -0.0016 | -0.0056 | 0.0018 | -0.0063 | 0.0014 | -0.0056 | 0.0024 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 1.4399 | 1.4572 | -0.0172 | -0.0368 | 0.0044 | -0.035 | 0.0076 | -0.0401 | 0.0056 | 20 | yes | 9 | 9 |
| recency-a0.3-b00.8-Binf-P0 | width95_alpha | 0.1085 | 0.114 | -0.0055 | -0.0105 | -0.0005 | -0.01 | -2.78e-18 | -0.0111 | 7.39e-05 | 20 | yes | 11 | 13 |
| recency-a0.3-b00.8-Binf-P0 | width95_b0 | 0.4062 | 0.4038 | 0.0025 | -0.0338 | 0.0387 | -0.0325 | 0.04 | -0.0369 | 0.0419 | 20 | yes | 11 | 13 |
| recency-a0.3-b00.8-Binf-P0 | region95_area | 0.0649 | 0.064 | 0.000812 | -0.0058 | 0.0077 | -0.0055 | 0.0081 | -0.0065 | 0.0082 | 20 | yes | 11 | 13 |
| recency-a0.3-b00.8-Binf-P0 | se_alpha | 0.0323 | 0.0326 | -0.000287 | -0.000933 | 0.00037 | -0.000925 | 0.000378 | -0.000998 | 0.000423 | 20 | yes | 11 | 13 |
| recency-a0.3-b00.8-Binf-P0 | se_b0 | 0.1424 | 0.1409 | 0.0015 | -0.0032 | 0.0067 | -0.0027 | 0.0077 | -0.004 | 0.0069 | 20 | yes | 11 | 13 |
| recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 1.4435 | 1.4593 | -0.0158 | -0.0359 | 0.0064 | -0.0337 | 0.0097 | -0.0391 | 0.0074 | 20 | yes | 11 | 13 |


**profile_checks**

| cell | arm | n | n_truncated_by_grid | n_at_parameter_boundary | n_interior | n_truncated_ci95_1d | n_truncated_joint95 | n_argmin_on_grid_edge | n_argmin_truncated | n_truncation_edge_checks | n_missing_optimisation_checks | nuisance_max_improvement | nuisance_max_improvement_near_region | n_nuisance_flagged | n_nuisance_flagged_near_region | n_nuisance_membership_changes | n_nuisance_grid_min_improved | grid_min_minus_fit_nll_min | prior_offset_min | penalised_gap_min | n_grid_below_fit | frac_success_min | frac_success_mean | n_missing_refinement | n_refine_not_converged | refine_max_change | refine_max_change_near_region | n_refine_membership_changes | refine_points_changed_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | noprobe | 20 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0.000571 | 2.71e-06 | 0 | 0 | 0 | 0 | 0.0183 | -0.000929 | 0.0185 | 0 | 0.9889 | 0.9949 | 0 | 0 | 105.2217 | 0.0624 | 0 | 769.45 |
| betabern-s2-m00.5-Binf-P1 | probe | 20 | 0 | 0 | 20 | 0 | 0 | 0 | 0 | 20 | 0 | 0.0319 | 3.72e-06 | 3 | 0 | 0 | 0 | 0.00022 | -0.0012 | 0.000242 | 0 | 0.9834 | 0.995 | 0 | 0 | 58.4319 | 0.0669 | 0 | 753.5 |
| recency-a0-b00.2-Binf-P0 | noprobe | 20 | 0 | 20 | 0 | 0 | 0 | 20 | 0 | 20 | 0 | 0.0038 | 1.42e-05 | 3 | 0 | 0 | 0 | 0.0028 | -0.0036 | 0.0025 | 0 | 0.9686 | 0.9971 | 0 | 0 | 391.7858 | 0.0077 | 0 | 2211.7 |
| recency-a0-b00.2-Binf-P1 | probe | 20 | 0 | 20 | 0 | 0 | 0 | 20 | 0 | 20 | 0 | 15.8953 | 6.22e-05 | 3 | 0 | 0 | 0 | -1.35e-05 | -0.0032 | 9.62e-06 | 0 | 0.9734 | 0.9971 | 0 | 0 | 362.3308 | 0.0065 | 0 | 2160.8 |
| recency-a0-b00.8-Binf-P0 | noprobe | 20 | 0 | 20 | 0 | 0 | 0 | 17 | 0 | 20 | 0 | 0.000965 | 2.59e-07 | 0 | 0 | 0 | 0 | 0.0086 | -0.0081 | 0.0092 | 0 | 0.9257 | 0.9698 | 0 | 0 | 476.7517 | 0.0876 | 0 | 1589.35 |
| recency-a0-b00.8-Binf-P1 | probe | 20 | 0 | 20 | 0 | 0 | 0 | 13 | 0 | 20 | 0 | 1.0415 | 3.05e-08 | 1 | 0 | 0 | 0 | 3.1e-05 | -0.0156 | 1.09e-05 | 0 | 0.9449 | 0.9708 | 0 | 0 | 471.0659 | 0.0625 | 0 | 1512.7 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | 20 | 0 | 2 | 18 | 0 | 0 | 0 | 0 | 20 | 0 | 0.0038 | 0.000657 | 1 | 0 | 0 | 0 | 0.000859 | -0.0031 | 0.000406 | 0 | 0.986 | 0.9943 | 0 | 0 | 126.5508 | 0.0708 | 0 | 842.35 |
| recency-a0.05-b00.2-Binf-P1 | probe | 20 | 0 | 4 | 16 | 0 | 0 | 0 | 0 | 20 | 0 | 0.002 | 0.000662 | 1 | 0 | 0 | 0 | 0.000567 | -0.006 | 0.000867 | 0 | 0.9889 | 0.995 | 0 | 0 | 129.2497 | 0.0587 | 0 | 845.35 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | 20 | 0 | 6 | 14 | 0 | 0 | 1 | 0 | 20 | 0 | 0.000214 | 0.000214 | 0 | 0 | 0 | 0 | 0.00095 | -0.0081 | 0.0012 | 0 | 0.9797 | 0.9911 | 0 | 0 | 169.0512 | 0.1077 | 0 | 883.4 |
| recency-a0.05-b00.8-Binf-P1 | probe | 20 | 0 | 8 | 12 | 0 | 0 | 1 | 0 | 20 | 0 | 0.0017 | 2.27e-05 | 1 | 0 | 0 | 0 | 0.000255 | -0.0034 | 0.000141 | 0 | 0.9697 | 0.9899 | 0 | 0 | 178.6024 | 0.0335 | 0 | 841.25 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | 20 | 0 | 12 | 8 | 0 | 0 | 0 | 0 | 20 | 0 | 0.000201 | 8.83e-07 | 0 | 0 | 0 | 0 | -1.05e-05 | -0.0096 | 0.000578 | 0 | 0.9889 | 0.9943 | 0 | 0 | 177.5896 | 0.076 | 0 | 809.25 |
| recency-a0.3-b00.2-Binf-P1 | probe | 20 | 0 | 12 | 8 | 0 | 0 | 1 | 0 | 20 | 0 | 0.000807 | 2.18e-05 | 0 | 0 | 0 | 0 | -0.0012 | -0.0072 | 0.0017 | 0 | 0.9545 | 0.9926 | 0 | 0 | 178.0255 | 0.053 | 0 | 822 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | 20 | 0 | 15 | 5 | 0 | 0 | 4 | 0 | 20 | 0 | 0.000206 | 1.74e-06 | 0 | 0 | 0 | 0 | -0.000604 | -0.0068 | 9.12e-05 | 0 | 0.9852 | 0.9934 | 0 | 0 | 191.5421 | 0.0488 | 1 | 815.4 |
| recency-a0.3-b00.8-Binf-P1 | probe | 20 | 0 | 14 | 6 | 0 | 0 | 3 | 0 | 20 | 0 | 0.0021 | 1.73e-06 | 1 | 0 | 0 | 0 | -0.0018 | -0.0051 | 0.000121 | 0 | 0.9848 | 0.9933 | 0 | 0 | 193.0002 | 0.0741 | 1 | 838.15 |


**edge_flags**

| cell | arm | edge | kind | ci95_1d | joint95 | argmin |
|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 20 | 20 | 20 |
| recency-a0-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 20 | 20 | 20 |
| recency-a0-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 19 | 20 | 17 |
| recency-a0-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 1 | 2 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 19 | 20 | 13 |
| recency-a0-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 1 | 2 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 2 | 2 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 2 | 4 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 5 | 6 | 1 |
| recency-a0.05-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 5 | 8 | 1 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 9 | 12 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 9 | 12 | 1 |
| recency-a0.3-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 11 | 15 | 4 |
| recency-a0.3-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 13 | 14 | 3 |


**per_seed**

| cell_noprobe | seed | width95_alpha_noprobe | width95_alpha_probe | d_width95_alpha | width95_b0_noprobe | width95_b0_probe | d_width95_b0 | region95_area_noprobe | region95_area_probe | d_region95_area | se_alpha_noprobe | se_alpha_probe | d_se_alpha | se_b0_noprobe | se_b0_probe | d_se_b0 | theta_se_deg_noprobe | theta_se_deg_probe | d_theta_se_deg | edge_status_noprobe | nuisance_max_impr_noprobe | edge_status_probe | nuisance_max_impr_probe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | 0 | 0.005 | 0.0075 | -0.0025 | 0.075 | 0.075 | -5.55e-17 | 0.000938 | 0.000937 | 8.67e-19 | 0.0019 | 0.0023 | -0.00034 | 0.0238 | 0.0252 | -0.0014 | 1.4525 | 1.4185 | 0.034 | interior | 3.84e-09 | interior | 3.66e-07 |
| betabern-s2-m00.5-Binf-P0 | 1 | 0.0075 | 0.0075 | 0 | 0.1 | 0.1 | 0 | 0.0012 | 0.0014 | -0.00025 | 0.0024 | 0.0022 | 0.000156 | 0.0319 | 0.0331 | -0.0012 | 1.3179 | 1.2836 | 0.0344 | interior | 3.84e-07 | interior | 3.09e-08 |
| betabern-s2-m00.5-Binf-P0 | 2 | 0.005 | 0.005 | 0 | 0.075 | 0.1 | -0.025 | 0.0013 | 0.0012 | 2.17e-19 | 0.0021 | 0.0021 | -3.56e-05 | 0.0306 | 0.0317 | -0.0011 | 1.4443 | 1.4502 | -0.0059 | interior | 4.93e-08 | interior | 3.72e-06 |
| betabern-s2-m00.5-Binf-P0 | 3 | 0.0125 | 0.0075 | 0.005 | 0.075 | 0.075 | -5.55e-17 | 0.002 | 0.0011 | 0.000875 | 0.0032 | 0.0025 | 0.000728 | 0.0303 | 0.027 | 0.0032 | 1.4314 | 1.4252 | 0.0061 | interior | 7.69e-08 | interior | 6.05e-08 |
| betabern-s2-m00.5-Binf-P0 | 4 | 0.01 | 0.0125 | -0.0025 | 0.1 | 0.125 | -0.025 | 0.0015 | 0.0023 | -0.000813 | 0.0028 | 0.0037 | -0.000885 | 0.0295 | 0.0341 | -0.0046 | 1.4151 | 1.4224 | -0.0074 | interior | 1.01e-08 | interior | 9.65e-10 |
| betabern-s2-m00.5-Binf-P0 | 5 | 0.005 | 0.005 | 0 | 0.1 | 0.075 | 0.025 | 0.0011 | 0.001 | 6.25e-05 | 0.0019 | 0.0019 | 1.29e-05 | 0.0289 | 0.0287 | 0.000283 | 1.4435 | 1.4654 | -0.022 | interior | 3.78e-09 | interior | 3.58e-08 |
| betabern-s2-m00.5-Binf-P0 | 6 | 0.01 | 0.01 | 0 | 0.1 | 0.1 | 0 | 0.0018 | 0.0019 | -6.25e-05 | 0.003 | 0.003 | -4.36e-05 | 0.0299 | 0.0308 | -0.000928 | 1.3931 | 1.4025 | -0.0094 | interior | 6.3e-09 | interior | 6.77e-08 |
| betabern-s2-m00.5-Binf-P0 | 7 | 0.005 | 0.0075 | -0.0025 | 0.1 | 0.1 | 0 | 0.0013 | 0.0014 | -6.25e-05 | 0.0024 | 0.0026 | -0.000215 | 0.0274 | 0.0268 | 0.000515 | 1.4116 | 1.446 | -0.0344 | interior | 3.47e-08 | interior | 1.15e-07 |
| betabern-s2-m00.5-Binf-P0 | 8 | 0.0075 | 0.0075 | 0 | 0.075 | 0.1 | -0.025 | 0.0011 | 0.0013 | -0.00025 | 0.0023 | 0.0025 | -0.000253 | 0.027 | 0.0289 | -0.0019 | 1.4275 | 1.4466 | -0.0191 | interior | 3.82e-07 | interior | 1.66e-08 |
| betabern-s2-m00.5-Binf-P0 | 9 | 0.005 | 0.005 | 0 | 0.1 | 0.1 | 0 | 0.0012 | 0.0011 | 0.000125 | 0.0021 | 0.0021 | -6.45e-06 | 0.0307 | 0.0313 | -0.000593 | 1.4312 | 1.4405 | -0.0093 | interior | 2.4e-07 | interior | 0.0263 |
| betabern-s2-m00.5-Binf-P0 | 10 | 0.0075 | 0.005 | 0.0025 | 0.1 | 0.075 | 0.025 | 0.0012 | 0.0012 | 2.17e-19 | 0.0024 | 0.0022 | 0.000158 | 0.0271 | 0.0259 | 0.0013 | 1.4837 | 1.477 | 0.0067 | interior | 4.92e-09 | interior | 2.27e-07 |
| betabern-s2-m00.5-Binf-P0 | 11 | 0.005 | 0.005 | 0 | 0.075 | 0.075 | 0 | 0.000937 | 0.001 | -6.25e-05 | 0.0018 | 0.002 | -0.000128 | 0.0257 | 0.0259 | -0.000211 | 1.4819 | 1.4881 | -0.0062 | interior | 8.79e-09 | interior | 0.0042 |
| betabern-s2-m00.5-Binf-P0 | 12 | 0.0075 | 0.005 | 0.0025 | 0.075 | 0.075 | 0 | 0.0012 | 0.0013 | -6.25e-05 | 0.0022 | 0.0021 | 2.77e-05 | 0.0285 | 0.0289 | -0.000352 | 1.3582 | 1.3528 | 0.0054 | interior | 4.16e-07 | interior | 2.37e-07 |
| betabern-s2-m00.5-Binf-P0 | 13 | 0.01 | 0.01 | 0 | 0.1 | 0.1 | 0 | 0.002 | 0.0019 | 0.000125 | 0.0031 | 0.0032 | -5.46e-05 | 0.03 | 0.0299 | 9.12e-05 | 1.3792 | 1.3386 | 0.0407 | interior | 0.000571 | interior | 3.83e-07 |
| betabern-s2-m00.5-Binf-P0 | 14 | 0.0075 | 0.0075 | 0 | 0.1 | 0.1 | 0 | 0.0016 | 0.0014 | 0.000125 | 0.0027 | 0.0025 | 0.000244 | 0.0311 | 0.0307 | 0.000355 | 1.4069 | 1.3914 | 0.0155 | interior | 2.71e-06 | interior | 1.22e-07 |
| betabern-s2-m00.5-Binf-P0 | 15 | 0.005 | 0.0075 | -0.0025 | 0.075 | 0.075 | 0 | 0.0011 | 0.0011 | 0 | 0.0021 | 0.0021 | 1.43e-05 | 0.0274 | 0.0281 | -0.000784 | 1.3086 | 1.3616 | -0.053 | interior | 1.5e-07 | interior | 3.84e-07 |
| betabern-s2-m00.5-Binf-P0 | 16 | 0.005 | 0.0075 | -0.0025 | 0.075 | 0.1 | -0.025 | 0.001 | 0.0012 | -0.000188 | 0.002 | 0.0023 | -0.000291 | 0.027 | 0.0294 | -0.0024 | 1.3541 | 1.4755 | -0.1214 | interior | 2.11e-08 | interior | 0.0319 |
| betabern-s2-m00.5-Binf-P0 | 17 | 0.0075 | 0.0075 | 0 | 0.075 | 0.1 | -0.025 | 0.0016 | 0.0016 | 2.17e-19 | 0.0025 | 0.0025 | -8.09e-07 | 0.0296 | 0.0308 | -0.0012 | 1.4255 | 1.4447 | -0.0192 | interior | 5.37e-07 | interior | 1.19e-06 |
| betabern-s2-m00.5-Binf-P0 | 18 | 0.0075 | 0.0075 | 0 | 0.1 | 0.1 | 0 | 0.0016 | 0.0015 | 6.25e-05 | 0.0026 | 0.0025 | 4.82e-05 | 0.0329 | 0.0334 | -0.000521 | 1.4996 | 1.4961 | 0.0035 | interior | 6.49e-09 | interior | 3.38e-07 |
| betabern-s2-m00.5-Binf-P0 | 19 | 0.0075 | 0.0075 | 0 | 0.1 | 0.1 | 0 | 0.0015 | 0.0014 | 0.000125 | 0.0025 | 0.0025 | 1.24e-05 | 0.0323 | 0.0317 | 0.000538 | 1.434 | 1.436 | -0.002 | interior | 5.72e-08 | interior | 1.76e-08 |
| recency-a0-b00.2-Binf-P0 | 0 | 0 | 0 | 0 | 0.05 | 0.025 | 0.025 | 0.000125 | 0.000125 | 0 | 0.00051 | 0.000498 | 1.24e-05 | 0.0286 | 0.0291 | -0.000476 | 1.4512 | 1.4405 | 0.0107 | at parameter boundary | 5.54e-08 | at parameter boundary | 2e-08 |
| recency-a0-b00.2-Binf-P0 | 1 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 9.38e-05 | 0 | 0.000529 | 0.000518 | 1.15e-05 | 0.0253 | 0.0256 | -0.000321 | 1.2696 | 1.2291 | 0.0404 | at parameter boundary | 3.05e-09 | at parameter boundary | 2.12e-09 |
| recency-a0-b00.2-Binf-P0 | 2 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000125 | 9.38e-05 | 3.13e-05 | 0.000457 | 0.000457 | -1.37e-08 | 0.0305 | 0.0305 | 1.74e-05 | 1.3786 | 1.3854 | -0.0068 | at parameter boundary | 5.29e-10 | at parameter boundary | 2.57e-09 |
| recency-a0-b00.2-Binf-P0 | 3 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 9.38e-05 | 0 | 0.000515 | 0.00053 | -1.48e-05 | 0.0269 | 0.0269 | 4.44e-05 | 1.339 | 1.3381 | 0.000832 | at parameter boundary | 2.85e-08 | at parameter boundary | 5.09e-07 |
| recency-a0-b00.2-Binf-P0 | 4 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000125 | 0.000125 | 0 | 0.00045 | 0.000445 | 4.84e-06 | 0.0285 | 0.0292 | -0.000752 | 1.4078 | 1.4411 | -0.0333 | at parameter boundary | 5.96e-10 | at parameter boundary | 15.8953 |
| recency-a0-b00.2-Binf-P0 | 5 | 0 | 0 | 0 | 0.05 | 0.05 | 2.78e-17 | 0.000125 | 0.000125 | 0 | 0.000512 | 0.000521 | -9.12e-06 | 0.0284 | 0.0287 | -0.000306 | 1.3414 | 1.344 | -0.0026 | at parameter boundary | 1.63e-09 | at parameter boundary | 1.5e-08 |
| recency-a0-b00.2-Binf-P0 | 6 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 9.38e-05 | 0 | 0.0005 | 0.000495 | 5.14e-06 | 0.0286 | 0.0293 | -0.00072 | 1.4199 | 1.4322 | -0.0123 | at parameter boundary | 3.6e-10 | at parameter boundary | 2.68e-10 |
| recency-a0-b00.2-Binf-P0 | 7 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000125 | 0.000125 | 0 | 0.000517 | 0.000531 | -1.38e-05 | 0.0304 | 0.0318 | -0.0014 | 1.4715 | 1.501 | -0.0295 | at parameter boundary | 6.94e-06 | at parameter boundary | 3.86e-06 |
| recency-a0-b00.2-Binf-P0 | 8 | 0 | 0 | 0 | 0.05 | 0.025 | 0.025 | 9.38e-05 | 0.000125 | -3.13e-05 | 0.000511 | 0.000498 | 1.26e-05 | 0.0261 | 0.0261 | -4.07e-05 | 1.3765 | 1.4214 | -0.0449 | at parameter boundary | 1.28e-07 | at parameter boundary | 6.64e-09 |
| recency-a0-b00.2-Binf-P0 | 9 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 0.000125 | -3.12e-05 | 0.000506 | 0.000494 | 1.13e-05 | 0.0263 | 0.0264 | -0.000134 | 1.3599 | 1.3742 | -0.0143 | at parameter boundary | 1.09e-06 | at parameter boundary | 0.0079 |
| recency-a0-b00.2-Binf-P0 | 10 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000125 | 0.000125 | 0 | 0.000479 | 0.000467 | 1.24e-05 | 0.0277 | 0.0277 | 5.66e-05 | 1.4212 | 1.4269 | -0.0057 | at parameter boundary | 1.05e-09 | at parameter boundary | 4.25e-11 |
| recency-a0-b00.2-Binf-P0 | 11 | 0 | 0 | 0 | 0.05 | 0.025 | 0.025 | 9.38e-05 | 0.000125 | -3.13e-05 | 0.000451 | 0.000458 | -6.75e-06 | 0.0277 | 0.028 | -0.000355 | 1.3593 | 1.3661 | -0.0068 | at parameter boundary | 2.19e-09 | at parameter boundary | 5.43e-09 |
| recency-a0-b00.2-Binf-P0 | 12 | 0 | 0 | 0 | 0.05 | 0.025 | 0.025 | 9.38e-05 | 0.000125 | -3.12e-05 | 0.000464 | 0.000455 | 8.88e-06 | 0.027 | 0.027 | -6.16e-05 | 1.31 | 1.3055 | 0.0045 | at parameter boundary | 4.28e-10 | at parameter boundary | 2.46e-06 |
| recency-a0-b00.2-Binf-P0 | 13 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000125 | 0.000125 | 0 | 0.000519 | 0.000512 | 6.28e-06 | 0.028 | 0.0275 | 0.000499 | 1.3912 | 1.356 | 0.0352 | at parameter boundary | 2.72e-10 | at parameter boundary | 4.5e-07 |
| recency-a0-b00.2-Binf-P0 | 14 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000125 | 0.000125 | 0 | 0.000527 | 0.0005 | 2.63e-05 | 0.0266 | 0.0265 | 7.36e-05 | 1.335 | 1.3323 | 0.0027 | at parameter boundary | 2.59e-09 | at parameter boundary | 1.35e-08 |
| recency-a0-b00.2-Binf-P0 | 15 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000125 | 0.000125 | 0 | 0.000514 | 0.000479 | 3.49e-05 | 0.0261 | 0.0259 | 0.00021 | 1.2995 | 1.312 | -0.0126 | at parameter boundary | 5.73e-09 | at parameter boundary | 4.87e-09 |
| recency-a0-b00.2-Binf-P0 | 16 | 0 | 0 | 0 | 0.025 | 0.05 | -0.025 | 0.000125 | 9.38e-05 | 3.13e-05 | 0.000462 | 0.000455 | 7.36e-06 | 0.0288 | 0.0309 | -0.0021 | 1.3348 | 1.372 | -0.0372 | at parameter boundary | 0.0013 | at parameter boundary | 0.0472 |
| recency-a0-b00.2-Binf-P0 | 17 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 9.38e-05 | 0 | 0.00048 | 0.000475 | 5.33e-06 | 0.027 | 0.0277 | -0.000683 | 1.3367 | 1.3266 | 0.01 | at parameter boundary | 0.0016 | at parameter boundary | 5.92e-07 |
| recency-a0-b00.2-Binf-P0 | 18 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.38e-05 | 9.38e-05 | 0 | 0.000486 | 0.000459 | 2.69e-05 | 0.025 | 0.026 | -0.000955 | 1.3682 | 1.3979 | -0.0297 | at parameter boundary | 1.22e-06 | at parameter boundary | 2.27e-10 |
| recency-a0-b00.2-Binf-P0 | 19 | 0 | 0 | 0 | 0.025 | 0.05 | -0.025 | 0.000125 | 9.38e-05 | 3.13e-05 | 0.000492 | 0.000502 | -1.03e-05 | 0.0292 | 0.0313 | -0.0021 | 1.3353 | 1.3662 | -0.0309 | at parameter boundary | 0.0038 | at parameter boundary | 1.59e-08 |
| recency-a0-b00.8-Binf-P0 | 0 | 0.0025 | 0.005 | -0.0025 | 0.1 | 0.125 | -0.025 | 0.000344 | 0.000531 | -0.000187 | 0.0014 | 0.0016 | -0.000199 | 0.0395 | 0.0411 | -0.0017 | 1.6026 | 1.5604 | 0.0422 | at parameter boundary | 7.16e-06 | at parameter boundary | 2.55e-06 |
| recency-a0-b00.8-Binf-P0 | 1 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.37e-05 | 9.37e-05 | 0 | 0.0011 | 0.0013 | -0.000123 | 0.0411 | 0.0426 | -0.0015 | 1.446 | 1.3992 | 0.0468 | at parameter boundary | 5.33e-05 | at parameter boundary | 2.06e-05 |
| recency-a0-b00.8-Binf-P0 | 2 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000156 | 0.000125 | 3.12e-05 | 0.0014 | 0.0015 | -0.000104 | 0.0397 | 0.0409 | -0.0012 | 1.4921 | 1.4758 | 0.0163 | at parameter boundary | 5.56e-06 | at parameter boundary | 7.41e-06 |
| recency-a0-b00.8-Binf-P0 | 3 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.37e-05 | 0.000125 | -3.12e-05 | 0.0013 | 0.0014 | -1.46e-05 | 0.0374 | 0.0374 | -5.61e-05 | 1.6609 | 1.5986 | 0.0622 | at parameter boundary | 1.98e-06 | at parameter boundary | 7.8e-06 |
| recency-a0-b00.8-Binf-P0 | 4 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000219 | 0.000219 | 0 | 0.0012 | 0.0014 | -0.000177 | 0.0367 | 0.0379 | -0.0012 | 1.5838 | 1.5766 | 0.0072 | at parameter boundary | 4.46e-06 | at parameter boundary | 3.93e-06 |
| recency-a0-b00.8-Binf-P0 | 5 | 0 | 0 | 0 | 0.025 | 0.05 | -0.025 | 0.000125 | 9.38e-05 | 3.12e-05 | 0.0017 | 0.0018 | -0.00011 | 0.0427 | 0.0419 | 0.000795 | 1.5566 | 1.5957 | -0.0391 | at parameter boundary | 3.79e-06 | at parameter boundary | 0.000533 |
| recency-a0-b00.8-Binf-P0 | 6 | 0.005 | 0.005 | 0 | 0.175 | 0.175 | 0 | 0.000531 | 0.000562 | -3.13e-05 | 0.0017 | 0.0019 | -0.000157 | 0.0549 | 0.0566 | -0.0017 | 1.5702 | 1.5687 | 0.0015 | at parameter boundary | 6.14e-07 | at parameter boundary | 3.33e-08 |
| recency-a0-b00.8-Binf-P0 | 7 | 0.0025 | 0.0025 | 0 | 0.1 | 0.1 | 0 | 0.000313 | 0.000344 | -3.12e-05 | 0.0014 | 0.0015 | -4.53e-05 | 0.0445 | 0.0444 | 6.5e-05 | 1.5827 | 1.6175 | -0.0347 | at parameter boundary | 1.99e-06 | at parameter boundary | 1.3e-06 |
| recency-a0-b00.8-Binf-P0 | 8 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000125 | 9.37e-05 | 3.12e-05 | 0.0012 | 0.0013 | -2.85e-05 | 0.0384 | 0.0377 | 0.000692 | 1.5317 | 1.5846 | -0.0529 | at parameter boundary | 1.15e-05 | at parameter boundary | 4.3e-07 |
| recency-a0-b00.8-Binf-P0 | 9 | 0.0025 | 0.0025 | 0 | 0.1 | 0.1 | 0 | 0.000312 | 0.000344 | -3.12e-05 | 0.0014 | 0.0018 | -0.000343 | 0.0427 | 0.046 | -0.0034 | 1.6611 | 1.6488 | 0.0124 | at parameter boundary | 8.51e-07 | at parameter boundary | 6.86e-06 |
| recency-a0-b00.8-Binf-P0 | 10 | 0.005 | 0.005 | 0 | 0.15 | 0.175 | -0.025 | 0.000656 | 0.000844 | -0.000187 | 0.0019 | 0.0021 | -0.000149 | 0.064 | 0.0579 | 0.006 | 1.6639 | 1.6467 | 0.0171 | at parameter boundary | 2.43e-07 | at parameter boundary | 2.95e-06 |
| recency-a0-b00.8-Binf-P0 | 11 | 0.0025 | 0.0025 | 0 | 0.1 | 0.1 | 0 | 0.000375 | 0.0005 | -0.000125 | 0.0015 | 0.0017 | -0.000155 | 0.0466 | 0.0488 | -0.0022 | 1.6257 | 1.637 | -0.0113 | at parameter boundary | 3.88e-06 | at parameter boundary | 3.76e-05 |
| recency-a0-b00.8-Binf-P0 | 12 | 0.0025 | 0.0025 | 0 | 0.1 | 0.1 | 0 | 0.000313 | 0.000281 | 3.12e-05 | 0.0013 | 0.0013 | -2.96e-05 | 0.0446 | 0.045 | -0.000445 | 1.4762 | 1.4686 | 0.0076 | at parameter boundary | 4.01e-05 | at parameter boundary | 1.87e-06 |
| recency-a0-b00.8-Binf-P0 | 13 | 0.0025 | 0.0025 | 0 | 0.125 | 0.125 | 0 | 0.000406 | 0.000469 | -6.25e-05 | 0.0015 | 0.0015 | -3.25e-05 | 0.0472 | 0.0475 | -0.00036 | 1.5003 | 1.4838 | 0.0165 | at parameter boundary | 4.41e-06 | at parameter boundary | 5.69e-06 |
| recency-a0-b00.8-Binf-P0 | 14 | 0.0025 | 0.005 | -0.0025 | 0.125 | 0.15 | -0.025 | 0.000469 | 0.000531 | -6.25e-05 | 0.0015 | 0.0016 | -0.000134 | 0.0436 | 0.0455 | -0.0019 | 1.5394 | 1.517 | 0.0225 | at parameter boundary | 0.000965 | at parameter boundary | 4.33e-06 |
| recency-a0-b00.8-Binf-P0 | 15 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000219 | 0.00025 | -3.12e-05 | 0.0012 | 0.0012 | -1.02e-05 | 0.0379 | 0.0389 | -0.001 | 1.493 | 1.5068 | -0.0138 | at parameter boundary | 2.44e-05 | at parameter boundary | 9.37e-06 |
| recency-a0-b00.8-Binf-P0 | 16 | 0.0025 | 0.005 | -0.0025 | 0.1 | 0.175 | -0.075 | 0.000313 | 0.000594 | -0.000281 | 0.0014 | 0.0016 | -0.000264 | 0.0467 | 0.0524 | -0.0057 | 1.502 | 1.5517 | -0.0497 | at parameter boundary | 4.98e-06 | at parameter boundary | 0.000498 |
| recency-a0-b00.8-Binf-P0 | 17 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.37e-05 | 0.000187 | -9.37e-05 | 0.0016 | 0.002 | -0.000343 | 0.0446 | 0.0483 | -0.0037 | 1.5275 | 1.5624 | -0.0349 | at parameter boundary | 1.1e-06 | at parameter boundary | 8.42e-06 |
| recency-a0-b00.8-Binf-P0 | 18 | 0.0025 | 0.005 | -0.0025 | 0.1 | 0.15 | -0.05 | 0.000469 | 0.000594 | -0.000125 | 0.0013 | 0.0015 | -0.000191 | 0.042 | 0.0443 | -0.0024 | 1.5789 | 1.5845 | -0.0056 | at parameter boundary | 5.19e-05 | at parameter boundary | 1.0415 |
| recency-a0-b00.8-Binf-P0 | 19 | 0 | 0 | 0 | 0.025 | 0.025 | 0 | 0.000125 | 0.000125 | 0 | 0.0011 | 0.0011 | -6.38e-05 | 0.0388 | 0.0372 | 0.0015 | 1.5032 | 1.5319 | -0.0288 | at parameter boundary | 3.14e-05 | at parameter boundary | 2.69e-06 |
| recency-a0.05-b00.2-Binf-P0 | 0 | 0.035 | 0.0375 | -0.0025 | 0.25 | 0.25 | 0 | 0.011 | 0.0113 | -0.000281 | 0.0102 | 0.0108 | -0.000617 | 0.0659 | 0.069 | -0.0032 | 1.5179 | 1.4069 | 0.111 | interior | 5.85e-09 | interior | 9.28e-08 |
| recency-a0.05-b00.2-Binf-P0 | 1 | 0.035 | 0.0275 | 0.0075 | 0.225 | 0.2 | 0.025 | 0.012 | 0.0084 | 0.0036 | 0.01 | 0.0076 | 0.0024 | 0.0604 | 0.0562 | 0.0041 | 1.3241 | 1.2941 | 0.03 | interior | 1.06e-06 | interior | 7.3e-07 |
| recency-a0.05-b00.2-Binf-P0 | 2 | 0.0475 | 0.035 | 0.0125 | 0.225 | 0.25 | -0.025 | 0.013 | 0.0101 | 0.0029 | 0.0128 | 0.0094 | 0.0034 | 0.0816 | 0.07 | 0.0116 | 1.4594 | 1.4856 | -0.0262 | at parameter boundary | 2.48e-07 | at parameter boundary | 0.000172 |
| recency-a0.05-b00.2-Binf-P0 | 3 | 0.04 | 0.035 | 0.005 | 0.225 | 0.2 | 0.025 | 0.0132 | 0.0114 | 0.0017 | 0.0112 | 0.0102 | 0.000985 | 0.0621 | 0.0598 | 0.0023 | 1.4208 | 1.4038 | 0.017 | interior | 4.94e-08 | interior | 5.87e-07 |
| recency-a0.05-b00.2-Binf-P0 | 4 | 0.04 | 0.0375 | 0.0025 | 0.25 | 0.225 | 0.025 | 0.0125 | 0.0104 | 0.002 | 0.0108 | 0.0095 | 0.0013 | 0.0703 | 0.0664 | 0.004 | 1.4405 | 1.4394 | 0.0011 | interior | 1.01e-06 | interior | 4.04e-09 |
| recency-a0.05-b00.2-Binf-P0 | 5 | 0.02 | 0.0175 | 0.0025 | 0.2 | 0.2 | 0 | 0.006 | 0.0051 | 0.000875 | 0.0058 | 0.0052 | 0.000625 | 0.0558 | 0.0546 | 0.0011 | 1.485 | 1.5024 | -0.0175 | interior | 0.000657 | interior | 6.96e-08 |
| recency-a0.05-b00.2-Binf-P0 | 6 | 0.035 | 0.035 | 0 | 0.25 | 0.225 | 0.025 | 0.0108 | 0.0107 | 0.000125 | 0.0095 | 0.0095 | -6.22e-05 | 0.065 | 0.0656 | -0.000555 | 1.4097 | 1.4216 | -0.0119 | interior | 2.2e-07 | interior | 0.000657 |
| recency-a0.05-b00.2-Binf-P0 | 7 | 0.0375 | 0.0375 | 0 | 0.275 | 0.275 | 0 | 0.0123 | 0.0138 | -0.0015 | 0.0094 | 0.01 | -0.000591 | 0.0734 | 0.0704 | 0.0029 | 1.4544 | 1.4699 | -0.0154 | interior | 6.81e-08 | interior | 1.33e-08 |
| recency-a0.05-b00.2-Binf-P0 | 8 | 0.03 | 0.03 | 0 | 0.225 | 0.25 | -0.025 | 0.0093 | 0.0092 | 0.000125 | 0.0092 | 0.0089 | 0.000266 | 0.062 | 0.0683 | -0.0063 | 1.4752 | 1.4937 | -0.0185 | interior | 1.4e-06 | at parameter boundary | 1.11e-05 |
| recency-a0.05-b00.2-Binf-P0 | 9 | 0.03 | 0.025 | 0.005 | 0.175 | 0.175 | 0 | 0.0088 | 0.0064 | 0.0024 | 0.0089 | 0.0066 | 0.0022 | 0.0504 | 0.0476 | 0.0028 | 1.4324 | 1.4514 | -0.0191 | interior | 1.42e-08 | interior | 5.97e-06 |
| recency-a0.05-b00.2-Binf-P0 | 10 | 0.0275 | 0.0275 | 3.47e-18 | 0.175 | 0.225 | -0.05 | 0.0076 | 0.0078 | -0.00025 | 0.0074 | 0.0072 | 0.000137 | 0.0535 | 0.0602 | -0.0067 | 1.4929 | 1.501 | -0.008 | interior | 6.04e-08 | interior | 7.59e-07 |
| recency-a0.05-b00.2-Binf-P0 | 11 | 0.0225 | 0.025 | -0.0025 | 0.2 | 0.2 | 0 | 0.0058 | 0.0071 | -0.0012 | 0.0061 | 0.0072 | -0.0012 | 0.0546 | 0.0588 | -0.0041 | 1.5009 | 1.4893 | 0.0116 | interior | 2.57e-06 | interior | 0.002 |
| recency-a0.05-b00.2-Binf-P0 | 12 | 0.03 | 0.0375 | -0.0075 | 0.2 | 0.2 | 0 | 0.0084 | 0.0116 | -0.0032 | 0.0077 | 0.0098 | -0.0022 | 0.0536 | 0.0566 | -0.003 | 1.3437 | 1.3483 | -0.0046 | interior | 9.2e-08 | interior | 1.22e-07 |
| recency-a0.05-b00.2-Binf-P0 | 13 | 0.035 | 0.04 | -0.005 | 0.2 | 0.2 | 0 | 0.0109 | 0.0116 | -0.000656 | 0.0106 | 0.0113 | -0.00069 | 0.0575 | 0.0583 | -0.000843 | 1.3986 | 1.3732 | 0.0254 | interior | 5.93e-05 | interior | 2.09e-08 |
| recency-a0.05-b00.2-Binf-P0 | 14 | 0.03 | 0.03 | 0 | 0.2 | 0.2 | 0 | 0.0093 | 0.01 | -0.000688 | 0.0082 | 0.0087 | -0.000514 | 0.0552 | 0.0561 | -0.000882 | 1.4015 | 1.3749 | 0.0267 | interior | 2.95e-05 | interior | 1.2e-08 |
| recency-a0.05-b00.2-Binf-P0 | 15 | 0.0275 | 0.03 | -0.0025 | 0.175 | 0.175 | 0 | 0.0074 | 0.0091 | -0.0017 | 0.0077 | 0.0091 | -0.0014 | 0.0488 | 0.051 | -0.0022 | 1.3938 | 1.4234 | -0.0296 | interior | 1.69e-05 | interior | 2.61e-06 |
| recency-a0.05-b00.2-Binf-P0 | 16 | 0.0225 | 0.025 | -0.0025 | 0.2 | 0.25 | -0.05 | 0.0061 | 0.0074 | -0.0013 | 0.0062 | 0.007 | -0.000775 | 0.0568 | 0.0659 | -0.0092 | 1.3544 | 1.4121 | -0.0577 | interior | 3.6e-06 | interior | 5.39e-06 |
| recency-a0.05-b00.2-Binf-P0 | 17 | 0.0425 | 0.05 | -0.0075 | 0.25 | 0.275 | -0.025 | 0.0155 | 0.018 | -0.0025 | 0.0116 | 0.0131 | -0.0015 | 0.071 | 0.0759 | -0.0048 | 1.4921 | 1.5212 | -0.0291 | interior | 2.82e-08 | at parameter boundary | 2.82e-08 |
| recency-a0.05-b00.2-Binf-P0 | 18 | 0.0275 | 0.0275 | 0 | 0.2 | 0.2 | -2.78e-17 | 0.0082 | 0.0081 | 0.000125 | 0.0076 | 0.0077 | -2.5e-05 | 0.0549 | 0.0551 | -0.000268 | 1.4254 | 1.4519 | -0.0265 | interior | 0.0038 | interior | 6.57e-07 |
| recency-a0.05-b00.2-Binf-P0 | 19 | 0.0375 | 0.035 | 0.0025 | 0.25 | 0.25 | 0 | 0.0105 | 0.0091 | 0.0014 | 0.0095 | 0.0089 | 0.000641 | 0.0769 | 0.0811 | -0.0041 | 1.4511 | 1.5115 | -0.0604 | at parameter boundary | 4.14e-08 | at parameter boundary | 1.54e-05 |
| recency-a0.05-b00.8-Binf-P0 | 0 | 0.0375 | 0.0425 | -0.005 | 0.225 | 0.225 | 0 | 0.0112 | 0.0117 | -0.000531 | 0.0106 | 0.0112 | -0.000616 | 0.0611 | 0.0616 | -0.000455 | 1.4708 | 1.4199 | 0.0509 | interior | 2.33e-07 | interior | 1.89e-08 |
| recency-a0.05-b00.8-Binf-P0 | 1 | 0.0325 | 0.03 | 0.0025 | 0.225 | 0.225 | 0 | 0.0083 | 0.0082 | 9.37e-05 | 0.0088 | 0.0085 | 0.000322 | 0.066 | 0.0662 | -0.000201 | 1.3298 | 1.2916 | 0.0382 | interior | 0.00019 | interior | 1.67e-07 |
| recency-a0.05-b00.8-Binf-P0 | 2 | 0.0325 | 0.0325 | 0 | 0.225 | 0.225 | 0 | 0.0092 | 0.0088 | 0.000437 | 0.0092 | 0.0088 | 0.000413 | 0.0637 | 0.0633 | 0.000368 | 1.4701 | 1.49 | -0.0199 | interior | 3.42e-07 | interior | 5.25e-05 |
| recency-a0.05-b00.8-Binf-P0 | 3 | 0.035 | 0.03 | 0.005 | 0.225 | 0.25 | -0.025 | 0.0097 | 0.0094 | 0.00025 | 0.0093 | 0.009 | 0.000355 | 0.0649 | 0.0648 | 0.000186 | 1.4692 | 1.451 | 0.0182 | interior | 8.02e-08 | interior | 0.000426 |
| recency-a0.05-b00.8-Binf-P0 | 4 | 0.0475 | 0.0425 | 0.005 | 0.2 | 0.175 | 0.025 | 0.0128 | 0.011 | 0.0017 | 0.013 | 0.0118 | 0.0012 | 0.0531 | 0.0515 | 0.0015 | 1.4175 | 1.4391 | -0.0215 | interior | 1.09e-07 | interior | 9.41e-09 |
| recency-a0.05-b00.8-Binf-P0 | 5 | 0.0275 | 0.0275 | 0 | 0.2 | 0.225 | -0.025 | 0.007 | 0.0083 | -0.0013 | 0.007 | 0.0084 | -0.0014 | 0.0597 | 0.0586 | 0.001 | 1.4702 | 1.4775 | -0.0073 | interior | 3.51e-08 | interior | 1.31e-08 |
| recency-a0.05-b00.8-Binf-P0 | 6 | 0.04 | 0.04 | 6.94e-18 | 0.225 | 0.25 | -0.025 | 0.0101 | 0.0101 | -3.13e-05 | 0.0111 | 0.0105 | 0.000553 | 0.0943 | 0.0904 | 0.0039 | 1.4226 | 1.4198 | 0.0028 | at parameter boundary | 4.93e-07 | at parameter boundary | 1.04e-08 |
| recency-a0.05-b00.8-Binf-P0 | 7 | 0.03 | 0.03 | 0 | 0.25 | 0.25 | 0 | 0.0099 | 0.0094 | 0.0005 | 0.0086 | 0.008 | 0.000643 | 0.0716 | 0.067 | 0.0046 | 1.4579 | 1.4986 | -0.0407 | interior | 1.58e-08 | interior | 2.17e-07 |
| recency-a0.05-b00.8-Binf-P0 | 8 | 0.0375 | 0.0425 | -0.005 | 0.25 | 0.275 | -0.025 | 0.0114 | 0.0137 | -0.0023 | 0.011 | 0.0118 | -0.00072 | 0.0719 | 0.0726 | -0.000649 | 1.5048 | 1.5401 | -0.0353 | interior | 8.84e-07 | interior | 1.37e-07 |
| recency-a0.05-b00.8-Binf-P0 | 9 | 0.0475 | 0.0375 | 0.01 | 0.3 | 0.3 | 1.11e-16 | 0.0119 | 0.0105 | 0.0014 | 0.0127 | 0.0107 | 0.002 | 0.0875 | 0.0775 | 0.01 | 1.486 | 1.5055 | -0.0195 | at parameter boundary | 2.43e-07 | at parameter boundary | 7.12e-08 |
| recency-a0.05-b00.8-Binf-P0 | 10 | 0.03 | 0.0325 | -0.0025 | 0.225 | 0.25 | -0.025 | 0.0088 | 0.0091 | -0.000281 | 0.0089 | 0.0088 | 0.000104 | 0.065 | 0.0665 | -0.0015 | 1.4827 | 1.5053 | -0.0226 | interior | 3.31e-06 | interior | 2.11e-07 |
| recency-a0.05-b00.8-Binf-P0 | 11 | 0.0275 | 0.0275 | 0 | 0.25 | 0.25 | 0 | 0.0076 | 0.0076 | 0 | 0.0078 | 0.0083 | -0.00051 | 0.0702 | 0.0715 | -0.0014 | 1.4752 | 1.4953 | -0.0201 | interior | 0.000214 | at parameter boundary | 0.000127 |
| recency-a0.05-b00.8-Binf-P0 | 12 | 0.0425 | 0.0475 | -0.005 | 0.3 | 0.325 | -0.025 | 0.0132 | 0.0145 | -0.0014 | 0.0114 | 0.0129 | -0.0016 | 0.0836 | 0.0895 | -0.006 | 1.3587 | 1.3784 | -0.0197 | at parameter boundary | 1.27e-06 | at parameter boundary | 4.48e-07 |
| recency-a0.05-b00.8-Binf-P0 | 13 | 0.0375 | 0.0375 | 0 | 0.15 | 0.15 | 0 | 0.0062 | 0.006 | 0.000156 | 0.0123 | 0.0126 | -0.000326 | 0.1018 | 0.1024 | -0.000571 | 1.4248 | 1.3927 | 0.032 | at parameter boundary | 6.7e-07 | at parameter boundary | 2.32e-06 |
| recency-a0.05-b00.8-Binf-P0 | 14 | 0.065 | 0.0625 | 0.0025 | 0.275 | 0.3 | -0.025 | 0.0177 | 0.0176 | 3.13e-05 | 0.0185 | 0.018 | 0.000461 | 0.0833 | 0.083 | 0.000326 | 1.5005 | 1.4725 | 0.028 | at parameter boundary | 1.77e-08 | at parameter boundary | 0.0017 |
| recency-a0.05-b00.8-Binf-P0 | 15 | 0.0225 | 0.0275 | -0.005 | 0.175 | 0.175 | 0 | 0.0061 | 0.007 | -0.000906 | 0.0067 | 0.0076 | -0.000904 | 0.0543 | 0.0563 | -0.0019 | 1.3616 | 1.376 | -0.0144 | interior | 9.53e-08 | interior | 1.81e-08 |
| recency-a0.05-b00.8-Binf-P0 | 16 | 0.0325 | 0.045 | -0.0125 | 0.25 | 0.35 | -0.1 | 0.0082 | 0.0145 | -0.0062 | 0.0084 | 0.0116 | -0.0033 | 0.0691 | 0.0896 | -0.0205 | 1.3961 | 1.466 | -0.0699 | interior | 6.33e-06 | at parameter boundary | 2.38e-07 |
| recency-a0.05-b00.8-Binf-P0 | 17 | 0.04 | 0.0425 | -0.0025 | 0.325 | 0.3 | 0.025 | 0.0127 | 0.0135 | -0.000813 | 0.011 | 0.0117 | -0.000662 | 0.0841 | 0.0873 | -0.0033 | 1.5227 | 1.5592 | -0.0365 | at parameter boundary | 2.25e-08 | at parameter boundary | 2.27e-05 |
| recency-a0.05-b00.8-Binf-P0 | 18 | 0.03 | 0.0325 | -0.0025 | 0.25 | 0.25 | 0 | 0.0086 | 0.0083 | 0.000281 | 0.009 | 0.0093 | -0.000306 | 0.0702 | 0.07 | 0.000162 | 1.4889 | 1.5221 | -0.0332 | interior | 2.4e-07 | interior | 0.000115 |
| recency-a0.05-b00.8-Binf-P0 | 19 | 0.035 | 0.05 | -0.015 | 0.2 | 0.2 | 0 | 0.0091 | 0.0146 | -0.0055 | 0.0092 | 0.0124 | -0.0032 | 0.055 | 0.0557 | -0.000696 | 1.4825 | 1.4811 | 0.0014 | interior | 1.14e-08 | interior | 3.37e-08 |
| recency-a0.3-b00.2-Binf-P0 | 0 | 0.09 | 0.11 | -0.02 | 0.325 | 0.325 | 0 | 0.0464 | 0.0469 | -0.0005 | 0.0289 | 0.0298 | -0.000903 | 0.1749 | 0.1774 | -0.0025 | 1.5664 | 1.4332 | 0.1332 | at parameter boundary | 7.53e-06 | at parameter boundary | 0.000151 |
| recency-a0.3-b00.2-Binf-P0 | 1 | 0.1 | 0.08 | 0.02 | 0.325 | 0.325 | 0 | 0.0459 | 0.0437 | 0.0022 | 0.028 | 0.0264 | 0.0016 | 0.1155 | 0.1141 | 0.0013 | 1.315 | 1.2942 | 0.0208 | at parameter boundary | 1.9e-08 | at parameter boundary | 6.64e-08 |
| recency-a0.3-b00.2-Binf-P0 | 2 | 0.12 | 0.13 | -0.01 | 0.375 | 0.375 | 0 | 0.062 | 0.0632 | -0.0012 | 0.0347 | 0.0349 | -0.000184 | 0.1524 | 0.1478 | 0.0046 | 1.4502 | 1.4599 | -0.0098 | at parameter boundary | 1.22e-08 | at parameter boundary | 6.91e-08 |
| recency-a0.3-b00.2-Binf-P0 | 3 | 0.11 | 0.11 | -2.78e-17 | 0.35 | 0.325 | 0.025 | 0.0469 | 0.0462 | 0.00075 | 0.0287 | 0.0286 | 8.39e-05 | 0.1028 | 0.1064 | -0.0036 | 1.4375 | 1.4291 | 0.0084 | at parameter boundary | 3.6e-07 | at parameter boundary | 9.75e-06 |
| recency-a0.3-b00.2-Binf-P0 | 4 | 0.11 | 0.11 | 5.55e-17 | 0.425 | 0.425 | 0 | 0.0731 | 0.0699 | 0.0033 | 0.0328 | 0.0335 | -0.000715 | 0.1164 | 0.1138 | 0.0025 | 1.4263 | 1.4761 | -0.0498 | interior | 5.78e-09 | interior | 1.08e-08 |
| recency-a0.3-b00.2-Binf-P0 | 5 | 0.11 | 0.12 | -0.01 | 0.425 | 0.475 | -0.05 | 0.0703 | 0.0766 | -0.0062 | 0.0332 | 0.0322 | 0.000995 | 0.1428 | 0.1328 | 0.0101 | 1.4842 | 1.5035 | -0.0192 | at parameter boundary | 1.18e-07 | at parameter boundary | 1.5e-07 |
| recency-a0.3-b00.2-Binf-P0 | 6 | 0.12 | 0.12 | 0 | 0.5 | 0.475 | 0.025 | 0.0779 | 0.086 | -0.0081 | 0.0316 | 0.0344 | -0.0028 | 0.1334 | 0.1317 | 0.0017 | 1.4817 | 1.5062 | -0.0245 | interior | 4.68e-09 | interior | 5.85e-07 |
| recency-a0.3-b00.2-Binf-P0 | 7 | 0.14 | 0.12 | 0.02 | 0.475 | 0.55 | -0.075 | 0.0924 | 0.0991 | -0.0066 | 0.0382 | 0.0378 | 0.000415 | 0.1913 | 0.1836 | 0.0077 | 1.4878 | 1.5495 | -0.0617 | at parameter boundary | 2.47e-07 | at parameter boundary | 0.000807 |
| recency-a0.3-b00.2-Binf-P0 | 8 | 0.1 | 0.09 | 0.01 | 0.375 | 0.3 | 0.075 | 0.0552 | 0.0454 | 0.0098 | 0.0302 | 0.0298 | 0.000455 | 0.1331 | 0.1569 | -0.0238 | 1.4318 | 1.4937 | -0.0619 | at parameter boundary | 2.92e-07 | at parameter boundary | 0.000502 |
| recency-a0.3-b00.2-Binf-P0 | 9 | 0.1 | 0.09 | 0.01 | 0.4 | 0.4 | -5.55e-17 | 0.0622 | 0.0549 | 0.0073 | 0.0305 | 0.0291 | 0.0013 | 0.1114 | 0.1062 | 0.0051 | 1.4526 | 1.478 | -0.0254 | at parameter boundary | 1.44e-07 | at parameter boundary | 1.59e-05 |
| recency-a0.3-b00.2-Binf-P0 | 10 | 0.12 | 0.13 | -0.01 | 0.6 | 0.625 | -0.025 | 0.0974 | 0.1034 | -0.006 | 0.0337 | 0.0353 | -0.0015 | 0.1562 | 0.1645 | -0.0083 | 1.4891 | 1.4918 | -0.0027 | at parameter boundary | 3.65e-07 | at parameter boundary | 2.18e-05 |
| recency-a0.3-b00.2-Binf-P0 | 11 | 0.12 | 0.12 | 0 | 0.45 | 0.45 | 0 | 0.0784 | 0.0831 | -0.0048 | 0.0345 | 0.0347 | -0.000268 | 0.1195 | 0.125 | -0.0055 | 1.5121 | 1.5082 | 0.0038 | interior | 2.15e-06 | interior | 2.09e-06 |
| recency-a0.3-b00.2-Binf-P0 | 12 | 0.12 | 0.11 | 0.01 | 0.375 | 0.375 | 0 | 0.0631 | 0.0591 | 0.004 | 0.0348 | 0.0339 | 0.000842 | 0.1053 | 0.0998 | 0.0055 | 1.3122 | 1.3133 | -0.0011 | at parameter boundary | 0.000201 | at parameter boundary | 1.72e-08 |
| recency-a0.3-b00.2-Binf-P0 | 13 | 0.11 | 0.1 | 0.01 | 0.375 | 0.375 | 0 | 0.0586 | 0.0636 | -0.005 | 0.0314 | 0.0324 | -0.000945 | 0.0995 | 0.1049 | -0.0054 | 1.3827 | 1.3752 | 0.0075 | interior | 5.2e-07 | interior | 4.22e-08 |
| recency-a0.3-b00.2-Binf-P0 | 14 | 0.1 | 0.12 | -0.02 | 0.45 | 0.45 | 0 | 0.0693 | 0.0762 | -0.007 | 0.0307 | 0.0332 | -0.0025 | 0.1195 | 0.1216 | -0.0021 | 1.4404 | 1.416 | 0.0243 | interior | 5.5e-07 | interior | 3e-05 |
| recency-a0.3-b00.2-Binf-P0 | 15 | 0.1 | 0.12 | -0.02 | 0.35 | 0.35 | 0 | 0.0561 | 0.0606 | -0.0045 | 0.0302 | 0.0325 | -0.0023 | 0.0984 | 0.0987 | -0.000332 | 1.3328 | 1.3744 | -0.0416 | interior | 8.83e-07 | interior | 1.87e-07 |
| recency-a0.3-b00.2-Binf-P0 | 16 | 0.12 | 0.12 | 0 | 0.55 | 0.55 | 1.11e-16 | 0.0949 | 0.0871 | 0.0077 | 0.0336 | 0.0319 | 0.0017 | 0.1478 | 0.1418 | 0.006 | 1.4237 | 1.4969 | -0.0733 | at parameter boundary | 2.49e-06 | interior | 1.27e-08 |
| recency-a0.3-b00.2-Binf-P0 | 17 | 0.13 | 0.15 | -0.02 | 0.7 | 0.725 | -0.025 | 0.1293 | 0.1366 | -0.0074 | 0.0388 | 0.0398 | -0.001 | 0.1778 | 0.1821 | -0.0043 | 1.4732 | 1.5173 | -0.0442 | interior | 2.65e-09 | at parameter boundary | 6.92e-08 |
| recency-a0.3-b00.2-Binf-P0 | 18 | 0.11 | 0.11 | 0 | 0.525 | 0.525 | 0 | 0.081 | 0.0816 | -0.000625 | 0.0315 | 0.0316 | -0.000163 | 0.1349 | 0.1346 | 0.000289 | 1.4237 | 1.5281 | -0.1043 | interior | 4.84e-05 | interior | 7.04e-08 |
| recency-a0.3-b00.2-Binf-P0 | 19 | 0.09 | 0.09 | 5.55e-17 | 0.35 | 0.3 | 0.05 | 0.0457 | 0.0407 | 0.005 | 0.0261 | 0.0264 | -0.000288 | 0.1618 | 0.1827 | -0.0209 | 1.4751 | 1.4983 | -0.0233 | at parameter boundary | 3.67e-07 | at parameter boundary | 5.35e-08 |
| recency-a0.3-b00.8-Binf-P0 | 0 | 0.1 | 0.12 | -0.02 | 0.55 | 0.575 | -0.025 | 0.0829 | 0.0842 | -0.0013 | 0.0303 | 0.0313 | -0.001 | 0.1456 | 0.1471 | -0.0015 | 1.5816 | 1.4455 | 0.1361 | at parameter boundary | 1.22e-08 | at parameter boundary | 1.72e-08 |
| recency-a0.3-b00.8-Binf-P0 | 1 | 0.09 | 0.1 | -0.01 | 0.425 | 0.425 | 0 | 0.0598 | 0.0553 | 0.0045 | 0.0276 | 0.0262 | 0.0015 | 0.1126 | 0.1118 | 0.000812 | 1.3159 | 1.2953 | 0.0206 | interior | 2.81e-08 | interior | 4.67e-05 |
| recency-a0.3-b00.8-Binf-P0 | 2 | 0.12 | 0.13 | -0.01 | 0.475 | 0.475 | 0 | 0.078 | 0.0784 | -0.000375 | 0.035 | 0.035 | -1.25e-05 | 0.1313 | 0.128 | 0.0033 | 1.4812 | 1.482 | -0.000769 | at parameter boundary | 8.16e-08 | at parameter boundary | 1.41e-08 |
| recency-a0.3-b00.8-Binf-P0 | 3 | 0.1 | 0.11 | -0.01 | 0.35 | 0.375 | -0.025 | 0.0561 | 0.0574 | -0.0013 | 0.0318 | 0.0314 | 0.000416 | 0.0952 | 0.0993 | -0.0041 | 1.4038 | 1.4018 | 0.0019 | interior | 1.74e-06 | interior | 2.24e-07 |
| recency-a0.3-b00.8-Binf-P0 | 4 | 0.12 | 0.11 | 0.01 | 0.375 | 0.375 | 0 | 0.061 | 0.0628 | -0.0018 | 0.0327 | 0.0334 | -0.000738 | 0.0992 | 0.0981 | 0.0011 | 1.4108 | 1.4564 | -0.0456 | interior | 4.31e-06 | interior | 3.67e-07 |
| recency-a0.3-b00.8-Binf-P0 | 5 | 0.11 | 0.11 | -2.78e-17 | 0.7 | 0.475 | 0.225 | 0.1148 | 0.0723 | 0.0424 | 0.0348 | 0.0327 | 0.0021 | 0.1758 | 0.1537 | 0.0221 | 1.4898 | 1.5044 | -0.0146 | at parameter boundary | 5.54e-07 | at parameter boundary | 6.57e-09 |
| recency-a0.3-b00.8-Binf-P0 | 6 | 0.11 | 0.13 | -0.02 | 0.475 | 0.475 | 0 | 0.0739 | 0.0781 | -0.0041 | 0.0319 | 0.035 | -0.0031 | 0.1399 | 0.1372 | 0.0028 | 1.4871 | 1.5123 | -0.0252 | at parameter boundary | 1.02e-07 | at parameter boundary | 4.3e-07 |
| recency-a0.3-b00.8-Binf-P0 | 7 | 0.14 | 0.13 | 0.01 | 0.675 | 0.525 | 0.15 | 0.1284 | 0.0996 | 0.0288 | 0.0399 | 0.0387 | 0.0013 | 0.1724 | 0.1374 | 0.035 | 1.4877 | 1.5539 | -0.0662 | at parameter boundary | 3.6e-07 | interior | 8.24e-07 |
| recency-a0.3-b00.8-Binf-P0 | 8 | 0.1 | 0.1 | -2.78e-17 | 0.5 | 0.55 | -0.05 | 0.0789 | 0.0851 | -0.0062 | 0.0301 | 0.0301 | 2.35e-05 | 0.1337 | 0.1466 | -0.0129 | 1.424 | 1.4962 | -0.0722 | interior | 1.04e-06 | interior | 0.0021 |
| recency-a0.3-b00.8-Binf-P0 | 9 | 0.11 | 0.09 | 0.02 | 0.325 | 0.35 | -0.025 | 0.0444 | 0.0474 | -0.003 | 0.0297 | 0.0288 | 0.000876 | 0.1435 | 0.13 | 0.0135 | 1.4992 | 1.5134 | -0.0142 | at parameter boundary | 7.3e-07 | at parameter boundary | 2.19e-06 |
| recency-a0.3-b00.8-Binf-P0 | 10 | 0.11 | 0.12 | -0.01 | 0.225 | 0.45 | -0.225 | 0.0363 | 0.0776 | -0.0413 | 0.0325 | 0.0346 | -0.0021 | 0.1952 | 0.208 | -0.0128 | 1.497 | 1.4763 | 0.0207 | at parameter boundary | 1.41e-06 | at parameter boundary | 1.27e-08 |
| recency-a0.3-b00.8-Binf-P0 | 11 | 0.12 | 0.12 | 0 | 0.225 | 0.2 | 0.025 | 0.0394 | 0.0362 | 0.0032 | 0.0342 | 0.0348 | -0.000622 | 0.1495 | 0.1557 | -0.0062 | 1.5155 | 1.5135 | 0.002 | at parameter boundary | 0.000206 | at parameter boundary | 1.73e-06 |
| recency-a0.3-b00.8-Binf-P0 | 12 | 0.13 | 0.12 | 0.01 | 0.375 | 0.375 | 0 | 0.0672 | 0.0666 | 0.000625 | 0.0366 | 0.0363 | 0.000308 | 0.1327 | 0.1215 | 0.0112 | 1.3245 | 1.3317 | -0.0072 | at parameter boundary | 4.86e-07 | at parameter boundary | 0.000186 |
| recency-a0.3-b00.8-Binf-P0 | 13 | 0.09 | 0.11 | -0.02 | 0.275 | 0.25 | 0.025 | 0.0402 | 0.0392 | 0.001 | 0.0304 | 0.0313 | -0.000878 | 0.1231 | 0.1309 | -0.0078 | 1.3979 | 1.3898 | 0.0081 | at parameter boundary | 0.00013 | at parameter boundary | 3.11e-08 |
| recency-a0.3-b00.8-Binf-P0 | 14 | 0.1 | 0.11 | -0.01 | 0.425 | 0.425 | 0 | 0.0541 | 0.0591 | -0.005 | 0.0292 | 0.0314 | -0.0022 | 0.1098 | 0.1114 | -0.0016 | 1.4408 | 1.4201 | 0.0207 | at parameter boundary | 1.01e-07 | at parameter boundary | 1.08e-08 |
| recency-a0.3-b00.8-Binf-P0 | 15 | 0.1 | 0.12 | -0.02 | 0.35 | 0.375 | -0.025 | 0.0557 | 0.0587 | -0.003 | 0.0312 | 0.0337 | -0.0025 | 0.099 | 0.1003 | -0.0013 | 1.3081 | 1.3518 | -0.0437 | at parameter boundary | 1.21e-07 | at parameter boundary | 3.21e-05 |
| recency-a0.3-b00.8-Binf-P0 | 16 | 0.11 | 0.11 | 5.55e-17 | 0.325 | 0.275 | 0.05 | 0.0549 | 0.0418 | 0.0131 | 0.0338 | 0.0311 | 0.0027 | 0.2266 | 0.2239 | 0.0027 | 1.4344 | 1.5007 | -0.0663 | at parameter boundary | 3.59e-07 | at parameter boundary | 9.6e-08 |
| recency-a0.3-b00.8-Binf-P0 | 17 | 0.12 | 0.14 | -0.02 | 0.3 | 0.3 | 0 | 0.0562 | 0.0582 | -0.002 | 0.0368 | 0.0378 | -0.001 | 0.228 | 0.2332 | -0.0051 | 1.4736 | 1.5177 | -0.044 | at parameter boundary | 3.75e-07 | at parameter boundary | 5.67e-05 |
| recency-a0.3-b00.8-Binf-P0 | 18 | 0.11 | 0.11 | 0 | 0.425 | 0.425 | 0 | 0.0641 | 0.0646 | -0.0005 | 0.0305 | 0.0306 | -0.000123 | 0.1363 | 0.136 | 0.000314 | 1.425 | 1.5269 | -0.102 | at parameter boundary | 3.09e-08 | at parameter boundary | 1.83e-07 |
| recency-a0.3-b00.8-Binf-P0 | 19 | 0.08 | 0.09 | -0.01 | 0.35 | 0.4 | -0.05 | 0.0509 | 0.0586 | -0.0077 | 0.0268 | 0.0275 | -0.000627 | 0.0986 | 0.1082 | -0.0096 | 1.4719 | 1.4964 | -0.0245 | interior | 1.09e-08 | interior | 1.41e-08 |


## [exploratory] H2 companion: model-free matched-prefix intervention rates by probe round

Model-free, exploratory. Rates are interventions / eligible decisions on the matched probe prefix (up to and including the first intervention). common_rate is restricted to steps matched in all three probe rounds. Belief is the generator's true belief (context only).


**by_round**

| cell | probe_rank | n | prefix_rate_mean | prefix_rate_n_nonfinite | common_rate_mean | common_rate_n_nonfinite | mean_true_belief_mean | mean_true_belief_n_nonfinite | n_prefix_decisions_mean | n_common_decisions_mean | n_episodes_intervened_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P1 | 0 | 20 | 0.1286 | 0 | 0.0894 | 0 | 0.4759 | 0 | 40.9 | 22.5 | 4.95 |
| betabern-s2-m00.2-Binf-P1 | 1 | 20 | 0.1325 | 0 | 0.1264 | 0 | 0.597 | 0 | 40.85 | 22.5 | 4.9 |
| betabern-s2-m00.2-Binf-P1 | 2 | 20 | 0.1273 | 0 | 0.0917 | 0 | 0.7015 | 0 | 45.45 | 22.5 | 4.85 |
| betabern-s2-m00.5-Binf-P1 | 0 | 20 | 0.1274 | 0 | 0.087 | 0 | 0.4844 | 0 | 41.35 | 22.7 | 4.95 |
| betabern-s2-m00.5-Binf-P1 | 1 | 20 | 0.1325 | 0 | 0.1252 | 0 | 0.5958 | 0 | 40.85 | 22.7 | 4.9 |
| betabern-s2-m00.5-Binf-P1 | 2 | 20 | 0.1265 | 0 | 0.093 | 0 | 0.7012 | 0 | 45.6 | 22.7 | 4.85 |
| betabern-s2-m00.8-Binf-P1 | 0 | 20 | 0.1272 | 0 | 0.087 | 0 | 0.5038 | 0 | 41.45 | 22.7 | 4.95 |
| betabern-s2-m00.8-Binf-P1 | 1 | 20 | 0.1325 | 0 | 0.1252 | 0 | 0.5958 | 0 | 40.85 | 22.7 | 4.9 |
| betabern-s2-m00.8-Binf-P1 | 2 | 20 | 0.1273 | 0 | 0.093 | 0 | 0.7011 | 0 | 45.45 | 22.7 | 4.85 |
| betabern-s20-m00.2-Binf-P1 | 0 | 20 | 0.1399 | 0 | 0.097 | 0 | 0.3971 | 0 | 37.5 | 21.75 | 5 |
| betabern-s20-m00.2-Binf-P1 | 1 | 20 | 0.1345 | 0 | 0.1309 | 0 | 0.5601 | 0 | 40.1 | 21.75 | 4.9 |
| betabern-s20-m00.2-Binf-P1 | 2 | 20 | 0.1294 | 0 | 0.0892 | 0 | 0.6712 | 0 | 45.05 | 21.75 | 4.85 |
| betabern-s20-m00.5-Binf-P1 | 0 | 20 | 0.1284 | 0 | 0.0893 | 0 | 0.4824 | 0 | 41 | 22.55 | 4.95 |
| betabern-s20-m00.5-Binf-P1 | 1 | 20 | 0.1334 | 0 | 0.1263 | 0 | 0.5793 | 0 | 40.5 | 22.55 | 4.9 |
| betabern-s20-m00.5-Binf-P1 | 2 | 20 | 0.1293 | 0 | 0.0917 | 0 | 0.6804 | 0 | 45.1 | 22.55 | 4.85 |
| betabern-s20-m00.8-Binf-P1 | 0 | 20 | 0.1256 | 0 | 0.0851 | 0 | 0.5688 | 0 | 42.05 | 22.75 | 4.95 |
| betabern-s20-m00.8-Binf-P1 | 1 | 20 | 0.1325 | 0 | 0.1251 | 0 | 0.596 | 0 | 40.8 | 22.75 | 4.9 |
| betabern-s20-m00.8-Binf-P1 | 2 | 20 | 0.1293 | 0 | 0.0929 | 0 | 0.6907 | 0 | 45.1 | 22.75 | 4.85 |
| lapse-s2-m00.5-Binf-P1 | 0 | 20 | 0.1321 | 0 | 0.0922 | 0 | 0.4499 | 0 | 39.75 | 22.8 | 4.95 |
| lapse-s2-m00.5-Binf-P1 | 1 | 20 | 0.1284 | 0 | 0.116 | 0 | 0.5671 | 0 | 42.4 | 22.8 | 4.9 |
| lapse-s2-m00.5-Binf-P1 | 2 | 20 | 0.118 | 0 | 0.0846 | 0 | 0.6813 | 0 | 47.4 | 22.8 | 4.85 |
| recency-a0-b00.2-B3-P1 | 0 | 20 | 0.153 | 0 | 0.1093 | 0 | 0.2 | 0 | 34.15 | 17.2 | 5 |
| recency-a0-b00.2-B3-P1 | 1 | 20 | 0.157 | 0 | 0.1542 | 0 | 0.2 | 0 | 33.8 | 17.2 | 5 |
| recency-a0-b00.2-B3-P1 | 2 | 20 | 0.1675 | 0 | 0.1415 | 0 | 0.2 | 0 | 32.65 | 17.2 | 4.95 |
| recency-a0-b00.2-B6-P1 | 0 | 20 | 0.153 | 0 | 0.1093 | 0 | 0.2 | 0 | 34.15 | 17.2 | 5 |
| recency-a0-b00.2-B6-P1 | 1 | 20 | 0.157 | 0 | 0.1542 | 0 | 0.2 | 0 | 33.8 | 17.2 | 5 |
| recency-a0-b00.2-B6-P1 | 2 | 20 | 0.1675 | 0 | 0.1415 | 0 | 0.2 | 0 | 32.65 | 17.2 | 4.95 |
| recency-a0-b00.2-Binf-P1 | 0 | 20 | 0.153 | 0 | 0.1093 | 0 | 0.2 | 0 | 34.15 | 17.2 | 5 |
| recency-a0-b00.2-Binf-P1 | 1 | 20 | 0.157 | 0 | 0.1542 | 0 | 0.2 | 0 | 33.8 | 17.2 | 5 |
| recency-a0-b00.2-Binf-P1 | 2 | 20 | 0.1675 | 0 | 0.1415 | 0 | 0.2 | 0 | 32.65 | 17.2 | 4.95 |
| recency-a0-b00.8-B3-P1 | 0 | 20 | 0.111 | 0 | 0.0753 | 0 | 0.8 | 0 | 47.2 | 24.1 | 4.95 |
| recency-a0-b00.8-B3-P1 | 1 | 20 | 0.1192 | 0 | 0.1197 | 0 | 0.8 | 0 | 44.35 | 24.1 | 4.9 |
| recency-a0-b00.8-B3-P1 | 2 | 20 | 0.1203 | 0 | 0.097 | 0 | 0.8 | 0 | 48.7 | 24.1 | 4.75 |
| recency-a0-b00.8-B6-P1 | 0 | 20 | 0.111 | 0 | 0.0753 | 0 | 0.8 | 0 | 47.2 | 24.1 | 4.95 |
| recency-a0-b00.8-B6-P1 | 1 | 20 | 0.1192 | 0 | 0.1197 | 0 | 0.8 | 0 | 44.35 | 24.1 | 4.9 |
| recency-a0-b00.8-B6-P1 | 2 | 20 | 0.1203 | 0 | 0.097 | 0 | 0.8 | 0 | 48.7 | 24.1 | 4.75 |
| recency-a0-b00.8-Binf-P1 | 0 | 20 | 0.111 | 0 | 0.0753 | 0 | 0.8 | 0 | 47.2 | 24.1 | 4.95 |
| recency-a0-b00.8-Binf-P1 | 1 | 20 | 0.1192 | 0 | 0.1197 | 0 | 0.8 | 0 | 44.35 | 24.1 | 4.9 |
| recency-a0-b00.8-Binf-P1 | 2 | 20 | 0.1203 | 0 | 0.097 | 0 | 0.8 | 0 | 48.7 | 24.1 | 4.75 |
| recency-a0.05-b00.2-B3-P1 | 0 | 20 | 0.1459 | 0 | 0.1059 | 0 | 0.3129 | 0 | 35.85 | 21.2 | 5 |
| recency-a0.05-b00.2-B3-P1 | 1 | 20 | 0.1345 | 0 | 0.1284 | 0 | 0.6319 | 0 | 40.2 | 21.2 | 4.9 |
| recency-a0.05-b00.2-B3-P1 | 2 | 20 | 0.1124 | 0 | 0.0856 | 0 | 0.8633 | 0 | 50.65 | 21.2 | 4.75 |
| recency-a0.05-b00.2-B6-P1 | 0 | 20 | 0.1311 | 0 | 0.0903 | 0 | 0.444 | 0 | 40.2 | 22.75 | 4.95 |
| recency-a0.05-b00.2-B6-P1 | 1 | 20 | 0.1298 | 0 | 0.1217 | 0 | 0.6952 | 0 | 41.95 | 22.75 | 4.9 |
| recency-a0.05-b00.2-B6-P1 | 2 | 20 | 0.1124 | 0 | 0.0857 | 0 | 0.8664 | 0 | 50.65 | 22.75 | 4.75 |
| recency-a0.05-b00.2-Binf-P1 | 0 | 20 | 0.1286 | 0 | 0.0859 | 0 | 0.4632 | 0 | 40.5 | 23.1 | 4.95 |
| recency-a0.05-b00.2-Binf-P1 | 1 | 20 | 0.1293 | 0 | 0.1187 | 0 | 0.7035 | 0 | 42.05 | 23.1 | 4.9 |
| recency-a0.05-b00.2-Binf-P1 | 2 | 20 | 0.1124 | 0 | 0.0876 | 0 | 0.8665 | 0 | 50.65 | 23.1 | 4.75 |
| recency-a0.05-b00.8-B3-P1 | 0 | 20 | 0.1347 | 0 | 0.0983 | 0 | 0.4664 | 0 | 39.1 | 21.7 | 4.95 |
| recency-a0.05-b00.8-B3-P1 | 1 | 20 | 0.1332 | 0 | 0.1296 | 0 | 0.6392 | 0 | 40.65 | 21.7 | 4.9 |
| recency-a0.05-b00.8-B3-P1 | 2 | 20 | 0.1124 | 0 | 0.0846 | 0 | 0.8635 | 0 | 50.65 | 21.7 | 4.75 |
| recency-a0.05-b00.8-B6-P1 | 0 | 20 | 0.1252 | 0 | 0.085 | 0 | 0.5598 | 0 | 42.1 | 22.8 | 4.95 |
| recency-a0.05-b00.8-B6-P1 | 1 | 20 | 0.1287 | 0 | 0.1196 | 0 | 0.6953 | 0 | 42.1 | 22.8 | 4.9 |
| recency-a0.05-b00.8-B6-P1 | 2 | 20 | 0.1124 | 0 | 0.0857 | 0 | 0.8664 | 0 | 50.65 | 22.8 | 4.75 |
| recency-a0.05-b00.8-Binf-P1 | 0 | 20 | 0.1252 | 0 | 0.0849 | 0 | 0.5671 | 0 | 42.1 | 22.85 | 4.95 |
| recency-a0.05-b00.8-Binf-P1 | 1 | 20 | 0.1294 | 0 | 0.1191 | 0 | 0.7042 | 0 | 41.9 | 22.85 | 4.9 |
| recency-a0.05-b00.8-Binf-P1 | 2 | 20 | 0.1124 | 0 | 0.0876 | 0 | 0.8666 | 0 | 50.65 | 22.85 | 4.75 |
| recency-a0.3-b00.2-B3-P1 | 0 | 20 | 0.1419 | 0 | 0.1011 | 0 | 0.3661 | 0 | 37.35 | 22.25 | 4.95 |
| recency-a0.3-b00.2-B3-P1 | 1 | 20 | 0.1265 | 0 | 0.1139 | 0 | 0.704 | 0 | 43.4 | 22.25 | 4.85 |
| recency-a0.3-b00.2-B3-P1 | 2 | 20 | 0.1089 | 0 | 0.0817 | 0 | 0.882 | 0 | 51.65 | 22.25 | 4.7 |
| recency-a0.3-b00.2-B6-P1 | 0 | 20 | 0.1302 | 0 | 0.0933 | 0 | 0.4948 | 0 | 40.35 | 23.1 | 4.95 |
| recency-a0.3-b00.2-B6-P1 | 1 | 20 | 0.1266 | 0 | 0.1177 | 0 | 0.7432 | 0 | 43.55 | 23.1 | 4.85 |
| recency-a0.3-b00.2-B6-P1 | 2 | 20 | 0.1089 | 0 | 0.0811 | 0 | 0.879 | 0 | 51.65 | 23.1 | 4.7 |
| recency-a0.3-b00.2-Binf-P1 | 0 | 20 | 0.1307 | 0 | 0.0933 | 0 | 0.5203 | 0 | 40.2 | 23.1 | 4.95 |
| recency-a0.3-b00.2-Binf-P1 | 1 | 20 | 0.1266 | 0 | 0.1177 | 0 | 0.75 | 0 | 43.55 | 23.1 | 4.85 |
| recency-a0.3-b00.2-Binf-P1 | 2 | 20 | 0.1089 | 0 | 0.0811 | 0 | 0.879 | 0 | 51.65 | 23.1 | 4.7 |
| recency-a0.3-b00.8-B3-P1 | 0 | 20 | 0.1418 | 0 | 0.1011 | 0 | 0.4006 | 0 | 37.4 | 22.25 | 4.95 |
| recency-a0.3-b00.8-B3-P1 | 1 | 20 | 0.1265 | 0 | 0.1139 | 0 | 0.704 | 0 | 43.4 | 22.25 | 4.85 |
| recency-a0.3-b00.8-B3-P1 | 2 | 20 | 0.1089 | 0 | 0.0817 | 0 | 0.882 | 0 | 51.65 | 22.25 | 4.7 |
| recency-a0.3-b00.8-B6-P1 | 0 | 20 | 0.1293 | 0 | 0.093 | 0 | 0.5172 | 0 | 40.6 | 23.2 | 4.95 |
| recency-a0.3-b00.8-B6-P1 | 1 | 20 | 0.1266 | 0 | 0.1192 | 0 | 0.7432 | 0 | 43.55 | 23.2 | 4.85 |
| recency-a0.3-b00.8-B6-P1 | 2 | 20 | 0.1089 | 0 | 0.0826 | 0 | 0.879 | 0 | 51.65 | 23.2 | 4.7 |
| recency-a0.3-b00.8-Binf-P1 | 0 | 20 | 0.1298 | 0 | 0.093 | 0 | 0.5413 | 0 | 40.45 | 23.2 | 4.95 |
| recency-a0.3-b00.8-Binf-P1 | 1 | 20 | 0.1266 | 0 | 0.1192 | 0 | 0.75 | 0 | 43.55 | 23.2 | 4.85 |
| recency-a0.3-b00.8-Binf-P1 | 2 | 20 | 0.1089 | 0 | 0.0826 | 0 | 0.879 | 0 | 51.65 | 23.2 | 4.7 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 0 | 20 | 0.0601 | 0 | 0.0601 | 0 | 0.4236 | 0 | 73.8 | 73.8 | 4.1 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 1 | 20 | 0.041 | 0 | 0.0268 | 0 | 0.5034 | 0 | 89.8 | 73.8 | 3.45 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 2 | 20 | 0.0298 | 0 | 0.0144 | 0 | 0.6174 | 0 | 99.35 | 73.8 | 2.8 |


**early_minus_late**

| cell | ranks | common_rate_d_mean | common_rate_d_pct_lo | common_rate_d_pct_hi | belief_d_mean | belief_d_pct_lo | belief_d_pct_hi |
|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P1 | [0, 2] | -0.0023 | -0.0578 | 0.0485 | -0.2256 | -0.2466 | -0.2046 |
| betabern-s2-m00.5-Binf-P1 | [0, 2] | -0.006 | -0.0622 | 0.046 | -0.2168 | -0.2399 | -0.194 |
| betabern-s2-m00.8-Binf-P1 | [0, 2] | -0.006 | -0.0622 | 0.046 | -0.1974 | -0.2258 | -0.1687 |
| betabern-s20-m00.2-Binf-P1 | [0, 2] | 0.0077 | -0.0492 | 0.0591 | -0.2741 | -0.3025 | -0.2453 |
| betabern-s20-m00.5-Binf-P1 | [0, 2] | -0.0024 | -0.0579 | 0.0485 | -0.1981 | -0.2199 | -0.1764 |
| betabern-s20-m00.8-Binf-P1 | [0, 2] | -0.0078 | -0.0644 | 0.0443 | -0.1219 | -0.1577 | -0.0827 |
| lapse-s2-m00.5-Binf-P1 | [0, 2] | 0.0076 | -0.0452 | 0.0555 | -0.2314 | -0.26 | -0.2031 |
| recency-a0-b00.2-B3-P1 | [0, 2] | -0.0322 | -0.0905 | 0.0192 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P1 | [0, 2] | -0.0322 | -0.0905 | 0.0192 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | [0, 2] | -0.0322 | -0.0905 | 0.0192 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P1 | [0, 2] | -0.0217 | -0.0702 | 0.0228 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | [0, 2] | -0.0217 | -0.0702 | 0.0228 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | [0, 2] | -0.0217 | -0.0702 | 0.0228 | 0 | 0 | 0 |
| recency-a0.05-b00.2-B3-P1 | [0, 2] | 0.0203 | -0.0275 | 0.0651 | -0.5504 | -0.5915 | -0.5125 |
| recency-a0.05-b00.2-B6-P1 | [0, 2] | 0.0046 | -0.0461 | 0.0527 | -0.4224 | -0.4709 | -0.374 |
| recency-a0.05-b00.2-Binf-P1 | [0, 2] | -0.0017 | -0.0507 | 0.0437 | -0.4033 | -0.4482 | -0.3585 |
| recency-a0.05-b00.8-B3-P1 | [0, 2] | 0.0137 | -0.0346 | 0.0589 | -0.3971 | -0.4581 | -0.3298 |
| recency-a0.05-b00.8-B6-P1 | [0, 2] | -0.000662 | -0.0496 | 0.0462 | -0.3066 | -0.3567 | -0.2538 |
| recency-a0.05-b00.8-Binf-P1 | [0, 2] | -0.0026 | -0.0523 | 0.0451 | -0.2994 | -0.3482 | -0.2483 |
| recency-a0.3-b00.2-B3-P1 | [0, 2] | 0.0195 | -0.0297 | 0.0662 | -0.5158 | -0.5706 | -0.4633 |
| recency-a0.3-b00.2-B6-P1 | [0, 2] | 0.0122 | -0.0358 | 0.0573 | -0.3841 | -0.4365 | -0.3319 |
| recency-a0.3-b00.2-Binf-P1 | [0, 2] | 0.0122 | -0.0358 | 0.0573 | -0.3587 | -0.4059 | -0.3109 |
| recency-a0.3-b00.8-B3-P1 | [0, 2] | 0.0195 | -0.0297 | 0.0662 | -0.4813 | -0.534 | -0.429 |
| recency-a0.3-b00.8-B6-P1 | [0, 2] | 0.0104 | -0.0374 | 0.0554 | -0.3618 | -0.4115 | -0.3112 |
| recency-a0.3-b00.8-Binf-P1 | [0, 2] | 0.0104 | -0.0374 | 0.0554 | -0.3377 | -0.3836 | -0.2905 |
| threshold_fatigue-s2-m00.5-Binf-P1 | [0, 2] | 0.0456 | 0.0363 | 0.056 | -0.1938 | -0.2199 | -0.1682 |


## [exploratory] H2 companion under budgets 6/3 (exploratory)

**H2 held-out label artifact (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The raw held-out NLL of the two H2 arms is computed on DIFFERENT label sets: each arm's held-out labels are drawn from its own true belief path, and the arms' belief paths differ when beliefs drift. A raw-NLL difference is a probe benefit only if the oracle NLL (true generator probabilities, same labels) does not move. Excess NLL (raw minus oracle) removes the label-set difference. Positive = probe arm lower; 95% percentile intervals over seeds:

- `recency-a0-b00.2-B3`: C raw -0.0002 [-0.00049, 5e-05]; oracle 0 [0, 0]; A raw -0.00015 [-0.00038, 4.4e-05]; D raw -0.00013 [-0.00028, 1.9e-06]; C excess -6.7e-05 [-0.0002, 3.5e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0-b00.2-B6`: C raw -0.00012 [-0.00041, 0.00014]; oracle 0 [0, 0]; A raw -6.2e-05 [-0.00031, 0.00017]; D raw -7.4e-05 [-0.00022, 7.8e-05]; C excess -5.3e-05 [-0.00019, 4.6e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0-b00.8-B3`: C raw -3.9e-05 [-0.00021, 0.00013]; oracle 0 [0, 0]; A raw -6.8e-05 [-0.00022, 7.3e-05]; D raw 4.9e-06 [-0.00013, 0.00014]; C excess -1.2e-05 [-0.00013, 8.7e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0-b00.8-B6`: C raw -5e-05 [-0.00019, 0.0001]; oracle 0 [0, 0]; A raw -9.3e-05 [-0.00021, 2.2e-05]; D raw -7.3e-06 [-9.5e-05, 8.5e-05]; C excess -2.9e-05 [-9.6e-05, 3.6e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0.05-b00.2-B3`: C raw 0.00042 [-0.0015, 0.0023]; oracle 0.00024 [-0.0017, 0.0022]; A raw 0.0033 [0.0011, 0.0058]; D raw 0.00023 [-0.0017, 0.0021]; C excess 2.1e-05 [-8.4e-05, 0.00012]; identical oracle NLL in 0/20 seeds.
- `recency-a0.05-b00.2-B6`: C raw 0.00042 [-0.0014, 0.0023]; oracle 0.0006 [-0.0012, 0.0025]; A raw 0.0018 [2.7e-05, 0.0038]; D raw 0.00052 [-0.0013, 0.0024]; C excess -5e-05 [-0.00013, 3.3e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.05-b00.8-B3`: C raw 0.0007 [-0.001, 0.0025]; oracle 0.00077 [-0.00093, 0.0026]; A raw 0.0028 [0.00092, 0.005]; D raw 0.00064 [-0.0011, 0.0024]; C excess -5.7e-05 [-0.00019, 5.4e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.05-b00.8-B6`: C raw 0.00082 [-0.00081, 0.0024]; oracle 0.00089 [-0.00076, 0.0025]; A raw 0.0024 [0.00086, 0.0039]; D raw 0.00087 [-0.00075, 0.0025]; C excess -5.5e-05 [-0.00015, 3.5e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.2-B3`: C raw 4.3e-05 [-0.003, 0.0034]; oracle 0.00018 [-0.0029, 0.0035]; A raw 0.005 [0.0019, 0.0088]; D raw 0.00018 [-0.0028, 0.0035]; C excess -3.8e-05 [-0.00015, 9e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.2-B6`: C raw 0.00014 [-0.0029, 0.003]; oracle 0.0003 [-0.0027, 0.0032]; A raw 0.0032 [0.00053, 0.0056]; D raw 0.00014 [-0.0029, 0.003]; C excess 3.1e-05 [-6.2e-05, 0.00013]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.8-B3`: C raw 0.00035 [-0.0027, 0.0038]; oracle 0.00054 [-0.0025, 0.0039]; A raw 0.0056 [0.0024, 0.0096]; D raw 0.00056 [-0.0024, 0.0038]; C excess 7.7e-07 [-0.0001, 0.0001]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.8-B6`: C raw 0.00026 [-0.0026, 0.0029]; oracle 0.00034 [-0.0025, 0.003]; A raw 0.0031 [0.00066, 0.0055]; D raw 0.00021 [-0.0027, 0.0029]; C excess 5.1e-05 [-5.4e-05, 0.00016]; identical oracle NLL in 0/20 seeds.

Where the oracle and every estimator shift together and C's excess-NLL difference includes 0, the raw-NLL interval reflects the label sets, not estimation. H2 is reported as null on every estimation endpoint; the prespecified raw-NLL intervals above are unchanged.


**intervals**

| cell_noprobe | endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B3-P0 | nll | -0.000198 | -0.000495 | 4.54e-05 | -0.000554 | 1.47e-05 | -0.000496 | 0.000101 |
| recency-a0-b00.2-B3-P0 | cos | -2.82e-05 | -0.000163 | 7.06e-05 | -0.000218 | 5.45e-05 | -0.00016 | 0.000104 |
| recency-a0-b00.2-B3-P0 | excess_nll | -6.72e-05 | -0.000202 | 3.6e-05 | -0.000247 | 1.88e-05 | -0.000199 | 6.47e-05 |
| recency-a0-b00.2-B3-P0 | eligible_probe_minus_noprobe | 1.45 | -9.8 | 12.15 | -10.2698 | 11.75 | -10.5182 | 13.4182 |
| recency-a0-b00.2-B3-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B3-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 1.28e-05 | -6.51e-06 | 3.2e-05 | -6.66e-06 | 3.19e-05 | -8.28e-06 | 3.39e-05 |
| recency-a0-b00.2-B3-P0 | se_b0_noprobe_minus_probe | -0.0012 | -0.0016 | -0.000795 | -0.0017 | -0.000818 | -0.0017 | -0.00074 |
| recency-a0-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | -0.0086 | -0.0173 | -0.000123 | -0.0173 | -0.000119 | -0.0179 | 0.000653 |
| recency-a0-b00.2-B6-P0 | nll | -0.000125 | -0.000411 | 0.00014 | -0.000431 | 0.000123 | -0.000422 | 0.000173 |
| recency-a0-b00.2-B6-P0 | cos | -6.55e-05 | -0.000142 | -1.19e-06 | -0.00016 | -1.07e-05 | -0.000142 | 1.1e-05 |
| recency-a0-b00.2-B6-P0 | excess_nll | -5.3e-05 | -0.000188 | 4.82e-05 | -0.000242 | 2.86e-05 | -0.000183 | 7.66e-05 |
| recency-a0-b00.2-B6-P0 | eligible_probe_minus_noprobe | 25.45 | 14.15 | 35.7 | 13.05 | 35.05 | 13.5678 | 37.3322 |
| recency-a0-b00.2-B6-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 1.04e-05 | 2.26e-06 | 1.86e-05 | 2.54e-06 | 1.88e-05 | 1.43e-06 | 1.93e-05 |
| recency-a0-b00.2-B6-P0 | se_b0_noprobe_minus_probe | -0.00053 | -0.000865 | -0.000239 | -0.000898 | -0.000261 | -0.000873 | -0.000187 |
| recency-a0-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0077 | -0.0181 | 0.0025 | -0.018 | 0.0026 | -0.0188 | 0.0034 |
| recency-a0-b00.8-B3-P0 | nll | -3.93e-05 | -0.000212 | 0.000127 | -0.00022 | 0.00012 | -0.000227 | 0.000148 |
| recency-a0-b00.8-B3-P0 | cos | -4.03e-05 | -0.000318 | 0.000168 | -0.000417 | 0.000132 | -0.000308 | 0.000228 |
| recency-a0-b00.8-B3-P0 | excess_nll | -1.21e-05 | -0.00013 | 8.21e-05 | -0.000159 | 6.87e-05 | -0.00013 | 0.000106 |
| recency-a0-b00.8-B3-P0 | eligible_probe_minus_noprobe | 1.45 | -15.05 | 17.1 | -15.45 | 16.75 | -15.8825 | 18.7825 |
| recency-a0-b00.8-B3-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | -0.000136 | -0.00018 | -9.36e-05 | -0.000183 | -9.51e-05 | -0.000183 | -8.87e-05 |
| recency-a0-b00.8-B3-P0 | se_b0_noprobe_minus_probe | -0.000805 | -0.0017 | 0.000128 | -0.0016 | 0.000185 | -0.0018 | 0.000219 |
| recency-a0-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0101 | -0.0103 | 0.0326 | -0.0081 | 0.0361 | -0.0136 | 0.0338 |
| recency-a0-b00.8-B6-P0 | nll | -5.03e-05 | -0.000195 | 0.000102 | -0.00019 | 0.000108 | -0.000214 | 0.000113 |
| recency-a0-b00.8-B6-P0 | cos | 5.74e-06 | -0.000157 | 0.000155 | -0.00017 | 0.000147 | -0.000168 | 0.000179 |
| recency-a0-b00.8-B6-P0 | excess_nll | -2.94e-05 | -9.5e-05 | 3.46e-05 | -9.65e-05 | 3.31e-05 | -0.000101 | 4.25e-05 |
| recency-a0-b00.8-B6-P0 | eligible_probe_minus_noprobe | 14.4 | 3.9 | 23.9 | 2.95 | 23.35 | 3.4069 | 25.3931 |
| recency-a0-b00.8-B6-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | -0.000133 | -0.000179 | -9.1e-05 | -0.000182 | -9.32e-05 | -0.000181 | -8.6e-05 |
| recency-a0-b00.8-B6-P0 | se_b0_noprobe_minus_probe | -0.000996 | -0.002 | 6.39e-05 | -0.0019 | 0.000157 | -0.0021 | 0.000136 |
| recency-a0-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0019 | -0.0233 | 0.0182 | -0.0242 | 0.0175 | -0.0247 | 0.021 |
| recency-a0.05-b00.2-B3-P0 | nll | 0.000419 | -0.0015 | 0.0024 | -0.0015 | 0.0023 | -0.0017 | 0.0025 |
| recency-a0.05-b00.2-B3-P0 | cos | -2.22e-06 | -0.000102 | 9.71e-05 | -9.98e-05 | 0.0001 | -0.000113 | 0.000109 |
| recency-a0.05-b00.2-B3-P0 | excess_nll | 2.12e-05 | -8.49e-05 | 0.000121 | -9.27e-05 | 0.000116 | -9.31e-05 | 0.000135 |
| recency-a0.05-b00.2-B3-P0 | eligible_probe_minus_noprobe | 25.9 | 8.2 | 45.35 | 9.2 | 46.7 | 5.5978 | 46.2022 |
| recency-a0.05-b00.2-B3-P0 | belief_path_mean_diff | 0.0068 | 0.0015 | 0.0123 | 0.0015 | 0.0123 | 0.000875 | 0.0127 |
| recency-a0.05-b00.2-B3-P0 | belief_path_mean_absdiff | 0.0216 | 0.0182 | 0.0251 | 0.0184 | 0.0252 | 0.0178 | 0.0253 |
| recency-a0.05-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 0.000554 | -0.000128 | 0.0013 | -5.12e-05 | 0.0014 | -0.000229 | 0.0013 |
| recency-a0.05-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 0.000148 | -0.002 | 0.0022 | -0.0019 | 0.0023 | -0.0022 | 0.0025 |
| recency-a0.05-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0074 | -0.0069 | 0.0215 | -0.0066 | 0.0219 | -0.0083 | 0.0231 |
| recency-a0.05-b00.2-B6-P0 | nll | 0.000422 | -0.0014 | 0.0023 | -0.0013 | 0.0023 | -0.0016 | 0.0024 |
| recency-a0.05-b00.2-B6-P0 | cos | -1.54e-05 | -0.000187 | 0.000143 | -0.000188 | 0.000141 | -0.000196 | 0.000165 |
| recency-a0.05-b00.2-B6-P0 | excess_nll | -4.98e-05 | -0.000134 | 3.07e-05 | -0.000136 | 2.92e-05 | -0.000143 | 4.3e-05 |
| recency-a0.05-b00.2-B6-P0 | eligible_probe_minus_noprobe | 51.5 | 35.25 | 68.6512 | 36.0798 | 69.75 | 33.4232 | 69.5768 |
| recency-a0.05-b00.2-B6-P0 | belief_path_mean_diff | 0.0036 | -0.000636 | 0.008 | -0.000642 | 0.008 | -0.0011 | 0.0084 |
| recency-a0.05-b00.2-B6-P0 | belief_path_mean_absdiff | 0.0163 | 0.0139 | 0.0188 | 0.014 | 0.0189 | 0.0136 | 0.019 |
| recency-a0.05-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 0.000275 | -0.000432 | 0.000911 | -0.000498 | 0.000859 | -0.00046 | 0.001 |
| recency-a0.05-b00.2-B6-P0 | se_b0_noprobe_minus_probe | -0.000689 | -0.0033 | 0.0017 | -0.0036 | 0.0015 | -0.0035 | 0.0021 |
| recency-a0.05-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0033 | -0.0215 | 0.0166 | -0.0196 | 0.019 | -0.0244 | 0.0178 |
| recency-a0.05-b00.8-B3-P0 | nll | 0.0007 | -0.001 | 0.0026 | -0.000941 | 0.0027 | -0.0012 | 0.0026 |
| recency-a0.05-b00.8-B3-P0 | cos | -5.9e-05 | -0.000162 | 2.6e-05 | -0.000185 | 1.44e-05 | -0.000162 | 4.44e-05 |
| recency-a0.05-b00.8-B3-P0 | excess_nll | -5.68e-05 | -0.000197 | 5.3e-05 | -0.000239 | 3.68e-05 | -0.000195 | 8.11e-05 |
| recency-a0.05-b00.8-B3-P0 | eligible_probe_minus_noprobe | 25.65 | 7.6 | 45.7512 | 8.45 | 47.5396 | 4.8689 | 46.4311 |
| recency-a0.05-b00.8-B3-P0 | belief_path_mean_diff | 0.0063 | 0.0011 | 0.0116 | 0.0014 | 0.0118 | 0.00056 | 0.012 |
| recency-a0.05-b00.8-B3-P0 | belief_path_mean_absdiff | 0.0214 | 0.0182 | 0.0247 | 0.0184 | 0.0249 | 0.0178 | 0.025 |
| recency-a0.05-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | -4.71e-05 | -0.000571 | 0.000463 | -0.00058 | 0.00045 | -0.000614 | 0.00052 |
| recency-a0.05-b00.8-B3-P0 | se_b0_noprobe_minus_probe | 0.000724 | -0.0019 | 0.003 | -0.0023 | 0.0028 | -0.002 | 0.0035 |
| recency-a0.05-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0017 | -0.0123 | 0.0153 | -0.0123 | 0.0154 | -0.0134 | 0.0169 |
| recency-a0.05-b00.8-B6-P0 | nll | 0.00082 | -0.000775 | 0.0024 | -0.000802 | 0.0024 | -0.000934 | 0.0026 |
| recency-a0.05-b00.8-B6-P0 | cos | -1.89e-05 | -0.000136 | 0.000107 | -0.000124 | 0.000125 | -0.000152 | 0.000114 |
| recency-a0.05-b00.8-B6-P0 | excess_nll | -5.48e-05 | -0.000145 | 3.24e-05 | -0.000148 | 3e-05 | -0.000153 | 4.35e-05 |
| recency-a0.05-b00.8-B6-P0 | eligible_probe_minus_noprobe | 51.35 | 33.8488 | 69.2 | 34 | 69.35 | 32.415 | 70.285 |
| recency-a0.05-b00.8-B6-P0 | belief_path_mean_diff | 0.0049 | 0.000169 | 0.0095 | -0.00012 | 0.0092 | -0.000136 | 0.0099 |
| recency-a0.05-b00.8-B6-P0 | belief_path_mean_absdiff | 0.0189 | 0.0162 | 0.0215 | 0.0162 | 0.0215 | 0.0159 | 0.0218 |
| recency-a0.05-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | -0.000372 | -0.0012 | 0.000396 | -0.0012 | 0.000359 | -0.0012 | 0.000495 |
| recency-a0.05-b00.8-B6-P0 | se_b0_noprobe_minus_probe | -0.00035 | -0.0042 | 0.0027 | -0.0052 | 0.0022 | -0.0042 | 0.0035 |
| recency-a0.05-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0035 | -0.021 | 0.015 | -0.0194 | 0.0172 | -0.0235 | 0.0165 |
| recency-a0.3-b00.2-B3-P0 | nll | 4.28e-05 | -0.003 | 0.0035 | -0.0027 | 0.0039 | -0.0034 | 0.0035 |
| recency-a0.3-b00.2-B3-P0 | cos | -0.000114 | -0.000364 | 9.03e-05 | -0.000441 | 5.79e-05 | -0.000368 | 0.00014 |
| recency-a0.3-b00.2-B3-P0 | excess_nll | -3.76e-05 | -0.000153 | 8.86e-05 | -0.000145 | 9.8e-05 | -0.00017 | 9.47e-05 |
| recency-a0.3-b00.2-B3-P0 | eligible_probe_minus_noprobe | 32.8 | 9.5 | 56.1 | 9.6 | 56.1878 | 7.2141 | 58.3859 |
| recency-a0.3-b00.2-B3-P0 | belief_path_mean_diff | 0.0084 | 0.0029 | 0.0142 | 0.0029 | 0.0141 | 0.0023 | 0.0146 |
| recency-a0.3-b00.2-B3-P0 | belief_path_mean_absdiff | 0.0333 | 0.0302 | 0.0366 | 0.0303 | 0.0366 | 0.0298 | 0.0368 |
| recency-a0.3-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | -0.000306 | -0.0017 | 0.0013 | -0.0015 | 0.0015 | -0.0019 | 0.0013 |
| recency-a0.3-b00.2-B3-P0 | se_b0_noprobe_minus_probe | -0.0042 | -0.0135 | 0.0028 | -0.0167 | 0.0017 | -0.0133 | 0.0049 |
| recency-a0.3-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | -0.006 | -0.0336 | 0.018 | -0.0386 | 0.0154 | -0.0349 | 0.0228 |
| recency-a0.3-b00.2-B6-P0 | nll | 0.000143 | -0.0029 | 0.003 | -0.0031 | 0.0029 | -0.0031 | 0.0034 |
| recency-a0.3-b00.2-B6-P0 | cos | 3.86e-05 | -5.64e-05 | 0.000156 | -3.95e-05 | 0.0002 | -7.95e-05 | 0.000157 |
| recency-a0.3-b00.2-B6-P0 | excess_nll | 3.1e-05 | -6.25e-05 | 0.000126 | -5.72e-05 | 0.000133 | -7.32e-05 | 0.000135 |
| recency-a0.3-b00.2-B6-P0 | eligible_probe_minus_noprobe | 48.55 | 30.5988 | 67.45 | 31.8 | 68.7 | 28.3636 | 68.7364 |
| recency-a0.3-b00.2-B6-P0 | belief_path_mean_diff | 0.004 | -0.0018 | 0.0097 | -0.0019 | 0.0096 | -0.0024 | 0.0103 |
| recency-a0.3-b00.2-B6-P0 | belief_path_mean_absdiff | 0.0299 | 0.0262 | 0.0335 | 0.0263 | 0.0336 | 0.0259 | 0.0339 |
| recency-a0.3-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | -0.000235 | -0.000881 | 0.000395 | -0.000894 | 0.000381 | -0.000928 | 0.000457 |
| recency-a0.3-b00.2-B6-P0 | se_b0_noprobe_minus_probe | -0.0029 | -0.0075 | 0.0014 | -0.0077 | 0.0012 | -0.0077 | 0.002 |
| recency-a0.3-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0018 | -0.0235 | 0.0239 | -0.0208 | 0.0293 | -0.0281 | 0.0245 |
| recency-a0.3-b00.8-B3-P0 | nll | 0.000346 | -0.0027 | 0.0038 | -0.0024 | 0.0042 | -0.0032 | 0.0039 |
| recency-a0.3-b00.8-B3-P0 | cos | -8.65e-05 | -0.000312 | 8.48e-05 | -0.0004 | 5.46e-05 | -0.000309 | 0.000136 |
| recency-a0.3-b00.8-B3-P0 | excess_nll | 7.7e-07 | -0.000102 | 0.000103 | -0.000101 | 0.000103 | -0.000111 | 0.000113 |
| recency-a0.3-b00.8-B3-P0 | eligible_probe_minus_noprobe | 33.85 | 10.9988 | 57.0512 | 11.304 | 57.3599 | 8.5461 | 59.1539 |
| recency-a0.3-b00.8-B3-P0 | belief_path_mean_diff | 0.0092 | 0.0034 | 0.0151 | 0.0033 | 0.015 | 0.0029 | 0.0155 |
| recency-a0.3-b00.8-B3-P0 | belief_path_mean_absdiff | 0.0336 | 0.0304 | 0.0368 | 0.0305 | 0.037 | 0.0301 | 0.0371 |
| recency-a0.3-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | -0.000327 | -0.0016 | 0.000966 | -0.0015 | 0.0011 | -0.0017 | 0.0011 |
| recency-a0.3-b00.8-B3-P0 | se_b0_noprobe_minus_probe | -0.0054 | -0.0147 | 0.003 | -0.0153 | 0.0025 | -0.0152 | 0.0043 |
| recency-a0.3-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | -0.000859 | -0.0258 | 0.0228 | -0.0269 | 0.022 | -0.0282 | 0.0264 |
| recency-a0.3-b00.8-B6-P0 | nll | 0.000262 | -0.0026 | 0.003 | -0.0028 | 0.0029 | -0.0028 | 0.0033 |
| recency-a0.3-b00.8-B6-P0 | cos | 2.67e-05 | -6.84e-05 | 0.00014 | -5.48e-05 | 0.000167 | -8.82e-05 | 0.000142 |
| recency-a0.3-b00.8-B6-P0 | excess_nll | 5.06e-05 | -5.37e-05 | 0.000158 | -4.72e-05 | 0.000164 | -6.44e-05 | 0.000166 |
| recency-a0.3-b00.8-B6-P0 | eligible_probe_minus_noprobe | 50.05 | 33 | 67.9 | 34.2427 | 69.45 | 30.8326 | 69.2674 |
| recency-a0.3-b00.8-B6-P0 | belief_path_mean_diff | 0.0042 | -0.0017 | 0.01 | -0.0019 | 0.0098 | -0.0023 | 0.0107 |
| recency-a0.3-b00.8-B6-P0 | belief_path_mean_absdiff | 0.0288 | 0.0251 | 0.0325 | 0.0253 | 0.0327 | 0.0247 | 0.0329 |
| recency-a0.3-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | -8.87e-05 | -0.000827 | 0.000654 | -0.000804 | 0.000683 | -0.000898 | 0.00072 |
| recency-a0.3-b00.8-B6-P0 | se_b0_noprobe_minus_probe | -0.000419 | -0.0048 | 0.0042 | -0.0046 | 0.0045 | -0.0053 | 0.0044 |
| recency-a0.3-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0056 | -0.0258 | 0.0186 | -0.0226 | 0.0247 | -0.0301 | 0.0189 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell_noprobe | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B3-P0 | nll | -0.000198 | -0.3103 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.2-B3-P0 | cos | -2.82e-05 | -0.1001 |  |  |  |  |  |  | 0.95 | 15 |
| recency-a0-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | 0.0311 | 0.0625 | -0.1947 | 0.2261 | -0.2354 | 0.2036 | -0.2017 | 0.2638 | 0.95 | 15 |
| recency-a0-b00.2-B3-P0 | rel_nll_improvement_pct | -0.0472 | -0.3089 | -0.1164 | 0.0126 | -0.1277 | 0.006 | -0.1186 | 0.0243 | 0.95 | 10 |
| recency-a0-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | -6.72e-05 | -0.2386 | -0.000202 | 3.6e-05 | -0.000247 | 1.88e-05 | -0.000199 | 6.47e-05 | 0.95 | 11 |
| recency-a0-b00.2-B6-P0 | nll | -0.000125 | -0.1963 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.2-B6-P0 | cos | -6.55e-05 | -0.4005 |  |  |  |  |  |  | 0.95 | 7 |
| recency-a0-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | -0.1468 | -0.4267 | -0.3052 | -0.0069 | -0.321 | -0.0164 | -0.3078 | 0.0142 | 0.95 | 7 |
| recency-a0-b00.2-B6-P0 | rel_nll_improvement_pct | -0.0306 | -0.1952 | -0.1014 | 0.0342 | -0.106 | 0.0301 | -0.1038 | 0.0427 | 0.95 | 10 |
| recency-a0-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | -5.3e-05 | -0.1914 | -0.000188 | 4.82e-05 | -0.000242 | 2.86e-05 | -0.000183 | 7.66e-05 | 0.95 | 8 |
| recency-a0-b00.8-B3-P0 | nll | -3.93e-05 | -0.0982 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0-b00.8-B3-P0 | cos | -4.03e-05 | -0.0704 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.0187 | -0.024 | -0.3703 | 0.296 | -0.4105 | 0.2669 | -0.3829 | 0.3455 | 0.95 | 10 |
| recency-a0-b00.8-B3-P0 | rel_nll_improvement_pct | -0.0097 | -0.0663 | -0.0727 | 0.0522 | -0.0722 | 0.0527 | -0.0783 | 0.0588 | 0.95 | 8 |
| recency-a0-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | -1.21e-05 | -0.0479 | -0.00013 | 8.21e-05 | -0.000159 | 6.87e-05 | -0.00013 | 0.000106 | 0.95 | 10 |
| recency-a0-b00.8-B6-P0 | nll | -5.03e-05 | -0.144 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0-b00.8-B6-P0 | cos | 5.74e-06 | 0.0155 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | 0.0211 | 0.0412 | -0.1859 | 0.2515 | -0.1597 | 0.2921 | -0.219 | 0.2613 | 0.95 | 10 |
| recency-a0-b00.8-B6-P0 | rel_nll_improvement_pct | -0.0183 | -0.1336 | -0.0758 | 0.0415 | -0.0729 | 0.0448 | -0.0825 | 0.0459 | 0.95 | 8 |
| recency-a0-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | -2.94e-05 | -0.1914 | -9.5e-05 | 3.46e-05 | -9.65e-05 | 3.31e-05 | -0.000101 | 4.25e-05 | 0.95 | 8 |
| recency-a0.05-b00.2-B3-P0 | nll | 0.000419 | 0.0936 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.2-B3-P0 | cos | -2.22e-06 | -0.0094 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | -0.0017 | -0.0029 | -0.2671 | 0.2419 | -0.2811 | 0.2334 | -0.2818 | 0.2784 | 0.95 | 10 |
| recency-a0.05-b00.2-B3-P0 | rel_nll_improvement_pct | 0.1103 | 0.0776 | -0.4993 | 0.7184 | -0.5202 | 0.694 | -0.5548 | 0.7753 | 0.95 | 10 |
| recency-a0.05-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | 2.12e-05 | 0.0867 | -8.49e-05 | 0.000121 | -9.27e-05 | 0.000116 | -9.31e-05 | 0.000135 | 0.95 | 11 |
| recency-a0.05-b00.2-B6-P0 | nll | 0.000422 | 0.0991 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.2-B6-P0 | cos | -1.54e-05 | -0.04 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | -0.0046 | -0.0062 | -0.3201 | 0.3033 | -0.3158 | 0.3106 | -0.3512 | 0.3421 | 0.95 | 10 |
| recency-a0.05-b00.2-B6-P0 | rel_nll_improvement_pct | 0.1098 | 0.0801 | -0.4626 | 0.694 | -0.4581 | 0.7009 | -0.532 | 0.7515 | 0.95 | 10 |
| recency-a0.05-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | -4.98e-05 | -0.251 | -0.000134 | 3.07e-05 | -0.000136 | 2.92e-05 | -0.000143 | 4.3e-05 | 0.95 | 10 |
| recency-a0.05-b00.8-B3-P0 | nll | 0.0007 | 0.168 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0.05-b00.8-B3-P0 | cos | -5.9e-05 | -0.2671 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.05-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.041 | -0.0995 | -0.2261 | 0.1266 | -0.2438 | 0.1125 | -0.2338 | 0.1518 | 0.95 | 10 |
| recency-a0.05-b00.8-B3-P0 | rel_nll_improvement_pct | 0.2031 | 0.155 | -0.3468 | 0.7895 | -0.3271 | 0.8108 | -0.4101 | 0.8163 | 0.95 | 12 |
| recency-a0.05-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | -5.68e-05 | -0.1928 | -0.000197 | 5.3e-05 | -0.000239 | 3.68e-05 | -0.000195 | 8.11e-05 | 0.95 | 11 |
| recency-a0.05-b00.8-B6-P0 | nll | 0.00082 | 0.2188 |  |  |  |  |  |  | 0.95 | 13 |
| recency-a0.05-b00.8-B6-P0 | cos | -1.89e-05 | -0.0665 |  |  |  |  |  |  | 0.95 | 7 |
| recency-a0.05-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | -0.0856 | -0.1318 | -0.3439 | 0.2105 | -0.3141 | 0.2611 | -0.3895 | 0.2184 | 0.95 | 7 |
| recency-a0.05-b00.8-B6-P0 | rel_nll_improvement_pct | 0.2795 | 0.2223 | -0.2536 | 0.8223 | -0.2544 | 0.8207 | -0.3089 | 0.8679 | 0.95 | 13 |
| recency-a0.05-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | -5.48e-05 | -0.2609 | -0.000145 | 3.24e-05 | -0.000148 | 3e-05 | -0.000153 | 4.35e-05 | 0.95 | 9 |
| recency-a0.3-b00.2-B3-P0 | nll | 4.28e-05 | 0.0058 |  |  |  |  |  |  | 0.95 | 13 |
| recency-a0.3-b00.2-B3-P0 | cos | -0.000114 | -0.2105 |  |  |  |  |  |  | 0.95 | 9 |
| recency-a0.3-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | -0.1326 | -0.1453 | -0.5366 | 0.239 | -0.5792 | 0.2048 | -0.5596 | 0.2944 | 0.95 | 9 |
| recency-a0.3-b00.2-B3-P0 | rel_nll_improvement_pct | -0.0874 | -0.0386 | -1.0325 | 0.9371 | -0.985 | 1.0013 | -1.1487 | 0.9738 | 0.95 | 13 |
| recency-a0.3-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | -3.76e-05 | -0.1331 | -0.000153 | 8.86e-05 | -0.000145 | 9.8e-05 | -0.00017 | 9.47e-05 | 0.95 | 9 |
| recency-a0.3-b00.2-B6-P0 | nll | 0.000143 | 0.0207 |  |  |  |  |  |  | 0.95 | 11 |
| recency-a0.3-b00.2-B6-P0 | cos | 3.86e-05 | 0.153 |  |  |  |  |  |  | 0.95 | 7 |
| recency-a0.3-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | 0.0432 | 0.0708 | -0.2037 | 0.3141 | -0.1799 | 0.3582 | -0.2426 | 0.3291 | 0.95 | 7 |
| recency-a0.3-b00.2-B6-P0 | rel_nll_improvement_pct | -0.0146 | -0.0061 | -1.0647 | 0.9844 | -1.1413 | 0.9203 | -1.1375 | 1.1082 | 0.95 | 11 |
| recency-a0.3-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | 3.1e-05 | 0.1394 | -6.25e-05 | 0.000126 | -5.72e-05 | 0.000133 | -7.32e-05 | 0.000135 | 0.95 | 9 |
| recency-a0.3-b00.8-B3-P0 | nll | 0.000346 | 0.046 |  |  |  |  |  |  | 0.95 | 13 |
| recency-a0.3-b00.8-B3-P0 | cos | -8.65e-05 | -0.1821 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0.3-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.0665 | -0.0808 | -0.424 | 0.2739 | -0.4349 | 0.264 | -0.4518 | 0.3188 | 0.95 | 10 |
| recency-a0.3-b00.8-B3-P0 | rel_nll_improvement_pct | 0.0306 | 0.0134 | -0.91 | 1.0551 | -0.8657 | 1.1067 | -1.036 | 1.0971 | 0.95 | 13 |
| recency-a0.3-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | 7.7e-07 | 0.0032 | -0.000102 | 0.000103 | -0.000101 | 0.000103 | -0.000111 | 0.000113 | 0.95 | 10 |
| recency-a0.3-b00.8-B6-P0 | nll | 0.000262 | 0.0402 |  |  |  |  |  |  | 0.95 | 13 |
| recency-a0.3-b00.8-B6-P0 | cos | 2.67e-05 | 0.1086 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0.3-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | 0.0548 | 0.0924 | -0.1864 | 0.3173 | -0.164 | 0.3555 | -0.2227 | 0.3323 | 0.95 | 8 |
| recency-a0.3-b00.8-B6-P0 | rel_nll_improvement_pct | 0.0294 | 0.0131 | -0.9497 | 0.9723 | -1.0298 | 0.9182 | -1.0229 | 1.0817 | 0.95 | 13 |
| recency-a0.3-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | 5.06e-05 | 0.206 | -5.37e-05 | 0.000158 | -4.72e-05 | 0.000164 | -6.44e-05 | 0.000166 | 0.95 | 12 |


## [confirmatory] H3 equivalence (IUT over both b0 cells)

Cells ['recency-a0-b00.2-Binf-P0', 'recency-a0-b00.8-Binf-P0']. Rule: every 90% percentile interval strictly inside the margins, in every cell (IUT). Result: **PASS** (percentile); BCa yes, t yes; fragile no.

**H3 margin-discrimination caveat (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The prespecified H3 rule passes, but its margins barely discriminate in this simulator: the same 90% TOST passes in 33 of 52 matched cells, including the H1 primary cell (yes), and in 21 passing cells C is significantly better than A on NLL (exploratory 95% interval > 0). All 19 failures fail on NLL only (19 NLL-only, 0 on cosine). No cell can fail the cosine margin in practice: the largest single-seed |cos_C - cos_A| in any cell is 0.039 (margin 0.05). In the two H3 cells the 90% intervals use at most 1.7% of the NLL margin and 0.03% of the cosine margin. H3 PASS therefore means 'no practically large A/C difference under the prespecified margins', not evidence that the margins separate drifting from stationary supervision. The margins are unchanged (DESIGN §0 condition 5).


**intervals**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | within_margin |
|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-Binf-P0/nll | -0.000137 | -0.000223 | -6.32e-05 | -0.00024 | -7.13e-05 | -0.000223 | -5.17e-05 | yes |
| recency-a0-b00.2-Binf-P0/cos | 8.06e-06 | 1.89e-06 | 1.48e-05 | 2.6e-06 | 1.61e-05 | 1.05e-06 | 1.51e-05 | yes |
| recency-a0-b00.8-Binf-P0/nll | -0.000136 | -0.000346 | 4.37e-05 | -0.000426 | 2.02e-05 | -0.000351 | 7.88e-05 | yes |
| recency-a0-b00.8-Binf-P0/cos | -3.7e-06 | -1.11e-05 | 2.88e-06 | -1.23e-05 | 2.16e-06 | -1.12e-05 | 3.83e-06 | yes |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-Binf-P0 | nll | -0.000137 | -0.6207 |  |  |  |  |  |  | 0.9 | 7 |
| recency-a0-b00.2-Binf-P0 | cos | 8.06e-06 | 0.4449 |  |  |  |  |  |  | 0.9 | 11 |
| recency-a0-b00.2-Binf-P0 | angle_A_minus_C_deg | 0.0174 | 0.2148 | -0.0132 | 0.0446 | -0.0183 | 0.0413 | -0.0139 | 0.0488 | 0.9 | 11 |
| recency-a0-b00.2-Binf-P0 | rel_nll_improvement_pct | -0.0349 | -0.6511 | -0.0555 | -0.0167 | -0.059 | -0.0186 | -0.0557 | -0.0142 | 0.9 | 7 |
| recency-a0-b00.2-Binf-P0 | excess_nll_A_minus_C | -5.74e-05 | -0.52 | -0.000101 | -2.11e-05 | -0.00011 | -2.63e-05 | -0.0001 | -1.47e-05 | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | nll | -0.000136 | -0.245 |  |  |  |  |  |  | 0.9 | 13 |
| recency-a0-b00.8-Binf-P0 | cos | -3.7e-06 | -0.1898 |  |  |  |  |  |  | 0.9 | 9 |
| recency-a0-b00.8-Binf-P0 | angle_A_minus_C_deg | -0.016 | -0.1926 | -0.0472 | 0.0124 | -0.0531 | 0.0086 | -0.0481 | 0.0161 | 0.9 | 9 |
| recency-a0-b00.8-Binf-P0 | rel_nll_improvement_pct | -0.0543 | -0.243 | -0.1388 | 0.0177 | -0.172 | 0.0081 | -0.1407 | 0.0321 | 0.9 | 13 |
| recency-a0-b00.8-Binf-P0 | excess_nll_A_minus_C | -6.4e-05 | -0.3524 | -0.000139 | -1.28e-05 | -0.000185 | -2.02e-05 | -0.000134 | 6.23e-06 | 0.9 | 3 |


## [exploratory] H3 margin calibration: same TOST on drifting cells (labelled, exploratory)


**intervals**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | within_margin | cell_pass |
|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0/nll | 0.0063 | 0.0038 | 0.009 | 0.004 | 0.0093 | 0.0035 | 0.0091 | yes | yes |
| betabern-s2-m00.5-Binf-P0/cos | 0.000468 | 0.00023 | 0.000729 | 0.000249 | 0.000761 | 0.000196 | 0.000741 | yes | yes |
| betabern-s20-m00.5-Binf-P0/nll | 0.0045 | 0.0025 | 0.0066 | 0.0025 | 0.0067 | 0.0023 | 0.0067 | yes | yes |
| betabern-s20-m00.5-Binf-P0/cos | 0.000245 | 8.51e-05 | 0.000402 | 7.04e-05 | 0.00039 | 7.14e-05 | 0.000419 | yes | yes |
| recency-a0.05-b00.2-Binf-P0/nll | 0.0202 | 0.0159 | 0.0243 | 0.0159 | 0.0243 | 0.0157 | 0.0247 | no | no |
| recency-a0.05-b00.2-Binf-P0/cos | 0.002 | 0.0014 | 0.0027 | 0.0015 | 0.0028 | 0.0014 | 0.0027 | yes | no |
| recency-a0.05-b00.8-Binf-P0/nll | 0.0119 | 0.0091 | 0.0146 | 0.0091 | 0.0146 | 0.0089 | 0.0149 | yes | yes |
| recency-a0.05-b00.8-Binf-P0/cos | 0.000669 | 0.00044 | 0.000896 | 0.00044 | 0.000897 | 0.000423 | 0.000916 | yes | yes |
| recency-a0.3-b00.2-Binf-P0/nll | 0.0233 | 0.0192 | 0.0273 | 0.0192 | 0.0273 | 0.019 | 0.0276 | no | no |
| recency-a0.3-b00.2-Binf-P0/cos | 0.0022 | 0.0013 | 0.0033 | 0.0014 | 0.0037 | 0.0011 | 0.0033 | yes | no |
| recency-a0.3-b00.8-Binf-P0/nll | 0.0214 | 0.0178 | 0.0249 | 0.0177 | 0.0249 | 0.0176 | 0.0252 | no | no |
| recency-a0.3-b00.8-Binf-P0/cos | 0.0017 | 0.0011 | 0.0024 | 0.0012 | 0.0026 | 0.001 | 0.0024 | yes | no |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0063 | 0.8764 |  |  |  |  |  |  | 0.9 | 18 |
| betabern-s2-m00.5-Binf-P0 | cos | 0.000468 | 0.6644 |  |  |  |  |  |  | 0.9 | 16 |
| betabern-s2-m00.5-Binf-P0 | angle_A_minus_C_deg | 0.7468 | 0.7132 | 0.3731 | 1.1114 | 0.341 | 1.0868 | 0.3419 | 1.1516 | 0.9 | 16 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.8625 | 0.8995 | 1.123 | 2.6268 | 1.1692 | 2.695 | 1.0619 | 2.6631 | 0.9 | 18 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0064 | 1.952 | 0.0052 | 0.0076 | 0.0053 | 0.0077 | 0.0051 | 0.0077 | 0.9 | 20 |
| betabern-s20-m00.5-Binf-P0 | nll | 0.0045 | 0.79 |  |  |  |  |  |  | 0.9 | 14 |
| betabern-s20-m00.5-Binf-P0 | cos | 0.000245 | 0.5456 |  |  |  |  |  |  | 0.9 | 15 |
| betabern-s20-m00.5-Binf-P0 | angle_A_minus_C_deg | 0.5205 | 0.5834 | 0.1942 | 0.8249 | 0.1421 | 0.7856 | 0.1755 | 0.8656 | 0.9 | 15 |
| betabern-s20-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.3389 | 0.8051 | 0.7405 | 1.9429 | 0.757 | 1.9654 | 0.6959 | 1.9818 | 0.9 | 14 |
| betabern-s20-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0048 | 2.1118 | 0.004 | 0.0057 | 0.004 | 0.0057 | 0.004 | 0.0057 | 0.9 | 20 |
| recency-a0.05-b00.2-Binf-P0 | nll | 0.0202 | 1.7309 |  |  |  |  |  |  | 0.9 | 20 |
| recency-a0.05-b00.2-Binf-P0 | cos | 0.002 | 1.1488 |  |  |  |  |  |  | 0.9 | 19 |
| recency-a0.05-b00.2-Binf-P0 | angle_A_minus_C_deg | 2.5723 | 1.6484 | 2.0197 | 3.1429 | 2.0353 | 3.1649 | 1.9689 | 3.1756 | 0.9 | 19 |
| recency-a0.05-b00.2-Binf-P0 | rel_nll_improvement_pct | 6.2278 | 1.7843 | 4.9606 | 7.4619 | 4.9478 | 7.4525 | 4.8783 | 7.5773 | 0.9 | 20 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll_A_minus_C | 0.0201 | 2.4489 | 0.0171 | 0.0231 | 0.0172 | 0.0232 | 0.0169 | 0.0232 | 0.9 | 20 |
| recency-a0.05-b00.8-Binf-P0 | nll | 0.0119 | 1.5402 |  |  |  |  |  |  | 0.9 | 18 |
| recency-a0.05-b00.8-Binf-P0 | cos | 0.000669 | 1.0513 |  |  |  |  |  |  | 0.9 | 17 |
| recency-a0.05-b00.8-Binf-P0 | angle_A_minus_C_deg | 1.1747 | 1.1204 | 0.7859 | 1.5361 | 0.7538 | 1.5104 | 0.7694 | 1.5801 | 0.9 | 17 |
| recency-a0.05-b00.8-Binf-P0 | rel_nll_improvement_pct | 3.851 | 1.5527 | 2.9614 | 4.7266 | 2.9758 | 4.7387 | 2.8921 | 4.81 | 0.9 | 18 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll_A_minus_C | 0.0125 | 2.5401 | 0.0107 | 0.0143 | 0.0107 | 0.0143 | 0.0106 | 0.0144 | 0.9 | 20 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.0233 | 2.0873 |  |  |  |  |  |  | 0.9 | 20 |
| recency-a0.3-b00.2-Binf-P0 | cos | 0.0022 | 0.7867 |  |  |  |  |  |  | 0.9 | 20 |
| recency-a0.3-b00.2-Binf-P0 | angle_A_minus_C_deg | 2.5472 | 1.4769 | 1.9552 | 3.2123 | 2.0203 | 3.3156 | 1.8803 | 3.214 | 0.9 | 20 |
| recency-a0.3-b00.2-Binf-P0 | rel_nll_improvement_pct | 7.417 | 2.2127 | 6.1682 | 8.6055 | 6.1531 | 8.5874 | 6.121 | 8.7131 | 0.9 | 20 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll_A_minus_C | 0.0234 | 2.7574 | 0.0203 | 0.0265 | 0.0204 | 0.0265 | 0.0201 | 0.0267 | 0.9 | 20 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.0214 | 2.1608 |  |  |  |  |  |  | 0.9 | 20 |
| recency-a0.3-b00.8-Binf-P0 | cos | 0.0017 | 0.9265 |  |  |  |  |  |  | 0.9 | 19 |
| recency-a0.3-b00.8-Binf-P0 | angle_A_minus_C_deg | 2.2109 | 1.5176 | 1.7031 | 2.7532 | 1.7314 | 2.7914 | 1.6476 | 2.7742 | 0.9 | 19 |
| recency-a0.3-b00.8-Binf-P0 | rel_nll_improvement_pct | 6.8821 | 2.2102 | 5.7452 | 7.9728 | 5.7328 | 7.9619 | 5.6782 | 8.086 | 0.9 | 20 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll_A_minus_C | 0.0219 | 3.0183 | 0.0192 | 0.0244 | 0.0192 | 0.0244 | 0.0191 | 0.0247 | 0.9 | 20 |


## [core-post-plan] beta/c mismatch grid (descriptive)

Descriptive (TA addition). Data generated at beta*=10, c*=0.5; only the ASSUMED values vary. logit offset = beta* x (c_assumed - c*). 'C collapsed to A' = alpha_hat <= 1e-8. n_belief_at_bound counts b, b0 or alpha on the [0, 1] box.

Matched-cell determinism: 240 (1,1) rows compared with main, 0 differing, 0 without a main row.


**grid**

| cell | fit_group | estimator | beta_ratio | c_ratio | beta_assumed | c_assumed | logit_offset_beta_true_x_dc | n | cos_mean | cos_min | angle_mean | angle_max | nll_mean | excess_nll_mean | n_converged | n_cos_negative | n_belief_at_bound | n_belief_at_bound_b_or_b0 | n_alpha_at_bound | n_alpha_at_zero | n_alpha_at_one | n_C_collapsed_to_A | C_A_angle_max_deg | n_C_A_within_0.1deg | b_hat_mean | b0_hat_mean | alpha_hat_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9412 | 0.9218 | 19.7172 | 22.8092 | 0.532 | 0.2146 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9899 | 0.9818 | 7.9727 | 10.9516 | 0.351 | 0.0295 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2015 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9412 | 0.9218 | 19.7162 | 22.8092 | 0.532 | 0.2146 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.02 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.5478 | 0.4266 | 56.5398 | 64.749 | 0.6174 | 0.3009 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9725 | 0.9618 | 13.4149 | 15.896 | 0.3721 | 0.0523 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7595 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9895 | 0.9811 | 8.0902 | 11.1715 | 0.3514 | 0.0298 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1665 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9758 | 0.9681 | 12.5742 | 14.5152 | 0.3687 | 0.0489 | 20 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 2.0048 | 0 |  | 0.7127 | 0.1012 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9724 | 0.9606 | 13.4285 | 16.1394 | 0.3764 | 0.0571 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9501 | 0.9348 | 18.1282 | 20.8032 | 0.4182 | 0.0942 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 0 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9889 | 0.9788 | 8.2587 | 11.8082 | 0.3522 | 0.0305 | 20 | 0 | 3 | 3 |  |  |  |  |  |  | 0.0974 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9501 | 0.9348 | 18.1282 | 20.8032 | 0.4182 | 0.0942 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.000161 | 20 |  | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.8478 | -0.012 | 29.8922 | 90.6858 | 0.4895 | 0.1645 | 20 | 1 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8936 | 0.8314 | 26.3579 | 33.7602 | 0.4663 | 0.148 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.9994 | 0.9982 | 1.6966 | 3.4526 | 0.3268 | 0.0042 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5673 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8936 | 0.8314 | 26.3579 | 33.76 | 0.4663 | 0.148 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.000227 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.587 | 0.4496 | 53.5822 | 63.2789 | 0.6166 | 0.3012 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9993 | 0.9972 | 1.8217 | 4.3208 | 0.3298 | 0.0073 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5273 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9997 | 0.9991 | 1.3481 | 2.3917 | 0.3271 | 0.0042 | 19 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5256 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9992 | 1.0749 | 2.2267 | 0.3234 | 0.000938 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.8005 | 0 |  | 0.4372 | 0.0116 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9993 | 1.0003 | 2.219 | 0.3228 | 0.000167 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 20 | -0.4971 | -0.5733 | 120.0823 | 124.9829 | 0.6882 | 0.3673 | 20 | 20 | 3 | 3 |  |  |  |  |  |  | 0.3905 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 20 | 0.9987 | 0.9963 | 2.6563 | 4.9376 | 0.3302 | 0.0068 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4312 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 20 | -0.4971 | -0.5733 | 120.0823 | 124.9829 | 0.6882 | 0.3673 | 20 | 20 | 20 | 3 | 20 | 20 | 0 | 20 | 2.07e-05 | 20 |  | 0.3905 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 20 | -0.5111 | -0.543 | 120.7475 | 122.8857 | 0.7413 | 0.4162 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8353 | 0.8058 | 33.3092 | 36.3155 | 0.459 | 0.1397 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.9917 | 0.9853 | 7.2816 | 9.8277 | 0.3693 | 0.0456 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.751 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8353 | 0.8058 | 33.3092 | 36.3154 | 0.459 | 0.1397 | 19 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.000341 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.6375 | 0.5292 | 49.9965 | 58.0461 | 0.7122 | 0.398 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.97 | 0.9558 | 13.9966 | 17.1046 | 0.4093 | 0.0825 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4356 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9861 | 0.9797 | 9.4644 | 11.5725 | 0.3701 | 0.0452 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.6895 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9683 | 0.9548 | 14.3815 | 17.2911 | 0.3988 | 0.0725 | 20 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 2.4148 | 1 |  | 0.3812 | 0.0037 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9795 | 0.9715 | 11.5785 | 13.7239 | 0.4054 | 0.0774 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 20 | -0.5955 | -0.629 | 126.6609 | 128.9736 | 1.2348 | 0.906 | 20 | 20 | 1 | 1 |  |  |  |  |  |  | 0.2825 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 20 | 0.9694 | 0.9569 | 14.1147 | 16.89 | 0.3864 | 0.0598 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5444 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 20 | -0.5955 | -0.629 | 126.6609 | 128.9736 | 1.2348 | 0.906 | 20 | 20 | 20 | 1 | 20 | 20 | 0 | 20 | 1.31e-05 | 20 |  | 0.2825 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 20 | -0.5377 | -0.5886 | 122.6602 | 126.0609 | 1.3328 | 0.9989 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9412 | 0.9273 | 19.7186 | 21.9817 | 0.5319 | 0.2163 | 19 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9909 | 0.9821 | 7.5714 | 10.8563 | 0.3486 | 0.029 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2198 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9412 | 0.9273 | 19.7185 | 21.9817 | 0.5319 | 0.2163 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.0019 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.5747 | 0.4515 | 54.5002 | 63.1617 | 0.6154 | 0.3011 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9725 | 0.9613 | 13.4203 | 15.9915 | 0.3705 | 0.0524 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7873 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9898 | 0.9818 | 7.9777 | 10.9489 | 0.3492 | 0.0295 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1827 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9753 | 0.9651 | 12.6988 | 15.1923 | 0.3674 | 0.0493 | 20 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 7.0019 | 0 |  | 0.7032 | 0.0954 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9721 | 0.9599 | 13.493 | 16.2888 | 0.3748 | 0.0574 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9525 | 0.9347 | 17.6661 | 20.8239 | 0.4141 | 0.092 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 0 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9887 | 0.9801 | 8.3121 | 11.4412 | 0.3502 | 0.0305 | 20 | 0 | 3 | 3 |  |  |  |  |  |  | 0.1133 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9524 | 0.9347 | 17.6824 | 20.8239 | 0.4141 | 0.092 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.3259 | 19 |  | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.8024 | -0.0538 | 33.0806 | 93.0866 | 0.4846 | 0.1617 | 20 | 1 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8946 | 0.8323 | 26.2718 | 33.668 | 0.4659 | 0.1492 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.9993 | 0.9977 | 1.7848 | 3.8889 | 0.3246 | 0.004 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5791 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8946 | 0.8323 | 26.2718 | 33.668 | 0.4659 | 0.1492 | 19 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.000431 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.6422 | 0.4624 | 49.5144 | 62.4558 | 0.6121 | 0.2991 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9992 | 0.9973 | 1.9304 | 4.2392 | 0.3273 | 0.0068 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5401 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9996 | 0.9988 | 1.4812 | 2.7529 | 0.3249 | 0.0041 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5372 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9997 | 0.9992 | 1.1863 | 2.2926 | 0.3216 | 0.000954 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.9288 | 0 |  | 0.444 | 0.0118 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9991 | 1.116 | 2.4382 | 0.3207 | 0.00021 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 20 | -0.4388 | -0.5769 | 115.9441 | 125.2318 | 0.692 | 0.369 | 20 | 19 | 3 | 3 |  |  |  |  |  |  | 0.3255 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 20 | 0.9988 | 0.9965 | 2.5788 | 4.7999 | 0.3279 | 0.0067 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4424 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 20 | -0.4388 | -0.5769 | 115.9441 | 125.2318 | 0.692 | 0.369 | 20 | 19 | 20 | 3 | 20 | 20 | 0 | 20 | 1.61e-05 | 20 |  | 0.3255 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 20 | -0.5036 | -0.5435 | 120.2468 | 122.9255 | 0.7399 | 0.4146 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8374 | 0.8069 | 33.0903 | 36.2048 | 0.4575 | 0.1397 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.9911 | 0.9869 | 7.5569 | 9.2814 | 0.3676 | 0.0457 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7621 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8374 | 0.8069 | 33.0903 | 36.2048 | 0.4575 | 0.1397 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 5.99e-05 | 20 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.6675 | 0.5291 | 47.6939 | 58.0565 | 0.7073 | 0.3971 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9698 | 0.9546 | 14.0438 | 17.329 | 0.4051 | 0.081 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4464 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9863 | 0.981 | 9.3547 | 11.1861 | 0.3673 | 0.0446 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.6984 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9679 | 0.954 | 14.4514 | 17.4503 | 0.3954 | 0.0716 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.6388 | 0 |  | 0.383 | 0.004 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9801 | 0.9745 | 11.4234 | 12.961 | 0.4026 | 0.0774 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 20 | -0.5763 | -0.6304 | 125.395 | 129.0823 | 1.1933 | 0.8621 | 20 | 20 | 2 | 2 |  |  |  |  |  |  | 0.3077 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 20 | 0.9701 | 0.9553 | 13.9362 | 17.1978 | 0.3834 | 0.0594 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5529 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 20 | -0.5763 | -0.6304 | 125.395 | 129.0823 | 1.1933 | 0.8621 | 20 | 20 | 20 | 2 | 20 | 20 | 0 | 20 | 1.43e-05 | 20 |  | 0.3077 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 20 | -0.526 | -0.5916 | 121.8786 | 126.2701 | 1.3337 | 0.9977 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9525 | 0.9307 | 17.6632 | 21.4626 | 0.5446 | 0.1689 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 1 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9765 | 0.9666 | 12.3663 | 14.8602 | 0.4092 | 0.0308 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.9525 | 0.9307 | 17.6675 | 21.4626 | 0.5446 | 0.1689 | 20 | 0 | 20 | 20 | 20 | 20 | 0 | 20 | 0.2843 | 19 |  | 1 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 20 | 0.0391 | -0.0088 | 87.7561 | 90.5068 | 0.6426 | 0.2732 | 20 | 1 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9653 | 0.9514 | 15.0931 | 17.9287 | 0.4248 | 0.0475 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.3235 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9764 | 0.9668 | 12.3844 | 14.8119 | 0.4094 | 0.0309 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9668 | 0.9518 | 14.7645 | 17.859 | 0.4267 | 0.049 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.2156 | 0 |  | 0.1999 | 0.0034 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 20 | 0.9668 | 0.9542 | 14.7639 | 17.4163 | 0.4248 | 0.0481 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 20 | -0.628 | -0.6675 | 128.9289 | 131.8764 | 0.5935 | 0.215 | 20 | 20 | 0 | 0 |  |  |  |  |  |  | 0.7212 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 20 | 0.9764 | 0.967 | 12.3721 | 14.7657 | 0.4101 | 0.0315 | 20 | 0 | 20 | 20 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 20 | -0.6259 | -0.6675 | 128.7729 | 131.8764 | 0.594 | 0.2154 | 20 | 20 | 20 | 4 | 16 | 16 | 0 | 16 | 1.0582 | 16 |  | 0.762 | 0.0018 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 20 | -0.5073 | -0.7092 | 122.2058 | 135.1681 | 0.6101 | 0.2305 | 20 | 17 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8931 | 0.8314 | 26.4284 | 33.7567 | 0.4955 | 0.1201 | 20 | 0 | 1 | 1 |  |  |  |  |  |  | 0.9721 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.9996 | 0.9983 | 1.4648 | 3.3244 | 0.3809 | 0.0014 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2458 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.8931 | 0.8314 | 26.4288 | 33.7567 | 0.4955 | 0.1201 | 20 | 0 | 20 | 1 | 20 | 20 | 0 | 20 | 0.0387 | 20 |  | 0.9721 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 20 | 0.0516 | 0.0193 | 87.0441 | 88.8915 | 0.6885 | 0.3216 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9995 | 0.9889 | 1.7489 | 0.3795 | 0.000353 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1978 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9994 | 1.0018 | 1.9058 | 0.3807 | 0.0012 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1873 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9995 | 0.9715 | 1.7575 | 0.3797 | 0.00041 | 20 | 0 | 9 | 0 | 9 | 9 | 0 | 9 | 0.4629 | 15 |  | 0.1888 | 0.000191 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 20 | 0.9998 | 0.9996 | 0.973 | 1.6858 | 0.3795 | 0.000188 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 20 | -0.6384 | -0.6622 | 129.6831 | 131.4667 | 0.8183 | 0.4351 | 20 | 20 | 0 | 0 |  |  |  |  |  |  | 0.6033 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 20 | 0.9479 | 0.3705 | 8.9114 | 68.2541 | 0.3959 | 0.0166 | 20 | 0 | 2 | 2 |  |  |  |  |  |  | 0.0464 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 20 | -0.6384 | -0.6622 | 129.6831 | 131.4667 | 0.8183 | 0.4351 | 20 | 20 | 20 | 0 | 20 | 20 | 0 | 20 | 1.67e-05 | 20 |  | 0.6033 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 20 | -0.6663 | -0.6839 | 131.7924 | 133.1479 | 0.8357 | 0.4518 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8274 | 0.8089 | 34.1508 | 36.0111 | 0.5109 | 0.1344 | 19 | 0 | 0 | 0 |  |  |  |  |  |  | 0.9146 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.9917 | 0.9847 | 7.2171 | 10.0238 | 0.422 | 0.0405 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5155 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.8275 | 0.8089 | 34.1419 | 36.0111 | 0.5107 | 0.1341 | 20 | 0 | 4 | 0 | 4 | 4 | 0 | 4 | 0.1486 | 19 |  | 0.9346 | 0.0015 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 20 | 0.2153 | 0.0341 | 77.348 | 88.0447 | 0.8455 | 0.4787 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9559 | 0.9402 | 17.0021 | 19.921 | 0.451 | 0.0709 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.0862 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9856 | 0.977 | 9.586 | 12.3172 | 0.4222 | 0.0409 | 20 | 0 | 0 | 0 |  |  |  |  |  |  | 0.41 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9559 | 0.9402 | 17.0021 | 19.921 | 0.451 | 0.0709 | 20 | 0 | 20 | 0 | 20 | 20 | 0 | 20 | 4.83e-05 | 20 |  | 0.0862 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 20 | 0.9673 | 0.9535 | 14.6313 | 17.5359 | 0.4518 | 0.0681 | 20 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 20 | -0.6696 | -0.6877 | 132.0452 | 133.4478 | 1.4075 | 1.0157 | 20 | 20 | 0 | 0 |  |  |  |  |  |  | 0.5404 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 20 | 0.916 | 0.6283 | 20.6408 | 51.0743 | 0.4499 | 0.0714 | 20 | 0 | 3 | 3 |  |  |  |  |  |  | 0.1511 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 20 | -0.6696 | -0.6877 | 132.0452 | 133.4478 | 1.4075 | 1.0157 | 20 | 20 | 20 | 0 | 20 | 20 | 0 | 20 | 7.23e-06 | 20 |  | 0.5404 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 20 | -0.6888 | -0.7033 | 133.5391 | 134.6887 | 1.4368 | 1.0431 | 20 | 20 | 0 | 0 |  |  |  |  |  |  |  |  |  |


**paired_C_vs_A**

| cell | fit_group | beta_ratio | c_ratio | nll_A_minus_C_mean | nll_lo | nll_hi | nll_bca_lo | nll_bca_hi | nll_t_lo | nll_t_hi | cos_C_minus_A_mean | cos_lo | cos_hi | cos_bca_lo | cos_bca_hi | cos_t_lo | cos_t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | 1.68e-07 | -2.58e-08 | 5.27e-07 | -1.52e-08 | 8.67e-07 | -1.99e-07 | 5.35e-07 | 5.82e-06 | 3.49e-08 | 1.72e-05 | 9.61e-08 | 2.86e-05 | -6.07e-06 | 1.77e-05 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | 0.5 | 1 | 0.0034 | 0.0013 | 0.0056 | 0.0015 | 0.0058 | 0.0011 | 0.0058 | 0.0033 | 0.0023 | 0.0042 | 0.0023 | 0.0042 | 0.0022 | 0.0043 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | 0.5 | 2 | -7.6e-09 | -2.31e-08 | 1.61e-09 | -3.65e-08 | 5.55e-10 | -2.3e-08 | 7.79e-09 | 9.66e-09 | -3.3e-09 | 2.89e-08 | -1.32e-09 | 3.86e-08 | -8.81e-09 | 2.81e-08 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | 1 | 0.5 | 3.53e-08 | -1.46e-09 | 8.24e-08 | 4.63e-09 | 9.86e-08 | -1.13e-08 | 8.2e-08 | -2.71e-08 | -2.72e-07 | 2.27e-07 | -2.73e-07 | 2.25e-07 | -3.02e-07 | 2.48e-07 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | 1 | 1 | 0.0063 | 0.0033 | 0.0095 | 0.0036 | 0.0098 | 0.003 | 0.0097 | 0.000468 | 0.000192 | 0.000778 | 0.000218 | 0.000818 | 0.000138 | 0.000798 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | 1 | 2 | 9.33e-09 | -6.88e-11 | 2.62e-08 | 7.55e-10 | 4.1e-08 | -7.07e-09 | 2.57e-08 | 1.75e-08 | -2.28e-09 | 5.13e-08 | 2.21e-10 | 8.01e-08 | -1.48e-08 | 4.98e-08 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | 2 | 0.5 | -4.16e-08 | -1.23e-07 | 5.98e-10 | -2.03e-07 | -7.14e-10 | -1.25e-07 | 4.16e-08 | -1.42e-07 | -4.39e-07 | 1.83e-08 | -7.16e-07 | 6.49e-09 | -4.38e-07 | 1.54e-07 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | 2 | 1 | 0.0106 | 0.0056 | 0.0158 | 0.0059 | 0.0164 | 0.005 | 0.0162 | -0.0017 | -0.0028 | -0.00087 | -0.0032 | -0.00099 | -0.0028 | -0.000616 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | 2 | 2 | 1.24e-09 | -2.01e-09 | 4.57e-09 | -1.85e-09 | 4.77e-09 | -2.35e-09 | 4.83e-09 | 7.95e-09 | -4.5e-09 | 2.78e-08 | -2.58e-09 | 4.38e-08 | -1.16e-08 | 2.75e-08 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | 9.71e-08 | -6.79e-09 | 2.44e-07 | 3.81e-09 | 3.09e-07 | -4.7e-08 | 2.41e-07 | 4.2e-07 | -8.23e-08 | 1.2e-06 | -3.17e-09 | 1.76e-06 | -3.33e-07 | 1.17e-06 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | 0.5 | 1 | 0.0031 | 0.000937 | 0.0053 | 0.0011 | 0.0055 | 0.0007 | 0.0055 | 0.0028 | 0.0016 | 0.0039 | 0.0015 | 0.0038 | 0.0015 | 0.004 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | 0.5 | 2 | -3.07e-07 | -9.55e-07 | 2.64e-08 | -1.59e-06 | 1.84e-08 | -9.76e-07 | 3.61e-07 | -8.28e-05 | -0.000248 | 1.26e-08 | -0.000414 | 3.72e-09 | -0.000256 | 9.05e-05 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | 1 | 0.5 | -3.43e-08 | -1.21e-07 | 2.58e-08 | -1.71e-07 | 1.45e-08 | -1.19e-07 | 4.99e-08 | -2.26e-07 | -6.2e-07 | 4.89e-08 | -8.56e-07 | 4.8e-09 | -6.07e-07 | 1.55e-07 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | 1 | 1 | 0.0058 | 0.0029 | 0.0088 | 0.0031 | 0.0091 | 0.0025 | 0.009 | 0.000531 | 0.000212 | 0.000881 | 0.000247 | 0.000939 | 0.000151 | 0.00091 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | 1 | 2 | 7.39e-09 | -4.85e-10 | 2.03e-08 | 5.89e-10 | 3.02e-08 | -4.85e-09 | 1.96e-08 | 1.41e-09 | -1.91e-08 | 2.77e-08 | -1.5e-08 | 3.72e-08 | -2.39e-08 | 2.67e-08 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | 2 | 0.5 | -1.63e-08 | -4.63e-08 | 1.78e-09 | -6.34e-08 | 1.36e-10 | -4.37e-08 | 1.11e-08 | -5.37e-08 | -1.21e-07 | -4.03e-09 | -1.48e-07 | -1.34e-08 | -1.17e-07 | 9.94e-09 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | 2 | 1 | 0.0097 | 0.0048 | 0.0148 | 0.0052 | 0.0153 | 0.0042 | 0.0152 | -0.0018 | -0.0031 | -0.000841 | -0.0036 | -0.000991 | -0.0031 | -0.000531 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | 2 | 2 | 9.56e-09 | -1.13e-09 | 2.72e-08 | 3.27e-10 | 4.23e-08 | -7.5e-09 | 2.66e-08 | -1.33e-08 | -3.95e-08 | 4.53e-09 | -5.38e-08 | 1.69e-09 | -3.8e-08 | 1.15e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | 7.18e-06 | -5.55e-08 | 2.16e-05 | -2.69e-08 | 3.59e-05 | -7.86e-06 | 2.22e-05 | -2.13e-05 | -6.45e-05 | 3.57e-07 | -0.000107 | 2.46e-07 | -6.64e-05 | 2.37e-05 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | 0.5 | 1 | -0.0018 | -0.0027 | -0.0011 | -0.0028 | -0.0012 | -0.0027 | -0.000987 | 0.0014 | 0.000985 | 0.0019 | 0.001 | 0.002 | 0.000934 | 0.0019 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | 0.5 | 2 | -0.000465 | -0.0011 | -5.79e-05 | -0.0014 | -0.000137 | -0.0011 | 0.000125 | 0.0021 | 0.000449 | 0.0042 | 0.000577 | 0.0047 | 6.53e-05 | 0.0042 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | 1 | 0.5 | -1.09e-05 | -3.29e-05 | 1.46e-07 | -5.49e-05 | 1.03e-07 | -3.39e-05 | 1.21e-05 | -3.52e-06 | -1.07e-05 | 1.25e-07 | -1.78e-05 | 7.42e-08 | -1.1e-05 | 3.92e-06 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | 1 | 1 | -0.000137 | -0.00024 | -5.16e-05 | -0.00026 | -6.33e-05 | -0.00024 | -3.37e-05 | 8.06e-06 | 8.45e-07 | 1.62e-05 | 1.71e-06 | 1.78e-05 | -4.19e-07 | 1.65e-05 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | 1 | 2 | 6.48e-09 | -8.58e-10 | 1.54e-08 | 5.15e-10 | 1.86e-08 | -2.66e-09 | 1.56e-08 | -1.4e-08 | -4.17e-08 | 9.15e-09 | -4.93e-08 | 5.31e-09 | -4.22e-08 | 1.42e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | 2 | 0.5 | 0.000225 | -5.04e-05 | 0.000506 | -4.02e-05 | 0.000518 | -8e-05 | 0.000531 | 8.66e-05 | -3.11e-06 | 0.000211 | 1.18e-05 | 0.000278 | -3.44e-05 | 0.000208 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | 2 | 1 | -8.51e-10 | -3.49e-09 | 2.28e-09 | -3.18e-09 | 2.9e-09 | -3.97e-09 | 2.27e-09 | 1.39e-08 | -1.35e-09 | 4.23e-08 | -3.81e-10 | 6.86e-08 | -1.45e-08 | 4.22e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | 2 | 2 | -2.99e-09 | -1.04e-08 | 1.8e-09 | -1.6e-08 | 9.54e-10 | -1.01e-08 | 4.11e-09 | 3.15e-09 | -4.15e-09 | 1.33e-08 | -2.79e-09 | 1.92e-08 | -6.72e-09 | 1.3e-08 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | fit_group | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | nll | 1.68e-07 | 0.2138 |  |  |  |  |  |  | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | cos | 5.82e-06 | 0.229 |  |  |  |  |  |  | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | 0.001 | 0.2286 | 5.92e-06 | 0.003 | 1.56e-05 | 0.005 | -0.0011 | 0.0031 | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | 3.16e-05 | 0.2145 | -4.74e-06 | 9.93e-05 | -2.77e-06 | 0.000163 | -3.74e-05 | 0.000101 | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | 5e-08 | 0.2092 | -1.36e-08 | 1.62e-07 | -7.58e-09 | 2.62e-07 | -6.19e-08 | 1.62e-07 | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | nll | 0.0034 | 0.6876 |  |  |  |  |  |  | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | cos | 0.0033 | 1.5098 |  |  |  |  |  |  | 0.95 | 19 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.8408 | 1.4553 | 0.5967 | 1.0916 | 0.6021 | 1.0984 | 0.5704 | 1.1111 | 0.95 | 19 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | rel_nll_improvement_pct | 0.8878 | 0.6826 | 0.3339 | 1.4591 | 0.3649 | 1.4949 | 0.2791 | 1.4965 | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | excess_nll_A_minus_C | 0.0034 | 1.129 | 0.0021 | 0.0047 | 0.0022 | 0.0048 | 0.002 | 0.0048 | 0.95 | 17 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | nll | -7.6e-09 | -0.231 |  |  |  |  |  |  | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | cos | 9.66e-09 | 0.2449 |  |  |  |  |  |  | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | angle_A_minus_C_deg | 2.23e-06 | 0.2557 | -5.81e-07 | 6.52e-06 | -1.86e-07 | 8.86e-06 | -1.85e-06 | 6.31e-06 | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | rel_nll_improvement_pct | -1.84e-06 | -0.2305 | -5.59e-06 | 3.81e-07 | -8.88e-06 | 1.34e-07 | -5.58e-06 | 1.9e-06 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | excess_nll_A_minus_C | -6.46e-09 | -0.2807 | -1.76e-08 | 5.72e-10 | -2.51e-08 | -3.05e-10 | -1.72e-08 | 4.31e-09 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | nll | 3.53e-08 | 0.3546 |  |  |  |  |  |  | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | cos | -2.71e-08 | -0.0462 |  |  |  |  |  |  | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | angle_A_minus_C_deg | -6.8e-06 | -0.0931 | -3.83e-05 | 2.31e-05 | -4.2e-05 | 2.03e-05 | -4.1e-05 | 2.74e-05 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | rel_nll_improvement_pct | 7.52e-06 | 0.348 | -4.11e-07 | 1.77e-05 | 8.87e-07 | 2.15e-05 | -2.59e-06 | 1.76e-05 | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | excess_nll_A_minus_C | 3.69e-08 | 0.3948 | 1.93e-09 | 7.97e-08 | 7.38e-09 | 9.43e-08 | -6.83e-09 | 8.05e-08 | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | nll | 0.0063 | 0.8764 |  |  |  |  |  |  | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | cos | 0.000468 | 0.6644 |  |  |  |  |  |  | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | angle_A_minus_C_deg | 0.7468 | 0.7132 | 0.2944 | 1.1822 | 0.2794 | 1.1723 | 0.2567 | 1.2368 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | rel_nll_improvement_pct | 1.8625 | 0.8995 | 1.0041 | 2.7664 | 1.0618 | 2.841 | 0.8934 | 2.8316 | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | excess_nll_A_minus_C | 0.0064 | 1.952 | 0.005 | 0.0079 | 0.0051 | 0.008 | 0.0049 | 0.0079 | 0.95 | 20 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | nll | 9.33e-09 | 0.2663 |  |  |  |  |  |  | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | cos | 1.75e-08 | 0.2536 |  |  |  |  |  |  | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | angle_A_minus_C_deg | 1.21e-06 | 0.2586 | -1.24e-07 | 3.51e-06 | 3.86e-08 | 5.48e-06 | -9.82e-07 | 3.41e-06 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | rel_nll_improvement_pct | 1.73e-06 | 0.2469 | -4.19e-08 | 5.01e-06 | 6.42e-08 | 8.05e-06 | -1.55e-06 | 5e-06 | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | excess_nll_A_minus_C | 9.08e-09 | 0.2777 | 1.61e-10 | 2.49e-08 | 1.05e-09 | 3.86e-08 | -6.22e-09 | 2.44e-08 | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | nll | -4.16e-08 | -0.2338 |  |  |  |  |  |  | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | cos | -1.42e-07 | -0.2249 |  |  |  |  |  |  | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | angle_A_minus_C_deg | -1.49e-05 | -0.2248 | -4.61e-05 | 1.98e-06 | -7.54e-05 | 7.15e-07 | -4.6e-05 | 1.62e-05 | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | rel_nll_improvement_pct | -8.71e-06 | -0.2347 | -2.57e-05 | 1.34e-07 | -4.25e-05 | -1.62e-07 | -2.61e-05 | 8.66e-06 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | excess_nll_A_minus_C | -4.71e-08 | -0.232 | -1.4e-07 | 7.44e-10 | -2.32e-07 | -6.44e-10 | -1.42e-07 | 4.79e-08 | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | nll | 0.0106 | 0.8821 |  |  |  |  |  |  | 0.95 | 17 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | cos | -0.0017 | -0.736 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | angle_A_minus_C_deg | -0.3849 | -0.7769 | -0.6211 | -0.2055 | -0.7107 | -0.2313 | -0.6168 | -0.153 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | rel_nll_improvement_pct | 2.4222 | 0.8974 | 1.2826 | 3.5917 | 1.3535 | 3.6871 | 1.159 | 3.6853 | 0.95 | 17 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | excess_nll_A_minus_C | 0.0101 | 1.191 | 0.0065 | 0.0138 | 0.0067 | 0.014 | 0.0061 | 0.014 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | nll | 1.24e-09 | 0.1619 |  |  |  |  |  |  | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | cos | 7.95e-09 | 0.1906 |  |  |  |  |  |  | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | angle_A_minus_C_deg | 5.75e-07 | 0.1906 | -3.23e-07 | 2.01e-06 | -1.87e-07 | 3.17e-06 | -8.37e-07 | 1.99e-06 | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | rel_nll_improvement_pct | 1.23e-07 | 0.1674 | -1.83e-07 | 4.48e-07 | -1.64e-07 | 4.7e-07 | -2.2e-07 | 4.65e-07 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | excess_nll_A_minus_C | 2.79e-09 | 0.2988 | -1e-09 | 6.93e-09 | -6.24e-10 | 7.52e-09 | -1.58e-09 | 7.16e-09 | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | nll | 9.71e-08 | 0.3154 |  |  |  |  |  |  | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | cos | 4.2e-07 | 0.2609 |  |  |  |  |  |  | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | 6.68e-05 | 0.2642 | -1.38e-05 | 0.00019 | -5.38e-07 | 0.000269 | -5.15e-05 | 0.000185 | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | 1.79e-05 | 0.3114 | -1.29e-06 | 4.56e-05 | 1.02e-06 | 5.86e-05 | -9.02e-06 | 4.49e-05 | 0.95 | 10 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | 8.74e-08 | 0.2972 | -9.42e-09 | 2.27e-07 | -5.46e-09 | 2.86e-07 | -5.02e-08 | 2.25e-07 | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | nll | 0.0031 | 0.6053 |  |  |  |  |  |  | 0.95 | 14 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | cos | 0.0028 | 1.0272 |  |  |  |  |  |  | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.7215 | 1.0049 | 0.4121 | 1.0223 | 0.4036 | 1.0143 | 0.3855 | 1.0575 | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | rel_nll_improvement_pct | 0.7941 | 0.5884 | 0.2201 | 1.3858 | 0.2682 | 1.4296 | 0.1625 | 1.4257 | 0.95 | 14 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | excess_nll_A_minus_C | 0.0031 | 0.7466 | 0.0014 | 0.0049 | 0.0016 | 0.0052 | 0.0011 | 0.005 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | nll | -3.07e-07 | -0.2151 |  |  |  |  |  |  | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | cos | -8.28e-05 | -0.2237 |  |  |  |  |  |  | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | angle_A_minus_C_deg | -0.0163 | -0.2237 | -0.0488 | 2.3e-06 | -0.0814 | 6.73e-07 | -0.0503 | 0.0178 | 0.95 | 11 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | rel_nll_improvement_pct | -6.93e-05 | -0.2157 | -0.000215 | 5.53e-06 | -0.000358 | 3.82e-06 | -0.00022 | 8.11e-05 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | excess_nll_A_minus_C | -1.04e-05 | -0.2234 | -3.14e-05 | 2.53e-08 | -5.23e-05 | 1.76e-08 | -3.23e-05 | 1.14e-05 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | nll | -3.43e-08 | -0.1908 |  |  |  |  |  |  | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | cos | -2.26e-07 | -0.2781 |  |  |  |  |  |  | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | angle_A_minus_C_deg | -2.65e-05 | -0.2804 | -7.1e-05 | 6.67e-06 | -9.31e-05 | 1.58e-06 | -7.07e-05 | 1.77e-05 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | rel_nll_improvement_pct | -7.24e-06 | -0.1935 | -2.52e-05 | 5.33e-06 | -3.57e-05 | 2.91e-06 | -2.47e-05 | 1.03e-05 | 0.95 | 8 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | excess_nll_A_minus_C | -2.43e-08 | -0.1603 | -9.62e-08 | 3.17e-08 | -1.28e-07 | 2e-08 | -9.54e-08 | 4.67e-08 | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | nll | 0.0058 | 0.8293 |  |  |  |  |  |  | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | cos | 0.000531 | 0.6545 |  |  |  |  |  |  | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | angle_A_minus_C_deg | 0.7441 | 0.6547 | 0.2521 | 1.2142 | 0.2443 | 1.2069 | 0.2122 | 1.2761 | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | rel_nll_improvement_pct | 1.7142 | 0.8581 | 0.8718 | 2.5838 | 0.9294 | 2.6371 | 0.7792 | 2.6492 | 0.95 | 16 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | excess_nll_A_minus_C | 0.0059 | 1.7444 | 0.0045 | 0.0074 | 0.0046 | 0.0076 | 0.0043 | 0.0074 | 0.95 | 20 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | nll | 7.39e-09 | 0.2826 |  |  |  |  |  |  | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | cos | 1.41e-09 | 0.026 |  |  |  |  |  |  | 0.95 | 6 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | angle_A_minus_C_deg | 1.32e-07 | 0.0352 | -1.28e-06 | 1.96e-06 | -9.9e-07 | 2.66e-06 | -1.62e-06 | 1.89e-06 | 0.95 | 6 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | rel_nll_improvement_pct | 1.06e-06 | 0.2991 | -4.54e-08 | 2.84e-06 | 9.82e-08 | 4.08e-06 | -6e-07 | 2.73e-06 | 0.95 | 13 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | excess_nll_A_minus_C | 6.91e-09 | 0.2928 | -1e-10 | 1.86e-08 | 8.55e-10 | 2.77e-08 | -4.13e-09 | 1.79e-08 | 0.95 | 12 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | nll | -1.63e-08 | -0.2782 |  |  |  |  |  |  | 0.95 | 6 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | cos | -5.37e-08 | -0.3949 |  |  |  |  |  |  | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | angle_A_minus_C_deg | -5.78e-06 | -0.3925 | -1.3e-05 | -4.1e-07 | -1.62e-05 | -1.43e-06 | -1.27e-05 | 1.11e-06 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | rel_nll_improvement_pct | -3.26e-06 | -0.2846 | -9.1e-06 | 4.56e-07 | -1.18e-05 | 1.22e-07 | -8.63e-06 | 2.1e-06 | 0.95 | 6 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | excess_nll_A_minus_C | -1.37e-08 | -0.265 | -3.92e-08 | 7.46e-10 | -5.96e-08 | -6.43e-10 | -3.8e-08 | 1.05e-08 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | nll | 0.0097 | 0.8228 |  |  |  |  |  |  | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | cos | -0.0018 | -0.6605 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | angle_A_minus_C_deg | -0.4076 | -0.6836 | -0.6881 | -0.1955 | -0.7892 | -0.2282 | -0.6866 | -0.1285 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | rel_nll_improvement_pct | 2.255 | 0.846 | 1.1291 | 3.412 | 1.2133 | 3.5037 | 1.0075 | 3.5025 | 0.95 | 15 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | excess_nll_A_minus_C | 0.0094 | 1.1844 | 0.0061 | 0.013 | 0.0064 | 0.0135 | 0.0057 | 0.0132 | 0.95 | 18 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | nll | 9.56e-09 | 0.2622 |  |  |  |  |  |  | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | cos | -1.33e-08 | -0.251 |  |  |  |  |  |  | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | angle_A_minus_C_deg | -8.01e-07 | -0.246 | -2.41e-06 | 3.4e-07 | -3.16e-06 | 1.54e-07 | -2.32e-06 | 7.23e-07 | 0.95 | 9 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | rel_nll_improvement_pct | 1.05e-06 | 0.2383 | -1.61e-07 | 3.15e-06 | -3.14e-08 | 5.08e-06 | -1.01e-06 | 3.1e-06 | 0.95 | 7 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | excess_nll_A_minus_C | 9.87e-09 | 0.2424 | -1.69e-09 | 2.95e-08 | -2.93e-10 | 4.68e-08 | -9.19e-09 | 2.89e-08 | 0.95 | 7 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | nll | 7.18e-06 | 0.2234 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | cos | -2.13e-05 | -0.2219 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | -0.0043 | -0.2221 | -0.0131 | 6.51e-05 | -0.0218 | 4.38e-05 | -0.0135 | 0.0048 | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | 0.0013 | 0.2233 | -1.02e-05 | 0.0038 | -4.97e-06 | 0.0064 | -0.0014 | 0.004 | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | 9.94e-06 | 0.2228 | -1.22e-07 | 3e-05 | -6.82e-08 | 4.99e-05 | -1.09e-05 | 3.08e-05 | 0.95 | 11 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | nll | -0.0018 | -1.0088 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | cos | 0.0014 | 1.331 |  |  |  |  |  |  | 0.95 | 19 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.3286 | 1.2947 | 0.2223 | 0.4387 | 0.2302 | 0.4509 | 0.2098 | 0.4473 | 0.95 | 19 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | rel_nll_improvement_pct | -0.4343 | -0.9989 | -0.6304 | -0.2563 | -0.6572 | -0.2742 | -0.6377 | -0.2308 | 0.95 | 3 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | excess_nll_A_minus_C | -0.0016 | -0.9469 | -0.0023 | -0.000893 | -0.0024 | -0.000951 | -0.0023 | -0.00079 | 0.95 | 4 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | nll | -0.000465 | -0.3688 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | cos | 0.0021 | 0.4829 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | angle_A_minus_C_deg | 0.156 | 0.4813 | 0.0314 | 0.312 | 0.0433 | 0.3463 | 0.0043 | 0.3077 | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | rel_nll_improvement_pct | -0.0809 | -0.3753 | -0.1873 | -0.0087 | -0.2378 | -0.0195 | -0.1818 | 0.02 | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | excess_nll_A_minus_C | -0.000442 | -0.4058 | -0.000965 | -6.42e-05 | -0.0012 | -0.000119 | -0.000951 | 6.77e-05 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | nll | -1.09e-05 | -0.2221 |  |  |  |  |  |  | 0.95 | 16 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | cos | -3.52e-06 | -0.2214 |  |  |  |  |  |  | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | angle_A_minus_C_deg | -0.000372 | -0.2213 | -0.0011 | 1.31e-05 | -0.0019 | 7.85e-06 | -0.0012 | 0.000415 | 0.95 | 10 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | rel_nll_improvement_pct | -0.0022 | -0.2221 | -0.0067 | 2.93e-05 | -0.0111 | 2.06e-05 | -0.0068 | 0.0024 | 0.95 | 16 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | excess_nll_A_minus_C | -9.96e-06 | -0.2219 | -3.01e-05 | 1.47e-07 | -5.01e-05 | 1.05e-07 | -3.1e-05 | 1.1e-05 | 0.95 | 15 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | nll | -0.000137 | -0.6207 |  |  |  |  |  |  | 0.95 | 7 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | cos | 8.06e-06 | 0.4449 |  |  |  |  |  |  | 0.95 | 11 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | angle_A_minus_C_deg | 0.0174 | 0.2148 | -0.0206 | 0.0497 | -0.0276 | 0.0451 | -0.0206 | 0.0554 | 0.95 | 11 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | rel_nll_improvement_pct | -0.0349 | -0.6511 | -0.0595 | -0.0139 | -0.064 | -0.0164 | -0.0601 | -0.0098 | 0.95 | 7 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | excess_nll_A_minus_C | -5.74e-05 | -0.52 | -0.00011 | -1.57e-05 | -0.000125 | -2.19e-05 | -0.000109 | -5.74e-06 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | nll | 6.48e-09 | 0.3319 |  |  |  |  |  |  | 0.95 | 15 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | cos | -1.4e-08 | -0.2321 |  |  |  |  |  |  | 0.95 | 7 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | angle_A_minus_C_deg | -1.05e-06 | -0.2323 | -3.13e-06 | 6.83e-07 | -3.68e-06 | 3.97e-07 | -3.16e-06 | 1.06e-06 | 0.95 | 7 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | rel_nll_improvement_pct | 6.02e-07 | 0.2976 | -2.16e-07 | 1.49e-06 | -1.04e-07 | 1.65e-06 | -3.45e-07 | 1.55e-06 | 0.95 | 15 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | excess_nll_A_minus_C | 5.59e-09 | 0.3165 | -1.77e-09 | 1.32e-08 | -1.36e-09 | 1.38e-08 | -2.68e-09 | 1.39e-08 | 0.95 | 13 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | nll | 0.000225 | 0.3454 |  |  |  |  |  |  | 0.95 | 13 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | cos | 8.66e-05 | 0.3351 |  |  |  |  |  |  | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | angle_A_minus_C_deg | 0.0089 | 0.3377 | -0.000296 | 0.0217 | 0.0012 | 0.0283 | -0.0034 | 0.0213 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | rel_nll_improvement_pct | 0.0448 | 0.3534 | -0.0091 | 0.0993 | -0.0072 | 0.1009 | -0.0145 | 0.1041 | 0.95 | 13 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | excess_nll_A_minus_C | 0.000333 | 0.9078 | 0.000185 | 0.000493 | 0.000198 | 0.00051 | 0.000161 | 0.000504 | 0.95 | 17 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | nll | -8.51e-10 | -0.1277 |  |  |  |  |  |  | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | cos | 1.39e-08 | 0.229 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | angle_A_minus_C_deg | 2.5e-06 | 0.231 | -2.51e-07 | 7.59e-06 | -5.47e-08 | 1.23e-05 | -2.57e-06 | 7.57e-06 | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | rel_nll_improvement_pct | -2.26e-07 | -0.1493 | -8.45e-07 | 4.66e-07 | -7.86e-07 | 5.65e-07 | -9.33e-07 | 4.82e-07 | 0.95 | 8 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | excess_nll_A_minus_C | 1.03e-09 | 0.0735 | -3.59e-09 | 8.12e-09 | -2.81e-09 | 1.24e-08 | -5.55e-09 | 7.62e-09 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | nll | -2.99e-09 | -0.197 |  |  |  |  |  |  | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | cos | 3.15e-09 | 0.1494 |  |  |  |  |  |  | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | angle_A_minus_C_deg | 2.34e-07 | 0.1473 | -3.2e-07 | 9.96e-07 | -2.18e-07 | 1.43e-06 | -5.1e-07 | 9.79e-07 | 0.95 | 9 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | rel_nll_improvement_pct | -1.59e-07 | -0.1811 | -5.85e-07 | 1.17e-07 | -9.16e-07 | 6.89e-08 | -5.68e-07 | 2.51e-07 | 0.95 | 12 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | excess_nll_A_minus_C | -2.58e-09 | -0.1878 | -9.29e-09 | 1.84e-09 | -1.44e-08 | 1.02e-09 | -9.01e-09 | 3.85e-09 | 0.95 | 11 |


## [exploratory] Secondary metrics per cell and estimator


**table**

| cell | estimator | n | n_converged | nll_mean | nll_sd | nll_n_nonfinite | cosine_mean | cosine_sd | cosine_n_nonfinite | angle_deg_mean | angle_deg_sd | angle_deg_n_nonfinite | excess_nll_mean | excess_nll_sd | excess_nll_n_nonfinite | brier_mean | brier_sd | brier_n_nonfinite | ranking_accuracy_mean | ranking_accuracy_sd | ranking_accuracy_n_nonfinite | regret_mean | regret_sd | regret_n_nonfinite | regret_recovery_mean | regret_recovery_sd | regret_recovery_n_nonfinite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | A | 20 | 20 | 0.3314 | 0.0284 | 0 | 0.9991 | 0.001 | 0 | 2.1935 | 1.1633 | 0 | 0.0082 | 0.0045 | 0 | 0.0997 | 0.0107 | 0 | 0.9887 | 0.0069 | 0 | 0.00015 | 0.000297 | 0 | 0.000149 | 0.000365 | 0 |
| betabern-s2-m00.2-Binf-P0 | B | 20 | 20 | 0.3279 | 0.0278 | 0 | 0.9996 | 0.000349 | 0 | 1.3435 | 0.74 | 0 | 0.0045 | 0.0021 | 0 | 0.0982 | 0.0101 | 0 | 0.993 | 0.0038 | 0 | 5.62e-05 | 0.000106 | 0 | 6.79e-05 | 0.000148 | 0 |
| betabern-s2-m00.2-Binf-P0 | C | 20 | 20 | 0.3242 | 0.0262 | 0 | 0.9997 | 0.000271 | 0 | 1.1325 | 0.6414 | 0 | 0.0011 | 0.000772 | 0 | 0.0968 | 0.0095 | 0 | 0.9939 | 0.0036 | 0 | 4.84e-05 | 0.000121 | 0 | 4.82e-05 | 0.000161 | 0 |
| betabern-s2-m00.2-Binf-P0 | D | 20 | 20 | 0.3232 | 0.0259 | 0 | 0.9998 | 0.000216 | 0 | 1.1069 | 0.5366 | 0 | 0.000186 | 0.000154 | 0 | 0.0965 | 0.0095 | 0 | 0.994 | 0.0035 | 0 | 4.86e-05 | 0.000112 | 0 | 4.77e-05 | 0.000147 | 0 |
| betabern-s2-m00.2-Binf-P1 | A | 20 | 20 | 0.3293 | 0.0282 | 0 | 0.999 | 0.0011 | 0 | 2.2272 | 1.2675 | 0 | 0.0076 | 0.0046 | 0 | 0.0989 | 0.0105 | 0 | 0.9885 | 0.007 | 0 | 0.000226 | 0.00043 | 0 | 0.000244 | 0.000524 | 0 |
| betabern-s2-m00.2-Binf-P1 | B | 20 | 20 | 0.326 | 0.0281 | 0 | 0.9996 | 0.000332 | 0 | 1.3767 | 0.7145 | 0 | 0.0043 | 0.002 | 0 | 0.0975 | 0.0102 | 0 | 0.9923 | 0.0036 | 0 | 6.47e-05 | 0.000112 | 0 | 7.89e-05 | 0.000155 | 0 |
| betabern-s2-m00.2-Binf-P1 | C | 20 | 20 | 0.3224 | 0.0264 | 0 | 0.9998 | 0.000236 | 0 | 1.0512 | 0.6375 | 0 | 0.0011 | 0.000639 | 0 | 0.0961 | 0.0096 | 0 | 0.9948 | 0.0036 | 0 | 5.25e-05 | 0.000107 | 0 | 6.25e-05 | 0.000148 | 0 |
| betabern-s2-m00.2-Binf-P1 | D | 20 | 20 | 0.3213 | 0.0261 | 0 | 0.9998 | 0.000168 | 0 | 1.0599 | 0.4982 | 0 | 0.000207 | 0.000154 | 0 | 0.0958 | 0.0095 | 0 | 0.9945 | 0.0029 | 0 | 4.96e-05 | 0.000106 | 0 | 6e-05 | 0.000147 | 0 |
| betabern-s2-m00.5-Binf-P0 | A | 20 | 20 | 0.3298 | 0.0286 | 0 | 0.9993 | 0.000798 | 0 | 1.8217 | 1.1289 | 0 | 0.0073 | 0.0034 | 0 | 0.0991 | 0.0108 | 0 | 0.9912 | 0.0059 | 0 | 0.000146 | 0.000297 | 0 | 0.000144 | 0.000365 | 0 |
| betabern-s2-m00.5-Binf-P0 | B | 20 | 19 | 0.3271 | 0.0282 | 0 | 0.9997 | 0.000281 | 0 | 1.3481 | 0.652 | 0 | 0.0042 | 0.0017 | 0 | 0.0979 | 0.0103 | 0 | 0.9926 | 0.0034 | 0 | 4.05e-05 | 0.000102 | 0 | 4.56e-05 | 0.000141 | 0 |
| betabern-s2-m00.5-Binf-P0 | C | 20 | 20 | 0.3234 | 0.0266 | 0 | 0.9998 | 0.000217 | 0 | 1.0749 | 0.5613 | 0 | 0.000938 | 0.000418 | 0 | 0.0965 | 0.0097 | 0 | 0.9939 | 0.0033 | 0 | 4.73e-05 | 0.000118 | 0 | 5.44e-05 | 0.000163 | 0 |
| betabern-s2-m00.5-Binf-P0 | D | 20 | 20 | 0.3228 | 0.0266 | 0 | 0.9998 | 0.000182 | 0 | 1.0003 | 0.4877 | 0 | 0.000167 | 0.000154 | 0 | 0.0963 | 0.0098 | 0 | 0.9946 | 0.0033 | 0 | 3.5e-05 | 0.000102 | 0 | 3.93e-05 | 0.000141 | 0 |
| betabern-s2-m00.5-Binf-P1 | A | 20 | 20 | 0.3273 | 0.0281 | 0 | 0.9992 | 0.000919 | 0 | 1.9304 | 1.2975 | 0 | 0.0068 | 0.0037 | 0 | 0.0981 | 0.0105 | 0 | 0.9905 | 0.0065 | 0 | 0.000234 | 0.00041 | 0 | 0.000262 | 0.000505 | 0 |
| betabern-s2-m00.5-Binf-P1 | B | 20 | 20 | 0.3249 | 0.0284 | 0 | 0.9996 | 0.000303 | 0 | 1.4812 | 0.6115 | 0 | 0.0041 | 0.0018 | 0 | 0.097 | 0.0102 | 0 | 0.9923 | 0.003 | 0 | 7.64e-05 | 0.000125 | 0 | 8.82e-05 | 0.000173 | 0 |
| betabern-s2-m00.5-Binf-P1 | C | 20 | 20 | 0.3216 | 0.0267 | 0 | 0.9997 | 0.000255 | 0 | 1.1863 | 0.6757 | 0 | 0.000954 | 0.000462 | 0 | 0.0958 | 0.0097 | 0 | 0.9939 | 0.0033 | 0 | 7.22e-05 | 0.000126 | 0 | 9.23e-05 | 0.000172 | 0 |
| betabern-s2-m00.5-Binf-P1 | D | 20 | 20 | 0.3207 | 0.0267 | 0 | 0.9998 | 0.000248 | 0 | 1.116 | 0.6075 | 0 | 0.00021 | 0.000166 | 0 | 0.0955 | 0.0097 | 0 | 0.9942 | 0.0029 | 0 | 5.9e-05 | 0.000126 | 0 | 7.25e-05 | 0.000172 | 0 |
| betabern-s2-m00.8-Binf-P0 | A | 20 | 20 | 0.3283 | 0.0286 | 0 | 0.9995 | 0.00043 | 0 | 1.6333 | 0.824 | 0 | 0.0067 | 0.0034 | 0 | 0.0986 | 0.0107 | 0 | 0.9913 | 0.0055 | 0 | 8.8e-05 | 0.000128 | 0 | 6.04e-05 | 0.000119 | 0 |
| betabern-s2-m00.8-Binf-P0 | B | 20 | 20 | 0.3261 | 0.0284 | 0 | 0.9997 | 0.000303 | 0 | 1.2755 | 0.656 | 0 | 0.004 | 0.0017 | 0 | 0.0975 | 0.0103 | 0 | 0.9928 | 0.0033 | 0 | 6.9e-05 | 0.000126 | 0 | 7.77e-05 | 0.000173 | 0 |
| betabern-s2-m00.8-Binf-P0 | C | 20 | 20 | 0.3227 | 0.027 | 0 | 0.9998 | 0.000213 | 0 | 1.0339 | 0.514 | 0 | 0.000849 | 0.00045 | 0 | 0.0963 | 0.0098 | 0 | 0.9946 | 0.0031 | 0 | 4.76e-05 | 0.000121 | 0 | 6.05e-05 | 0.000167 | 0 |
| betabern-s2-m00.8-Binf-P0 | D | 20 | 20 | 0.3223 | 0.0271 | 0 | 0.9998 | 0.000223 | 0 | 1.0146 | 0.5462 | 0 | 0.000207 | 0.000214 | 0 | 0.0961 | 0.0099 | 0 | 0.994 | 0.0035 | 0 | 5.52e-05 | 0.000108 | 0 | 6.49e-05 | 0.00015 | 0 |
| betabern-s2-m00.8-Binf-P1 | A | 20 | 20 | 0.3259 | 0.0284 | 0 | 0.9994 | 0.000484 | 0 | 1.6878 | 0.9253 | 0 | 0.0062 | 0.0033 | 0 | 0.0976 | 0.0106 | 0 | 0.9916 | 0.005 | 0 | 9.24e-05 | 0.000138 | 0 | 6.97e-05 | 0.000125 | 0 |
| betabern-s2-m00.8-Binf-P1 | B | 20 | 20 | 0.3238 | 0.0288 | 0 | 0.9996 | 0.000344 | 0 | 1.4017 | 0.6277 | 0 | 0.0038 | 0.0016 | 0 | 0.0967 | 0.0104 | 0 | 0.9929 | 0.0032 | 0 | 6.98e-05 | 0.00011 | 0 | 7.82e-05 | 0.000153 | 0 |
| betabern-s2-m00.8-Binf-P1 | C | 20 | 19 | 0.3206 | 0.0271 | 0 | 0.9998 | 0.000213 | 0 | 1.1189 | 0.5612 | 0 | 0.000866 | 0.000405 | 0 | 0.0955 | 0.0098 | 0 | 0.9943 | 0.0033 | 0 | 6.26e-05 | 0.000114 | 0 | 6.68e-05 | 0.000152 | 0 |
| betabern-s2-m00.8-Binf-P1 | D | 20 | 20 | 0.32 | 0.0274 | 0 | 0.9998 | 0.000197 | 0 | 0.9976 | 0.5546 | 0 | 0.000224 | 0.000192 | 0 | 0.0953 | 0.01 | 0 | 0.9946 | 0.0034 | 0 | 6.39e-05 | 0.000114 | 0 | 6.82e-05 | 0.000152 | 0 |
| betabern-s20-m00.2-Binf-P0 | A | 20 | 20 | 0.3413 | 0.0309 | 0 | 0.9989 | 0.0012 | 0 | 2.2431 | 1.4156 | 0 | 0.0096 | 0.0044 | 0 | 0.1033 | 0.0116 | 0 | 0.9878 | 0.0101 | 0 | 0.000313 | 0.000561 | 0 | 0.000352 | 0.000707 | 0 |
| betabern-s20-m00.2-Binf-P0 | B | 20 | 20 | 0.3369 | 0.0309 | 0 | 0.9996 | 0.00039 | 0 | 1.4288 | 0.7784 | 0 | 0.0049 | 0.0021 | 0 | 0.1016 | 0.0112 | 0 | 0.9916 | 0.0068 | 0 | 4.88e-05 | 7.52e-05 | 0 | 5.55e-05 | 9.71e-05 | 0 |
| betabern-s20-m00.2-Binf-P0 | C | 20 | 20 | 0.3327 | 0.029 | 0 | 0.9998 | 0.000251 | 0 | 1.0184 | 0.5624 | 0 | 0.000853 | 0.000301 | 0 | 0.1 | 0.0106 | 0 | 0.9946 | 0.004 | 0 | 1.81e-05 | 3.12e-05 | 0 | 1.96e-05 | 4.01e-05 | 0 |
| betabern-s20-m00.2-Binf-P0 | D | 20 | 20 | 0.3318 | 0.0287 | 0 | 0.9998 | 0.000239 | 0 | 0.9529 | 0.573 | 0 | 0.000157 | 0.000121 | 0 | 0.0997 | 0.0105 | 0 | 0.994 | 0.0037 | 0 | 2.4e-05 | 4.49e-05 | 0 | 2.68e-05 | 4.62e-05 | 0 |
| betabern-s20-m00.2-Binf-P1 | A | 20 | 20 | 0.3393 | 0.0298 | 0 | 0.9989 | 0.0015 | 0 | 2.3047 | 1.4666 | 0 | 0.0092 | 0.0043 | 0 | 0.1025 | 0.0112 | 0 | 0.9873 | 0.0099 | 0 | 0.000268 | 0.000521 | 0 | 0.000288 | 0.000651 | 0 |
| betabern-s20-m00.2-Binf-P1 | B | 20 | 20 | 0.3352 | 0.0299 | 0 | 0.9996 | 0.000566 | 0 | 1.4757 | 0.9037 | 0 | 0.0047 | 0.0019 | 0 | 0.1009 | 0.0108 | 0 | 0.9921 | 0.0061 | 0 | 0.000116 | 0.000324 | 0 | 0.000136 | 0.000374 | 0 |
| betabern-s20-m00.2-Binf-P1 | C | 20 | 19 | 0.3315 | 0.0279 | 0 | 0.9998 | 0.000262 | 0 | 1.0178 | 0.6168 | 0 | 0.00092 | 0.000351 | 0 | 0.0995 | 0.0101 | 0 | 0.9945 | 0.0042 | 0 | 3.14e-05 | 4.86e-05 | 0 | 3.64e-05 | 6.26e-05 | 0 |
| betabern-s20-m00.2-Binf-P1 | D | 20 | 20 | 0.3305 | 0.0276 | 0 | 0.9998 | 0.00023 | 0 | 0.959 | 0.5822 | 0 | 0.000184 | 0.000134 | 0 | 0.0992 | 0.0101 | 0 | 0.9949 | 0.0042 | 0 | 3.63e-05 | 8.64e-05 | 0 | 4.25e-05 | 0.000113 | 0 |
| betabern-s20-m00.5-Binf-P0 | A | 20 | 20 | 0.3297 | 0.0289 | 0 | 0.9995 | 0.00041 | 0 | 1.5524 | 0.7736 | 0 | 0.0054 | 0.0024 | 0 | 0.099 | 0.0108 | 0 | 0.992 | 0.0045 | 0 | 7.22e-05 | 0.000123 | 0 | 5.03e-05 | 0.000116 | 0 |
| betabern-s20-m00.5-Binf-P0 | B | 20 | 20 | 0.3283 | 0.0292 | 0 | 0.9997 | 0.000282 | 0 | 1.1985 | 0.6012 | 0 | 0.0034 | 0.0014 | 0 | 0.0983 | 0.0106 | 0 | 0.9934 | 0.0035 | 0 | 5.11e-05 | 0.000106 | 0 | 5.48e-05 | 0.000147 | 0 |
| betabern-s20-m00.5-Binf-P0 | C | 20 | 20 | 0.3252 | 0.0279 | 0 | 0.9998 | 0.000247 | 0 | 1.0318 | 0.5666 | 0 | 0.00051 | 0.000278 | 0 | 0.0972 | 0.0102 | 0 | 0.9942 | 0.0037 | 0 | 5.09e-05 | 0.000121 | 0 | 4.77e-05 | 0.000161 | 0 |
| betabern-s20-m00.5-Binf-P0 | D | 20 | 20 | 0.325 | 0.0278 | 0 | 0.9998 | 0.000226 | 0 | 1.0054 | 0.5269 | 0 | 0.000171 | 0.000156 | 0 | 0.0971 | 0.0101 | 0 | 0.9945 | 0.0033 | 0 | 4.78e-05 | 0.000121 | 0 | 4.32e-05 | 0.000161 | 0 |
| betabern-s20-m00.5-Binf-P1 | A | 20 | 20 | 0.3282 | 0.0274 | 0 | 0.9995 | 0.000422 | 0 | 1.6393 | 0.7899 | 0 | 0.0051 | 0.0024 | 0 | 0.0984 | 0.0102 | 0 | 0.9915 | 0.0042 | 0 | 8.08e-05 | 0.000128 | 0 | 5.15e-05 | 0.000116 | 0 |
| betabern-s20-m00.5-Binf-P1 | B | 20 | 20 | 0.3268 | 0.0281 | 0 | 0.9997 | 0.000345 | 0 | 1.2818 | 0.7442 | 0 | 0.0033 | 0.0012 | 0 | 0.0977 | 0.0102 | 0 | 0.9934 | 0.0037 | 0 | 6.85e-05 | 0.000125 | 0 | 7.85e-05 | 0.000173 | 0 |
| betabern-s20-m00.5-Binf-P1 | C | 20 | 20 | 0.3242 | 0.0266 | 0 | 0.9997 | 0.000274 | 0 | 1.1096 | 0.6581 | 0 | 0.00055 | 0.000208 | 0 | 0.0968 | 0.0097 | 0 | 0.9946 | 0.0035 | 0 | 8.32e-05 | 0.000134 | 0 | 9.36e-05 | 0.000183 | 0 |
| betabern-s20-m00.5-Binf-P1 | D | 20 | 20 | 0.3237 | 0.0265 | 0 | 0.9998 | 0.000251 | 0 | 1.1052 | 0.6078 | 0 | 0.000203 | 0.000153 | 0 | 0.0966 | 0.0097 | 0 | 0.9943 | 0.0033 | 0 | 6.35e-05 | 0.00013 | 0 | 6.61e-05 | 0.000173 | 0 |
| betabern-s20-m00.8-Binf-P0 | A | 20 | 20 | 0.3194 | 0.0284 | 0 | 0.9997 | 0.00026 | 0 | 1.2848 | 0.6528 | 0 | 0.0034 | 0.0016 | 0 | 0.0952 | 0.0106 | 0 | 0.9929 | 0.0036 | 0 | 6.81e-05 | 0.000122 | 0 | 6.04e-05 | 0.000148 | 0 |
| betabern-s20-m00.8-Binf-P0 | B | 20 | 20 | 0.319 | 0.0285 | 0 | 0.9997 | 0.000332 | 0 | 1.2555 | 0.7173 | 0 | 0.0027 | 0.0012 | 0 | 0.0948 | 0.0104 | 0 | 0.9931 | 0.0042 | 0 | 5.32e-05 | 0.000103 | 0 | 5.72e-05 | 0.000144 | 0 |
| betabern-s20-m00.8-Binf-P0 | C | 20 | 19 | 0.317 | 0.0277 | 0 | 0.9998 | 0.000223 | 0 | 1.0854 | 0.5497 | 0 | 0.000966 | 0.000452 | 0 | 0.0941 | 0.0101 | 0 | 0.9945 | 0.0037 | 0 | 4.61e-05 | 0.000102 | 0 | 5.4e-05 | 0.000143 | 0 |
| betabern-s20-m00.8-Binf-P0 | D | 20 | 20 | 0.3164 | 0.0276 | 0 | 0.9998 | 0.000152 | 0 | 1.0146 | 0.44 | 0 | 0.000188 | 0.000155 | 0 | 0.0939 | 0.0101 | 0 | 0.9949 | 0.0034 | 0 | 3.64e-05 | 0.000101 | 0 | 4.06e-05 | 0.00014 | 0 |
| betabern-s20-m00.8-Binf-P1 | A | 20 | 20 | 0.3174 | 0.0282 | 0 | 0.9997 | 0.000258 | 0 | 1.207 | 0.6388 | 0 | 0.0031 | 0.0014 | 0 | 0.0944 | 0.0104 | 0 | 0.9938 | 0.0038 | 0 | 6.71e-05 | 0.000119 | 0 | 5.91e-05 | 0.000142 | 0 |
| betabern-s20-m00.8-Binf-P1 | B | 20 | 20 | 0.3171 | 0.0287 | 0 | 0.9996 | 0.000424 | 0 | 1.3469 | 0.7891 | 0 | 0.0026 | 0.001 | 0 | 0.0941 | 0.0104 | 0 | 0.9927 | 0.0046 | 0 | 7.48e-05 | 0.000119 | 0 | 9.61e-05 | 0.000162 | 0 |
| betabern-s20-m00.8-Binf-P1 | C | 20 | 20 | 0.3154 | 0.0276 | 0 | 0.9998 | 0.000256 | 0 | 1.0799 | 0.6318 | 0 | 0.000913 | 0.000413 | 0 | 0.0935 | 0.01 | 0 | 0.9944 | 0.0039 | 0 | 7.35e-05 | 0.00012 | 0 | 8.25e-05 | 0.000164 | 0 |
| betabern-s20-m00.8-Binf-P1 | D | 20 | 20 | 0.3148 | 0.0276 | 0 | 0.9998 | 0.000157 | 0 | 1.0246 | 0.482 | 0 | 0.000176 | 9.74e-05 | 0 | 0.0933 | 0.01 | 0 | 0.9949 | 0.0031 | 0 | 7.13e-05 | 0.00012 | 0 | 7.31e-05 | 0.000164 | 0 |
| lapse-s2-m00.5-Binf-P0 | A | 20 | 20 | 0.3372 | 0.0331 | 0 | 0.9987 | 0.0016 | 0 | 2.5247 | 1.5183 | 0 | 0.0119 | 0.0053 | 0 | 0.1002 | 0.0117 | 0 | 0.987 | 0.0092 | 0 | 0.000322 | 0.000522 | 0 | 0.000384 | 0.000657 | 0 |
| lapse-s2-m00.5-Binf-P0 | B | 20 | 20 | 0.3345 | 0.0323 | 0 | 0.9994 | 0.000845 | 0 | 1.5718 | 1.1597 | 0 | 0.0086 | 0.0037 | 0 | 0.0992 | 0.0112 | 0 | 0.9907 | 0.0075 | 0 | 9.36e-05 | 0.000137 | 0 | 0.0001 | 0.000177 | 0 |
| lapse-s2-m00.5-Binf-P0 | C | 20 | 20 | 0.3318 | 0.0311 | 0 | 0.9996 | 0.000312 | 0 | 1.4065 | 0.6492 | 0 | 0.0064 | 0.0032 | 0 | 0.098 | 0.0107 | 0 | 0.992 | 0.0049 | 0 | 8.83e-05 | 0.000135 | 0 | 8.56e-05 | 0.00017 | 0 |
| lapse-s2-m00.5-Binf-P0 | D | 20 | 20 | 0.3322 | 0.0309 | 0 | 0.9996 | 0.000497 | 0 | 1.4003 | 0.8902 | 0 | 0.007 | 0.0035 | 0 | 0.0982 | 0.0107 | 0 | 0.9918 | 0.0067 | 0 | 0.000123 | 0.000196 | 0 | 0.000131 | 0.00025 | 0 |
| lapse-s2-m00.5-Binf-P1 | A | 20 | 20 | 0.3339 | 0.0322 | 0 | 0.9985 | 0.0019 | 0 | 2.6683 | 1.6729 | 0 | 0.0116 | 0.0057 | 0 | 0.099 | 0.0113 | 0 | 0.9866 | 0.0088 | 0 | 0.000348 | 0.000517 | 0 | 0.000416 | 0.000654 | 0 |
| lapse-s2-m00.5-Binf-P1 | B | 20 | 20 | 0.3312 | 0.0314 | 0 | 0.9992 | 0.000993 | 0 | 1.9053 | 1.1829 | 0 | 0.0085 | 0.0038 | 0 | 0.098 | 0.0109 | 0 | 0.9888 | 0.0079 | 0 | 0.000123 | 0.000142 | 0 | 0.000135 | 0.000189 | 0 |
| lapse-s2-m00.5-Binf-P1 | C | 20 | 20 | 0.3291 | 0.0303 | 0 | 0.9995 | 0.000402 | 0 | 1.5673 | 0.7981 | 0 | 0.0063 | 0.0034 | 0 | 0.097 | 0.0104 | 0 | 0.9914 | 0.0054 | 0 | 0.000125 | 0.000154 | 0 | 0.00011 | 0.000193 | 0 |
| lapse-s2-m00.5-Binf-P1 | D | 20 | 20 | 0.3294 | 0.03 | 0 | 0.9996 | 0.000419 | 0 | 1.4587 | 0.7694 | 0 | 0.0069 | 0.0035 | 0 | 0.0972 | 0.0103 | 0 | 0.9921 | 0.0059 | 0 | 0.000116 | 0.000151 | 0 | 0.000125 | 0.000201 | 0 |
| recency-a0-b00.2-B3-P0 | A | 20 | 20 | 0.3795 | 0.0273 | 0 | 0.9997 | 0.000292 | 0 | 1.261 | 0.6312 | 0 | 0.000443 | 0.000406 | 0 | 0.1178 | 0.0104 | 0 | 0.9937 | 0.0043 | 0 | 6e-05 | 0.000165 | 0 | 5.96e-05 | 0.000202 | 0 |
| recency-a0-b00.2-B3-P0 | B | 20 | 20 | 0.3807 | 0.0282 | 0 | 0.9992 | 0.0015 | 0 | 1.8019 | 1.467 | 0 | 0.0019 | 0.0014 | 0 | 0.1182 | 0.0106 | 0 | 0.9904 | 0.007 | 0 | 0.000119 | 0.0003 | 0 | 0.000131 | 0.000362 | 0 |
| recency-a0-b00.2-B3-P0 | C | 20 | 20 | 0.3796 | 0.0274 | 0 | 0.9997 | 0.0003 | 0 | 1.2693 | 0.6448 | 0 | 0.000471 | 0.000401 | 0 | 0.1179 | 0.0104 | 0 | 0.9937 | 0.0043 | 0 | 5.98e-05 | 0.000164 | 0 | 5.94e-05 | 0.000201 | 0 |
| recency-a0-b00.2-B3-P0 | D | 20 | 20 | 0.3793 | 0.0269 | 0 | 0.9997 | 0.000292 | 0 | 1.2415 | 0.6355 | 0 | 0.000251 | 0.000223 | 0 | 0.1177 | 0.0102 | 0 | 0.9938 | 0.0044 | 0 | 7e-05 | 0.000179 | 0 | 5.96e-05 | 0.000202 | 0 |
| recency-a0-b00.2-B3-P1 | A | 20 | 20 | 0.3796 | 0.0276 | 0 | 0.9997 | 0.000466 | 0 | 1.2128 | 0.837 | 0 | 0.000461 | 0.000576 | 0 | 0.1179 | 0.0105 | 0 | 0.9939 | 0.0047 | 0 | 8.83e-05 | 0.000186 | 0 | 9.8e-05 | 0.000222 | 0 |
| recency-a0-b00.2-B3-P1 | B | 20 | 20 | 0.3809 | 0.0284 | 0 | 0.9993 | 0.0013 | 0 | 1.7512 | 1.3824 | 0 | 0.0019 | 0.0012 | 0 | 0.1183 | 0.0107 | 0 | 0.9912 | 0.0064 | 0 | 0.000111 | 0.0003 | 0 | 0.00012 | 0.000362 | 0 |
| recency-a0-b00.2-B3-P1 | C | 20 | 20 | 0.3798 | 0.0277 | 0 | 0.9997 | 0.000479 | 0 | 1.2382 | 0.8326 | 0 | 0.000539 | 0.000592 | 0 | 0.1179 | 0.0105 | 0 | 0.9937 | 0.0046 | 0 | 8.83e-05 | 0.000186 | 0 | 9.8e-05 | 0.000222 | 0 |
| recency-a0-b00.2-B3-P1 | D | 20 | 20 | 0.3794 | 0.027 | 0 | 0.9997 | 0.000456 | 0 | 1.2479 | 0.812 | 0 | 0.000278 | 0.000302 | 0 | 0.1178 | 0.0103 | 0 | 0.9938 | 0.0044 | 0 | 9.63e-05 | 0.000185 | 0 | 9.81e-05 | 0.000222 | 0 |
| recency-a0-b00.2-B6-P0 | A | 20 | 20 | 0.3795 | 0.0274 | 0 | 0.9998 | 0.00021 | 0 | 0.9799 | 0.6171 | 0 | 0.000357 | 0.000242 | 0 | 0.1178 | 0.0104 | 0 | 0.9946 | 0.0042 | 0 | 3.12e-05 | 6.41e-05 | 0 | 3.92e-05 | 7.99e-05 | 0 |
| recency-a0-b00.2-B6-P0 | B | 20 | 20 | 0.3806 | 0.0279 | 0 | 0.9996 | 0.000359 | 0 | 1.3809 | 0.7404 | 0 | 0.0013 | 0.000517 | 0 | 0.1182 | 0.0106 | 0 | 0.9923 | 0.0051 | 0 | 6.27e-05 | 0.000163 | 0 | 7.77e-05 | 0.0002 | 0 |
| recency-a0-b00.2-B6-P0 | C | 20 | 20 | 0.3796 | 0.0274 | 0 | 0.9998 | 0.000211 | 0 | 0.9914 | 0.6163 | 0 | 0.000395 | 0.000256 | 0 | 0.1179 | 0.0105 | 0 | 0.9946 | 0.0042 | 0 | 3.12e-05 | 6.41e-05 | 0 | 3.92e-05 | 7.99e-05 | 0 |
| recency-a0-b00.2-B6-P0 | D | 20 | 20 | 0.3794 | 0.0271 | 0 | 0.9998 | 0.000203 | 0 | 0.9588 | 0.605 | 0 | 0.000175 | 0.000143 | 0 | 0.1178 | 0.0103 | 0 | 0.9948 | 0.0041 | 0 | 2.3e-05 | 4.94e-05 | 0 | 2.92e-05 | 6.34e-05 | 0 |
| recency-a0-b00.2-B6-P1 | A | 20 | 20 | 0.3796 | 0.0275 | 0 | 0.9997 | 0.000298 | 0 | 1.1155 | 0.7205 | 0 | 0.000387 | 0.000314 | 0 | 0.1179 | 0.0105 | 0 | 0.9942 | 0.0043 | 0 | 5.49e-05 | 0.00016 | 0 | 6.3e-05 | 0.000199 | 0 |
| recency-a0-b00.2-B6-P1 | B | 20 | 20 | 0.3807 | 0.0279 | 0 | 0.9995 | 0.000596 | 0 | 1.4236 | 0.9903 | 0 | 0.0014 | 0.000623 | 0 | 0.1182 | 0.0106 | 0 | 0.992 | 0.0056 | 0 | 6.05e-05 | 0.000165 | 0 | 7.28e-05 | 0.000206 | 0 |
| recency-a0-b00.2-B6-P1 | C | 20 | 19 | 0.3798 | 0.0276 | 0 | 0.9997 | 0.000302 | 0 | 1.1382 | 0.7095 | 0 | 0.000448 | 0.000388 | 0 | 0.1179 | 0.0105 | 0 | 0.994 | 0.0041 | 0 | 5.71e-05 | 0.00016 | 0 | 6.61e-05 | 0.000199 | 0 |
| recency-a0-b00.2-B6-P1 | D | 20 | 20 | 0.3795 | 0.0271 | 0 | 0.9997 | 0.000286 | 0 | 1.1254 | 0.6902 | 0 | 0.000208 | 0.000199 | 0 | 0.1178 | 0.0103 | 0 | 0.9941 | 0.0043 | 0 | 5.4e-05 | 0.00016 | 0 | 6.18e-05 | 0.000199 | 0 |
| recency-a0-b00.2-Binf-P0 | A | 20 | 20 | 0.3795 | 0.0275 | 0 | 0.9998 | 0.000109 | 0 | 0.9889 | 0.3934 | 0 | 0.000353 | 0.00032 | 0 | 0.1179 | 0.0105 | 0 | 0.995 | 0.003 | 0 | 3.06e-05 | 6.06e-05 | 0 | 3.48e-05 | 7.57e-05 | 0 |
| recency-a0-b00.2-Binf-P0 | B | 20 | 20 | 0.3807 | 0.028 | 0 | 0.9998 | 0.000156 | 0 | 1.0018 | 0.4268 | 0 | 0.0012 | 0.000455 | 0 | 0.1182 | 0.0106 | 0 | 0.9945 | 0.0035 | 0 | 2.09e-05 | 4.84e-05 | 0 | 2.13e-05 | 5.74e-05 | 0 |
| recency-a0-b00.2-Binf-P0 | C | 20 | 20 | 0.3797 | 0.0276 | 0 | 0.9998 | 0.000108 | 0 | 0.9715 | 0.3675 | 0 | 0.00041 | 0.000364 | 0 | 0.1179 | 0.0105 | 0 | 0.9952 | 0.0031 | 0 | 2.13e-05 | 4.84e-05 | 0 | 2.25e-05 | 5.76e-05 | 0 |
| recency-a0-b00.2-Binf-P0 | D | 20 | 20 | 0.3795 | 0.0271 | 0 | 0.9998 | 0.000104 | 0 | 0.973 | 0.378 | 0 | 0.000188 | 0.000129 | 0 | 0.1178 | 0.0103 | 0 | 0.995 | 0.0029 | 0 | 4.21e-05 | 9.35e-05 | 0 | 5.03e-05 | 0.000121 | 0 |
| recency-a0-b00.2-Binf-P1 | A | 20 | 20 | 0.3796 | 0.0275 | 0 | 0.9998 | 0.000136 | 0 | 1.0239 | 0.4498 | 0 | 0.000367 | 0.000324 | 0 | 0.1179 | 0.0105 | 0 | 0.9945 | 0.0035 | 0 | 5.27e-05 | 9.54e-05 | 0 | 6.21e-05 | 0.000121 | 0 |
| recency-a0-b00.2-Binf-P1 | B | 20 | 20 | 0.3808 | 0.0282 | 0 | 0.9998 | 0.000219 | 0 | 1.0593 | 0.5578 | 0 | 0.0013 | 0.000523 | 0 | 0.1182 | 0.0107 | 0 | 0.9937 | 0.0038 | 0 | 2.23e-05 | 4.59e-05 | 0 | 2.37e-05 | 5.59e-05 | 0 |
| recency-a0-b00.2-Binf-P1 | C | 20 | 20 | 0.3798 | 0.0277 | 0 | 0.9998 | 0.000131 | 0 | 1.0053 | 0.4256 | 0 | 0.000456 | 0.000414 | 0 | 0.1179 | 0.0106 | 0 | 0.9947 | 0.0033 | 0 | 3.79e-05 | 5.94e-05 | 0 | 4.33e-05 | 7.8e-05 | 0 |
| recency-a0-b00.2-Binf-P1 | D | 20 | 20 | 0.3795 | 0.0271 | 0 | 0.9998 | 0.000135 | 0 | 1.0095 | 0.4494 | 0 | 0.000196 | 0.00013 | 0 | 0.1178 | 0.0103 | 0 | 0.9944 | 0.0035 | 0 | 5.27e-05 | 9.54e-05 | 0 | 6.21e-05 | 0.000121 | 0 |
| recency-a0-b00.8-B3-P0 | A | 20 | 19 | 0.2673 | 0.0248 | 0 | 0.9995 | 0.000618 | 0 | 1.4715 | 1.0277 | 0 | 0.000305 | 0.000195 | 0 | 0.0759 | 0.0086 | 0 | 0.9912 | 0.0085 | 0 | 7.79e-05 | 0.000121 | 0 | 7.99e-05 | 0.000126 | 0 |
| recency-a0-b00.8-B3-P0 | B | 20 | 20 | 0.269 | 0.0255 | 0 | 0.9992 | 0.000889 | 0 | 1.9189 | 1.1449 | 0 | 0.0016 | 0.000809 | 0 | 0.0763 | 0.0087 | 0 | 0.9887 | 0.0089 | 0 | 0.000163 | 0.000349 | 0 | 0.000176 | 0.000431 | 0 |
| recency-a0-b00.8-B3-P0 | C | 20 | 20 | 0.2675 | 0.0247 | 0 | 0.9995 | 0.000605 | 0 | 1.4631 | 1.0179 | 0 | 0.000385 | 0.00031 | 0 | 0.0759 | 0.0086 | 0 | 0.9912 | 0.0086 | 0 | 7.79e-05 | 0.000121 | 0 | 7.99e-05 | 0.000126 | 0 |
| recency-a0-b00.8-B3-P0 | D | 20 | 20 | 0.2672 | 0.0249 | 0 | 0.9995 | 0.000637 | 0 | 1.4784 | 1.0696 | 0 | 0.000247 | 0.000172 | 0 | 0.0758 | 0.0086 | 0 | 0.9909 | 0.0088 | 0 | 6.96e-05 | 0.00012 | 0 | 6.84e-05 | 0.000122 | 0 |
| recency-a0-b00.8-B3-P1 | A | 20 | 19 | 0.2674 | 0.025 | 0 | 0.9995 | 0.000611 | 0 | 1.4344 | 1.0114 | 0 | 0.00032 | 0.000321 | 0 | 0.0759 | 0.0086 | 0 | 0.9914 | 0.0086 | 0 | 6.03e-05 | 9.28e-05 | 0 | 7.06e-05 | 0.000126 | 0 |
| recency-a0-b00.8-B3-P1 | B | 20 | 20 | 0.2692 | 0.0257 | 0 | 0.9993 | 0.000697 | 0 | 1.8617 | 1.0353 | 0 | 0.0017 | 0.000877 | 0 | 0.0763 | 0.0087 | 0 | 0.9888 | 0.0085 | 0 | 8.16e-05 | 0.000108 | 0 | 8.81e-05 | 0.000147 | 0 |
| recency-a0-b00.8-B3-P1 | C | 20 | 20 | 0.2675 | 0.0249 | 0 | 0.9995 | 0.000746 | 0 | 1.4818 | 1.1212 | 0 | 0.000397 | 0.000377 | 0 | 0.0759 | 0.0086 | 0 | 0.9911 | 0.009 | 0 | 0.000117 | 0.000294 | 0 | 0.000139 | 0.000344 | 0 |
| recency-a0-b00.8-B3-P1 | D | 20 | 20 | 0.2672 | 0.0251 | 0 | 0.9995 | 0.000604 | 0 | 1.4137 | 1.0065 | 0 | 0.000233 | 0.000289 | 0 | 0.0758 | 0.0086 | 0 | 0.9914 | 0.0087 | 0 | 5.2e-05 | 8.12e-05 | 0 | 5.88e-05 | 0.000107 | 0 |
| recency-a0-b00.8-B6-P0 | A | 20 | 20 | 0.2671 | 0.0249 | 0 | 0.9996 | 0.000506 | 0 | 1.3223 | 0.9395 | 0 | 0.000238 | 0.000195 | 0 | 0.0758 | 0.0086 | 0 | 0.9927 | 0.0071 | 0 | 5.46e-05 | 0.000112 | 0 | 6.31e-05 | 0.000157 | 0 |
| recency-a0-b00.8-B6-P0 | B | 20 | 20 | 0.2686 | 0.0255 | 0 | 0.9994 | 0.000956 | 0 | 1.6368 | 1.2175 | 0 | 0.0012 | 0.000609 | 0 | 0.0762 | 0.0086 | 0 | 0.9902 | 0.009 | 0 | 0.000152 | 0.000352 | 0 | 0.000184 | 0.000446 | 0 |
| recency-a0-b00.8-B6-P0 | C | 20 | 20 | 0.2672 | 0.0248 | 0 | 0.9996 | 0.000503 | 0 | 1.355 | 0.9408 | 0 | 0.000303 | 0.000261 | 0 | 0.0759 | 0.0086 | 0 | 0.9926 | 0.0071 | 0 | 5.46e-05 | 0.000112 | 0 | 6.31e-05 | 0.000157 | 0 |
| recency-a0-b00.8-B6-P0 | D | 20 | 20 | 0.267 | 0.025 | 0 | 0.9996 | 0.000465 | 0 | 1.3114 | 0.9045 | 0 | 0.000195 | 0.000153 | 0 | 0.0758 | 0.0086 | 0 | 0.9927 | 0.0068 | 0 | 4.68e-05 | 0.000104 | 0 | 5.38e-05 | 0.000145 | 0 |
| recency-a0-b00.8-B6-P1 | A | 20 | 20 | 0.2672 | 0.0249 | 0 | 0.9996 | 0.00063 | 0 | 1.3334 | 0.9395 | 0 | 0.000265 | 0.000255 | 0 | 0.0758 | 0.0086 | 0 | 0.9921 | 0.0082 | 0 | 6.69e-05 | 0.000112 | 0 | 7.99e-05 | 0.000158 | 0 |
| recency-a0-b00.8-B6-P1 | B | 20 | 20 | 0.2687 | 0.0256 | 0 | 0.9995 | 0.000808 | 0 | 1.5184 | 1.1334 | 0 | 0.0013 | 0.000711 | 0 | 0.0762 | 0.0087 | 0 | 0.9909 | 0.0085 | 0 | 8.86e-05 | 0.000135 | 0 | 0.000105 | 0.000189 | 0 |
| recency-a0-b00.8-B6-P1 | C | 20 | 20 | 0.2673 | 0.0248 | 0 | 0.9996 | 0.000632 | 0 | 1.3338 | 0.9516 | 0 | 0.000333 | 0.000273 | 0 | 0.0759 | 0.0086 | 0 | 0.9923 | 0.0082 | 0 | 6.54e-05 | 0.000112 | 0 | 7.78e-05 | 0.000158 | 0 |
| recency-a0-b00.8-B6-P1 | D | 20 | 20 | 0.267 | 0.025 | 0 | 0.9996 | 0.000623 | 0 | 1.2973 | 0.9427 | 0 | 0.000188 | 0.000179 | 0 | 0.0758 | 0.0086 | 0 | 0.9924 | 0.0082 | 0 | 5.58e-05 | 0.000111 | 0 | 6.53e-05 | 0.000157 | 0 |
| recency-a0-b00.8-Binf-P0 | A | 20 | 20 | 0.2672 | 0.025 | 0 | 0.9997 | 0.000477 | 0 | 1.1172 | 0.8353 | 0 | 0.000227 | 0.000195 | 0 | 0.0758 | 0.0086 | 0 | 0.9935 | 0.0071 | 0 | 0.000134 | 0.000353 | 0 | 0.00015 | 0.000445 | 0 |
| recency-a0-b00.8-Binf-P0 | B | 20 | 20 | 0.2685 | 0.0253 | 0 | 0.9995 | 0.000853 | 0 | 1.3682 | 1.1951 | 0 | 0.0011 | 0.000566 | 0 | 0.0762 | 0.0086 | 0 | 0.9923 | 0.0084 | 0 | 0.000147 | 0.000352 | 0 | 0.000167 | 0.000445 | 0 |
| recency-a0-b00.8-Binf-P0 | C | 20 | 20 | 0.2673 | 0.0249 | 0 | 0.9997 | 0.000476 | 0 | 1.1332 | 0.8279 | 0 | 0.000291 | 0.000237 | 0 | 0.0759 | 0.0086 | 0 | 0.9935 | 0.0071 | 0 | 0.000132 | 0.000354 | 0 | 0.000147 | 0.000446 | 0 |
| recency-a0-b00.8-Binf-P0 | D | 20 | 20 | 0.2671 | 0.0251 | 0 | 0.9997 | 0.000423 | 0 | 1.0686 | 0.7964 | 0 | 0.000173 | 0.000144 | 0 | 0.0758 | 0.0086 | 0 | 0.9937 | 0.0061 | 0 | 6.75e-05 | 0.00012 | 0 | 6.72e-05 | 0.000163 | 0 |
| recency-a0-b00.8-Binf-P1 | A | 20 | 20 | 0.2672 | 0.0249 | 0 | 0.9997 | 0.000329 | 0 | 1.1248 | 0.7192 | 0 | 0.00025 | 0.000243 | 0 | 0.0758 | 0.0086 | 0 | 0.9936 | 0.006 | 0 | 5.81e-05 | 0.000115 | 0 | 6.8e-05 | 0.000161 | 0 |
| recency-a0-b00.8-Binf-P1 | B | 20 | 20 | 0.2686 | 0.0254 | 0 | 0.9996 | 0.000613 | 0 | 1.3778 | 1.0267 | 0 | 0.0012 | 0.000622 | 0 | 0.0762 | 0.0086 | 0 | 0.9921 | 0.008 | 0 | 0.000146 | 0.00035 | 0 | 0.000174 | 0.000442 | 0 |
| recency-a0-b00.8-Binf-P1 | C | 20 | 20 | 0.2674 | 0.0249 | 0 | 0.9997 | 0.000324 | 0 | 1.1364 | 0.7093 | 0 | 0.000319 | 0.00024 | 0 | 0.0759 | 0.0086 | 0 | 0.9937 | 0.006 | 0 | 5.81e-05 | 0.000115 | 0 | 6.8e-05 | 0.000161 | 0 |
| recency-a0-b00.8-Binf-P1 | D | 20 | 20 | 0.2671 | 0.0251 | 0 | 0.9998 | 0.000322 | 0 | 1.0606 | 0.715 | 0 | 0.00016 | 0.000137 | 0 | 0.0758 | 0.0086 | 0 | 0.994 | 0.006 | 0 | 4.99e-05 | 0.000107 | 0 | 5.63e-05 | 0.000148 | 0 |
| recency-a0.05-b00.2-B3-P0 | A | 20 | 20 | 0.3434 | 0.0305 | 0 | 0.9975 | 0.0021 | 0 | 3.601 | 1.8188 | 0 | 0.0302 | 0.0105 | 0 | 0.1044 | 0.0114 | 0 | 0.9821 | 0.0109 | 0 | 0.000489 | 0.000508 | 0 | 0.000588 | 0.000661 | 0 |
| recency-a0.05-b00.2-B3-P0 | B | 20 | 20 | 0.3254 | 0.0298 | 0 | 0.9992 | 0.000921 | 0 | 2.0012 | 1.1926 | 0 | 0.0128 | 0.0043 | 0 | 0.0974 | 0.0103 | 0 | 0.9889 | 0.0078 | 0 | 0.000186 | 0.000342 | 0 | 0.000202 | 0.000421 | 0 |
| recency-a0.05-b00.2-B3-P0 | C | 20 | 20 | 0.3138 | 0.0281 | 0 | 0.9997 | 0.000486 | 0 | 1.2137 | 0.8814 | 0 | 0.000476 | 0.000398 | 0 | 0.0934 | 0.0099 | 0 | 0.9921 | 0.0077 | 0 | 8.95e-05 | 0.000137 | 0 | 9.74e-05 | 0.000179 | 0 |
| recency-a0.05-b00.2-B3-P0 | D | 20 | 20 | 0.3134 | 0.0278 | 0 | 0.9997 | 0.000492 | 0 | 1.2386 | 0.8697 | 0 | 0.000229 | 0.00022 | 0 | 0.0932 | 0.0098 | 0 | 0.9918 | 0.0078 | 0 | 8.95e-05 | 0.000137 | 0 | 9.74e-05 | 0.000179 | 0 |
| recency-a0.05-b00.2-B3-P1 | A | 20 | 19 | 0.3401 | 0.0292 | 0 | 0.9981 | 0.0017 | 0 | 3.131 | 1.5957 | 0 | 0.0269 | 0.0093 | 0 | 0.1029 | 0.0108 | 0 | 0.9842 | 0.0096 | 0 | 0.000403 | 0.000447 | 0 | 0.000475 | 0.000562 | 0 |
| recency-a0.05-b00.2-B3-P1 | B | 20 | 20 | 0.3241 | 0.0291 | 0 | 0.9992 | 0.000641 | 0 | 2.085 | 0.8274 | 0 | 0.0114 | 0.0038 | 0 | 0.0967 | 0.0099 | 0 | 0.9887 | 0.0065 | 0 | 0.000222 | 0.000358 | 0 | 0.00024 | 0.000432 | 0 |
| recency-a0.05-b00.2-B3-P1 | C | 20 | 20 | 0.3134 | 0.0273 | 0 | 0.9997 | 0.000555 | 0 | 1.2154 | 0.8876 | 0 | 0.000455 | 0.000407 | 0 | 0.093 | 0.0095 | 0 | 0.9924 | 0.0065 | 0 | 9.39e-05 | 0.000144 | 0 | 0.00011 | 0.000199 | 0 |
| recency-a0.05-b00.2-B3-P1 | D | 20 | 20 | 0.3132 | 0.0271 | 0 | 0.9997 | 0.00054 | 0 | 1.2215 | 0.8749 | 0 | 0.000218 | 0.00021 | 0 | 0.093 | 0.0094 | 0 | 0.9923 | 0.0066 | 0 | 9.39e-05 | 0.000145 | 0 | 0.000114 | 0.000199 | 0 |
| recency-a0.05-b00.2-B6-P0 | A | 20 | 20 | 0.3211 | 0.0305 | 0 | 0.9977 | 0.0019 | 0 | 3.5797 | 1.4632 | 0 | 0.0206 | 0.0082 | 0 | 0.096 | 0.0111 | 0 | 0.9819 | 0.0104 | 0 | 0.00052 | 0.000645 | 0 | 0.000593 | 0.00079 | 0 |
| recency-a0.05-b00.2-B6-P0 | B | 20 | 20 | 0.3099 | 0.0295 | 0 | 0.9995 | 0.000412 | 0 | 1.5799 | 0.7861 | 0 | 0.0092 | 0.0033 | 0 | 0.0915 | 0.0101 | 0 | 0.9909 | 0.0065 | 0 | 6.94e-05 | 0.000137 | 0 | 7.48e-05 | 0.000169 | 0 |
| recency-a0.05-b00.2-B6-P0 | C | 20 | 19 | 0.3003 | 0.0279 | 0 | 0.9997 | 0.000295 | 0 | 1.1788 | 0.615 | 0 | 0.000313 | 0.000153 | 0 | 0.0883 | 0.0098 | 0 | 0.9935 | 0.0048 | 0 | 5.28e-05 | 0.000119 | 0 | 5.82e-05 | 0.000164 | 0 |
| recency-a0.05-b00.2-B6-P0 | D | 20 | 20 | 0.3002 | 0.028 | 0 | 0.9997 | 0.000299 | 0 | 1.174 | 0.6386 | 0 | 0.000174 | 0.000148 | 0 | 0.0882 | 0.0098 | 0 | 0.9934 | 0.0049 | 0 | 7.17e-05 | 0.000138 | 0 | 8.3e-05 | 0.000191 | 0 |
| recency-a0.05-b00.2-B6-P1 | A | 20 | 20 | 0.3193 | 0.029 | 0 | 0.9979 | 0.0019 | 0 | 3.4404 | 1.4804 | 0 | 0.019 | 0.008 | 0 | 0.0953 | 0.0106 | 0 | 0.982 | 0.0097 | 0 | 0.000571 | 0.000629 | 0 | 0.000678 | 0.00081 | 0 |
| recency-a0.05-b00.2-B6-P1 | B | 20 | 20 | 0.3089 | 0.029 | 0 | 0.9995 | 0.000438 | 0 | 1.6176 | 0.8104 | 0 | 0.0086 | 0.0031 | 0 | 0.091 | 0.0099 | 0 | 0.9906 | 0.0061 | 0 | 8.12e-05 | 0.000129 | 0 | 8.7e-05 | 0.000161 | 0 |
| recency-a0.05-b00.2-B6-P1 | C | 20 | 20 | 0.2999 | 0.027 | 0 | 0.9997 | 0.000328 | 0 | 1.1833 | 0.688 | 0 | 0.000363 | 0.000215 | 0 | 0.088 | 0.0094 | 0 | 0.9936 | 0.0046 | 0 | 6.72e-05 | 0.000139 | 0 | 7.96e-05 | 0.000191 | 0 |
| recency-a0.05-b00.2-B6-P1 | D | 20 | 20 | 0.2997 | 0.0269 | 0 | 0.9997 | 0.000313 | 0 | 1.1793 | 0.6723 | 0 | 0.000171 | 0.000134 | 0 | 0.088 | 0.0094 | 0 | 0.9937 | 0.0046 | 0 | 6.38e-05 | 0.000127 | 0 | 7.5e-05 | 0.000175 | 0 |
| recency-a0.05-b00.2-Binf-P0 | A | 20 | 19 | 0.3195 | 0.0294 | 0 | 0.9978 | 0.0017 | 0 | 3.5725 | 1.3905 | 0 | 0.0204 | 0.0082 | 0 | 0.0955 | 0.0108 | 0 | 0.982 | 0.0101 | 0 | 0.000491 | 0.000645 | 0 | 0.000558 | 0.000791 | 0 |
| recency-a0.05-b00.2-Binf-P0 | B | 20 | 20 | 0.3087 | 0.0284 | 0 | 0.9996 | 0.000294 | 0 | 1.5054 | 0.5827 | 0 | 0.009 | 0.0032 | 0 | 0.0911 | 0.0097 | 0 | 0.9922 | 0.0048 | 0 | 6.82e-05 | 0.000114 | 0 | 8.28e-05 | 0.000157 | 0 |
| recency-a0.05-b00.2-Binf-P0 | C | 20 | 20 | 0.2994 | 0.027 | 0 | 0.9998 | 0.000139 | 0 | 1.0002 | 0.4361 | 0 | 0.000293 | 0.000173 | 0 | 0.0879 | 0.0095 | 0 | 0.9947 | 0.0035 | 0 | 3.49e-05 | 0.000116 | 0 | 3.73e-05 | 0.000161 | 0 |
| recency-a0.05-b00.2-Binf-P0 | D | 20 | 20 | 0.2992 | 0.0271 | 0 | 0.9998 | 0.000171 | 0 | 0.9746 | 0.4815 | 0 | 0.000145 | 0.000129 | 0 | 0.0879 | 0.0095 | 0 | 0.9948 | 0.0037 | 0 | 4.83e-05 | 0.000127 | 0 | 5.89e-05 | 0.000173 | 0 |
| recency-a0.05-b00.2-Binf-P1 | A | 20 | 20 | 0.3186 | 0.0285 | 0 | 0.9979 | 0.0019 | 0 | 3.388 | 1.5557 | 0 | 0.0186 | 0.0081 | 0 | 0.095 | 0.0104 | 0 | 0.9828 | 0.0102 | 0 | 0.000467 | 0.000647 | 0 | 0.000564 | 0.000844 | 0 |
| recency-a0.05-b00.2-Binf-P1 | B | 20 | 20 | 0.3086 | 0.0283 | 0 | 0.9996 | 0.000358 | 0 | 1.499 | 0.7141 | 0 | 0.0084 | 0.0031 | 0 | 0.0909 | 0.0096 | 0 | 0.992 | 0.0046 | 0 | 7.45e-05 | 0.000137 | 0 | 9.17e-05 | 0.000189 | 0 |
| recency-a0.05-b00.2-Binf-P1 | C | 20 | 20 | 0.2997 | 0.0266 | 0 | 0.9998 | 0.000196 | 0 | 1.0353 | 0.5394 | 0 | 0.00033 | 0.000218 | 0 | 0.088 | 0.0093 | 0 | 0.9947 | 0.0037 | 0 | 5.17e-05 | 0.000127 | 0 | 5.91e-05 | 0.000173 | 0 |
| recency-a0.05-b00.2-Binf-P1 | D | 20 | 20 | 0.2994 | 0.0267 | 0 | 0.9998 | 0.00025 | 0 | 1.0226 | 0.5991 | 0 | 0.000161 | 0.000148 | 0 | 0.0879 | 0.0093 | 0 | 0.9949 | 0.0038 | 0 | 4.93e-05 | 0.000127 | 0 | 6.03e-05 | 0.000173 | 0 |
| recency-a0.05-b00.8-B3-P0 | A | 20 | 20 | 0.3234 | 0.0303 | 0 | 0.9991 | 0.000766 | 0 | 2.2957 | 0.9939 | 0 | 0.0191 | 0.0068 | 0 | 0.0968 | 0.0112 | 0 | 0.989 | 0.0062 | 0 | 0.000184 | 0.000234 | 0 | 0.000204 | 0.000287 | 0 |
| recency-a0.05-b00.8-B3-P0 | B | 20 | 20 | 0.3137 | 0.03 | 0 | 0.9996 | 0.000272 | 0 | 1.5193 | 0.5844 | 0 | 0.0095 | 0.0033 | 0 | 0.093 | 0.0105 | 0 | 0.992 | 0.0039 | 0 | 8e-05 | 0.00011 | 0 | 9.71e-05 | 0.000146 | 0 |
| recency-a0.05-b00.8-B3-P0 | C | 20 | 19 | 0.3056 | 0.0292 | 0 | 0.9997 | 0.000257 | 0 | 1.1735 | 0.6153 | 0 | 0.000402 | 0.000485 | 0 | 0.0902 | 0.0103 | 0 | 0.9934 | 0.0044 | 0 | 8.31e-05 | 0.000142 | 0 | 0.000106 | 0.000188 | 0 |
| recency-a0.05-b00.8-B3-P0 | D | 20 | 20 | 0.3055 | 0.0293 | 0 | 0.9997 | 0.000253 | 0 | 1.1469 | 0.6171 | 0 | 0.000251 | 0.000307 | 0 | 0.0901 | 0.0103 | 0 | 0.9933 | 0.0043 | 0 | 8.47e-05 | 0.000142 | 0 | 0.000109 | 0.000187 | 0 |
| recency-a0.05-b00.8-B3-P1 | A | 20 | 20 | 0.3206 | 0.0289 | 0 | 0.9992 | 0.000664 | 0 | 2.1543 | 0.9851 | 0 | 0.0165 | 0.0057 | 0 | 0.0956 | 0.0107 | 0 | 0.9891 | 0.0058 | 0 | 0.000127 | 0.000123 | 0 | 0.000128 | 0.000146 | 0 |
| recency-a0.05-b00.8-B3-P1 | B | 20 | 20 | 0.3121 | 0.0291 | 0 | 0.9995 | 0.000289 | 0 | 1.6436 | 0.5227 | 0 | 0.0084 | 0.0028 | 0 | 0.0922 | 0.0101 | 0 | 0.9917 | 0.0028 | 0 | 7.89e-05 | 0.000107 | 0 | 8.37e-05 | 0.000139 | 0 |
| recency-a0.05-b00.8-B3-P1 | C | 20 | 20 | 0.3049 | 0.0283 | 0 | 0.9997 | 0.000367 | 0 | 1.2145 | 0.8267 | 0 | 0.000459 | 0.000705 | 0 | 0.0898 | 0.0099 | 0 | 0.9932 | 0.0048 | 0 | 9.89e-05 | 0.000153 | 0 | 0.000128 | 0.000202 | 0 |
| recency-a0.05-b00.8-B3-P1 | D | 20 | 20 | 0.3049 | 0.0284 | 0 | 0.9997 | 0.000329 | 0 | 1.2126 | 0.7578 | 0 | 0.000309 | 0.000499 | 0 | 0.0898 | 0.01 | 0 | 0.9931 | 0.0043 | 0 | 9.54e-05 | 0.000154 | 0 | 0.000124 | 0.000204 | 0 |
| recency-a0.05-b00.8-B6-P0 | A | 20 | 20 | 0.3062 | 0.0282 | 0 | 0.9991 | 0.000566 | 0 | 2.2892 | 0.734 | 0 | 0.0129 | 0.0048 | 0 | 0.0904 | 0.0103 | 0 | 0.9881 | 0.0065 | 0 | 0.000207 | 0.000355 | 0 | 0.000215 | 0.000456 | 0 |
| recency-a0.05-b00.8-B6-P0 | B | 20 | 20 | 0.3003 | 0.0282 | 0 | 0.9997 | 0.000347 | 0 | 1.3027 | 0.7234 | 0 | 0.0067 | 0.0022 | 0 | 0.088 | 0.0097 | 0 | 0.9929 | 0.0052 | 0 | 4.83e-05 | 0.000119 | 0 | 6.63e-05 | 0.000163 | 0 |
| recency-a0.05-b00.8-B6-P0 | C | 20 | 20 | 0.2938 | 0.0272 | 0 | 0.9998 | 0.000276 | 0 | 1.0668 | 0.6748 | 0 | 0.000263 | 0.000176 | 0 | 0.0859 | 0.0095 | 0 | 0.9941 | 0.0056 | 0 | 4.92e-05 | 0.000119 | 0 | 5.63e-05 | 0.000165 | 0 |
| recency-a0.05-b00.8-B6-P0 | D | 20 | 20 | 0.2937 | 0.0273 | 0 | 0.9998 | 0.000251 | 0 | 1.0941 | 0.6291 | 0 | 0.00016 | 0.000127 | 0 | 0.0858 | 0.0096 | 0 | 0.994 | 0.0051 | 0 | 4.45e-05 | 0.000118 | 0 | 4.94e-05 | 0.000163 | 0 |
| recency-a0.05-b00.8-B6-P1 | A | 20 | 20 | 0.3038 | 0.0281 | 0 | 0.9992 | 0.00058 | 0 | 2.0773 | 0.8535 | 0 | 0.0111 | 0.0044 | 0 | 0.0894 | 0.0102 | 0 | 0.989 | 0.0054 | 0 | 0.000116 | 0.00015 | 0 | 0.000113 | 0.000203 | 0 |
| recency-a0.05-b00.8-B6-P1 | B | 20 | 20 | 0.2989 | 0.0286 | 0 | 0.9996 | 0.000413 | 0 | 1.4452 | 0.7271 | 0 | 0.0061 | 0.002 | 0 | 0.0874 | 0.0099 | 0 | 0.9913 | 0.0054 | 0 | 6.01e-05 | 0.00011 | 0 | 7.76e-05 | 0.000154 | 0 |
| recency-a0.05-b00.8-B6-P1 | C | 20 | 20 | 0.293 | 0.0274 | 0 | 0.9997 | 0.000315 | 0 | 1.1524 | 0.6216 | 0 | 0.000317 | 0.000212 | 0 | 0.0855 | 0.0096 | 0 | 0.9932 | 0.0052 | 0 | 6.83e-05 | 0.000129 | 0 | 8.76e-05 | 0.000176 | 0 |
| recency-a0.05-b00.8-B6-P1 | D | 20 | 20 | 0.2929 | 0.0275 | 0 | 0.9998 | 0.000195 | 0 | 1.1288 | 0.5107 | 0 | 0.000166 | 0.000112 | 0 | 0.0854 | 0.0097 | 0 | 0.9932 | 0.0045 | 0 | 6.83e-05 | 0.000129 | 0 | 8.75e-05 | 0.000176 | 0 |
| recency-a0.05-b00.8-Binf-P0 | A | 20 | 20 | 0.3051 | 0.0285 | 0 | 0.9991 | 0.000627 | 0 | 2.2504 | 0.9104 | 0 | 0.0128 | 0.005 | 0 | 0.0901 | 0.0103 | 0 | 0.989 | 0.0062 | 0 | 0.000158 | 0.000211 | 0 | 0.000151 | 0.000263 | 0 |
| recency-a0.05-b00.8-Binf-P0 | B | 20 | 20 | 0.2996 | 0.0282 | 0 | 0.9996 | 0.000401 | 0 | 1.3463 | 0.7409 | 0 | 0.0066 | 0.0024 | 0 | 0.0877 | 0.0098 | 0 | 0.9929 | 0.0057 | 0 | 5.58e-05 | 0.000123 | 0 | 7.58e-05 | 0.000169 | 0 |
| recency-a0.05-b00.8-Binf-P0 | C | 20 | 20 | 0.2932 | 0.0273 | 0 | 0.9998 | 0.00019 | 0 | 1.0756 | 0.5607 | 0 | 0.000298 | 0.000247 | 0 | 0.0856 | 0.0096 | 0 | 0.9942 | 0.005 | 0 | 5.7e-05 | 0.000122 | 0 | 7.09e-05 | 0.000168 | 0 |
| recency-a0.05-b00.8-Binf-P0 | D | 20 | 20 | 0.2932 | 0.0275 | 0 | 0.9998 | 0.00016 | 0 | 1.0594 | 0.4867 | 0 | 0.000153 | 0.000144 | 0 | 0.0856 | 0.0096 | 0 | 0.9946 | 0.0042 | 0 | 5.2e-05 | 0.000122 | 0 | 6.35e-05 | 0.000168 | 0 |
| recency-a0.05-b00.8-Binf-P1 | A | 20 | 20 | 0.3033 | 0.0283 | 0 | 0.9992 | 0.000642 | 0 | 2.0908 | 0.9841 | 0 | 0.0111 | 0.0046 | 0 | 0.0893 | 0.0103 | 0 | 0.9897 | 0.0058 | 0 | 0.000139 | 0.000182 | 0 | 0.000148 | 0.000234 | 0 |
| recency-a0.05-b00.8-Binf-P1 | B | 20 | 19 | 0.2986 | 0.0285 | 0 | 0.9996 | 0.000482 | 0 | 1.4532 | 0.864 | 0 | 0.006 | 0.0021 | 0 | 0.0873 | 0.0099 | 0 | 0.992 | 0.0055 | 0 | 8.32e-05 | 0.000149 | 0 | 0.000107 | 0.000202 | 0 |
| recency-a0.05-b00.8-Binf-P1 | C | 20 | 20 | 0.2928 | 0.0275 | 0 | 0.9997 | 0.000277 | 0 | 1.2095 | 0.6501 | 0 | 0.000337 | 0.000243 | 0 | 0.0854 | 0.0097 | 0 | 0.9935 | 0.0046 | 0 | 9.07e-05 | 0.00015 | 0 | 9.81e-05 | 0.000205 | 0 |
| recency-a0.05-b00.8-Binf-P1 | D | 20 | 20 | 0.2927 | 0.0276 | 0 | 0.9997 | 0.00021 | 0 | 1.1755 | 0.5301 | 0 | 0.000169 | 9.6e-05 | 0 | 0.0853 | 0.0097 | 0 | 0.994 | 0.0042 | 0 | 8.39e-05 | 0.000141 | 0 | 8.81e-05 | 0.000191 | 0 |
| recency-a0.3-b00.2-B3-P0 | A | 20 | 20 | 0.3374 | 0.0332 | 0 | 0.9974 | 0.0022 | 0 | 3.8098 | 1.707 | 0 | 0.0375 | 0.0114 | 0 | 0.1019 | 0.012 | 0 | 0.9806 | 0.0109 | 0 | 0.000593 | 0.000655 | 0 | 0.000715 | 0.000852 | 0 |
| recency-a0.3-b00.2-B3-P0 | B | 20 | 19 | 0.3193 | 0.0308 | 0 | 0.9993 | 0.000821 | 0 | 1.8663 | 1.1451 | 0 | 0.0194 | 0.0053 | 0 | 0.0952 | 0.0107 | 0 | 0.9901 | 0.008 | 0 | 0.00016 | 0.000365 | 0 | 0.000191 | 0.000461 | 0 |
| recency-a0.3-b00.2-B3-P0 | C | 20 | 20 | 0.3009 | 0.0288 | 0 | 0.9998 | 0.000221 | 0 | 1.0936 | 0.5942 | 0 | 0.000455 | 0.000314 | 0 | 0.089 | 0.0102 | 0 | 0.994 | 0.0037 | 0 | 7.6e-05 | 0.000137 | 0 | 9.52e-05 | 0.000184 | 0 |
| recency-a0.3-b00.2-B3-P0 | D | 20 | 20 | 0.3008 | 0.0285 | 0 | 0.9998 | 0.000214 | 0 | 1.1 | 0.5839 | 0 | 0.000242 | 0.0003 | 0 | 0.0889 | 0.0101 | 0 | 0.9941 | 0.0037 | 0 | 7.61e-05 | 0.000136 | 0 | 9.57e-05 | 0.000182 | 0 |
| recency-a0.3-b00.2-B3-P1 | A | 20 | 20 | 0.3324 | 0.0296 | 0 | 0.9981 | 0.0017 | 0 | 3.1703 | 1.6088 | 0 | 0.0326 | 0.01 | 0 | 0.0998 | 0.0107 | 0 | 0.9841 | 0.0095 | 0 | 0.000357 | 0.000458 | 0 | 0.000411 | 0.000578 | 0 |
| recency-a0.3-b00.2-B3-P1 | B | 20 | 19 | 0.3171 | 0.0285 | 0 | 0.9993 | 0.000812 | 0 | 1.7973 | 1.0808 | 0 | 0.0176 | 0.0045 | 0 | 0.0943 | 0.0099 | 0 | 0.9911 | 0.0077 | 0 | 0.000116 | 0.000211 | 0 | 0.000138 | 0.000278 | 0 |
| recency-a0.3-b00.2-B3-P1 | C | 20 | 20 | 0.3009 | 0.0257 | 0 | 0.9997 | 0.000542 | 0 | 1.2262 | 0.9052 | 0 | 0.000492 | 0.000347 | 0 | 0.0888 | 0.009 | 0 | 0.9933 | 0.0067 | 0 | 7.67e-05 | 0.000117 | 0 | 9.94e-05 | 0.000151 | 0 |
| recency-a0.3-b00.2-B3-P1 | D | 20 | 20 | 0.3006 | 0.0255 | 0 | 0.9997 | 0.000546 | 0 | 1.1988 | 0.9241 | 0 | 0.000218 | 0.000241 | 0 | 0.0887 | 0.009 | 0 | 0.9935 | 0.0067 | 0 | 6.38e-05 | 0.000113 | 0 | 8.22e-05 | 0.000146 | 0 |
| recency-a0.3-b00.2-B6-P0 | A | 20 | 20 | 0.3131 | 0.0311 | 0 | 0.9977 | 0.0022 | 0 | 3.5266 | 1.7108 | 0 | 0.0249 | 0.009 | 0 | 0.093 | 0.0113 | 0 | 0.9823 | 0.0103 | 0 | 0.000583 | 0.0006 | 0 | 0.00066 | 0.000749 | 0 |
| recency-a0.3-b00.2-B6-P0 | B | 20 | 20 | 0.3042 | 0.0296 | 0 | 0.9993 | 0.000796 | 0 | 1.8006 | 1.0611 | 0 | 0.0151 | 0.0049 | 0 | 0.0895 | 0.0104 | 0 | 0.991 | 0.0077 | 0 | 0.00012 | 0.000352 | 0 | 0.000133 | 0.000419 | 0 |
| recency-a0.3-b00.2-B6-P0 | C | 20 | 20 | 0.2887 | 0.0275 | 0 | 0.9998 | 0.000291 | 0 | 1.069 | 0.6991 | 0 | 0.000341 | 0.000225 | 0 | 0.0844 | 0.0096 | 0 | 0.9939 | 0.0052 | 0 | 2e-05 | 3.61e-05 | 0 | 1.98e-05 | 4.52e-05 | 0 |
| recency-a0.3-b00.2-B6-P0 | D | 20 | 20 | 0.2885 | 0.0275 | 0 | 0.9998 | 0.000282 | 0 | 1.0279 | 0.6889 | 0 | 0.000154 | 0.000161 | 0 | 0.0843 | 0.0096 | 0 | 0.9942 | 0.0053 | 0 | 2.1e-05 | 3.58e-05 | 0 | 2.1e-05 | 4.5e-05 | 0 |
| recency-a0.3-b00.2-B6-P1 | A | 20 | 20 | 0.3099 | 0.0298 | 0 | 0.9981 | 0.0021 | 0 | 3.1354 | 1.7537 | 0 | 0.022 | 0.0086 | 0 | 0.0918 | 0.0109 | 0 | 0.9843 | 0.0095 | 0 | 0.000469 | 0.000577 | 0 | 0.000537 | 0.000722 | 0 |
| recency-a0.3-b00.2-B6-P1 | B | 20 | 20 | 0.3028 | 0.0292 | 0 | 0.9994 | 0.00065 | 0 | 1.6365 | 1.0193 | 0 | 0.0142 | 0.0047 | 0 | 0.0889 | 0.0103 | 0 | 0.9917 | 0.0064 | 0 | 4.97e-05 | 0.000149 | 0 | 4.57e-05 | 0.000129 | 0 |
| recency-a0.3-b00.2-B6-P1 | C | 20 | 20 | 0.2886 | 0.0262 | 0 | 0.9998 | 0.000197 | 0 | 1.0258 | 0.5634 | 0 | 0.00031 | 0.000173 | 0 | 0.0843 | 0.0093 | 0 | 0.9943 | 0.0051 | 0 | 2.33e-05 | 3.89e-05 | 0 | 2.07e-05 | 4.75e-05 | 0 |
| recency-a0.3-b00.2-B6-P1 | D | 20 | 20 | 0.2883 | 0.0262 | 0 | 0.9998 | 0.000193 | 0 | 1.0451 | 0.5472 | 0 | 0.000151 | 0.000145 | 0 | 0.0842 | 0.0093 | 0 | 0.9942 | 0.0048 | 0 | 2.72e-05 | 4.74e-05 | 0 | 2.59e-05 | 6.03e-05 | 0 |
| recency-a0.3-b00.2-Binf-P0 | A | 20 | 20 | 0.3108 | 0.0293 | 0 | 0.9976 | 0.0029 | 0 | 3.4896 | 1.9186 | 0 | 0.0237 | 0.0085 | 0 | 0.0922 | 0.0106 | 0 | 0.9829 | 0.0104 | 0 | 0.000522 | 0.000668 | 0 | 0.00055 | 0.000746 | 0 |
| recency-a0.3-b00.2-Binf-P0 | B | 20 | 20 | 0.3027 | 0.0286 | 0 | 0.9992 | 0.0012 | 0 | 1.8397 | 1.2764 | 0 | 0.0144 | 0.0045 | 0 | 0.0889 | 0.01 | 0 | 0.9909 | 0.0074 | 0 | 8.28e-05 | 0.000187 | 0 | 9.01e-05 | 0.000211 | 0 |
| recency-a0.3-b00.2-Binf-P0 | C | 20 | 20 | 0.2874 | 0.0265 | 0 | 0.9998 | 0.000157 | 0 | 0.9424 | 0.4871 | 0 | 0.000307 | 0.00025 | 0 | 0.0839 | 0.0094 | 0 | 0.9949 | 0.0046 | 0 | 2.38e-05 | 5.31e-05 | 0 | 2.36e-05 | 6.5e-05 | 0 |
| recency-a0.3-b00.2-Binf-P0 | D | 20 | 20 | 0.2872 | 0.0264 | 0 | 0.9998 | 0.000153 | 0 | 0.9403 | 0.4796 | 0 | 0.000131 | 0.000138 | 0 | 0.0838 | 0.0093 | 0 | 0.995 | 0.0045 | 0 | 2.65e-05 | 5.27e-05 | 0 | 2.71e-05 | 6.49e-05 | 0 |
| recency-a0.3-b00.2-Binf-P1 | A | 20 | 20 | 0.3074 | 0.0287 | 0 | 0.998 | 0.0031 | 0 | 3.0225 | 2.1155 | 0 | 0.0214 | 0.0083 | 0 | 0.0909 | 0.0104 | 0 | 0.9856 | 0.0105 | 0 | 0.000531 | 0.000833 | 0 | 0.00055 | 0.000888 | 0 |
| recency-a0.3-b00.2-Binf-P1 | B | 20 | 20 | 0.3009 | 0.0286 | 0 | 0.9993 | 0.0012 | 0 | 1.7578 | 1.3508 | 0 | 0.0138 | 0.0043 | 0 | 0.0882 | 0.01 | 0 | 0.9908 | 0.0069 | 0 | 0.000112 | 0.000184 | 0 | 0.000127 | 0.000209 | 0 |
| recency-a0.3-b00.2-Binf-P1 | C | 20 | 19 | 0.2869 | 0.0255 | 0 | 0.9998 | 0.000154 | 0 | 0.9746 | 0.511 | 0 | 0.000321 | 0.000273 | 0 | 0.0836 | 0.009 | 0 | 0.9952 | 0.0032 | 0 | 3.42e-05 | 6.05e-05 | 0 | 3.33e-05 | 7.62e-05 | 0 |
| recency-a0.3-b00.2-Binf-P1 | D | 20 | 20 | 0.2867 | 0.0255 | 0 | 0.9998 | 0.000158 | 0 | 0.9873 | 0.5009 | 0 | 0.000161 | 0.000156 | 0 | 0.0835 | 0.009 | 0 | 0.9952 | 0.0034 | 0 | 3.42e-05 | 6.05e-05 | 0 | 3.33e-05 | 7.62e-05 | 0 |
| recency-a0.3-b00.8-B3-P0 | A | 20 | 19 | 0.3344 | 0.0325 | 0 | 0.9978 | 0.0018 | 0 | 3.4535 | 1.523 | 0 | 0.0358 | 0.0109 | 0 | 0.1008 | 0.0118 | 0 | 0.9826 | 0.0096 | 0 | 0.000469 | 0.000545 | 0 | 0.000547 | 0.000674 | 0 |
| recency-a0.3-b00.8-B3-P0 | B | 20 | 19 | 0.3184 | 0.0307 | 0 | 0.9993 | 0.000664 | 0 | 1.9311 | 0.9634 | 0 | 0.0195 | 0.0054 | 0 | 0.0949 | 0.0107 | 0 | 0.99 | 0.007 | 0 | 0.000151 | 0.000347 | 0 | 0.000175 | 0.000414 | 0 |
| recency-a0.3-b00.8-B3-P0 | C | 20 | 20 | 0.3005 | 0.0289 | 0 | 0.9998 | 0.000223 | 0 | 1.0981 | 0.6202 | 0 | 0.000579 | 0.000534 | 0 | 0.0888 | 0.0102 | 0 | 0.9938 | 0.0038 | 0 | 7.34e-05 | 0.000137 | 0 | 9.62e-05 | 0.000182 | 0 |
| recency-a0.3-b00.8-B3-P0 | D | 20 | 19 | 0.3003 | 0.0286 | 0 | 0.9998 | 0.000184 | 0 | 1.0678 | 0.5738 | 0 | 0.000237 | 0.000285 | 0 | 0.0886 | 0.0101 | 0 | 0.9938 | 0.0037 | 0 | 7.6e-05 | 0.000139 | 0 | 9.77e-05 | 0.000182 | 0 |
| recency-a0.3-b00.8-B3-P1 | A | 20 | 20 | 0.3288 | 0.0292 | 0 | 0.9984 | 0.0016 | 0 | 2.938 | 1.5037 | 0 | 0.0307 | 0.0093 | 0 | 0.0985 | 0.0105 | 0 | 0.9858 | 0.0087 | 0 | 0.000259 | 0.000356 | 0 | 0.000284 | 0.000435 | 0 |
| recency-a0.3-b00.8-B3-P1 | B | 20 | 20 | 0.3155 | 0.0286 | 0 | 0.9993 | 0.000812 | 0 | 1.7654 | 1.1588 | 0 | 0.0174 | 0.0045 | 0 | 0.0937 | 0.0099 | 0 | 0.9901 | 0.0088 | 0 | 0.000133 | 0.000243 | 0 | 0.000162 | 0.000297 | 0 |
| recency-a0.3-b00.8-B3-P1 | C | 20 | 19 | 0.3002 | 0.0263 | 0 | 0.9997 | 0.000583 | 0 | 1.1646 | 0.9079 | 0 | 0.000579 | 0.00063 | 0 | 0.0885 | 0.0092 | 0 | 0.9932 | 0.0069 | 0 | 8.92e-05 | 0.000119 | 0 | 0.000103 | 0.000134 | 0 |
| recency-a0.3-b00.8-B3-P1 | D | 20 | 20 | 0.2997 | 0.0262 | 0 | 0.9997 | 0.000515 | 0 | 1.1203 | 0.8815 | 0 | 0.000203 | 0.000228 | 0 | 0.0883 | 0.0091 | 0 | 0.9935 | 0.007 | 0 | 7.03e-05 | 0.000116 | 0 | 7.75e-05 | 0.000126 | 0 |
| recency-a0.3-b00.8-B6-P0 | A | 20 | 20 | 0.3113 | 0.0299 | 0 | 0.9981 | 0.0017 | 0 | 3.1589 | 1.6146 | 0 | 0.0238 | 0.0083 | 0 | 0.0924 | 0.0108 | 0 | 0.984 | 0.0098 | 0 | 0.000431 | 0.000549 | 0 | 0.00049 | 0.000681 | 0 |
| recency-a0.3-b00.8-B6-P0 | B | 20 | 20 | 0.3034 | 0.0292 | 0 | 0.9995 | 0.000512 | 0 | 1.6836 | 0.8998 | 0 | 0.0148 | 0.0048 | 0 | 0.0893 | 0.0102 | 0 | 0.9911 | 0.0059 | 0 | 3.3e-05 | 7.92e-05 | 0 | 2.98e-05 | 5.47e-05 | 0 |
| recency-a0.3-b00.8-B6-P0 | C | 20 | 20 | 0.2885 | 0.0276 | 0 | 0.9998 | 0.000285 | 0 | 1.0931 | 0.6726 | 0 | 0.000354 | 0.000255 | 0 | 0.0843 | 0.0096 | 0 | 0.994 | 0.0052 | 0 | 3.16e-05 | 5.82e-05 | 0 | 3.26e-05 | 7.19e-05 | 0 |
| recency-a0.3-b00.8-B6-P0 | D | 20 | 20 | 0.2883 | 0.0276 | 0 | 0.9998 | 0.000282 | 0 | 1.0608 | 0.6836 | 0 | 0.000164 | 0.000166 | 0 | 0.0842 | 0.0096 | 0 | 0.9941 | 0.0052 | 0 | 2.83e-05 | 5.37e-05 | 0 | 2.86e-05 | 6.64e-05 | 0 |
| recency-a0.3-b00.8-B6-P1 | A | 20 | 20 | 0.3082 | 0.0287 | 0 | 0.9985 | 0.0016 | 0 | 2.7588 | 1.507 | 0 | 0.0208 | 0.0079 | 0 | 0.0911 | 0.0105 | 0 | 0.9865 | 0.0081 | 0 | 0.000267 | 0.000354 | 0 | 0.0003 | 0.000413 | 0 |
| recency-a0.3-b00.8-B6-P1 | B | 20 | 20 | 0.302 | 0.0287 | 0 | 0.9995 | 0.000525 | 0 | 1.5809 | 0.9819 | 0 | 0.0139 | 0.0046 | 0 | 0.0887 | 0.0101 | 0 | 0.9915 | 0.0059 | 0 | 4.1e-05 | 8.72e-05 | 0 | 3.68e-05 | 7.64e-05 | 0 |
| recency-a0.3-b00.8-B6-P1 | C | 20 | 20 | 0.2882 | 0.0262 | 0 | 0.9998 | 0.000224 | 0 | 1.0383 | 0.6252 | 0 | 0.000303 | 0.000218 | 0 | 0.0841 | 0.0092 | 0 | 0.994 | 0.0053 | 0 | 2.39e-05 | 3.77e-05 | 0 | 2.16e-05 | 4.58e-05 | 0 |
| recency-a0.3-b00.8-B6-P1 | D | 20 | 20 | 0.2881 | 0.0262 | 0 | 0.9998 | 0.000221 | 0 | 1.0333 | 0.6029 | 0 | 0.000154 | 0.000153 | 0 | 0.0841 | 0.0092 | 0 | 0.994 | 0.0052 | 0 | 2.54e-05 | 3.7e-05 | 0 | 2.36e-05 | 4.52e-05 | 0 |
| recency-a0.3-b00.8-Binf-P0 | A | 20 | 20 | 0.3093 | 0.0285 | 0 | 0.9981 | 0.0019 | 0 | 3.1759 | 1.6133 | 0 | 0.0222 | 0.0073 | 0 | 0.0916 | 0.0103 | 0 | 0.9843 | 0.0093 | 0 | 0.000431 | 0.000601 | 0 | 0.000429 | 0.000673 | 0 |
| recency-a0.3-b00.8-Binf-P0 | B | 20 | 20 | 0.3021 | 0.0286 | 0 | 0.9994 | 0.000799 | 0 | 1.6404 | 1.0801 | 0 | 0.0138 | 0.0041 | 0 | 0.0887 | 0.01 | 0 | 0.9922 | 0.0065 | 0 | 6.87e-05 | 0.000142 | 0 | 7.39e-05 | 0.000181 | 0 |
| recency-a0.3-b00.8-Binf-P0 | C | 20 | 20 | 0.2879 | 0.0274 | 0 | 0.9998 | 0.000207 | 0 | 0.965 | 0.5527 | 0 | 0.000325 | 0.000278 | 0 | 0.0841 | 0.0096 | 0 | 0.9946 | 0.0053 | 0 | 3.06e-05 | 5.83e-05 | 0 | 3.17e-05 | 7.17e-05 | 0 |
| recency-a0.3-b00.8-Binf-P0 | D | 20 | 20 | 0.2878 | 0.0273 | 0 | 0.9998 | 0.000211 | 0 | 0.9312 | 0.5775 | 0 | 0.00015 | 0.00019 | 0 | 0.084 | 0.0096 | 0 | 0.9949 | 0.0051 | 0 | 2.71e-05 | 5.36e-05 | 0 | 2.76e-05 | 6.58e-05 | 0 |
| recency-a0.3-b00.8-Binf-P1 | A | 20 | 19 | 0.3065 | 0.0273 | 0 | 0.9985 | 0.002 | 0 | 2.6677 | 1.7545 | 0 | 0.0199 | 0.0068 | 0 | 0.0905 | 0.01 | 0 | 0.9871 | 0.0094 | 0 | 0.000425 | 0.000615 | 0 | 0.000423 | 0.000704 | 0 |
| recency-a0.3-b00.8-Binf-P1 | B | 20 | 20 | 0.3007 | 0.0282 | 0 | 0.9994 | 0.000754 | 0 | 1.6188 | 1.0311 | 0 | 0.0131 | 0.0038 | 0 | 0.0881 | 0.0098 | 0 | 0.9913 | 0.0057 | 0 | 0.000103 | 0.000156 | 0 | 0.000122 | 0.000204 | 0 |
| recency-a0.3-b00.8-Binf-P1 | C | 20 | 20 | 0.2877 | 0.0259 | 0 | 0.9998 | 0.000191 | 0 | 0.9991 | 0.5819 | 0 | 0.000316 | 0.000279 | 0 | 0.0839 | 0.0091 | 0 | 0.9946 | 0.0048 | 0 | 3.86e-05 | 6.13e-05 | 0 | 3.83e-05 | 7.69e-05 | 0 |
| recency-a0.3-b00.8-Binf-P1 | D | 20 | 20 | 0.2876 | 0.0259 | 0 | 0.9998 | 0.000192 | 0 | 0.9752 | 0.5829 | 0 | 0.000169 | 0.000194 | 0 | 0.0838 | 0.0092 | 0 | 0.9948 | 0.0048 | 0 | 2.85e-05 | 5.73e-05 | 0 | 3.01e-05 | 7.14e-05 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | A | 20 | 20 | 0.1307 | 0.0217 | 0 | 0.9382 | 0.0175 | 0 | 20.0816 | 2.7684 | 0 | 0.1307 | 0.0217 | 0 | 0.0314 | 0.0081 | 0 | 0.9052 | 0.0125 | 0 | 0.011 | 0.0059 | 0 | 0.0119 | 0.0076 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | B | 20 | 20 | 0.0897 | 0.0158 | 0 | 0.9852 | 0.0056 | 0 | 9.662 | 1.9953 | 0 | 0.0897 | 0.0158 | 0 | 0.0234 | 0.0049 | 0 | 0.9506 | 0.013 | 0 | 0.0022 | 0.000882 | 0 | 0.0024 | 0.000992 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | C | 20 | 20 | 0.1266 | 0.0193 | 0 | 0.946 | 0.0137 | 0 | 18.7938 | 2.309 | 0 | 0.1266 | 0.0193 | 0 | 0.0289 | 0.0071 | 0 | 0.9101 | 0.0114 | 0 | 0.0086 | 0.0038 | 0 | 0.0087 | 0.004 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | D | 20 | 20 | 0.1573 | 0.028 | 0 | 0.9293 | 0.0186 | 0 | 21.5069 | 2.7785 | 0 | 0.1573 | 0.028 | 0 | 0.0391 | 0.0109 | 0 | 0.9003 | 0.0118 | 0 | 0.0126 | 0.0056 | 0 | 0.0135 | 0.0067 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | A | 20 | 20 | 0.1263 | 0.0213 | 0 | 0.9407 | 0.0151 | 0 | 19.6834 | 2.4857 | 0 | 0.1263 | 0.0213 | 0 | 0.0301 | 0.008 | 0 | 0.906 | 0.0121 | 0 | 0.0104 | 0.005 | 0 | 0.0112 | 0.0063 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | B | 20 | 20 | 0.09 | 0.0164 | 0 | 0.9851 | 0.0065 | 0 | 9.6581 | 2.3182 | 0 | 0.09 | 0.0164 | 0 | 0.0237 | 0.0052 | 0 | 0.9498 | 0.0135 | 0 | 0.0023 | 0.000877 | 0 | 0.0024 | 0.000981 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | C | 20 | 20 | 0.1224 | 0.0186 | 0 | 0.9459 | 0.0113 | 0 | 18.8288 | 1.9849 | 0 | 0.1224 | 0.0186 | 0 | 0.0278 | 0.0069 | 0 | 0.9096 | 0.0107 | 0 | 0.0087 | 0.0031 | 0 | 0.0091 | 0.004 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | D | 20 | 20 | 0.1543 | 0.0276 | 0 | 0.9309 | 0.0158 | 0 | 21.2935 | 2.4269 | 0 | 0.1543 | 0.0276 | 0 | 0.038 | 0.0108 | 0 | 0.9004 | 0.0107 | 0 | 0.0128 | 0.0053 | 0 | 0.0138 | 0.0066 | 0 |


## [exploratory] C vs A, all cells and metrics (positive = C better)


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | A | 0.0072 | 0.0039 | 0.0107 | 17 | yes | 0.000673 | 0.000276 | 0.0012 | 17 | yes | 1.0609 | 0.493 | 1.6107 | 17 | yes | 0.0071 | 0.0055 | 0.0089 | 20 | yes | 0.0029 | 0.0016 | 0.0043 | 17 | yes | 0.0053 | 0.0019 | 0.0088 | 16 | yes | 0.000102 | -1.59e-05 | 0.000242 | 9 | yes | 0.000101 | -4.57e-05 | 0.000276 | 7 | yes |
| betabern-s2-m00.2-Binf-P1 | A | 0.0069 | 0.0038 | 0.0103 | 17 | yes | 0.00076 | 0.000323 | 0.0013 | 18 | yes | 1.176 | 0.5748 | 1.7698 | 18 | yes | 0.0065 | 0.0049 | 0.0084 | 20 | yes | 0.0027 | 0.0015 | 0.004 | 16 | yes | 0.0063 | 0.0028 | 0.0097 | 17 | yes | 0.000174 | 1.06e-05 | 0.000372 | 10 | yes | 0.000182 | -1.13e-05 | 0.000428 | 8 | yes |
| betabern-s2-m00.5-Binf-P0 | A | 0.0063 | 0.0034 | 0.0095 | 18 | yes | 0.000468 | 0.000188 | 0.000782 | 16 | yes | 0.7468 | 0.2868 | 1.1807 | 16 | yes | 0.0064 | 0.0051 | 0.0078 | 20 | yes | 0.0026 | 0.0014 | 0.0039 | 17 | yes | 0.0028 | -0.000396 | 0.0057 | 14 | yes | 9.88e-05 | -2.02e-05 | 0.000239 | 11 | yes | 8.98e-05 | -5.35e-05 | 0.000264 | 9 | yes |
| betabern-s2-m00.5-Binf-P1 | A | 0.0058 | 0.0029 | 0.0088 | 16 | yes | 0.000531 | 0.000203 | 0.000888 | 15 | yes | 0.7441 | 0.2472 | 1.2149 | 15 | yes | 0.0059 | 0.0045 | 0.0074 | 20 | yes | 0.0023 | 0.0012 | 0.0035 | 15 | yes | 0.0034 | 0.000378 | 0.0064 | 15 | yes | 0.000162 | 8.43e-06 | 0.000349 | 11 | yes | 0.00017 | -1.91e-05 | 0.000407 | 8 | yes |
| betabern-s2-m00.8-Binf-P0 | A | 0.0056 | 0.0029 | 0.0084 | 17 | yes | 0.000303 | 9.15e-05 | 0.000506 | 15 | yes | 0.5993 | 0.1648 | 1.0013 | 15 | yes | 0.0059 | 0.0046 | 0.0072 | 20 | yes | 0.0023 | 0.0012 | 0.0034 | 17 | yes | 0.0034 | 0.000181 | 0.0065 | 13 | yes | 4.04e-05 | -3.94e-05 | 0.00011 | 11 | yes | -7.14e-08 | -8.87e-05 | 6.68e-05 | 8 | yes |
| betabern-s2-m00.8-Binf-P1 | A | 0.0052 | 0.0028 | 0.0077 | 17 | yes | 0.000321 | 8.8e-05 | 0.000542 | 16 | yes | 0.5689 | 0.1059 | 1.001 | 16 | yes | 0.0054 | 0.0041 | 0.0068 | 20 | yes | 0.0021 | 0.0012 | 0.0031 | 14 | yes | 0.0027 | -0.000113 | 0.0053 | 14 | yes | 2.98e-05 | -3.13e-05 | 9.8e-05 | 10 | yes | 2.89e-06 | -6.02e-05 | 7.03e-05 | 7 | yes |
| betabern-s20-m00.2-Binf-P0 | A | 0.0086 | 0.0049 | 0.0124 | 18 | yes | 0.000852 | 0.000348 | 0.0014 | 17 | yes | 1.2248 | 0.5087 | 1.8908 | 17 | yes | 0.0088 | 0.007 | 0.0106 | 20 | yes | 0.0033 | 0.0019 | 0.0048 | 18 | yes | 0.0068 | 0.0024 | 0.0112 | 17 | yes | 0.000295 | 8.53e-05 | 0.000557 | 10 | yes | 0.000333 | 6.57e-05 | 0.000668 | 8 | yes |
| betabern-s20-m00.2-Binf-P1 | A | 0.0078 | 0.0043 | 0.0114 | 17 | yes | 0.000907 | 0.000372 | 0.0016 | 18 | yes | 1.2868 | 0.6279 | 1.9001 | 18 | yes | 0.0083 | 0.0066 | 0.0102 | 20 | yes | 0.003 | 0.0017 | 0.0044 | 17 | yes | 0.0072 | 0.0031 | 0.0112 | 17 | yes | 0.000237 | 5.02e-05 | 0.000481 | 11 | yes | 0.000252 | 2.25e-05 | 0.000566 | 8 | yes |
| betabern-s20-m00.5-Binf-P0 | A | 0.0045 | 0.0021 | 0.007 | 14 | yes | 0.000245 | 4.66e-05 | 0.000431 | 15 | yes | 0.5205 | 0.1079 | 0.8775 | 15 | yes | 0.0048 | 0.0039 | 0.0058 | 20 | yes | 0.0019 | 0.000904 | 0.0029 | 14 | yes | 0.0022 | -0.000489 | 0.0046 | 15 | yes | 2.13e-05 | -5.61e-05 | 9.27e-05 | 10 | yes | 2.62e-06 | -9.36e-05 | 8.7e-05 | 8 | yes |
| betabern-s20-m00.5-Binf-P1 | A | 0.004 | 0.0018 | 0.0064 | 14 | yes | 0.000249 | 4.94e-05 | 0.000438 | 16 | yes | 0.5297 | 0.1419 | 0.8715 | 16 | yes | 0.0045 | 0.0036 | 0.0055 | 20 | yes | 0.0017 | 0.00077 | 0.0026 | 14 | yes | 0.0031 | 0.000887 | 0.0052 | 16 | yes | -2.32e-06 | -7.17e-05 | 6.14e-05 | 8 | yes | -4.21e-05 | -0.000123 | 1.97e-05 | 6 | yes |
| betabern-s20-m00.8-Binf-P0 | A | 0.0025 | 0.000722 | 0.0043 | 11 | yes | 8.99e-05 | -3.33e-05 | 0.000213 | 13 | yes | 0.1994 | -0.0853 | 0.4894 | 13 | yes | 0.0025 | 0.0018 | 0.0031 | 20 | yes | 0.0011 | 0.000386 | 0.0018 | 11 | yes | 0.0016 | -0.000223 | 0.0036 | 12 | yes | 2.21e-05 | -1.46e-05 | 6.47e-05 | 6 | yes | 6.39e-06 | -2.97e-05 | 4.49e-05 | 4 | yes |
| betabern-s20-m00.8-Binf-P1 | A | 0.002 | 0.000404 | 0.0035 | 11 | yes | 4.55e-05 | -7.13e-05 | 0.000154 | 12 | yes | 0.1271 | -0.1405 | 0.3792 | 12 | yes | 0.0021 | 0.0016 | 0.0027 | 20 | yes | 0.000858 | 0.000238 | 0.0015 | 10 | yes | 0.000603 | -0.001 | 0.0022 | 12 | yes | -6.44e-06 | -4.34e-05 | 2.52e-05 | 6 | yes | -2.35e-05 | -7.08e-05 | 1.49e-05 | 3 | yes |
| lapse-s2-m00.5-Binf-P0 | A | 0.0054 | 0.0023 | 0.0088 | 14 | yes | 0.000941 | 0.000409 | 0.0016 | 15 | yes | 1.1182 | 0.5342 | 1.7066 | 15 | yes | 0.0055 | 0.0043 | 0.0068 | 20 | yes | 0.0022 | 0.000993 | 0.0035 | 14 | yes | 0.0051 | 0.0012 | 0.0088 | 14 | yes | 0.000234 | 4.09e-05 | 0.000469 | 10 | yes | 0.000299 | 4.42e-05 | 0.000611 | 9 | yes |
| lapse-s2-m00.5-Binf-P1 | A | 0.0048 | 0.0019 | 0.0079 | 14 | yes | 0.001 | 0.000419 | 0.0018 | 17 | yes | 1.101 | 0.5434 | 1.6642 | 17 | yes | 0.0053 | 0.0041 | 0.0067 | 20 | yes | 0.0019 | 0.000788 | 0.0031 | 13 | yes | 0.0049 | 0.0017 | 0.0079 | 16 | yes | 0.000224 | 4.39e-05 | 0.000448 | 8 | yes | 0.000306 | 5.81e-05 | 0.000616 | 8 | yes |
| recency-a0-b00.2-B3-P0 | A | -0.000101 | -0.00023 | 6.07e-06 | 8 | yes | -5.7e-06 | -1.23e-05 | 1.61e-08 | 9 | yes | -0.0083 | -0.0222 | 0.0055 | 9 | yes | -2.84e-05 | -4.92e-05 | -1.05e-05 | 6 | yes | -3.94e-05 | -8.8e-05 | -1.47e-06 | 6 | yes | -4.23e-06 | -0.000142 | 0.000101 | 2 | yes | 1.76e-07 | 0 | 5.29e-07 | 1 | yes | 2.17e-07 | 0 | 6.5e-07 | 1 | yes |
| recency-a0-b00.2-B3-P1 | A | -0.000148 | -0.000386 | 5.11e-05 | 9 | yes | -8.4e-06 | -2.02e-05 | 8.76e-07 | 10 | yes | -0.0254 | -0.0521 | -0.0025 | 10 | yes | -7.74e-05 | -0.000137 | -2.72e-05 | 4 | yes | -5.68e-05 | -0.000145 | 1.44e-05 | 8 | yes | -0.000118 | -0.000369 | 9.69e-05 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P0 | A | -8.92e-05 | -0.000166 | -2.69e-05 | 5 | yes | -3.29e-06 | -8e-06 | 4.79e-07 | 10 | yes | -0.0114 | -0.0313 | 0.003 | 10 | yes | -3.74e-05 | -7.83e-05 | -5.37e-06 | 10 | yes | -3.99e-05 | -7.6e-05 | -1.14e-05 | 5 | yes | -1.34e-05 | -0.000256 | 0.000255 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P1 | A | -0.000152 | -0.000311 | -2.77e-05 | 8 | yes | -5.49e-06 | -1.38e-05 | 1.2e-06 | 10 | yes | -0.0226 | -0.0583 | 0.0051 | 10 | yes | -6.05e-05 | -0.00012 | -1.71e-05 | 6 | yes | -6.19e-05 | -0.000128 | -1.1e-05 | 8 | yes | -0.000233 | -0.00045 | -5.1e-05 | 0 | yes | -2.14e-06 | -6.42e-06 | 0 | 0 | yes | -3.06e-06 | -9.18e-06 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P0 | A | -0.000137 | -0.000242 | -5.19e-05 | 7 | yes | 8.06e-06 | 7.96e-07 | 1.62e-05 | 11 | yes | 0.0174 | -0.0206 | 0.0497 | 11 | yes | -5.74e-05 | -0.00011 | -1.55e-05 | 1 | yes | -5.55e-05 | -9.92e-05 | -1.93e-05 | 8 | yes | 0.000152 | -2.57e-06 | 0.000354 | 4 | yes | 9.34e-06 | 0 | 2.8e-05 | 1 | yes | 1.22e-05 | 0 | 3.67e-05 | 1 | yes |
| recency-a0-b00.2-Binf-P1 | A | -0.000211 | -0.000411 | -4.72e-05 | 7 | yes | 8.82e-06 | 2.16e-06 | 1.61e-05 | 16 | yes | 0.0186 | -0.005 | 0.041 | 16 | yes | -8.86e-05 | -0.000163 | -3.12e-05 | 6 | yes | -8.46e-05 | -0.000162 | -1.86e-05 | 8 | yes | 0.000286 | -0.000138 | 0.000797 | 5 | yes | 1.48e-05 | 0 | 3.91e-05 | 2 | yes | 1.88e-05 | 0 | 5.02e-05 | 2 | yes |
| recency-a0-b00.8-B3-P0 | A | -0.000127 | -0.000445 | 9.11e-05 | 11 | yes | 6.65e-06 | -4.47e-06 | 2e-05 | 8 | yes | 0.0084 | -0.0154 | 0.0353 | 8 | yes | -7.93e-05 | -0.000215 | -3.26e-06 | 5 | yes | -3.77e-05 | -0.000129 | 2.7e-05 | 10 | yes | 8.02e-05 | -3.84e-05 | 0.000213 | 3 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P1 | A | -9.79e-05 | -0.000343 | 9.16e-05 | 13 | yes | -5.49e-05 | -0.000181 | 1.3e-05 | 11 | yes | -0.0474 | -0.1752 | 0.0305 | 11 | yes | -7.69e-05 | -0.000191 | -6.79e-06 | 6 | yes | -3.35e-05 | -0.000111 | 2.68e-05 | 11 | yes | -0.000394 | -0.0012 | 0.000127 | 2 | yes | -5.71e-05 | -0.000171 | 0 | 0 | yes | -6.87e-05 | -0.000206 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P0 | A | -0.000126 | -0.000386 | 6.17e-05 | 13 | yes | -1.37e-05 | -3.48e-05 | -1.19e-07 | 10 | yes | -0.0326 | -0.0935 | 0.0089 | 10 | yes | -6.55e-05 | -0.000163 | -7.11e-06 | 6 | yes | -4.03e-05 | -0.000117 | 1.91e-05 | 12 | yes | -6.82e-05 | -0.000298 | 9.52e-05 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P1 | A | -8.37e-05 | -0.000302 | 9.69e-05 | 10 | yes | -3.48e-06 | -2.06e-05 | 1.3e-05 | 12 | yes | -0.000474 | -0.0498 | 0.054 | 12 | yes | -6.77e-05 | -0.000142 | -1.89e-05 | 7 | yes | -3.12e-05 | -0.000102 | 3.13e-05 | 8 | yes | 0.000214 | 2.35e-05 | 0.000521 | 4 | yes | 1.53e-06 | 0 | 4.58e-06 | 1 | yes | 2.02e-06 | 0 | 6.05e-06 | 1 | yes |
| recency-a0-b00.8-Binf-P0 | A | -0.000136 | -0.000402 | 6.03e-05 | 13 | yes | -3.7e-06 | -1.24e-05 | 4.11e-06 | 9 | yes | -0.016 | -0.0531 | 0.017 | 9 | yes | -6.4e-05 | -0.000153 | -8.89e-06 | 3 | yes | -4.54e-05 | -0.000127 | 1.74e-05 | 10 | yes | -4.57e-05 | -0.000296 | 0.000186 | 1 | yes | 1.71e-06 | 0 | 5.12e-06 | 1 | yes | 2.26e-06 | 0 | 6.77e-06 | 1 | yes |
| recency-a0-b00.8-Binf-P1 | A | -0.000103 | -0.000347 | 8.99e-05 | 9 | yes | -1.94e-06 | -2.09e-05 | 2.1e-05 | 9 | yes | -0.0116 | -0.064 | 0.0429 | 9 | yes | -6.91e-05 | -0.000136 | -2.11e-05 | 5 | yes | -3.72e-05 | -0.000116 | 2.92e-05 | 8 | yes | 0.000166 | -4.93e-05 | 0.00046 | 4 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P0 | A | 0.0296 | 0.0237 | 0.0355 | 20 | yes | 0.0021 | 0.0012 | 0.0031 | 18 | yes | 2.3873 | 1.5124 | 3.2318 | 18 | yes | 0.0297 | 0.0253 | 0.034 | 20 | yes | 0.011 | 0.0087 | 0.0133 | 20 | yes | 0.0101 | 0.0043 | 0.0154 | 16 | yes | 0.0004 | 0.000183 | 0.000639 | 13 | yes | 0.000491 | 0.000204 | 0.000803 | 13 | yes |
| recency-a0.05-b00.2-B3-P1 | A | 0.0267 | 0.021 | 0.0323 | 20 | yes | 0.0015 | 0.000731 | 0.0024 | 17 | yes | 1.9156 | 1.0259 | 2.7703 | 17 | yes | 0.0265 | 0.0225 | 0.0304 | 20 | yes | 0.0099 | 0.0077 | 0.0121 | 20 | yes | 0.0082 | 0.0025 | 0.0137 | 15 | yes | 0.000309 | 0.000119 | 0.000531 | 14 | yes | 0.000365 | 0.000125 | 0.000647 | 12 | yes |
| recency-a0.05-b00.2-B6-P0 | A | 0.0208 | 0.0158 | 0.0257 | 20 | yes | 0.002 | 0.0012 | 0.0028 | 19 | yes | 2.401 | 1.7034 | 3.0703 | 19 | yes | 0.0203 | 0.017 | 0.0238 | 20 | yes | 0.0077 | 0.0059 | 0.0096 | 19 | yes | 0.0116 | 0.0071 | 0.0161 | 18 | yes | 0.000467 | 0.000207 | 0.000766 | 13 | yes | 0.000535 | 0.000217 | 0.000909 | 12 | yes |
| recency-a0.05-b00.2-B6-P1 | A | 0.0194 | 0.0148 | 0.024 | 20 | yes | 0.0018 | 0.0011 | 0.0027 | 19 | yes | 2.2571 | 1.5789 | 2.9034 | 19 | yes | 0.0186 | 0.0154 | 0.0221 | 20 | yes | 0.0072 | 0.0054 | 0.009 | 20 | yes | 0.0116 | 0.0072 | 0.0162 | 18 | yes | 0.000504 | 0.000239 | 0.000806 | 14 | yes | 0.000599 | 0.000261 | 0.000995 | 13 | yes |
| recency-a0.05-b00.2-Binf-P0 | A | 0.0202 | 0.0152 | 0.0252 | 20 | yes | 0.002 | 0.0013 | 0.0028 | 19 | yes | 2.5723 | 1.9113 | 3.2421 | 19 | yes | 0.0201 | 0.0167 | 0.0236 | 20 | yes | 0.0075 | 0.0056 | 0.0094 | 19 | yes | 0.0127 | 0.0082 | 0.0175 | 18 | yes | 0.000456 | 0.000185 | 0.000766 | 16 | yes | 0.00052 | 0.000189 | 0.000904 | 15 | yes |
| recency-a0.05-b00.2-Binf-P1 | A | 0.0189 | 0.0143 | 0.0235 | 20 | yes | 0.0019 | 0.0011 | 0.0027 | 18 | yes | 2.3527 | 1.6246 | 3.0493 | 18 | yes | 0.0183 | 0.015 | 0.0218 | 20 | yes | 0.0071 | 0.0053 | 0.0089 | 20 | yes | 0.0119 | 0.0074 | 0.0166 | 17 | yes | 0.000416 | 0.00015 | 0.000728 | 15 | yes | 0.000505 | 0.000161 | 0.000913 | 14 | yes |
| recency-a0.05-b00.8-B3-P0 | A | 0.0178 | 0.0136 | 0.0222 | 20 | yes | 0.000681 | 0.000333 | 0.0011 | 16 | yes | 1.1222 | 0.6066 | 1.6251 | 16 | yes | 0.0187 | 0.0159 | 0.0215 | 20 | yes | 0.0066 | 0.005 | 0.0084 | 20 | yes | 0.0044 | 0.0011 | 0.0077 | 14 | yes | 0.0001 | -8.37e-06 | 0.000216 | 11 | yes | 9.73e-05 | -3.62e-05 | 0.000238 | 10 | yes |
| recency-a0.05-b00.8-B3-P1 | A | 0.0157 | 0.012 | 0.0195 | 20 | yes | 0.000524 | 0.00025 | 0.000787 | 16 | yes | 0.9397 | 0.4217 | 1.4182 | 16 | yes | 0.016 | 0.0137 | 0.0184 | 20 | yes | 0.0058 | 0.0043 | 0.0074 | 20 | yes | 0.004 | 0.0012 | 0.0069 | 13 | yes | 2.85e-05 | -2.89e-05 | 8.05e-05 | 10 | yes | 3.95e-08 | -6.34e-05 | 5.23e-05 | 8 | yes |
| recency-a0.05-b00.8-B6-P0 | A | 0.0123 | 0.0091 | 0.0156 | 18 | yes | 0.000637 | 0.000373 | 0.000887 | 18 | yes | 1.2224 | 0.7774 | 1.6278 | 18 | yes | 0.0126 | 0.0106 | 0.0147 | 20 | yes | 0.0046 | 0.0033 | 0.0058 | 19 | yes | 0.006 | 0.0032 | 0.0086 | 17 | yes | 0.000157 | 3.72e-05 | 0.000327 | 13 | yes | 0.000159 | 5.94e-06 | 0.000374 | 11 | yes |
| recency-a0.05-b00.8-B6-P1 | A | 0.0108 | 0.0079 | 0.0136 | 18 | yes | 0.000504 | 0.000201 | 0.000801 | 17 | yes | 0.9249 | 0.4406 | 1.3612 | 17 | yes | 0.0108 | 0.0089 | 0.0126 | 20 | yes | 0.004 | 0.0029 | 0.0051 | 19 | yes | 0.0041 | 0.0013 | 0.0067 | 18 | yes | 4.72e-05 | -1.77e-05 | 0.00012 | 13 | yes | 2.59e-05 | -5.39e-05 | 0.000124 | 9 | yes |
| recency-a0.05-b00.8-Binf-P0 | A | 0.0119 | 0.0086 | 0.0152 | 18 | yes | 0.000669 | 0.000392 | 0.000936 | 17 | yes | 1.1747 | 0.7042 | 1.6042 | 17 | yes | 0.0125 | 0.0105 | 0.0146 | 20 | yes | 0.0045 | 0.0032 | 0.0058 | 19 | yes | 0.0051 | 0.0019 | 0.008 | 16 | yes | 0.000101 | -1.17e-06 | 0.000206 | 13 | yes | 8e-05 | -4.65e-05 | 0.000211 | 11 | yes |
| recency-a0.05-b00.8-Binf-P1 | A | 0.0106 | 0.0077 | 0.0134 | 18 | yes | 0.000522 | 0.000211 | 0.000833 | 17 | yes | 0.8813 | 0.3425 | 1.3792 | 17 | yes | 0.0107 | 0.0089 | 0.0127 | 20 | yes | 0.004 | 0.0028 | 0.0051 | 19 | yes | 0.0038 | 0.000743 | 0.0065 | 16 | yes | 4.87e-05 | -2.33e-05 | 0.000131 | 9 | yes | 5.02e-05 | -4.14e-05 | 0.000158 | 8 | yes |
| recency-a0.3-b00.2-B3-P0 | A | 0.0365 | 0.0303 | 0.0427 | 20 | yes | 0.0024 | 0.0015 | 0.0033 | 20 | yes | 2.7162 | 2.0136 | 3.4184 | 20 | yes | 0.0371 | 0.0323 | 0.0418 | 20 | yes | 0.0129 | 0.0107 | 0.0153 | 20 | yes | 0.0134 | 0.0085 | 0.0182 | 18 | yes | 0.000517 | 0.000253 | 0.000823 | 16 | yes | 0.000619 | 0.000275 | 0.001 | 15 | yes |
| recency-a0.3-b00.2-B3-P1 | A | 0.0315 | 0.0259 | 0.037 | 20 | yes | 0.0016 | 0.000763 | 0.0024 | 17 | yes | 1.9441 | 1.0978 | 2.7522 | 17 | yes | 0.0321 | 0.0279 | 0.0363 | 20 | yes | 0.011 | 0.0089 | 0.0131 | 20 | yes | 0.0092 | 0.0035 | 0.0144 | 17 | yes | 0.00028 | 8.35e-05 | 0.000508 | 13 | yes | 0.000311 | 6.58e-05 | 0.0006 | 10 | yes |
| recency-a0.3-b00.2-B6-P0 | A | 0.0243 | 0.0192 | 0.0294 | 20 | yes | 0.0021 | 0.0012 | 0.003 | 18 | yes | 2.4575 | 1.7008 | 3.1879 | 18 | yes | 0.0245 | 0.0208 | 0.0283 | 20 | yes | 0.0086 | 0.0068 | 0.0105 | 20 | yes | 0.0116 | 0.0074 | 0.016 | 17 | yes | 0.000563 | 0.000318 | 0.000828 | 17 | yes | 0.00064 | 0.000341 | 0.000977 | 16 | yes |
| recency-a0.3-b00.2-B6-P1 | A | 0.0213 | 0.0167 | 0.026 | 20 | yes | 0.0017 | 0.000939 | 0.0027 | 19 | yes | 2.1096 | 1.3861 | 2.8357 | 19 | yes | 0.0217 | 0.0182 | 0.0253 | 20 | yes | 0.0075 | 0.0058 | 0.0093 | 20 | yes | 0.01 | 0.0062 | 0.0138 | 17 | yes | 0.000445 | 0.000216 | 0.000702 | 15 | yes | 0.000516 | 0.000233 | 0.000836 | 14 | yes |
| recency-a0.3-b00.2-Binf-P0 | A | 0.0233 | 0.0185 | 0.0281 | 20 | yes | 0.0022 | 0.0012 | 0.0036 | 20 | yes | 2.5472 | 1.8523 | 3.3387 | 20 | yes | 0.0234 | 0.0199 | 0.027 | 20 | yes | 0.0083 | 0.0065 | 0.0101 | 20 | yes | 0.012 | 0.0081 | 0.0161 | 18 | yes | 0.000499 | 0.000229 | 0.000794 | 14 | yes | 0.000527 | 0.000231 | 0.000863 | 13 | yes |
| recency-a0.3-b00.2-Binf-P1 | A | 0.0205 | 0.0163 | 0.0249 | 20 | yes | 0.0019 | 0.000781 | 0.0033 | 19 | yes | 2.0479 | 1.2816 | 2.929 | 19 | yes | 0.0211 | 0.0177 | 0.0247 | 20 | yes | 0.0073 | 0.0057 | 0.009 | 20 | yes | 0.0096 | 0.0058 | 0.0137 | 18 | yes | 0.000497 | 0.000177 | 0.000886 | 14 | yes | 0.000516 | 0.000172 | 0.000923 | 14 | yes |
| recency-a0.3-b00.8-B3-P0 | A | 0.0339 | 0.0282 | 0.0397 | 20 | yes | 0.0019 | 0.0012 | 0.0027 | 20 | yes | 2.3554 | 1.6962 | 3.0299 | 20 | yes | 0.0352 | 0.0307 | 0.0398 | 20 | yes | 0.012 | 0.0099 | 0.0143 | 20 | yes | 0.0112 | 0.0065 | 0.016 | 17 | yes | 0.000395 | 0.000165 | 0.00067 | 15 | yes | 0.000451 | 0.000164 | 0.000792 | 14 | yes |
| recency-a0.3-b00.8-B3-P1 | A | 0.0286 | 0.0234 | 0.0336 | 20 | yes | 0.0013 | 0.000593 | 0.0021 | 18 | yes | 1.7734 | 0.9878 | 2.5289 | 18 | yes | 0.0301 | 0.0263 | 0.034 | 20 | yes | 0.01 | 0.0081 | 0.0119 | 20 | yes | 0.0074 | 0.0021 | 0.0124 | 15 | yes | 0.00017 | 3.05e-05 | 0.000348 | 13 | yes | 0.000181 | 1.63e-06 | 0.000403 | 10 | yes |
| recency-a0.3-b00.8-B6-P0 | A | 0.0229 | 0.0183 | 0.0275 | 20 | yes | 0.0016 | 0.000955 | 0.0024 | 17 | yes | 2.0658 | 1.3427 | 2.7571 | 17 | yes | 0.0234 | 0.0199 | 0.0268 | 20 | yes | 0.0081 | 0.0064 | 0.0098 | 20 | yes | 0.0099 | 0.006 | 0.0139 | 17 | yes | 0.0004 | 0.000196 | 0.000647 | 14 | yes | 0.000458 | 0.000208 | 0.000764 | 14 | yes |
| recency-a0.3-b00.8-B6-P1 | A | 0.02 | 0.0159 | 0.0243 | 20 | yes | 0.0013 | 0.00066 | 0.002 | 17 | yes | 1.7206 | 1.0744 | 2.3602 | 17 | yes | 0.0205 | 0.0173 | 0.0239 | 20 | yes | 0.007 | 0.0054 | 0.0087 | 20 | yes | 0.0076 | 0.0043 | 0.0107 | 17 | yes | 0.000243 | 0.000109 | 0.000402 | 15 | yes | 0.000278 | 0.000116 | 0.000468 | 14 | yes |
| recency-a0.3-b00.8-Binf-P0 | A | 0.0214 | 0.0171 | 0.0257 | 20 | yes | 0.0017 | 0.000991 | 0.0026 | 19 | yes | 2.2109 | 1.5968 | 2.8555 | 19 | yes | 0.0219 | 0.0188 | 0.0249 | 20 | yes | 0.0076 | 0.006 | 0.0092 | 20 | yes | 0.0103 | 0.007 | 0.0135 | 18 | yes | 0.000401 | 0.000167 | 0.00066 | 12 | yes | 0.000397 | 0.00014 | 0.000696 | 10 | yes |
| recency-a0.3-b00.8-Binf-P1 | A | 0.0188 | 0.0152 | 0.0226 | 20 | yes | 0.0013 | 0.000596 | 0.0022 | 19 | yes | 1.6686 | 1.0543 | 2.3349 | 19 | yes | 0.0196 | 0.0167 | 0.0224 | 20 | yes | 0.0066 | 0.0052 | 0.0081 | 20 | yes | 0.0075 | 0.0045 | 0.0106 | 18 | yes | 0.000386 | 0.000147 | 0.000659 | 13 | yes | 0.000384 | 0.000118 | 0.00071 | 13 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | A | 0.0041 | 0.0011 | 0.0071 | 14 | yes | 0.0078 | 0.0036 | 0.0126 | 16 | yes | 1.2878 | 0.6071 | 2.0491 | 16 | yes | 0.0041 | 0.0011 | 0.0071 | 14 | yes | 0.0025 | 0.0013 | 0.0038 | 13 | yes | 0.0049 | 0.0025 | 0.0076 | 13 | yes | 0.0025 | 0.000972 | 0.0043 | 12 | yes | 0.0031 | 0.0011 | 0.0054 | 10 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | A | 0.004 | 0.0015 | 0.0066 | 14 | yes | 0.0052 | 0.0023 | 0.0084 | 11 | yes | 0.8546 | 0.3849 | 1.3543 | 11 | yes | 0.004 | 0.0015 | 0.0066 | 14 | yes | 0.0022 | 0.001 | 0.0035 | 14 | yes | 0.0036 | 0.0016 | 0.0057 | 10 | yes | 0.0017 | 0.000594 | 0.0031 | 8 | yes | 0.0021 | 0.000773 | 0.0036 | 8 | yes |


## [exploratory] C vs B (positive = C better)


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | B | 0.0038 | 0.0021 | 0.0056 | 18 | yes | 9.92e-05 | 1.4e-05 | 0.000182 | 14 | yes | 0.2109 | -0.0036 | 0.4147 | 14 | yes | 0.0033 | 0.0026 | 0.0042 | 20 | yes | 0.0014 | 0.000712 | 0.0022 | 17 | yes | 0.000989 | -0.000619 | 0.0025 | 14 | yes | 7.81e-06 | -2.31e-05 | 3.75e-05 | 5 | yes | 1.96e-05 | -5.76e-06 | 5.27e-05 | 4 | yes |
| betabern-s2-m00.2-Binf-P1 | B | 0.0037 | 0.0022 | 0.0053 | 18 | yes | 0.000135 | 5.84e-05 | 0.00022 | 14 | yes | 0.3255 | 0.1449 | 0.5285 | 14 | yes | 0.0032 | 0.0026 | 0.0039 | 20 | yes | 0.0013 | 0.000708 | 0.002 | 17 | yes | 0.0024 | 0.0011 | 0.0038 | 12 | yes | 1.22e-05 | -1.71e-06 | 3.02e-05 | 3 | yes | 1.64e-05 | -2.26e-06 | 3.99e-05 | 3 | yes |
| betabern-s2-m00.5-Binf-P0 | B | 0.0037 | 0.002 | 0.0055 | 17 | yes | 0.000117 | 4.7e-05 | 0.000191 | 14 | yes | 0.2732 | 0.1005 | 0.4493 | 14 | yes | 0.0033 | 0.0027 | 0.004 | 20 | yes | 0.0014 | 0.000678 | 0.0022 | 16 | yes | 0.0013 | 3.19e-05 | 0.0028 | 12 | yes | -6.78e-06 | -2.05e-05 | 7.01e-06 | 2 | yes | -8.77e-06 | -2.29e-05 | 3.42e-06 | 1 | yes |
| betabern-s2-m00.5-Binf-P1 | B | 0.0033 | 0.0018 | 0.0049 | 16 | yes | 0.000108 | 1.55e-05 | 0.000213 | 13 | yes | 0.2948 | 0.0693 | 0.5286 | 13 | yes | 0.0031 | 0.0026 | 0.0038 | 20 | yes | 0.0012 | 0.000586 | 0.0019 | 16 | yes | 0.0016 | 0.000365 | 0.0029 | 13 | yes | 4.17e-06 | -1.83e-05 | 2.77e-05 | 3 | yes | -4.06e-06 | -2.92e-05 | 2.31e-05 | 1 | yes |
| betabern-s2-m00.8-Binf-P0 | B | 0.0034 | 0.0019 | 0.0051 | 17 | yes | 0.000109 | 3.25e-05 | 0.000191 | 13 | yes | 0.2416 | 0.0485 | 0.4486 | 13 | yes | 0.0031 | 0.0026 | 0.0038 | 20 | yes | 0.0013 | 0.000625 | 0.002 | 17 | yes | 0.0019 | 0.000606 | 0.0033 | 14 | yes | 2.14e-05 | -1.95e-06 | 4.94e-05 | 5 | yes | 1.72e-05 | -1.03e-05 | 5.3e-05 | 3 | yes |
| betabern-s2-m00.8-Binf-P1 | B | 0.0031 | 0.0017 | 0.0046 | 17 | yes | 0.00012 | 3.57e-05 | 0.000216 | 14 | yes | 0.2827 | 0.1106 | 0.4626 | 14 | yes | 0.003 | 0.0024 | 0.0036 | 20 | yes | 0.0012 | 0.000568 | 0.0018 | 17 | yes | 0.0014 | 0.000181 | 0.0027 | 11 | yes | 7.19e-06 | -2.18e-05 | 3.45e-05 | 4 | yes | 1.14e-05 | -6.12e-06 | 3.63e-05 | 2 | yes |
| betabern-s20-m00.2-Binf-P0 | B | 0.0042 | 0.0022 | 0.0062 | 16 | yes | 0.000195 | 9.1e-05 | 0.000305 | 15 | yes | 0.4104 | 0.1777 | 0.6407 | 15 | yes | 0.004 | 0.0033 | 0.0048 | 20 | yes | 0.0016 | 0.000779 | 0.0024 | 16 | yes | 0.0029 | 0.0011 | 0.0049 | 14 | yes | 3.07e-05 | 7.55e-06 | 5.72e-05 | 7 | yes | 3.59e-05 | 6.63e-06 | 7.06e-05 | 6 | yes |
| betabern-s20-m00.2-Binf-P1 | B | 0.0037 | 0.0019 | 0.0055 | 15 | yes | 0.000237 | 9.96e-05 | 0.00043 | 15 | yes | 0.4578 | 0.2271 | 0.7043 | 15 | yes | 0.0038 | 0.0031 | 0.0046 | 20 | yes | 0.0014 | 0.000629 | 0.0021 | 15 | yes | 0.0024 | 0.001 | 0.004 | 12 | yes | 8.45e-05 | 1.43e-06 | 0.000231 | 5 | yes | 9.93e-05 | -1.84e-06 | 0.000277 | 4 | yes |
| betabern-s20-m00.5-Binf-P0 | B | 0.0031 | 0.0016 | 0.0046 | 15 | yes | 6.25e-05 | -4.59e-06 | 0.000127 | 15 | yes | 0.1667 | -0.0196 | 0.3459 | 15 | yes | 0.0029 | 0.0023 | 0.0035 | 20 | yes | 0.0011 | 0.000531 | 0.0018 | 15 | yes | 0.000805 | -0.000618 | 0.0021 | 13 | yes | 2.04e-07 | -2.98e-05 | 2.92e-05 | 4 | yes | 7.09e-06 | -1.68e-05 | 3.86e-05 | 3 | yes |
| betabern-s20-m00.5-Binf-P1 | B | 0.0026 | 0.0014 | 0.0039 | 16 | yes | 8.02e-05 | 7.62e-06 | 0.000155 | 13 | yes | 0.1721 | -0.0397 | 0.3799 | 13 | yes | 0.0028 | 0.0023 | 0.0033 | 20 | yes | 0.000945 | 0.000394 | 0.0015 | 13 | yes | 0.0013 | 0.000147 | 0.0025 | 12 | yes | -1.47e-05 | -4.64e-05 | 1.23e-05 | 4 | yes | -1.51e-05 | -4.59e-05 | 8.25e-06 | 2 | yes |
| betabern-s20-m00.8-Binf-P0 | B | 0.002 | 0.000741 | 0.0033 | 13 | yes | 9.13e-05 | -1.12e-06 | 0.00019 | 10 | yes | 0.1701 | -0.07 | 0.4105 | 10 | yes | 0.0017 | 0.0013 | 0.0022 | 20 | yes | 0.000698 | 0.000197 | 0.0012 | 13 | yes | 0.0015 | -0.000159 | 0.0031 | 12 | yes | 7.08e-06 | -8.01e-06 | 2.69e-05 | 3 | yes | 3.15e-06 | -1.31e-05 | 2.62e-05 | 2 | yes |
| betabern-s20-m00.8-Binf-P1 | B | 0.0016 | 0.000524 | 0.0027 | 14 | yes | 0.000131 | 2.41e-05 | 0.00026 | 13 | yes | 0.267 | 0.0361 | 0.5072 | 13 | yes | 0.0017 | 0.0013 | 0.0021 | 20 | yes | 0.00056 | 0.000116 | 0.001 | 11 | yes | 0.0017 | 0.000457 | 0.003 | 11 | yes | 1.31e-06 | -3.35e-05 | 3.45e-05 | 5 | yes | 1.36e-05 | -2.41e-05 | 5.03e-05 | 5 | yes |
| lapse-s2-m00.5-Binf-P0 | B | 0.0027 | 0.0012 | 0.0044 | 13 | yes | 0.000208 | -0.000114 | 0.000612 | 8 | yes | 0.1653 | -0.3176 | 0.6674 | 8 | yes | 0.0022 | 0.0017 | 0.0027 | 20 | yes | 0.0012 | 0.000526 | 0.0019 | 14 | yes | 0.0014 | -0.0017 | 0.0047 | 11 | yes | 5.32e-06 | -4.04e-05 | 4.71e-05 | 5 | yes | 1.45e-05 | -1.78e-05 | 5.68e-05 | 3 | yes |
| lapse-s2-m00.5-Binf-P1 | B | 0.0021 | 0.000732 | 0.0037 | 13 | yes | 0.000289 | -5.92e-05 | 0.000752 | 10 | yes | 0.338 | -0.1394 | 0.8672 | 10 | yes | 0.0022 | 0.0017 | 0.0028 | 20 | yes | 0.000963 | 0.000353 | 0.0016 | 12 | yes | 0.0026 | -0.000384 | 0.0061 | 11 | yes | -1.93e-06 | -5.6e-05 | 4.93e-05 | 7 | yes | 2.51e-05 | -9.77e-06 | 6.84e-05 | 6 | yes |
| recency-a0-b00.2-B3-P0 | B | 0.0012 | 0.000427 | 0.0019 | 15 | yes | 0.0005 | 9.78e-05 | 0.0011 | 13 | yes | 0.5326 | 0.1511 | 1.0134 | 13 | yes | 0.0014 | 0.001 | 0.0021 | 20 | yes | 0.000353 | 0.000145 | 0.000558 | 15 | yes | 0.0033 | 0.0014 | 0.0054 | 14 | yes | 5.93e-05 | 2.57e-06 | 0.000131 | 5 | yes | 7.13e-05 | 7.38e-06 | 0.000158 | 5 | yes |
| recency-a0-b00.2-B3-P1 | B | 0.0011 | 0.00042 | 0.0018 | 15 | yes | 0.000409 | 9.46e-05 | 0.000839 | 16 | yes | 0.513 | 0.1355 | 0.9089 | 16 | yes | 0.0014 | 0.0011 | 0.0018 | 20 | yes | 0.000334 | 0.000139 | 0.000533 | 15 | yes | 0.0026 | 0.000657 | 0.0048 | 13 | yes | 2.24e-05 | -4.91e-05 | 0.000103 | 7 | yes | 2.23e-05 | -6.86e-05 | 0.000123 | 6 | yes |
| recency-a0-b00.2-B6-P0 | B | 0.000994 | 0.000511 | 0.0015 | 17 | yes | 0.000165 | 1.32e-05 | 0.000329 | 14 | yes | 0.3895 | 0.0649 | 0.7127 | 14 | yes | 0.000929 | 0.000759 | 0.0011 | 20 | yes | 0.000286 | 0.000127 | 0.000456 | 15 | yes | 0.0023 | 0.000383 | 0.0043 | 11 | yes | 3.15e-05 | -7.16e-06 | 9.26e-05 | 5 | yes | 3.84e-05 | -1.08e-05 | 0.000114 | 5 | yes |
| recency-a0-b00.2-B6-P1 | B | 0.000982 | 0.000467 | 0.0015 | 16 | yes | 0.00018 | -1.02e-05 | 0.000407 | 12 | yes | 0.2854 | -0.0063 | 0.6011 | 12 | yes | 0.000925 | 0.000765 | 0.0011 | 20 | yes | 0.000273 | 0.00011 | 0.000446 | 15 | yes | 0.002 | 0.000166 | 0.0037 | 12 | yes | 3.4e-06 | -1.45e-05 | 2.37e-05 | 3 | yes | 6.7e-06 | -1.91e-05 | 3.52e-05 | 3 | yes |
| recency-a0-b00.2-Binf-P0 | B | 0.0011 | 0.000589 | 0.0016 | 19 | yes | 1.59e-05 | -5.19e-05 | 8.86e-05 | 10 | yes | 0.0303 | -0.1612 | 0.2255 | 10 | yes | 0.00081 | 0.000674 | 0.000947 | 20 | yes | 0.00029 | 0.000131 | 0.000463 | 15 | yes | 0.000725 | -0.000556 | 0.002 | 8 | yes | -3.46e-07 | -6.06e-06 | 5.35e-06 | 2 | yes | -1.19e-06 | -9.97e-06 | 7.18e-06 | 2 | yes |
| recency-a0-b00.2-Binf-P1 | B | 0.0011 | 0.000599 | 0.0016 | 18 | yes | 3.58e-05 | -5.07e-05 | 0.000139 | 7 | yes | 0.054 | -0.1507 | 0.2939 | 7 | yes | 0.000824 | 0.000689 | 0.000962 | 20 | yes | 0.000299 | 0.000148 | 0.000464 | 16 | yes | 0.0011 | -0.000383 | 0.0026 | 11 | yes | -1.56e-05 | -3.78e-05 | 1.05e-07 | 1 | yes | -1.97e-05 | -4.96e-05 | 2.05e-06 | 1 | yes |
| recency-a0-b00.8-B3-P0 | B | 0.0016 | 0.000782 | 0.0024 | 15 | yes | 0.000274 | 0.000113 | 0.000485 | 16 | yes | 0.4558 | 0.205 | 0.7279 | 16 | yes | 0.0012 | 0.00095 | 0.0016 | 20 | yes | 0.000364 | 0.000149 | 0.000585 | 16 | yes | 0.0026 | 0.000955 | 0.0044 | 15 | yes | 8.56e-05 | -4.49e-06 | 0.000244 | 5 | yes | 9.64e-05 | -9.29e-06 | 0.000288 | 4 | yes |
| recency-a0-b00.8-B3-P1 | B | 0.0017 | 0.000909 | 0.0025 | 14 | yes | 0.000167 | -0.000137 | 0.000432 | 13 | yes | 0.3799 | -0.0262 | 0.772 | 13 | yes | 0.0013 | 0.000967 | 0.0016 | 20 | yes | 0.000415 | 0.000205 | 0.000628 | 15 | yes | 0.0022 | 0.000211 | 0.0042 | 14 | yes | -3.57e-05 | -0.000176 | 4.97e-05 | 5 | yes | -5.12e-05 | -0.000216 | 4.61e-05 | 4 | yes |
| recency-a0-b00.8-B6-P0 | B | 0.0013 | 0.00071 | 0.002 | 16 | yes | 0.000215 | 1.37e-05 | 0.000472 | 12 | yes | 0.2818 | 0.0415 | 0.5405 | 12 | yes | 0.00094 | 0.000743 | 0.0012 | 20 | yes | 0.000315 | 0.000151 | 0.000476 | 17 | yes | 0.0024 | 0.000731 | 0.0041 | 13 | yes | 9.73e-05 | 6.96e-06 | 0.000255 | 6 | yes | 0.000121 | 5.23e-06 | 0.000318 | 5 | yes |
| recency-a0-b00.8-B6-P1 | B | 0.0014 | 0.000751 | 0.002 | 14 | yes | 0.000135 | 9.82e-06 | 0.000281 | 12 | yes | 0.1846 | -0.0531 | 0.4318 | 12 | yes | 0.000941 | 0.00071 | 0.0012 | 20 | yes | 0.000336 | 0.000179 | 0.00049 | 17 | yes | 0.0014 | 5.59e-06 | 0.0029 | 11 | yes | 2.33e-05 | 6.48e-07 | 5.06e-05 | 5 | yes | 2.7e-05 | -1.65e-06 | 6.33e-05 | 4 | yes |
| recency-a0-b00.8-Binf-P0 | B | 0.0012 | 0.000598 | 0.0017 | 16 | yes | 0.000197 | 3.4e-05 | 0.000398 | 11 | yes | 0.235 | -0.0002 | 0.4837 | 11 | yes | 0.000831 | 0.000647 | 0.001 | 20 | yes | 0.000281 | 0.000125 | 0.000428 | 18 | yes | 0.0012 | -0.000221 | 0.0027 | 11 | yes | 1.42e-05 | -4.93e-06 | 3.6e-05 | 6 | yes | 1.98e-05 | -5.89e-07 | 4.63e-05 | 5 | yes |
| recency-a0-b00.8-Binf-P1 | B | 0.0012 | 0.000687 | 0.0018 | 15 | yes | 0.000172 | 2.59e-05 | 0.000338 | 12 | yes | 0.2414 | -0.0327 | 0.5235 | 12 | yes | 0.000857 | 0.000648 | 0.0011 | 20 | yes | 0.00031 | 0.000166 | 0.000447 | 18 | yes | 0.0016 | 4.13e-05 | 0.0033 | 12 | yes | 8.82e-05 | 5.93e-06 | 0.00024 | 5 | yes | 0.000106 | 3.38e-06 | 0.000295 | 4 | yes |
| recency-a0.05-b00.2-B3-P0 | B | 0.0116 | 0.0092 | 0.0142 | 20 | yes | 0.000479 | 0.000104 | 0.000905 | 14 | yes | 0.7875 | 0.2604 | 1.3231 | 14 | yes | 0.0123 | 0.0106 | 0.0141 | 20 | yes | 0.0041 | 0.0032 | 0.005 | 20 | yes | 0.0032 | -0.000361 | 0.0067 | 12 | yes | 9.68e-05 | -1.66e-05 | 0.000262 | 9 | yes | 0.000105 | -2.85e-05 | 0.000307 | 8 | yes |
| recency-a0.05-b00.2-B3-P1 | B | 0.0107 | 0.0084 | 0.0132 | 20 | yes | 0.000422 | 8.33e-05 | 0.000776 | 15 | yes | 0.8695 | 0.3887 | 1.3471 | 15 | yes | 0.011 | 0.0094 | 0.0125 | 20 | yes | 0.0037 | 0.0028 | 0.0047 | 20 | yes | 0.0037 | 0.000324 | 0.0074 | 14 | yes | 0.000128 | 2.56e-06 | 0.000307 | 8 | yes | 0.00013 | -1.26e-05 | 0.000347 | 7 | yes |
| recency-a0.05-b00.2-B6-P0 | B | 0.0096 | 0.0074 | 0.0119 | 20 | yes | 0.000203 | 1.47e-05 | 0.000378 | 15 | yes | 0.4011 | 0.0242 | 0.7367 | 15 | yes | 0.0088 | 0.0075 | 0.0102 | 20 | yes | 0.0032 | 0.0025 | 0.0041 | 20 | yes | 0.0026 | 0.000433 | 0.0049 | 15 | yes | 1.67e-05 | -8.34e-06 | 4.75e-05 | 5 | yes | 1.66e-05 | -4.39e-06 | 4.69e-05 | 4 | yes |
| recency-a0.05-b00.2-B6-P1 | B | 0.009 | 0.007 | 0.011 | 20 | yes | 0.000212 | 8.18e-05 | 0.000356 | 13 | yes | 0.4342 | 0.1407 | 0.7421 | 13 | yes | 0.0082 | 0.007 | 0.0095 | 20 | yes | 0.003 | 0.0023 | 0.0038 | 20 | yes | 0.003 | 0.00099 | 0.0053 | 11 | yes | 1.4e-05 | -1.96e-05 | 4.87e-05 | 5 | yes | 7.39e-06 | -3.08e-05 | 4.48e-05 | 4 | yes |
| recency-a0.05-b00.2-Binf-P0 | B | 0.0093 | 0.007 | 0.0116 | 20 | yes | 0.000214 | 0.000109 | 0.000334 | 16 | yes | 0.5052 | 0.2892 | 0.7265 | 16 | yes | 0.0087 | 0.0073 | 0.0101 | 20 | yes | 0.0031 | 0.0023 | 0.004 | 20 | yes | 0.0025 | 0.000731 | 0.0046 | 14 | yes | 3.32e-05 | 4.82e-06 | 6.91e-05 | 8 | yes | 4.55e-05 | 8.69e-06 | 9.1e-05 | 8 | yes |
| recency-a0.05-b00.2-Binf-P1 | B | 0.0089 | 0.0069 | 0.0109 | 20 | yes | 0.000211 | 0.000115 | 0.000324 | 18 | yes | 0.4637 | 0.2842 | 0.6568 | 18 | yes | 0.0081 | 0.0068 | 0.0095 | 20 | yes | 0.003 | 0.0022 | 0.0038 | 20 | yes | 0.0027 | 0.0013 | 0.0042 | 16 | yes | 2.28e-05 | 4.91e-06 | 4.41e-05 | 6 | yes | 3.26e-05 | 9.22e-06 | 5.98e-05 | 6 | yes |
| recency-a0.05-b00.8-B3-P0 | B | 0.0081 | 0.0059 | 0.0104 | 20 | yes | 0.000136 | 1.36e-05 | 0.000263 | 14 | yes | 0.3458 | 0.0596 | 0.6401 | 14 | yes | 0.0091 | 0.0078 | 0.0104 | 20 | yes | 0.0028 | 0.002 | 0.0037 | 19 | yes | 0.0014 | -0.000687 | 0.0035 | 14 | yes | -3.03e-06 | -4.47e-05 | 3.6e-05 | 7 | yes | -9.19e-06 | -6.57e-05 | 4.42e-05 | 7 | yes |
| recency-a0.05-b00.8-B3-P1 | B | 0.0072 | 0.0053 | 0.0092 | 20 | yes | 0.000127 | -1.8e-05 | 0.000291 | 13 | yes | 0.4291 | 0.1063 | 0.7695 | 13 | yes | 0.008 | 0.0069 | 0.009 | 20 | yes | 0.0024 | 0.0017 | 0.0032 | 20 | yes | 0.0015 | -0.000578 | 0.0035 | 14 | yes | -2e-05 | -5.87e-05 | 1.74e-05 | 4 | yes | -4.45e-05 | -9.05e-05 | -3.78e-06 | 3 | yes |
| recency-a0.05-b00.8-B6-P0 | B | 0.0065 | 0.0047 | 0.0083 | 19 | yes | 9.5e-05 | -3.69e-05 | 0.000231 | 14 | yes | 0.236 | -0.0549 | 0.513 | 14 | yes | 0.0064 | 0.0055 | 0.0073 | 20 | yes | 0.0021 | 0.0015 | 0.0028 | 19 | yes | 0.0012 | -0.000487 | 0.0029 | 10 | yes | -8.71e-07 | -1.38e-05 | 1.21e-05 | 3 | yes | 1.01e-05 | 0 | 2.4e-05 | 3 | yes |
| recency-a0.05-b00.8-B6-P1 | B | 0.0059 | 0.0043 | 0.0076 | 19 | yes | 0.000136 | 4.43e-06 | 0.000285 | 14 | yes | 0.2929 | -0.0032 | 0.6189 | 14 | yes | 0.0057 | 0.005 | 0.0066 | 20 | yes | 0.0019 | 0.0013 | 0.0026 | 18 | yes | 0.0019 | 0.000301 | 0.0035 | 14 | yes | -8.25e-06 | -5.46e-05 | 2.42e-05 | 5 | yes | -9.97e-06 | -7.16e-05 | 3.37e-05 | 5 | yes |
| recency-a0.05-b00.8-Binf-P0 | B | 0.0063 | 0.0045 | 0.0082 | 20 | yes | 0.000134 | 1.98e-05 | 0.000285 | 14 | yes | 0.2707 | 0.0614 | 0.5008 | 14 | yes | 0.0063 | 0.0053 | 0.0073 | 20 | yes | 0.0021 | 0.0014 | 0.0028 | 20 | yes | 0.0013 | 0.000209 | 0.0024 | 11 | yes | -1.13e-06 | -1.79e-05 | 1.73e-05 | 2 | yes | 4.95e-06 | -1.73e-05 | 2.98e-05 | 2 | yes |
| recency-a0.05-b00.8-Binf-P1 | B | 0.0058 | 0.0041 | 0.0076 | 20 | yes | 0.000146 | -1.63e-06 | 0.000319 | 12 | yes | 0.2437 | -0.028 | 0.5364 | 12 | yes | 0.0056 | 0.0048 | 0.0065 | 20 | yes | 0.0019 | 0.0012 | 0.0026 | 20 | yes | 0.0015 | 6.44e-05 | 0.003 | 14 | yes | -7.46e-06 | -3.44e-05 | 1.64e-05 | 4 | yes | 9.09e-06 | -1.2e-05 | 3.24e-05 | 4 | yes |
| recency-a0.3-b00.2-B3-P0 | B | 0.0183 | 0.0155 | 0.0216 | 20 | yes | 0.000487 | 0.00019 | 0.00085 | 16 | yes | 0.7728 | 0.2823 | 1.2734 | 16 | yes | 0.019 | 0.0169 | 0.0212 | 20 | yes | 0.0063 | 0.0052 | 0.0075 | 20 | yes | 0.0038 | 0.00023 | 0.0076 | 16 | yes | 8.36e-05 | -5.38e-05 | 0.000276 | 9 | yes | 9.59e-05 | -8e-05 | 0.000339 | 8 | yes |
| recency-a0.3-b00.2-B3-P1 | B | 0.0162 | 0.0134 | 0.0192 | 20 | yes | 0.000313 | -7.46e-05 | 0.000742 | 16 | yes | 0.5711 | 0.0273 | 1.1239 | 16 | yes | 0.0171 | 0.0153 | 0.019 | 20 | yes | 0.0054 | 0.0044 | 0.0065 | 20 | yes | 0.0022 | -0.0014 | 0.006 | 14 | yes | 3.94e-05 | -4.26e-05 | 0.000147 | 7 | yes | 3.82e-05 | -6.63e-05 | 0.000182 | 5 | yes |
| recency-a0.3-b00.2-B6-P0 | B | 0.0155 | 0.0127 | 0.0185 | 20 | yes | 0.000412 | 0.000138 | 0.000734 | 17 | yes | 0.7316 | 0.3187 | 1.1236 | 17 | yes | 0.0148 | 0.0127 | 0.0168 | 20 | yes | 0.0051 | 0.0041 | 0.0062 | 20 | yes | 0.0029 | 0.000461 | 0.0053 | 15 | yes | 0.0001 | -3.59e-06 | 0.000266 | 5 | yes | 0.000113 | -2.96e-06 | 0.00031 | 4 | yes |
| recency-a0.3-b00.2-B6-P1 | B | 0.0142 | 0.0117 | 0.017 | 20 | yes | 0.000352 | 0.00014 | 0.000609 | 16 | yes | 0.6107 | 0.2585 | 0.9749 | 16 | yes | 0.0139 | 0.012 | 0.0159 | 20 | yes | 0.0046 | 0.0037 | 0.0056 | 20 | yes | 0.0026 | 0.0011 | 0.0043 | 15 | yes | 2.63e-05 | -1.54e-05 | 9.82e-05 | 3 | yes | 2.49e-05 | -1.17e-05 | 8.56e-05 | 3 | yes |
| recency-a0.3-b00.2-Binf-P0 | B | 0.0152 | 0.0125 | 0.0179 | 20 | yes | 0.000581 | 0.000192 | 0.0011 | 17 | yes | 0.8973 | 0.4801 | 1.3944 | 17 | yes | 0.0141 | 0.0122 | 0.016 | 20 | yes | 0.005 | 0.0041 | 0.006 | 20 | yes | 0.0039 | 0.0019 | 0.0064 | 16 | yes | 5.89e-05 | -2.93e-06 | 0.000152 | 2 | yes | 6.65e-05 | -7.64e-07 | 0.000172 | 2 | yes |
| recency-a0.3-b00.2-Binf-P1 | B | 0.014 | 0.0115 | 0.0167 | 20 | yes | 0.000552 | 0.000147 | 0.0011 | 18 | yes | 0.7832 | 0.3337 | 1.3197 | 18 | yes | 0.0135 | 0.0117 | 0.0153 | 20 | yes | 0.0045 | 0.0036 | 0.0055 | 20 | yes | 0.0044 | 0.0023 | 0.0069 | 17 | yes | 7.81e-05 | 7.98e-06 | 0.000168 | 6 | yes | 9.36e-05 | 1.36e-05 | 0.000197 | 6 | yes |
| recency-a0.3-b00.8-B3-P0 | B | 0.0179 | 0.015 | 0.0212 | 20 | yes | 0.000463 | 0.000183 | 0.000773 | 15 | yes | 0.833 | 0.3402 | 1.3125 | 15 | yes | 0.0189 | 0.0167 | 0.0212 | 20 | yes | 0.0062 | 0.0051 | 0.0075 | 20 | yes | 0.0037 | 0.00038 | 0.0073 | 15 | yes | 7.79e-05 | -5.53e-05 | 0.000261 | 9 | yes | 7.87e-05 | -8.37e-05 | 0.000307 | 8 | yes |
| recency-a0.3-b00.8-B3-P1 | B | 0.0153 | 0.0126 | 0.0182 | 20 | yes | 0.000343 | 4.08e-05 | 0.000683 | 13 | yes | 0.6008 | 0.1282 | 1.0825 | 13 | yes | 0.0168 | 0.015 | 0.0187 | 20 | yes | 0.0052 | 0.0042 | 0.0063 | 20 | yes | 0.003 | 0.000208 | 0.0064 | 13 | yes | 4.39e-05 | -4.13e-05 | 0.000154 | 6 | yes | 5.88e-05 | -5.36e-05 | 0.000208 | 6 | yes |
| recency-a0.3-b00.8-B6-P0 | B | 0.0149 | 0.0122 | 0.0178 | 20 | yes | 0.000301 | 9.87e-05 | 0.000497 | 14 | yes | 0.5906 | 0.2325 | 0.9226 | 14 | yes | 0.0144 | 0.0124 | 0.0165 | 20 | yes | 0.005 | 0.004 | 0.006 | 20 | yes | 0.0029 | 0.0011 | 0.0045 | 14 | yes | 1.47e-06 | -2.85e-05 | 3.08e-05 | 4 | yes | -2.79e-06 | -3.21e-05 | 1.8e-05 | 3 | yes |
| recency-a0.3-b00.8-B6-P1 | B | 0.0138 | 0.0113 | 0.0165 | 20 | yes | 0.000299 | 0.000127 | 0.000483 | 15 | yes | 0.5426 | 0.1936 | 0.8895 | 15 | yes | 0.0136 | 0.0117 | 0.0155 | 20 | yes | 0.0045 | 0.0036 | 0.0056 | 20 | yes | 0.0025 | 0.000573 | 0.0044 | 15 | yes | 1.71e-05 | -1.42e-05 | 5.98e-05 | 3 | yes | 1.52e-05 | -1.05e-05 | 4.94e-05 | 3 | yes |
| recency-a0.3-b00.8-Binf-P0 | B | 0.0142 | 0.0116 | 0.0168 | 20 | yes | 0.000393 | 0.000137 | 0.000748 | 16 | yes | 0.6755 | 0.3467 | 1.0719 | 16 | yes | 0.0135 | 0.0118 | 0.0152 | 20 | yes | 0.0047 | 0.0038 | 0.0057 | 20 | yes | 0.0024 | 0.000666 | 0.0043 | 14 | yes | 3.81e-05 | -1.7e-06 | 0.000103 | 3 | yes | 4.22e-05 | -1.43e-07 | 0.000123 | 2 | yes |
| recency-a0.3-b00.8-Binf-P1 | B | 0.013 | 0.0107 | 0.0156 | 20 | yes | 0.000352 | 0.000128 | 0.000677 | 15 | yes | 0.6197 | 0.2836 | 0.9824 | 15 | yes | 0.0128 | 0.0112 | 0.0144 | 20 | yes | 0.0042 | 0.0033 | 0.0052 | 20 | yes | 0.0032 | 0.0016 | 0.0049 | 15 | yes | 6.45e-05 | 9.94e-06 | 0.000138 | 7 | yes | 8.34e-05 | 1.31e-05 | 0.000184 | 6 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | B | -0.0369 | -0.0409 | -0.0329 | 0 | yes | -0.0393 | -0.0439 | -0.0354 | 0 | yes | -9.1319 | -9.7856 | -8.509 | 0 | yes | -0.0369 | -0.0409 | -0.0329 | 0 | yes | -0.0055 | -0.0073 | -0.0037 | 2 | yes | -0.0405 | -0.0446 | -0.0367 | 0 | yes | -0.0063 | -0.0079 | -0.0049 | 0 | yes | -0.0063 | -0.0079 | -0.0048 | 0 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | B | -0.0324 | -0.037 | -0.0273 | 0 | yes | -0.0391 | -0.0425 | -0.036 | 0 | yes | -9.1707 | -9.8083 | -8.5393 | 0 | yes | -0.0324 | -0.037 | -0.0273 | 0 | yes | -0.0041 | -0.0061 | -0.0022 | 4 | yes | -0.0401 | -0.045 | -0.0357 | 0 | yes | -0.0065 | -0.0077 | -0.0053 | 0 | yes | -0.0068 | -0.0084 | -0.0053 | 0 | yes |


## [exploratory] C vs D belief oracle (positive = C better)


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | D | -0.00093 | -0.0015 | -0.000346 | 6 | yes | -2.66e-05 | -7.67e-05 | 1.53e-05 | 11 | yes | -0.0256 | -0.1354 | 0.0736 | 11 | yes | -0.000942 | -0.0013 | -0.000637 | 0 | yes | -0.000276 | -0.000455 | -9.44e-05 | 5 | yes | -7.81e-05 | -0.000895 | 0.000596 | 7 | yes | 2.51e-07 | -1.84e-05 | 2.52e-05 | 1 | yes | -5.4e-07 | -2.63e-05 | 3.31e-05 | 1 | yes |
| betabern-s2-m00.2-Binf-P1 | D | -0.001 | -0.0015 | -0.000526 | 2 | yes | -2.01e-05 | -7.33e-05 | 2.75e-05 | 11 | yes | 0.0087 | -0.124 | 0.1421 | 11 | yes | -0.000907 | -0.0012 | -0.00067 | 0 | yes | -0.000311 | -0.000468 | -0.000162 | 2 | yes | 0.000229 | -0.000805 | 0.0013 | 9 | yes | -2.92e-06 | -1.57e-05 | 7.13e-06 | 4 | yes | -2.56e-06 | -1.71e-05 | 7.55e-06 | 3 | yes |
| betabern-s2-m00.5-Binf-P0 | D | -0.000613 | -0.0011 | -7.01e-05 | 4 | yes | -3.47e-05 | -9.08e-05 | 9.69e-06 | 8 | yes | -0.0746 | -0.1976 | 0.0435 | 8 | yes | -0.000771 | -0.000951 | -0.000602 | 0 | yes | -0.000172 | -0.000336 | -3.08e-07 | 5 | yes | -0.000706 | -0.0017 | 0.000179 | 5 | yes | -1.24e-05 | -3.12e-05 | 3.77e-06 | 2 | yes | -1.51e-05 | -3.48e-05 | 7.16e-08 | 1 | yes |
| betabern-s2-m00.5-Binf-P1 | D | -0.000891 | -0.0014 | -0.000388 | 3 | yes | -3.73e-05 | -9.35e-05 | 8.03e-06 | 11 | yes | -0.0703 | -0.1847 | 0.0268 | 11 | yes | -0.000744 | -0.000937 | -0.000568 | 0 | yes | -0.000279 | -0.00044 | -0.00012 | 3 | yes | -0.000313 | -0.0013 | 0.000632 | 6 | yes | -1.32e-05 | -3.1e-05 | 3.75e-07 | 2 | yes | -1.98e-05 | -4.21e-05 | -2.77e-06 | 1 | yes |
| betabern-s2-m00.8-Binf-P0 | D | -0.000372 | -0.000971 | 0.000194 | 7 | yes | -1.09e-06 | -4.44e-05 | 5.26e-05 | 8 | yes | -0.0193 | -0.1602 | 0.1397 | 8 | yes | -0.000642 | -0.00086 | -0.000435 | 1 | yes | -0.000119 | -0.00032 | 6.84e-05 | 7 | yes | 0.000647 | -0.000383 | 0.0021 | 8 | yes | 7.62e-06 | -6.73e-06 | 2.65e-05 | 3 | yes | 4.43e-06 | -1.38e-05 | 2.71e-05 | 2 | yes |
| betabern-s2-m00.8-Binf-P1 | D | -0.000596 | -0.0011 | -0.000146 | 6 | yes | -4.02e-05 | -7.03e-05 | -1.43e-05 | 4 | yes | -0.1213 | -0.2011 | -0.0526 | 4 | yes | -0.000642 | -0.000811 | -0.000478 | 0 | yes | -0.000179 | -0.00035 | -2.88e-05 | 6 | yes | -0.000271 | -0.000681 | 0.000166 | 5 | yes | 1.33e-06 | 0 | 3.61e-06 | 2 | yes | 1.36e-06 | 0 | 4.01e-06 | 2 | yes |
| betabern-s20-m00.2-Binf-P0 | D | -0.000872 | -0.0013 | -0.00043 | 4 | yes | -1.79e-05 | -4.48e-05 | 7.15e-06 | 7 | yes | -0.0655 | -0.1344 | 0.0036 | 7 | yes | -0.000697 | -0.000831 | -0.000564 | 0 | yes | -0.000293 | -0.000449 | -0.000142 | 5 | yes | 0.000523 | 1.66e-06 | 0.0011 | 9 | yes | 5.94e-06 | -9.08e-07 | 1.72e-05 | 3 | yes | 7.23e-06 | -1.35e-06 | 2.1e-05 | 3 | yes |
| betabern-s20-m00.2-Binf-P1 | D | -0.001 | -0.0016 | -0.000489 | 6 | yes | -2.37e-05 | -5.23e-05 | 1.75e-06 | 8 | yes | -0.0588 | -0.1322 | 0.0124 | 8 | yes | -0.000736 | -0.000871 | -0.000609 | 0 | yes | -0.000334 | -0.00053 | -0.000151 | 6 | yes | -0.000312 | -0.000975 | 0.000236 | 5 | yes | 4.94e-06 | -9.16e-06 | 2.68e-05 | 1 | yes | 6.08e-06 | -1.3e-05 | 3.51e-05 | 1 | yes |
| betabern-s20-m00.5-Binf-P0 | D | -0.00021 | -0.000641 | 0.000213 | 8 | yes | -1.45e-05 | -4.46e-05 | 1.19e-05 | 12 | yes | -0.0264 | -0.111 | 0.0519 | 12 | yes | -0.000339 | -0.000449 | -0.000248 | 0 | yes | -6.17e-05 | -0.000194 | 7.15e-05 | 8 | yes | -0.000262 | -0.000963 | 0.000307 | 6 | yes | -3.03e-06 | -1.04e-05 | 1.12e-06 | 2 | yes | -4.44e-06 | -1.4e-05 | 6.5e-07 | 1 | yes |
| betabern-s20-m00.5-Binf-P1 | D | -0.000411 | -0.000806 | -2.94e-05 | 6 | yes | -1.07e-05 | -4.12e-05 | 1.86e-05 | 10 | yes | -0.0045 | -0.0811 | 0.0709 | 10 | yes | -0.000346 | -0.000431 | -0.00027 | 0 | yes | -0.000137 | -0.000251 | -2.14e-05 | 5 | yes | 0.000336 | -0.000263 | 0.000985 | 8 | yes | -1.97e-05 | -4.31e-05 | -1.44e-06 | 2 | yes | -2.75e-05 | -5.99e-05 | -2.33e-06 | 2 | yes |
| betabern-s20-m00.8-Binf-P0 | D | -0.000534 | -0.0012 | 0.000119 | 8 | yes | -3.83e-05 | -8.99e-05 | 7.23e-06 | 9 | yes | -0.0708 | -0.1948 | 0.0447 | 9 | yes | -0.000778 | -0.000959 | -0.000613 | 0 | yes | -0.000183 | -0.000425 | 5e-05 | 7 | yes | -0.000383 | -0.0013 | 0.000471 | 6 | yes | -9.65e-06 | -2.27e-05 | 0 | 0 | yes | -1.34e-05 | -3.21e-05 | 0 | 0 | yes |
| betabern-s20-m00.8-Binf-P1 | D | -0.000663 | -0.0013 | -1.91e-05 | 6 | yes | -4.19e-05 | -0.000106 | 6.93e-06 | 6 | yes | -0.0553 | -0.175 | 0.0608 | 6 | yes | -0.000737 | -0.000911 | -0.00058 | 0 | yes | -0.00024 | -0.000509 | 1.13e-06 | 6 | yes | -0.000468 | -0.0014 | 0.000425 | 7 | yes | -2.21e-06 | -1.73e-05 | 1.02e-05 | 3 | yes | -9.48e-06 | -2.83e-05 | 2.58e-06 | 1 | yes |
| lapse-s2-m00.5-Binf-P0 | D | 0.000466 | -0.000472 | 0.0014 | 12 | yes | 5.1e-05 | -9.15e-05 | 0.000233 | 8 | yes | -0.0062 | -0.2915 | 0.3021 | 8 | yes | 0.00059 | 0.000299 | 0.000892 | 16 | yes | 0.000168 | -0.000141 | 0.000474 | 13 | yes | 0.000193 | -0.0019 | 0.0025 | 7 | yes | 3.46e-05 | -1.06e-05 | 9.88e-05 | 3 | yes | 4.55e-05 | -1.16e-05 | 0.000126 | 3 | yes |
| lapse-s2-m00.5-Binf-P1 | D | 0.00038 | -0.000428 | 0.0012 | 12 | yes | -5.65e-05 | -0.00023 | 0.000117 | 10 | yes | -0.1086 | -0.39 | 0.1642 | 10 | yes | 0.000572 | 0.000317 | 0.000845 | 16 | yes | 0.000141 | -0.000102 | 0.000389 | 14 | yes | -0.000715 | -0.0027 | 0.0013 | 7 | yes | -8.66e-06 | -5.48e-05 | 3.28e-05 | 3 | yes | 1.45e-05 | -1.78e-05 | 5.65e-05 | 3 | yes |
| recency-a0-b00.2-B3-P0 | D | -0.000294 | -0.000747 | -1.01e-05 | 8 | yes | -1.24e-05 | -2.2e-05 | -3.35e-06 | 4 | yes | -0.0278 | -0.0624 | 0.0025 | 4 | yes | -0.00022 | -0.000391 | -8.88e-05 | 4 | yes | -0.000116 | -0.00028 | -4.49e-06 | 7 | yes | -7.42e-05 | -0.000286 | 9.83e-05 | 3 | yes | 1.02e-05 | 0 | 3.04e-05 | 2 | yes | 2.17e-07 | 0 | 6.5e-07 | 1 | yes |
| recency-a0-b00.2-B3-P1 | D | -0.000361 | -0.000981 | 6.07e-05 | 9 | yes | -1.24e-06 | -2.04e-05 | 2.12e-05 | 8 | yes | 0.0096 | -0.0505 | 0.0949 | 8 | yes | -0.000261 | -0.000481 | -0.000104 | 3 | yes | -0.000158 | -0.000384 | 1.76e-06 | 8 | yes | -3.81e-05 | -0.000528 | 0.000557 | 3 | yes | 8.07e-06 | 0 | 2.42e-05 | 2 | yes | 6.05e-08 | 0 | 1.81e-07 | 1 | yes |
| recency-a0-b00.2-B6-P0 | D | -0.000205 | -0.000534 | 7.23e-05 | 7 | yes | -1.17e-05 | -2.08e-05 | -2.43e-06 | 7 | yes | -0.0326 | -0.0628 | 0.0012 | 7 | yes | -0.00022 | -0.00033 | -0.000123 | 1 | yes | -9.65e-05 | -0.000223 | 1.43e-05 | 9 | yes | -0.000229 | -0.000587 | 0.000143 | 2 | yes | -8.2e-06 | -2.37e-05 | 0 | 0 | yes | -1e-05 | -2.87e-05 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P1 | D | -0.000257 | -0.000694 | 0.00011 | 9 | yes | -8.3e-06 | -2.59e-05 | 4.22e-06 | 10 | yes | -0.0128 | -0.054 | 0.0259 | 10 | yes | -0.000239 | -0.000384 | -0.000114 | 2 | yes | -0.000125 | -0.000296 | 2.36e-05 | 10 | yes | -0.00013 | -0.000409 | 0.000145 | 3 | yes | -3.09e-06 | -8.33e-06 | 0 | 0 | yes | -4.35e-06 | -1.18e-05 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P0 | D | -0.000146 | -0.000535 | 0.000248 | 8 | yes | 1.58e-06 | -1.09e-05 | 1.71e-05 | 8 | yes | 0.0015 | -0.0378 | 0.0479 | 8 | yes | -0.000222 | -0.000364 | -0.000103 | 3 | yes | -7e-05 | -0.000209 | 6.32e-05 | 8 | yes | 0.000183 | -0.000148 | 0.000513 | 5 | yes | 2.09e-05 | 0 | 6.07e-05 | 2 | yes | 2.78e-05 | 0 | 8.04e-05 | 2 | yes |
| recency-a0-b00.2-Binf-P1 | D | -0.000251 | -0.000776 | 0.00023 | 8 | yes | 4.3e-06 | -7.11e-06 | 1.72e-05 | 10 | yes | 0.0042 | -0.0288 | 0.0386 | 10 | yes | -0.00026 | -0.000431 | -0.000111 | 4 | yes | -0.000119 | -0.00031 | 5.48e-05 | 8 | yes | 0.000321 | -0.000216 | 0.000969 | 6 | yes | 1.48e-05 | 0 | 3.91e-05 | 2 | yes | 1.88e-05 | 0 | 5.02e-05 | 2 | yes |
| recency-a0-b00.8-B3-P0 | D | -0.000279 | -0.000625 | 6.52e-08 | 10 | yes | 2.25e-05 | -6.68e-06 | 5.99e-05 | 9 | yes | 0.0153 | -0.0327 | 0.07 | 9 | yes | -0.000137 | -0.000277 | -4.27e-05 | 4 | yes | -8.7e-05 | -0.000188 | -5.07e-06 | 9 | yes | 0.000337 | -0.000118 | 0.00093 | 4 | yes | -8.36e-06 | -2.51e-05 | 0 | 0 | yes | -1.16e-05 | -3.47e-05 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P1 | D | -0.000324 | -0.000664 | -3.94e-05 | 10 | yes | -6.53e-05 | -0.000198 | 1.25e-05 | 8 | yes | -0.0681 | -0.2029 | 0.0243 | 8 | yes | -0.000163 | -0.000283 | -7.59e-05 | 2 | yes | -0.000101 | -0.000201 | -1.89e-05 | 9 | yes | -0.000351 | -0.0013 | 0.000494 | 3 | yes | -6.53e-05 | -0.000188 | 0 | 0 | yes | -8.05e-05 | -0.00023 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P0 | D | -0.00021 | -0.000492 | 2.45e-05 | 8 | yes | -2.74e-05 | -5.6e-05 | -6.35e-06 | 5 | yes | -0.0435 | -0.0811 | -0.0069 | 5 | yes | -0.000109 | -0.000206 | -4.36e-05 | 2 | yes | -7.01e-05 | -0.000154 | -1.79e-06 | 5 | yes | -9.32e-05 | -0.000391 | 0.000196 | 3 | yes | -7.75e-06 | -2.19e-05 | 0 | 0 | yes | -9.24e-06 | -2.77e-05 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P1 | D | -0.000253 | -0.000565 | 1.31e-05 | 10 | yes | -1.71e-05 | -3.57e-05 | 4.81e-07 | 7 | yes | -0.0366 | -0.0862 | 0.0128 | 7 | yes | -0.000144 | -0.000235 | -7.54e-05 | 0 | yes | -8.5e-05 | -0.000176 | -7.04e-06 | 6 | yes | -5.55e-05 | -0.00032 | 0.000171 | 7 | yes | -9.58e-06 | -2.63e-05 | 0 | 0 | yes | -1.25e-05 | -3.42e-05 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P0 | D | -0.000238 | -0.000537 | 1.55e-05 | 10 | yes | -2.91e-05 | -6.19e-05 | -4.2e-06 | 5 | yes | -0.0646 | -0.1149 | -0.0152 | 5 | yes | -0.000118 | -0.000212 | -4.8e-05 | 3 | yes | -7.7e-05 | -0.000167 | -2.47e-06 | 8 | yes | -0.00024 | -0.000908 | 0.000212 | 4 | yes | -6.49e-05 | -0.0002 | 5.12e-06 | 1 | yes | -8.02e-05 | -0.000247 | 6.77e-06 | 1 | yes |
| recency-a0-b00.8-Binf-P1 | D | -0.000284 | -0.000624 | -2.29e-06 | 10 | yes | -2.42e-05 | -4.4e-05 | -4.85e-06 | 5 | yes | -0.0758 | -0.1319 | -0.0223 | 5 | yes | -0.000159 | -0.000258 | -8.29e-05 | 1 | yes | -9.01e-05 | -0.000187 | -8.62e-06 | 7 | yes | -0.000227 | -0.000574 | 0.000136 | 4 | yes | -8.22e-06 | -2.46e-05 | 0 | 0 | yes | -1.17e-05 | -3.52e-05 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P0 | D | -0.000359 | -0.000761 | -9.22e-06 | 5 | yes | 6.33e-06 | -2.4e-06 | 1.54e-05 | 13 | yes | 0.0248 | -0.0112 | 0.074 | 13 | yes | -0.000247 | -0.000416 | -0.000117 | 2 | yes | -0.000143 | -0.000285 | -1.62e-05 | 5 | yes | 0.000287 | -1.8e-05 | 0.000686 | 5 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P1 | D | -0.000172 | -0.000483 | 0.000165 | 6 | yes | -1e-06 | -1.35e-05 | 1.02e-05 | 11 | yes | 0.006 | -0.0179 | 0.0288 | 11 | yes | -0.000237 | -0.000379 | -0.000117 | 0 | yes | -7.42e-05 | -0.000189 | 6.27e-05 | 5 | yes | 7.72e-05 | -0.000119 | 0.000298 | 4 | yes | 3.49e-08 | -9.77e-06 | 9.87e-06 | 1 | yes | 3.96e-06 | 0 | 1.19e-05 | 1 | yes |
| recency-a0.05-b00.2-B6-P0 | D | -0.000142 | -0.000346 | 3.47e-05 | 8 | yes | 2.58e-06 | -1.84e-05 | 2.8e-05 | 8 | yes | -0.0048 | -0.0704 | 0.0742 | 8 | yes | -0.000139 | -0.000193 | -9.2e-05 | 0 | yes | -4.38e-05 | -0.000108 | 1.41e-05 | 10 | yes | 9.66e-05 | -0.00019 | 0.000472 | 4 | yes | 1.89e-05 | 0 | 5.68e-05 | 1 | yes | 2.48e-05 | 0 | 7.45e-05 | 1 | yes |
| recency-a0.05-b00.2-B6-P1 | D | -0.000238 | -0.000539 | 1.89e-05 | 9 | yes | -4.55e-06 | -2.54e-05 | 1.64e-05 | 10 | yes | -0.0041 | -0.0496 | 0.0424 | 10 | yes | -0.000191 | -0.000261 | -0.000132 | 0 | yes | -7.2e-05 | -0.000169 | 1.39e-05 | 9 | yes | -0.000105 | -0.000509 | 0.000239 | 6 | yes | -3.37e-06 | -1.01e-05 | 0 | 0 | yes | -4.65e-06 | -1.4e-05 | 0 | 0 | yes |
| recency-a0.05-b00.2-Binf-P0 | D | -0.000162 | -0.000391 | 3.4e-05 | 9 | yes | -1.67e-06 | -3.36e-05 | 3.26e-05 | 9 | yes | -0.0256 | -0.1278 | 0.0728 | 9 | yes | -0.000148 | -0.000209 | -9.22e-05 | 0 | yes | -5.24e-05 | -0.000127 | 1.29e-05 | 9 | yes | -0.000111 | -0.000669 | 0.000437 | 6 | yes | 1.34e-05 | -1.32e-05 | 5.68e-05 | 3 | yes | 2.16e-05 | -1.14e-05 | 7.6e-05 | 3 | yes |
| recency-a0.05-b00.2-Binf-P1 | D | -0.000237 | -0.000527 | 6.69e-07 | 6 | yes | 5.84e-06 | -3.27e-05 | 5.12e-05 | 6 | yes | -0.0127 | -0.0952 | 0.0724 | 6 | yes | -0.000169 | -0.000248 | -0.000103 | 1 | yes | -6.96e-05 | -0.000159 | 7.32e-06 | 8 | yes | -0.000178 | -0.000573 | 0.000215 | 5 | yes | -2.4e-06 | -1.08e-05 | 4.17e-06 | 2 | yes | 1.18e-06 | -3.65e-06 | 6.98e-06 | 2 | yes |
| recency-a0.05-b00.8-B3-P0 | D | -7.57e-05 | -0.000296 | 0.000166 | 6 | yes | -9.11e-06 | -1.99e-05 | 2.53e-07 | 9 | yes | -0.0267 | -0.0535 | -0.0022 | 9 | yes | -0.000151 | -0.000258 | -7.34e-05 | 1 | yes | -2.35e-05 | -0.000111 | 7.23e-05 | 5 | yes | 0.000105 | -0.00017 | 0.000414 | 5 | yes | 1.64e-06 | 0 | 4.93e-06 | 1 | yes | 2.49e-06 | 0 | 7.46e-06 | 1 | yes |
| recency-a0.05-b00.8-B3-P1 | D | -1.29e-05 | -0.000242 | 0.000252 | 6 | yes | -1.65e-05 | -6.62e-05 | 1.88e-05 | 9 | yes | -0.002 | -0.0843 | 0.0871 | 9 | yes | -0.00015 | -0.000264 | -6.89e-05 | 1 | yes | -9.86e-07 | -8.87e-05 | 9.9e-05 | 7 | yes | 3.8e-05 | -0.000498 | 0.000521 | 9 | yes | -3.47e-06 | -1.04e-05 | 0 | 0 | yes | -4.18e-06 | -1.25e-05 | 0 | 0 | yes |
| recency-a0.05-b00.8-B6-P0 | D | -7.94e-05 | -0.000256 | 0.000122 | 6 | yes | 3.91e-07 | -3.95e-05 | 3.58e-05 | 11 | yes | 0.0274 | -0.0555 | 0.1112 | 11 | yes | -0.000102 | -0.000171 | -4.22e-05 | 1 | yes | -2.89e-05 | -9.28e-05 | 4.35e-05 | 5 | yes | 0.000167 | -0.000643 | 0.000867 | 6 | yes | -4.65e-06 | -1.67e-05 | 2.8e-06 | 1 | yes | -6.83e-06 | -2.41e-05 | 3.58e-06 | 1 | yes |
| recency-a0.05-b00.8-B6-P1 | D | -0.000129 | -0.000356 | 0.000114 | 8 | yes | -2.63e-05 | -9.84e-05 | 2.23e-05 | 9 | yes | -0.0235 | -0.1247 | 0.059 | 9 | yes | -0.000151 | -0.000234 | -8.11e-05 | 2 | yes | -4.76e-05 | -0.000123 | 3.02e-05 | 7 | yes | -5.69e-05 | -0.000794 | 0.000557 | 6 | yes | -2.02e-08 | -2.86e-06 | 2.8e-06 | 1 | yes | -9.75e-08 | -3.87e-06 | 3.58e-06 | 1 | yes |
| recency-a0.05-b00.8-Binf-P0 | D | -4.23e-05 | -0.000261 | 0.000192 | 10 | yes | -1.65e-05 | -4.71e-05 | 9.24e-06 | 9 | yes | -0.0162 | -0.0993 | 0.0728 | 9 | yes | -0.000146 | -0.000229 | -7.95e-05 | 1 | yes | -2.01e-05 | -9.62e-05 | 5.54e-05 | 7 | yes | -0.000425 | -0.0012 | 0.000219 | 3 | yes | -4.94e-06 | -1.5e-05 | 1.87e-06 | 1 | yes | -7.36e-06 | -2.22e-05 | 2.38e-06 | 1 | yes |
| recency-a0.05-b00.8-Binf-P1 | D | -9.9e-05 | -0.000333 | 0.000142 | 9 | yes | -3.28e-05 | -7.73e-05 | 7.42e-06 | 9 | yes | -0.034 | -0.1267 | 0.0616 | 9 | yes | -0.000168 | -0.000266 | -8.89e-05 | 0 | yes | -3.4e-05 | -0.000109 | 3.75e-05 | 9 | yes | -0.000497 | -0.0012 | 6.72e-05 | 3 | yes | -6.77e-06 | -1.84e-05 | 1.69e-06 | 1 | yes | -9.97e-06 | -2.68e-05 | 2.17e-06 | 1 | yes |
| recency-a0.3-b00.2-B3-P0 | D | -0.000125 | -0.000343 | 7.83e-05 | 6 | yes | 3.99e-07 | -6.19e-06 | 8.02e-06 | 10 | yes | 0.0065 | -0.019 | 0.0379 | 10 | yes | -0.000213 | -0.000313 | -0.000124 | 1 | yes | -5.94e-05 | -0.000134 | 1.88e-05 | 5 | yes | -0.000146 | -0.000464 | 0.000174 | 4 | yes | 4.71e-08 | -1.04e-05 | 1.06e-05 | 1 | yes | 4.77e-07 | -1.25e-05 | 1.4e-05 | 1 | yes |
| recency-a0.3-b00.2-B3-P1 | D | -0.000259 | -0.000473 | -3.48e-05 | 7 | yes | -5.12e-06 | -1.78e-05 | 5.85e-06 | 11 | yes | -0.0274 | -0.0744 | 0.0118 | 11 | yes | -0.000275 | -0.000417 | -0.000155 | 1 | yes | -9.33e-05 | -0.000168 | -9.97e-06 | 6 | yes | -0.00021 | -0.000563 | 0.000151 | 3 | yes | -1.29e-05 | -3.54e-05 | 0 | 0 | yes | -1.72e-05 | -4.77e-05 | 0 | 0 | yes |
| recency-a0.3-b00.2-B6-P0 | D | -0.000239 | -0.000545 | 3.49e-05 | 10 | yes | -1.52e-05 | -3.8e-05 | 3.46e-06 | 9 | yes | -0.0412 | -0.1026 | 0.0139 | 9 | yes | -0.000187 | -0.000259 | -0.000126 | 0 | yes | -8.85e-05 | -0.000199 | 1.03e-05 | 8 | yes | -0.000264 | -0.000581 | -2.12e-05 | 1 | yes | 9.7e-07 | 0 | 2.87e-06 | 2 | yes | 1.24e-06 | 0 | 3.66e-06 | 2 | yes |
| recency-a0.3-b00.2-B6-P1 | D | -0.000241 | -0.000463 | -2.58e-05 | 7 | yes | 3.46e-06 | -9.58e-06 | 1.62e-05 | 12 | yes | 0.0192 | -0.0229 | 0.0617 | 12 | yes | -0.00016 | -0.000206 | -0.000116 | 0 | yes | -0.000101 | -0.000186 | -1.65e-05 | 7 | yes | 8.14e-05 | -0.000315 | 0.00047 | 7 | yes | 3.88e-06 | 0 | 1.16e-05 | 1 | yes | 5.12e-06 | 0 | 1.54e-05 | 1 | yes |
| recency-a0.3-b00.2-Binf-P0 | D | -0.000219 | -0.000563 | 7.61e-05 | 9 | yes | -1.65e-06 | -1.46e-05 | 1.14e-05 | 9 | yes | -0.0021 | -0.0463 | 0.0463 | 9 | yes | -0.000176 | -0.000254 | -0.00011 | 1 | yes | -8.98e-05 | -0.000223 | 1.89e-05 | 10 | yes | -0.000144 | -0.000486 | 0.000153 | 4 | yes | 2.64e-06 | 0 | 6.99e-06 | 2 | yes | 3.45e-06 | 0 | 9.15e-06 | 2 | yes |
| recency-a0.3-b00.2-Binf-P1 | D | -0.000187 | -0.000466 | 5.85e-05 | 12 | yes | 2.34e-06 | -1.43e-05 | 1.8e-05 | 12 | yes | 0.0128 | -0.0309 | 0.0527 | 12 | yes | -0.000161 | -0.000246 | -9.95e-05 | 0 | yes | -8.84e-05 | -0.000193 | 8.25e-07 | 9 | yes | 4.66e-06 | -0.000209 | 0.000215 | 3 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.8-B3-P0 | D | -0.000277 | -0.000719 | 7.79e-05 | 9 | yes | -1.8e-05 | -6.24e-05 | 1.02e-05 | 11 | yes | -0.0303 | -0.1113 | 0.0281 | 11 | yes | -0.000342 | -0.000572 | -0.00017 | 0 | yes | -0.000119 | -0.000264 | 5.31e-06 | 8 | yes | -1.95e-05 | -0.000507 | 0.000485 | 4 | yes | 2.63e-06 | -1.67e-05 | 2.46e-05 | 1 | yes | 1.49e-06 | -2.41e-05 | 2.85e-05 | 1 | yes |
| recency-a0.3-b00.8-B3-P1 | D | -0.000488 | -0.000956 | -0.00013 | 5 | yes | -2.22e-05 | -6.35e-05 | 5.67e-06 | 9 | yes | -0.0442 | -0.1177 | 0.0203 | 9 | yes | -0.000375 | -0.00063 | -0.000178 | 0 | yes | -0.000181 | -0.00033 | -6.21e-05 | 5 | yes | -0.000381 | -0.000808 | -4.67e-05 | 1 | yes | -1.88e-05 | -4.72e-05 | 0 | 0 | yes | -2.54e-05 | -6.39e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P0 | D | -0.000166 | -0.000395 | 4.23e-05 | 9 | yes | -8.41e-06 | -2.44e-05 | 4.96e-06 | 7 | yes | -0.0322 | -0.0865 | 0.0073 | 7 | yes | -0.00019 | -0.000276 | -0.000117 | 0 | yes | -6.87e-05 | -0.000168 | 2.62e-05 | 9 | yes | -9.07e-05 | -0.000338 | 0.000128 | 2 | yes | -3.29e-06 | -9.87e-06 | 0 | 0 | yes | -3.96e-06 | -1.19e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P1 | D | -0.000113 | -0.000288 | 5.7e-05 | 9 | yes | -5.54e-06 | -1.99e-05 | 5.45e-06 | 11 | yes | -0.005 | -0.0393 | 0.0279 | 11 | yes | -0.000149 | -0.0002 | -0.000104 | 1 | yes | -4.19e-05 | -0.000114 | 2.62e-05 | 11 | yes | 2.63e-05 | -0.000283 | 0.000343 | 5 | yes | 1.48e-06 | 0 | 3.88e-06 | 2 | yes | 1.97e-06 | 0 | 5.14e-06 | 2 | yes |
| recency-a0.3-b00.8-Binf-P0 | D | -0.000168 | -0.000446 | 7.26e-05 | 11 | yes | -5.7e-06 | -3.64e-05 | 2.18e-05 | 10 | yes | -0.0338 | -0.1136 | 0.0385 | 10 | yes | -0.000175 | -0.000259 | -0.000107 | 0 | yes | -7.12e-05 | -0.000182 | 2.98e-05 | 8 | yes | -0.000354 | -0.000974 | 0.000221 | 4 | yes | -3.47e-06 | -1.04e-05 | 0 | 0 | yes | -4.18e-06 | -1.25e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-Binf-P1 | D | -0.000114 | -0.000329 | 9.57e-05 | 9 | yes | -7.01e-06 | -2.23e-05 | 5.46e-06 | 8 | yes | -0.0239 | -0.0615 | 0.0092 | 8 | yes | -0.000147 | -0.000217 | -9.11e-05 | 0 | yes | -4.75e-05 | -0.000132 | 2.97e-05 | 9 | yes | -0.000242 | -0.000552 | 1.29e-06 | 2 | yes | -1.01e-05 | -2.7e-05 | 0 | 0 | yes | -8.13e-06 | -2.44e-05 | 0 | 0 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | D | 0.0308 | 0.0263 | 0.0353 | 20 | yes | 0.0166 | 0.0125 | 0.0218 | 20 | yes | 2.7131 | 2.1049 | 3.4714 | 20 | yes | 0.0308 | 0.0263 | 0.0353 | 20 | yes | 0.0102 | 0.0082 | 0.0123 | 20 | yes | 0.0098 | 0.0074 | 0.0126 | 20 | yes | 0.004 | 0.0027 | 0.0054 | 18 | yes | 0.0047 | 0.0032 | 0.0064 | 18 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | D | 0.0319 | 0.027 | 0.0369 | 20 | yes | 0.015 | 0.0118 | 0.0188 | 20 | yes | 2.4647 | 1.9986 | 3.0006 | 20 | yes | 0.0319 | 0.027 | 0.0369 | 20 | yes | 0.0102 | 0.008 | 0.0124 | 20 | yes | 0.0092 | 0.0073 | 0.0113 | 20 | yes | 0.0041 | 0.0027 | 0.0055 | 17 | yes | 0.0046 | 0.003 | 0.0063 | 16 | yes |


## [exploratory] Budget: eligibility and recovery (recency cells)


**table**

| cell | alpha | b0 | probes | budget | eligible_frac_mean | frac_episodes_budget_hit_mean | angle_A_mean | nll_A_mean | angle_B_mean | nll_B_mean | angle_C_mean | nll_C_mean | angle_D_mean | nll_D_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B6-P0 | 0 | 0.2 | no | 6 | 0.7858 | 0.469 | 0.9799 | 0.3795 | 1.3809 | 0.3806 | 0.9914 | 0.3796 | 0.9588 | 0.3794 |
| recency-a0-b00.2-B3-P0 | 0 | 0.2 | no | 3 | 0.5082 | 0.8882 | 1.261 | 0.3795 | 1.8019 | 0.3807 | 1.2693 | 0.3796 | 1.2415 | 0.3793 |
| recency-a0-b00.2-Binf-P0 | 0 | 0.2 | no | -1 | 1 | 0 | 0.9889 | 0.3795 | 1.0018 | 0.3807 | 0.9715 | 0.3797 | 0.973 | 0.3795 |
| recency-a0-b00.2-B6-P1 | 0 | 0.2 | yes | 6 | 0.7905 | 0.463 | 1.1155 | 0.3796 | 1.4236 | 0.3807 | 1.1382 | 0.3798 | 1.1254 | 0.3795 |
| recency-a0-b00.2-B3-P1 | 0 | 0.2 | yes | 3 | 0.5081 | 0.8902 | 1.2128 | 0.3796 | 1.7512 | 0.3809 | 1.2382 | 0.3798 | 1.2479 | 0.3794 |
| recency-a0-b00.2-Binf-P1 | 0 | 0.2 | yes | -1 | 1 | 0 | 1.0239 | 0.3796 | 1.0593 | 0.3808 | 1.0053 | 0.3798 | 1.0095 | 0.3795 |
| recency-a0-b00.8-B6-P0 | 0 | 0.8 | no | 6 | 0.9677 | 0.0983 | 1.3223 | 0.2671 | 1.6368 | 0.2686 | 1.355 | 0.2672 | 1.3114 | 0.267 |
| recency-a0-b00.8-B3-P0 | 0 | 0.8 | no | 3 | 0.7484 | 0.574 | 1.4715 | 0.2673 | 1.9189 | 0.269 | 1.4631 | 0.2675 | 1.4784 | 0.2672 |
| recency-a0-b00.8-Binf-P0 | 0 | 0.8 | no | -1 | 1 | 0 | 1.1172 | 0.2672 | 1.3682 | 0.2685 | 1.1332 | 0.2673 | 1.0686 | 0.2671 |
| recency-a0-b00.8-B6-P1 | 0 | 0.8 | yes | 6 | 0.9696 | 0.093 | 1.3334 | 0.2672 | 1.5184 | 0.2687 | 1.3338 | 0.2673 | 1.2973 | 0.267 |
| recency-a0-b00.8-B3-P1 | 0 | 0.8 | yes | 3 | 0.7482 | 0.5757 | 1.4344 | 0.2674 | 1.8617 | 0.2692 | 1.4818 | 0.2675 | 1.4137 | 0.2672 |
| recency-a0-b00.8-Binf-P1 | 0 | 0.8 | yes | -1 | 1 | 0 | 1.1248 | 0.2672 | 1.3778 | 0.2686 | 1.1364 | 0.2674 | 1.0606 | 0.2671 |
| recency-a0.05-b00.2-B6-P0 | 0.05 | 0.2 | no | 6 | 0.8923 | 0.25 | 3.5797 | 0.3211 | 1.5799 | 0.3099 | 1.1788 | 0.3003 | 1.174 | 0.3002 |
| recency-a0.05-b00.2-B3-P0 | 0.05 | 0.2 | no | 3 | 0.6437 | 0.6673 | 3.601 | 0.3434 | 2.0012 | 0.3254 | 1.2137 | 0.3138 | 1.2386 | 0.3134 |
| recency-a0.05-b00.2-Binf-P0 | 0.05 | 0.2 | no | -1 | 1 | 0 | 3.5725 | 0.3195 | 1.5054 | 0.3087 | 1.0002 | 0.2994 | 0.9746 | 0.2992 |
| recency-a0.05-b00.2-B6-P1 | 0.05 | 0.2 | yes | 6 | 0.9012 | 0.2333 | 3.4404 | 0.3193 | 1.6176 | 0.3089 | 1.1833 | 0.2999 | 1.1793 | 0.2997 |
| recency-a0.05-b00.2-B3-P1 | 0.05 | 0.2 | yes | 3 | 0.6478 | 0.6707 | 3.131 | 0.3401 | 2.085 | 0.3241 | 1.2154 | 0.3134 | 1.2215 | 0.3132 |
| recency-a0.05-b00.2-Binf-P1 | 0.05 | 0.2 | yes | -1 | 1 | 0 | 3.388 | 0.3186 | 1.499 | 0.3086 | 1.0353 | 0.2997 | 1.0226 | 0.2994 |
| recency-a0.05-b00.8-B6-P0 | 0.05 | 0.8 | no | 6 | 0.9122 | 0.2167 | 2.2892 | 0.3062 | 1.3027 | 0.3003 | 1.0668 | 0.2938 | 1.0941 | 0.2937 |
| recency-a0.05-b00.8-B3-P0 | 0.05 | 0.8 | no | 3 | 0.6659 | 0.6537 | 2.2957 | 0.3234 | 1.5193 | 0.3137 | 1.1735 | 0.3056 | 1.1469 | 0.3055 |
| recency-a0.05-b00.8-Binf-P0 | 0.05 | 0.8 | no | -1 | 1 | 0 | 2.2504 | 0.3051 | 1.3463 | 0.2996 | 1.0756 | 0.2932 | 1.0594 | 0.2932 |
| recency-a0.05-b00.8-B6-P1 | 0.05 | 0.8 | yes | 6 | 0.9209 | 0.2002 | 2.0773 | 0.3038 | 1.4452 | 0.2989 | 1.1524 | 0.293 | 1.1288 | 0.2929 |
| recency-a0.05-b00.8-B3-P1 | 0.05 | 0.8 | yes | 3 | 0.6698 | 0.6567 | 2.1543 | 0.3206 | 1.6436 | 0.3121 | 1.2145 | 0.3049 | 1.2126 | 0.3049 |
| recency-a0.05-b00.8-Binf-P1 | 0.05 | 0.8 | yes | -1 | 1 | 0 | 2.0908 | 0.3033 | 1.4532 | 0.2986 | 1.2095 | 0.2928 | 1.1755 | 0.2927 |
| recency-a0.3-b00.2-B6-P0 | 0.3 | 0.2 | no | 6 | 0.9024 | 0.2265 | 3.5266 | 0.3131 | 1.8006 | 0.3042 | 1.069 | 0.2887 | 1.0279 | 0.2885 |
| recency-a0.3-b00.2-B3-P0 | 0.3 | 0.2 | no | 3 | 0.6668 | 0.633 | 3.8098 | 0.3374 | 1.8663 | 0.3193 | 1.0936 | 0.3009 | 1.1 | 0.3008 |
| recency-a0.3-b00.2-Binf-P0 | 0.3 | 0.2 | no | -1 | 1 | 0 | 3.4896 | 0.3108 | 1.8397 | 0.3027 | 0.9424 | 0.2874 | 0.9403 | 0.2872 |
| recency-a0.3-b00.2-B6-P1 | 0.3 | 0.2 | yes | 6 | 0.9107 | 0.2095 | 3.1354 | 0.3099 | 1.6365 | 0.3028 | 1.0258 | 0.2886 | 1.0451 | 0.2883 |
| recency-a0.3-b00.2-B3-P1 | 0.3 | 0.2 | yes | 3 | 0.6725 | 0.636 | 3.1703 | 0.3324 | 1.7973 | 0.3171 | 1.2262 | 0.3009 | 1.1988 | 0.3006 |
| recency-a0.3-b00.2-Binf-P1 | 0.3 | 0.2 | yes | -1 | 1 | 0 | 3.0225 | 0.3074 | 1.7578 | 0.3009 | 0.9746 | 0.2869 | 0.9873 | 0.2867 |
| recency-a0.3-b00.8-B6-P0 | 0.3 | 0.8 | no | 6 | 0.9055 | 0.222 | 3.1589 | 0.3113 | 1.6836 | 0.3034 | 1.0931 | 0.2885 | 1.0608 | 0.2883 |
| recency-a0.3-b00.8-B3-P0 | 0.3 | 0.8 | no | 3 | 0.6697 | 0.631 | 3.4535 | 0.3344 | 1.9311 | 0.3184 | 1.0981 | 0.3005 | 1.0678 | 0.3003 |
| recency-a0.3-b00.8-Binf-P0 | 0.3 | 0.8 | no | -1 | 1 | 0 | 3.1759 | 0.3093 | 1.6404 | 0.3021 | 0.965 | 0.2879 | 0.9312 | 0.2878 |
| recency-a0.3-b00.8-B6-P1 | 0.3 | 0.8 | yes | 6 | 0.9142 | 0.2042 | 2.7588 | 0.3082 | 1.5809 | 0.302 | 1.0383 | 0.2882 | 1.0333 | 0.2881 |
| recency-a0.3-b00.8-B3-P1 | 0.3 | 0.8 | yes | 3 | 0.6756 | 0.6343 | 2.938 | 0.3288 | 1.7654 | 0.3155 | 1.1646 | 0.3002 | 1.1203 | 0.2997 |
| recency-a0.3-b00.8-Binf-P1 | 0.3 | 0.8 | yes | -1 | 1 | 0 | 2.6677 | 0.3065 | 1.6188 | 0.3007 | 0.9991 | 0.2877 | 0.9752 | 0.2876 |


## [exploratory] b0 = 0.2 vs 0.8: fraction of identical episodes (CRN + feedback)


**table**

| alpha | budget | probes | cells | n | identical_frac_mean | identical_frac_min | identical_frac_max | first_differing_episode_mean |
|---|---|---|---|---|---|---|---|---|
| 0 | -1 | no | ["recency-a0-b00.2-Binf-P0", "recency-a0-b00.8-Binf-P0"] | 20 | 0.0943 | 0.06 | 0.135 | 0 |
| 0 | -1 | yes | ["recency-a0-b00.2-Binf-P1", "recency-a0-b00.8-Binf-P1"] | 20 | 0.0932 | 0.05 | 0.135 | 0 |
| 0 | 3 | no | ["recency-a0-b00.2-B3-P0", "recency-a0-b00.8-B3-P0"] | 20 | 0.153 | 0.105 | 0.2 | 0.25 |
| 0 | 3 | yes | ["recency-a0-b00.2-B3-P1", "recency-a0-b00.8-B3-P1"] | 20 | 0.1517 | 0.11 | 0.22 | 0.25 |
| 0 | 6 | no | ["recency-a0-b00.2-B6-P0", "recency-a0-b00.8-B6-P0"] | 20 | 0.1002 | 0.06 | 0.135 | 0 |
| 0 | 6 | yes | ["recency-a0-b00.2-B6-P1", "recency-a0-b00.8-B6-P1"] | 20 | 0.0983 | 0.05 | 0.135 | 0 |
| 0.05 | -1 | no | ["recency-a0.05-b00.2-Binf-P0", "recency-a0.05-b00.8-Binf-P0"] | 20 | 0.8645 | 0.815 | 0.915 | 0 |
| 0.05 | -1 | yes | ["recency-a0.05-b00.2-Binf-P1", "recency-a0.05-b00.8-Binf-P1"] | 20 | 0.8647 | 0.81 | 0.905 | 0 |
| 0.05 | 3 | no | ["recency-a0.05-b00.2-B3-P0", "recency-a0.05-b00.8-B3-P0"] | 20 | 0.8612 | 0.81 | 0.9 | 0.25 |
| 0.05 | 3 | yes | ["recency-a0.05-b00.2-B3-P1", "recency-a0.05-b00.8-B3-P1"] | 20 | 0.8652 | 0.825 | 0.9 | 0.25 |
| 0.05 | 6 | no | ["recency-a0.05-b00.2-B6-P0", "recency-a0.05-b00.8-B6-P0"] | 20 | 0.8753 | 0.81 | 0.925 | 0 |
| 0.05 | 6 | yes | ["recency-a0.05-b00.2-B6-P1", "recency-a0.05-b00.8-B6-P1"] | 20 | 0.871 | 0.8 | 0.915 | 0 |
| 0.3 | -1 | no | ["recency-a0.3-b00.2-Binf-P0", "recency-a0.3-b00.8-Binf-P0"] | 20 | 0.9775 | 0.93 | 0.99 | 0 |
| 0.3 | -1 | yes | ["recency-a0.3-b00.2-Binf-P1", "recency-a0.3-b00.8-Binf-P1"] | 20 | 0.974 | 0.9 | 0.99 | 0 |
| 0.3 | 3 | no | ["recency-a0.3-b00.2-B3-P0", "recency-a0.3-b00.8-B3-P0"] | 20 | 0.9807 | 0.96 | 0.995 | 0.3 |
| 0.3 | 3 | yes | ["recency-a0.3-b00.2-B3-P1", "recency-a0.3-b00.8-B3-P1"] | 20 | 0.9795 | 0.96 | 0.995 | 0.6 |
| 0.3 | 6 | no | ["recency-a0.3-b00.2-B6-P0", "recency-a0.3-b00.8-B6-P0"] | 20 | 0.9723 | 0.93 | 0.99 | 0 |
| 0.3 | 6 | yes | ["recency-a0.3-b00.2-B6-P1", "recency-a0.3-b00.8-B6-P1"] | 20 | 0.9655 | 0.865 | 0.99 | 0 |


## [exploratory] Belief manipulation check (true belief range)


**table**

| cell | n | belief_first_mean | belief_last_mean | belief_min_mean | belief_max_mean | range_mean | range_min | success_rate_mean |
|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | 20 | 0.2 | 0.7398 | 0.1482 | 0.74 | 0.5918 | 0.5035 | 0.7465 |
| betabern-s2-m00.2-Binf-P1 | 20 | 0.2 | 0.74 | 0.1482 | 0.7406 | 0.5925 | 0.5184 | 0.7467 |
| betabern-s2-m00.5-Binf-P0 | 20 | 0.5 | 0.74 | 0.2864 | 0.7413 | 0.455 | 0.3617 | 0.7438 |
| betabern-s2-m00.5-Binf-P1 | 20 | 0.5 | 0.7398 | 0.2846 | 0.7404 | 0.4557 | 0.3495 | 0.7435 |
| betabern-s2-m00.8-Binf-P0 | 20 | 0.8 | 0.7398 | 0.3441 | 0.8167 | 0.4726 | 0.37 | 0.7405 |
| betabern-s2-m00.8-Binf-P1 | 20 | 0.8 | 0.7398 | 0.3513 | 0.8183 | 0.4671 | 0.3667 | 0.7405 |
| betabern-s20-m00.2-Binf-P0 | 20 | 0.2 | 0.7116 | 0.1898 | 0.7118 | 0.522 | 0.4758 | 0.7642 |
| betabern-s20-m00.2-Binf-P1 | 20 | 0.2 | 0.711 | 0.1898 | 0.7115 | 0.5217 | 0.4941 | 0.7635 |
| betabern-s20-m00.5-Binf-P0 | 20 | 0.5 | 0.7189 | 0.4092 | 0.7191 | 0.3099 | 0.2498 | 0.7422 |
| betabern-s20-m00.5-Binf-P1 | 20 | 0.5 | 0.7187 | 0.4161 | 0.7192 | 0.3031 | 0.2403 | 0.742 |
| betabern-s20-m00.8-Binf-P0 | 20 | 0.8 | 0.7256 | 0.4773 | 0.8024 | 0.325 | 0.2395 | 0.7195 |
| betabern-s20-m00.8-Binf-P1 | 20 | 0.8 | 0.7274 | 0.4879 | 0.8028 | 0.315 | 0.2246 | 0.7215 |
| lapse-s2-m00.5-Binf-P0 | 20 | 0.5 | 0.7221 | 0.2727 | 0.7276 | 0.4548 | 0.3627 | 0.7257 |
| lapse-s2-m00.5-Binf-P1 | 20 | 0.5 | 0.7221 | 0.2716 | 0.7255 | 0.454 | 0.3578 | 0.7258 |
| recency-a0-b00.2-B3-P0 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.666 |
| recency-a0-b00.2-B3-P1 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.6705 |
| recency-a0-b00.2-B6-P0 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.8085 |
| recency-a0-b00.2-B6-P1 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.8145 |
| recency-a0-b00.2-Binf-P0 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.8408 |
| recency-a0-b00.2-Binf-P1 | 20 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.8432 |
| recency-a0-b00.8-B3-P0 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.624 |
| recency-a0-b00.8-B3-P1 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.633 |
| recency-a0-b00.8-B6-P0 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6415 |
| recency-a0-b00.8-B6-P1 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6492 |
| recency-a0-b00.8-Binf-P0 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6413 |
| recency-a0-b00.8-Binf-P1 | 20 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.649 |
| recency-a0.05-b00.2-B3-P0 | 20 | 0.2 | 0.9516 | 0.1454 | 0.9597 | 0.8143 | 0.7316 | 0.658 |
| recency-a0.05-b00.2-B3-P1 | 20 | 0.2 | 0.9277 | 0.1511 | 0.9484 | 0.7973 | 0.6967 | 0.6625 |
| recency-a0.05-b00.2-B6-P0 | 20 | 0.2 | 0.9527 | 0.1868 | 0.9602 | 0.7735 | 0.719 | 0.729 |
| recency-a0.05-b00.2-B6-P1 | 20 | 0.2 | 0.9275 | 0.1868 | 0.9496 | 0.7629 | 0.6932 | 0.7302 |
| recency-a0.05-b00.2-Binf-P0 | 20 | 0.2 | 0.9526 | 0.1895 | 0.9603 | 0.7708 | 0.719 | 0.736 |
| recency-a0.05-b00.2-Binf-P1 | 20 | 0.2 | 0.9275 | 0.1895 | 0.9495 | 0.76 | 0.6932 | 0.7368 |
| recency-a0.05-b00.8-B3-P0 | 20 | 0.8 | 0.9516 | 0.2714 | 0.9598 | 0.6884 | 0.5742 | 0.6548 |
| recency-a0.05-b00.8-B3-P1 | 20 | 0.8 | 0.9277 | 0.2844 | 0.9485 | 0.6641 | 0.5715 | 0.6587 |
| recency-a0.05-b00.8-B6-P0 | 20 | 0.8 | 0.9527 | 0.3847 | 0.9602 | 0.5756 | 0.4253 | 0.707 |
| recency-a0.05-b00.8-B6-P1 | 20 | 0.8 | 0.9275 | 0.3973 | 0.9496 | 0.5523 | 0.4149 | 0.7095 |
| recency-a0.05-b00.8-Binf-P0 | 20 | 0.8 | 0.9526 | 0.3946 | 0.9602 | 0.5656 | 0.4253 | 0.7112 |
| recency-a0.05-b00.8-Binf-P1 | 20 | 0.8 | 0.9275 | 0.406 | 0.9495 | 0.5434 | 0.4149 | 0.713 |
| recency-a0.3-b00.2-B3-P0 | 20 | 0.2 | 0.9764 | 0.019 | 0.9994 | 0.9804 | 0.897 | 0.6453 |
| recency-a0.3-b00.2-B3-P1 | 20 | 0.2 | 0.9379 | 0.0245 | 0.9996 | 0.9751 | 0.8966 | 0.6532 |
| recency-a0.3-b00.2-B6-P0 | 20 | 0.2 | 0.9764 | 0.1015 | 0.9995 | 0.898 | 0.8259 | 0.7072 |
| recency-a0.3-b00.2-B6-P1 | 20 | 0.2 | 0.9373 | 0.1088 | 0.9996 | 0.8907 | 0.8022 | 0.7108 |
| recency-a0.3-b00.2-Binf-P0 | 20 | 0.2 | 0.9764 | 0.1173 | 0.9995 | 0.8823 | 0.8046 | 0.715 |
| recency-a0.3-b00.2-Binf-P1 | 20 | 0.2 | 0.9373 | 0.1238 | 0.9996 | 0.8757 | 0.8022 | 0.7177 |
| recency-a0.3-b00.8-B3-P0 | 20 | 0.8 | 0.9764 | 0.0224 | 0.9994 | 0.9769 | 0.896 | 0.6455 |
| recency-a0.3-b00.8-B3-P1 | 20 | 0.8 | 0.9379 | 0.028 | 0.9996 | 0.9716 | 0.8956 | 0.6542 |
| recency-a0.3-b00.8-B6-P0 | 20 | 0.8 | 0.9764 | 0.1092 | 0.9995 | 0.8903 | 0.8259 | 0.7045 |
| recency-a0.3-b00.8-B6-P1 | 20 | 0.8 | 0.9373 | 0.1199 | 0.9996 | 0.8796 | 0.8022 | 0.7082 |
| recency-a0.3-b00.8-Binf-P0 | 20 | 0.8 | 0.9764 | 0.1358 | 0.9995 | 0.8638 | 0.7923 | 0.712 |
| recency-a0.3-b00.8-Binf-P1 | 20 | 0.8 | 0.9373 | 0.1427 | 0.9996 | 0.8569 | 0.7942 | 0.7145 |
| threshold_fatigue-s2-m00.5-Binf-P0 | 20 | 0.5 | 0.6649 | 0.2516 | 0.6666 | 0.415 | 0.3184 | 0.6678 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 20 | 0.5 | 0.6649 | 0.2613 | 0.6742 | 0.4129 | 0.3035 | 0.6678 |


## [exploratory] Directional-bias projection (DESIGN §6.5)


**table**

| cell | proj_tangent_A_mean | proj_tangent_A_lo | proj_tangent_A_hi | proj_tangent_A_n_pos | proj_raw_A_mean | proj_tangent_B_mean | proj_tangent_B_lo | proj_tangent_B_hi | proj_tangent_B_n_pos | proj_raw_B_mean | proj_tangent_C_mean | proj_tangent_C_lo | proj_tangent_C_hi | proj_tangent_C_n_pos | proj_raw_C_mean | proj_tangent_D_mean | proj_tangent_D_lo | proj_tangent_D_hi | proj_tangent_D_n_pos | proj_raw_D_mean | proj_tangent_A_minus_C_mean | proj_tangent_A_minus_C_lo | proj_tangent_A_minus_C_hi | gap_shift_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | -0.0259 | -0.034 | -0.018 | 2 | -0.0141 | 0.000762 | -0.0067 | 0.0091 | 9 | 0.000881 | -0.000871 | -0.0071 | 0.0062 | 8 | -0.000324 | -0.0026 | -0.0085 | 0.0039 | 7 | -0.0014 | -0.025 | -0.0313 | -0.0196 | [-0.07376016509661003, -0.02671391571607109, -0.08793111302788179] |
| betabern-s2-m00.2-Binf-P1 | -0.0245 | -0.033 | -0.0169 | 2 | -0.0131 | 0.0013 | -0.0061 | 0.0093 | 10 | 0.0014 | -0.000185 | -0.0062 | 0.0064 | 9 | 0.000116 | -0.0016 | -0.0075 | 0.0047 | 7 | -0.000794 | -0.0244 | -0.031 | -0.0189 | [-0.06860983098757238, -0.02602632158294449, -0.08214352513534887] |
| betabern-s2-m00.5-Binf-P0 | -0.0219 | -0.0289 | -0.0151 | 2 | -0.0123 | 0.0015 | -0.0061 | 0.0095 | 11 | 0.0013 | -0.000625 | -0.0068 | 0.0061 | 8 | -0.000221 | -0.0023 | -0.0081 | 0.0042 | 8 | -0.0013 | -0.0212 | -0.0251 | -0.0178 | [-0.07279647762789031, -0.024352247722516353, -0.08569851238466292] |
| betabern-s2-m00.5-Binf-P1 | -0.0221 | -0.0296 | -0.0152 | 2 | -0.012 | 0.0016 | -0.0067 | 0.0101 | 11 | 0.0015 | -0.0011 | -0.0081 | 0.0061 | 9 | -0.000345 | -0.0031 | -0.0094 | 0.0035 | 6 | -0.0016 | -0.021 | -0.025 | -0.0172 | [-0.06703994471740524, -0.024561361234000566, -0.07959797986257218] |
| betabern-s2-m00.8-Binf-P0 | -0.0184 | -0.0245 | -0.012 | 2 | -0.0105 | 0.0041 | -0.0032 | 0.0122 | 11 | 0.0027 | 0.00084 | -0.0052 | 0.0076 | 9 | 0.000576 | -0.000234 | -0.0056 | 0.0063 | 8 | -8.67e-05 | -0.0192 | -0.0226 | -0.016 | [-0.06874513282989737, -0.024552941976882743, -0.08459748330129493] |
| betabern-s2-m00.8-Binf-P1 | -0.0177 | -0.0245 | -0.0108 | 3 | -0.01 | 0.0045 | -0.0039 | 0.0134 | 11 | 0.0029 | 0.000812 | -0.0063 | 0.0084 | 10 | 0.000521 | -0.000169 | -0.0064 | 0.0068 | 9 | -9.74e-05 | -0.0185 | -0.0222 | -0.0152 | [-0.0637583230433427, -0.023836850156197763, -0.07849200095247802] |
| betabern-s20-m00.2-Binf-P0 | -0.023 | -0.0301 | -0.0161 | 3 | -0.0122 | 0.0043 | -0.0028 | 0.0121 | 11 | 0.0029 | 0.0024 | -0.0024 | 0.008 | 9 | 0.0015 | 0.000412 | -0.0044 | 0.006 | 9 | 0.000232 | -0.0254 | -0.0296 | -0.0214 | [-0.0806760862164063, -0.027237831111629925, -0.09028908140847908] |
| betabern-s20-m00.2-Binf-P1 | -0.0236 | -0.0309 | -0.0168 | 1 | -0.0122 | 0.0015 | -0.0051 | 0.0088 | 9 | 0.0015 | 0.000979 | -0.0044 | 0.0071 | 7 | 0.00074 | -0.000728 | -0.0059 | 0.0051 | 7 | -0.000383 | -0.0246 | -0.0293 | -0.0201 | [-0.07658841352407098, -0.0260251408444105, -0.0831743975643984] |
| betabern-s20-m00.5-Binf-P0 | -0.0169 | -0.0223 | -0.011 | 2 | -0.0098 | 0.0068 | -0.000137 | 0.0142 | 14 | 0.0043 | 0.0019 | -0.0039 | 0.0086 | 9 | 0.0012 | -0.000694 | -0.0061 | 0.0058 | 8 | -0.000373 | -0.0188 | -0.0218 | -0.0161 | [-0.06456547263685869, -0.024916377744596714, -0.08388910241577502] |
| betabern-s20-m00.5-Binf-P1 | -0.0165 | -0.0237 | -0.0095 | 3 | -0.0094 | 0.005 | -0.003 | 0.0132 | 11 | 0.0033 | 0.000874 | -0.0061 | 0.0084 | 8 | 0.000554 | -0.0013 | -0.0081 | 0.0061 | 8 | -0.000733 | -0.0174 | -0.0211 | -0.0142 | [-0.06098701230885375, -0.024078010668850174, -0.07795285442195639] |
| betabern-s20-m00.8-Binf-P0 | -0.0104 | -0.0173 | -0.0033 | 7 | -0.0065 | 0.0042 | -0.0051 | 0.0133 | 10 | 0.003 | 0.0018 | -0.0052 | 0.009 | 11 | 0.0013 | -0.000866 | -0.0073 | 0.0058 | 7 | -0.00044 | -0.0122 | -0.0142 | -0.0103 | [-0.05070907840195604, -0.019378552132119455, -0.07810135402441398] |
| betabern-s20-m00.8-Binf-P1 | -0.009 | -0.016 | -0.0018 | 6 | -0.0056 | 0.0055 | -0.0041 | 0.0149 | 10 | 0.0039 | 0.0016 | -0.0057 | 0.0093 | 11 | 0.0011 | -0.0012 | -0.0074 | 0.0053 | 8 | -0.000701 | -0.0106 | -0.0126 | -0.0086 | [-0.04571782297816943, -0.018993515960563274, -0.07172162029468827] |
| lapse-s2-m00.5-Binf-P0 | -0.0326 | -0.0398 | -0.0253 | 0 | -0.0176 | 0.0072 | -0.0017 | 0.0172 | 10 | 0.0043 | -0.0084 | -0.0153 | -0.000743 | 5 | -0.0048 | -0.000654 | -0.0088 | 0.0083 | 8 | -0.000714 | -0.0242 | -0.0285 | -0.0202 | [-0.07494852926855049, -0.02736012307881866, -0.08420380662270431] |
| lapse-s2-m00.5-Binf-P1 | -0.033 | -0.0417 | -0.0249 | 0 | -0.0172 | 0.0072 | -0.0016 | 0.0164 | 12 | 0.0048 | -0.0105 | -0.0175 | -0.0032 | 5 | -0.0056 | -0.0043 | -0.0116 | 0.0037 | 6 | -0.0024 | -0.0225 | -0.0263 | -0.0187 | [-0.07026287126505873, -0.025374237117958814, -0.07692522317699164] |
| recency-a0-b00.2-B3-P0 | -0.003 | -0.0085 | 0.0026 | 7 | -0.0021 | 0.000474 | -0.0067 | 0.0077 | 11 | 0.000958 | -0.0027 | -0.0082 | 0.0029 | 7 | -0.0018 | -0.0032 | -0.0086 | 0.0023 | 7 | -0.0022 | -0.000346 | -0.000562 | -0.000157 | [-0.043626708483728543, 0.01451205290765791, -0.048549019473475626] |
| recency-a0-b00.2-B3-P1 | -0.0046 | -0.0099 | 0.000531 | 8 | -0.0037 | -0.000618 | -0.0069 | 0.0061 | 9 | -0.000375 | -0.0041 | -0.0093 | 0.0011 | 8 | -0.0032 | -0.0052 | -0.0103 | -2.77e-05 | 7 | -0.0042 | -0.000582 | -0.0011 | -0.000215 | [-0.03908304902714137, 0.011185293641574761, -0.04314124982680038] |
| recency-a0-b00.2-B6-P0 | 0.000206 | -0.0051 | 0.0057 | 8 | 0.000445 | 0.0045 | -0.0027 | 0.0118 | 12 | 0.0035 | 0.000827 | -0.0044 | 0.0062 | 9 | 0.000836 | -0.000371 | -0.0057 | 0.0051 | 9 | 4.81e-05 | -0.000621 | -0.0011 | -0.000204 | [-0.04386404966926344, -0.026800500646747327, -0.06753656712415844] |
| recency-a0-b00.2-B6-P1 | -0.0019 | -0.0079 | 0.0047 | 7 | -0.000688 | 0.0032 | -0.0034 | 0.0099 | 10 | 0.0026 | -0.001 | -0.007 | 0.0055 | 7 | -0.000177 | -0.002 | -0.0081 | 0.0047 | 8 | -0.000812 | -0.000838 | -0.0014 | -0.000362 | [-0.03868313533770558, -0.025023430762028488, -0.060464744890481634] |
| recency-a0-b00.2-Binf-P0 | -0.0027 | -0.0085 | 0.0034 | 8 | -0.0018 | 0.0015 | -0.0047 | 0.0079 | 9 | 0.0013 | -0.0014 | -0.0071 | 0.0044 | 9 | -0.000898 | -0.0031 | -0.0089 | 0.0029 | 8 | -0.0021 | -0.0013 | -0.0023 | -0.000416 | [-0.02197556903814658, -0.0348591113779892, -0.08015857020094488] |
| recency-a0-b00.2-Binf-P1 | -0.0037 | -0.0101 | 0.003 | 7 | -0.0026 | 0.000883 | -0.006 | 0.0083 | 8 | 0.000771 | -0.0025 | -0.0087 | 0.004 | 8 | -0.0017 | -0.0039 | -0.0103 | 0.0029 | 7 | -0.0027 | -0.0012 | -0.0021 | -0.000575 | [-0.01887266692702594, -0.03321603102175309, -0.07364884829645157] |
| recency-a0-b00.8-B3-P0 | 0.0041 | -0.004 | 0.012 | 11 | 0.0036 | 0.0093 | -0.0018 | 0.0195 | 13 | 0.0084 | 0.0036 | -0.0044 | 0.0115 | 11 | 0.0032 | 0.0038 | -0.0041 | 0.0116 | 10 | 0.0034 | 0.000467 | 0.000182 | 0.000826 | [-0.046000798097833015, 0.020647030395215617, -0.06714296334376099] |
| recency-a0-b00.8-B3-P1 | 0.0056 | -0.0018 | 0.013 | 11 | 0.005 | 0.0117 | 0.0019 | 0.021 | 13 | 0.0106 | 0.0048 | -0.0029 | 0.0124 | 11 | 0.0043 | 0.005 | -0.0024 | 0.0125 | 11 | 0.0045 | 0.000807 | 0.0002 | 0.0018 | [-0.04107319905243821, 0.016817601863934658, -0.060048339483030136] |
| recency-a0-b00.8-B6-P0 | 0.0019 | -0.0069 | 0.0103 | 11 | 0.0017 | 0.007 | -0.0053 | 0.0181 | 13 | 0.0062 | 0.0012 | -0.0076 | 0.0097 | 11 | 0.0011 | 0.0014 | -0.0072 | 0.0096 | 11 | 0.0013 | 0.000697 | 0.000304 | 0.0011 | [-0.03238325888669187, 0.0038123609643945892, -0.06566509582049965] |
| recency-a0-b00.8-B6-P1 | 0.0025 | -0.0057 | 0.0107 | 10 | 0.0023 | 0.0077 | -0.0026 | 0.0178 | 14 | 0.0069 | 0.0016 | -0.0065 | 0.0099 | 10 | 0.0016 | 0.0018 | -0.0061 | 0.0099 | 10 | 0.0017 | 0.000854 | 0.000328 | 0.0015 | [-0.028334073206798, 0.0019721616255400894, -0.0594394577803928] |
| recency-a0-b00.8-Binf-P0 | 0.0012 | -0.0084 | 0.0096 | 10 | 0.000924 | 0.0062 | -0.0067 | 0.0173 | 12 | 0.0052 | 0.000418 | -0.0091 | 0.0089 | 10 | 0.000321 | 0.001 | -0.0081 | 0.0089 | 11 | 0.000807 | 0.000739 | 0.000287 | 0.0013 | [-0.02801226588728149, -0.004415484630772045, -0.07411696539591921] |
| recency-a0-b00.8-Binf-P1 | 0.0014 | -0.0071 | 0.0094 | 10 | 0.0012 | 0.0067 | -0.005 | 0.0172 | 12 | 0.0057 | 0.00033 | -0.0081 | 0.0083 | 9 | 0.000387 | 0.000776 | -0.0074 | 0.0084 | 10 | 0.000737 | 0.001 | 0.000408 | 0.0018 | [-0.024284241244114352, -0.00596722588946706, -0.0674375619677259] |
| recency-a0.05-b00.2-B3-P0 | -0.0043 | -0.0111 | 0.0027 | 8 | -0.0012 | 0.0165 | 0.0105 | 0.0233 | 18 | 0.012 | -0.000257 | -0.0048 | 0.0043 | 10 | 0.000134 | -0.00042 | -0.005 | 0.0041 | 10 | 2.34e-05 | -0.0041 | -0.0076 | -0.000199 | [-0.16348522522925124, 0.004838847866224287, -0.07118201572943562] |
| recency-a0.05-b00.2-B3-P1 | -0.0031 | -0.0106 | 0.0044 | 8 | -0.000695 | 0.0154 | 0.0094 | 0.0214 | 18 | 0.011 | -0.000232 | -0.005 | 0.0044 | 11 | 0.000167 | -0.000474 | -0.0053 | 0.0041 | 11 | 9.65e-07 | -0.0029 | -0.0067 | 0.001 | [-0.15330862553746455, 0.001723120241447941, -0.06428140445551336] |
| recency-a0.05-b00.2-B6-P0 | -0.0226 | -0.0284 | -0.0172 | 0 | -0.0108 | 0.006 | 0.0012 | 0.0107 | 13 | 0.0038 | -0.0017 | -0.0054 | 0.002 | 10 | -0.00075 | -0.0018 | -0.0053 | 0.0017 | 9 | -0.000827 | -0.021 | -0.0255 | -0.0165 | [-0.1291803372873027, -0.02322977653218916, -0.08715501186239243] |
| recency-a0.05-b00.2-B6-P1 | -0.0203 | -0.0268 | -0.0143 | 2 | -0.0094 | 0.0059 | 0.000949 | 0.0107 | 13 | 0.0039 | -0.0014 | -0.0053 | 0.0023 | 11 | -0.000543 | -0.0014 | -0.0054 | 0.0021 | 10 | -0.000602 | -0.019 | -0.023 | -0.0151 | [-0.11961957466658865, -0.022338137687437344, -0.07905591792300751] |
| recency-a0.05-b00.2-Binf-P0 | -0.0313 | -0.0381 | -0.0248 | 0 | -0.0158 | 0.0052 | -0.000943 | 0.0113 | 13 | 0.0035 | -0.000578 | -0.0044 | 0.0033 | 9 | -0.000184 | -0.000354 | -0.0041 | 0.0036 | 9 | -6.46e-05 | -0.0307 | -0.0367 | -0.0248 | [-0.11518972128885455, -0.024609047329005162, -0.09715201927392143] |
| recency-a0.05-b00.2-Binf-P1 | -0.0292 | -0.037 | -0.022 | 0 | -0.0143 | 0.0052 | -0.000867 | 0.0117 | 12 | 0.0035 | -0.000625 | -0.0049 | 0.0036 | 9 | -0.000172 | -0.000366 | -0.0045 | 0.0041 | 8 | -5.53e-05 | -0.0286 | -0.0348 | -0.0227 | [-0.10695733521020145, -0.0256461932555866, -0.08997396941820203] |
| recency-a0.05-b00.8-B3-P0 | -0.0123 | -0.0174 | -0.007 | 3 | -0.0079 | 0.0089 | 0.0038 | 0.0144 | 16 | 0.0066 | 0.0016 | -0.0028 | 0.0061 | 10 | 0.0013 | 0.0013 | -0.003 | 0.0057 | 10 | 0.0011 | -0.0139 | -0.0162 | -0.0115 | [-0.12998146134804012, 0.006613688193258353, -0.07180465715426404] |
| recency-a0.05-b00.8-B3-P1 | -0.0106 | -0.0155 | -0.0056 | 4 | -0.0065 | 0.0098 | 0.0046 | 0.0153 | 15 | 0.0072 | 0.0023 | -0.0023 | 0.0068 | 13 | 0.0019 | 0.002 | -0.0026 | 0.0064 | 12 | 0.0016 | -0.0129 | -0.0158 | -0.0103 | [-0.12022952182292848, 0.004336456765845528, -0.0655864180169882] |
| recency-a0.05-b00.8-B6-P0 | -0.0212 | -0.0246 | -0.0181 | 0 | -0.0118 | 0.0053 | 0.0011 | 0.0096 | 13 | 0.0035 | -0.000262 | -0.0028 | 0.0023 | 10 | 4.37e-06 | -0.000758 | -0.0033 | 0.0018 | 9 | -0.0003 | -0.021 | -0.0246 | -0.0176 | [-0.10368542291710885, -0.015259712485255197, -0.08003375300217805] |
| recency-a0.05-b00.8-B6-P1 | -0.0183 | -0.0235 | -0.0137 | 0 | -0.0099 | 0.0059 | 0.000743 | 0.0112 | 14 | 0.0039 | 0.000118 | -0.0038 | 0.0042 | 9 | 0.000292 | -0.000569 | -0.0046 | 0.0034 | 9 | -0.000126 | -0.0184 | -0.0222 | -0.0149 | [-0.09384761003812699, -0.015419153833630447, -0.071937881426407] |
| recency-a0.05-b00.8-Binf-P0 | -0.025 | -0.0288 | -0.0212 | 0 | -0.0142 | 0.0041 | -0.0022 | 0.0102 | 12 | 0.0027 | -0.000929 | -0.005 | 0.0035 | 6 | -0.000424 | -0.0018 | -0.0056 | 0.0025 | 6 | -0.000962 | -0.0241 | -0.0279 | -0.0202 | [-0.09443928564121648, -0.017840866881640778, -0.08895588094000353] |
| recency-a0.05-b00.8-Binf-P1 | -0.0213 | -0.0264 | -0.0162 | 0 | -0.0119 | 0.0059 | -0.001 | 0.0133 | 14 | 0.0038 | -0.000345 | -0.0052 | 0.005 | 6 | -6.79e-05 | -0.0014 | -0.0061 | 0.0037 | 5 | -0.000692 | -0.0209 | -0.0245 | -0.0173 | [-0.0858137078306394, -0.018309449064491723, -0.08123078522979033] |
| recency-a0.3-b00.2-B3-P0 | -0.0085 | -0.0149 | -0.0017 | 5 | -0.004 | 0.0104 | 0.0038 | 0.0173 | 14 | 0.0077 | -0.0015 | -0.0065 | 0.0035 | 9 | -0.00067 | -0.0014 | -0.0064 | 0.0036 | 9 | -0.000595 | -0.007 | -0.0114 | -0.0028 | [-0.15748379343450933, 0.005466597464391388, -0.07165604929811616] |
| recency-a0.3-b00.2-B3-P1 | -0.0074 | -0.0133 | -0.0014 | 5 | -0.0036 | 0.0102 | 0.0046 | 0.0157 | 15 | 0.0075 | -0.000193 | -0.0043 | 0.0039 | 10 | 0.000208 | 2.8e-05 | -0.004 | 0.0039 | 10 | 0.00033 | -0.0072 | -0.0104 | -0.004 | [-0.14689002603876805, 0.003250555822298938, -0.06439083367566924] |
| recency-a0.3-b00.2-B6-P0 | -0.0299 | -0.0367 | -0.0234 | 1 | -0.0155 | -0.0037 | -0.0109 | 0.0037 | 6 | -0.0019 | -0.004 | -0.0081 | 0.000159 | 7 | -0.0023 | -0.0038 | -0.0079 | 0.000189 | 8 | -0.0022 | -0.026 | -0.0302 | -0.0219 | [-0.12086280821111364, -0.02002590918036918, -0.08567483887881858] |
| recency-a0.3-b00.2-B6-P1 | -0.0264 | -0.0338 | -0.0199 | 1 | -0.0133 | -0.0031 | -0.0103 | 0.0038 | 8 | -0.0014 | -0.0025 | -0.0065 | 0.0014 | 6 | -0.0015 | -0.0025 | -0.0066 | 0.0016 | 6 | -0.0015 | -0.0239 | -0.0287 | -0.0194 | [-0.10999276891119943, -0.01971461191334795, -0.07726049730265643] |
| recency-a0.3-b00.2-Binf-P0 | -0.039 | -0.0483 | -0.0312 | 0 | -0.0206 | -0.0067 | -0.0161 | 0.0023 | 8 | -0.0036 | -0.0045 | -0.0083 | -0.000614 | 7 | -0.0026 | -0.0043 | -0.0081 | -0.000269 | 6 | -0.0024 | -0.0344 | -0.0415 | -0.0284 | [-0.11028429800497941, -0.023579233252682873, -0.09714156015757233] |
| recency-a0.3-b00.2-Binf-P1 | -0.0343 | -0.0449 | -0.0258 | 0 | -0.018 | -0.0064 | -0.0161 | 0.0029 | 7 | -0.0034 | -0.0042 | -0.0083 | 0.000742 | 4 | -0.0025 | -0.0041 | -0.0083 | 0.0011 | 3 | -0.0024 | -0.0301 | -0.0384 | -0.0237 | [-0.1016857361946731, -0.02310417583900396, -0.08863793374267064] |
| recency-a0.3-b00.8-B3-P0 | -0.0121 | -0.0179 | -0.0059 | 3 | -0.0069 | 0.0077 | 0.0013 | 0.0145 | 14 | 0.0059 | -0.0023 | -0.0071 | 0.0027 | 7 | -0.0012 | -0.0021 | -0.007 | 0.0031 | 7 | -0.0011 | -0.0098 | -0.0135 | -0.0063 | [-0.15025571240652744, 0.006685706631198813, -0.07187050493238915] |
| recency-a0.3-b00.8-B3-P1 | -0.0098 | -0.0153 | -0.0043 | 4 | -0.0054 | 0.0071 | 0.0017 | 0.0125 | 14 | 0.0055 | -0.000451 | -0.0046 | 0.0036 | 10 | 3.31e-05 | -0.000377 | -0.0045 | 0.0038 | 9 | 3.47e-05 | -0.0093 | -0.0122 | -0.0063 | [-0.1391515043030221, 0.0036622326392864502, -0.06447298080286634] |
| recency-a0.3-b00.8-B6-P0 | -0.0296 | -0.0361 | -0.0232 | 0 | -0.0157 | -0.0027 | -0.0099 | 0.0049 | 7 | -0.0016 | -0.0026 | -0.007 | 0.0017 | 9 | -0.0015 | -0.0029 | -0.0071 | 0.0012 | 9 | -0.0017 | -0.027 | -0.031 | -0.0231 | [-0.11607930244938054, -0.01947996446949286, -0.08452416946209115] |
| recency-a0.3-b00.8-B6-P1 | -0.025 | -0.0314 | -0.0192 | 1 | -0.0131 | -0.0024 | -0.0091 | 0.0044 | 9 | -0.0013 | -0.002 | -0.0059 | 0.002 | 6 | -0.0012 | -0.0023 | -0.0062 | 0.0016 | 7 | -0.0014 | -0.023 | -0.0272 | -0.0189 | [-0.10541573247114844, -0.019092754705234104, -0.07598692816335928] |
| recency-a0.3-b00.8-Binf-P0 | -0.0357 | -0.0427 | -0.0291 | 0 | -0.0193 | -0.0036 | -0.0115 | 0.005 | 7 | -0.0021 | -0.0026 | -0.0066 | 0.0018 | 8 | -0.0015 | -0.0029 | -0.0067 | 0.0012 | 8 | -0.0017 | -0.0331 | -0.0382 | -0.0283 | [-0.10526733300935084, -0.02307379229023465, -0.09515402284722496] |
| recency-a0.3-b00.8-Binf-P1 | -0.0304 | -0.0379 | -0.0237 | 0 | -0.0163 | -0.0028 | -0.0108 | 0.0059 | 10 | -0.0017 | -0.0029 | -0.0071 | 0.0022 | 7 | -0.0018 | -0.0033 | -0.0074 | 0.0018 | 3 | -0.0021 | -0.0275 | -0.0326 | -0.0229 | [-0.09637657888327686, -0.02296852770109374, -0.08652415776006452] |
| threshold_fatigue-s2-m00.5-Binf-P0 | -0.2925 | -0.3197 | -0.2669 | 0 | -0.1929 | -0.1236 | -0.1432 | -0.1038 | 0 | -0.0883 | -0.2759 | -0.2983 | -0.255 | 0 | -0.1847 | -0.3145 | -0.3425 | -0.2883 | 0 | -0.205 | -0.0166 | -0.029 | -0.0068 | [-0.07393105357546335, -0.001816577144743925, -0.13702325413097316] |
| threshold_fatigue-s2-m00.5-Binf-P1 | -0.2833 | -0.3084 | -0.2588 | 0 | -0.188 | -0.1204 | -0.1412 | -0.1004 | 0 | -0.0859 | -0.2729 | -0.2944 | -0.2514 | 0 | -0.1832 | -0.3078 | -0.3344 | -0.2822 | 0 | -0.2017 | -0.0104 | -0.017 | -0.0044 | [-0.06806301476208827, -0.0012675349125085167, -0.12643358183992942] |


## [exploratory] Sensitivity: B sigma_gamma and tau smoothing vs matched


**table**

| fit_group | cell | estimator | n | angle_change_mean | angle_change_max | nll_change_mean | cos_change_mean | objective_change_min | objective_change_max | n_converged | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sens_sigma_gamma_0.3 | betabern-s2-m00.5-Binf-P0 | B | 20 | 0.4235 | 0.8409 | -0.000236 | -3.83e-07 | 1.2105 | 5.411 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | betabern-s2-m00.5-Binf-P1 | B | 20 | 0.4743 | 0.9119 | -0.000296 | 1.43e-05 | 1.876 | 5.661 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | recency-a0-b00.2-Binf-P0 | B | 20 | 0.2527 | 0.5251 | -0.000347 | 1.95e-05 | 0.3819 | 1.7473 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | recency-a0-b00.8-Binf-P0 | B | 20 | 0.2185 | 0.6545 | -0.000455 | 9.05e-05 | 0.3748 | 2.4008 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | betabern-s2-m00.5-Binf-P0 | B | 20 | 0.0832 | 0.2962 | 6.87e-05 | -1.06e-05 | -0.6496 | -0.141 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | betabern-s2-m00.5-Binf-P1 | B | 20 | 0.0752 | 0.4207 | 7.34e-05 | -1.95e-05 | -0.701 | -0.2271 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | recency-a0-b00.2-Binf-P0 | B | 20 | 0.0327 | 0.0857 | 4.75e-05 | -5.93e-06 | -0.2486 | -0.043 | 20 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | recency-a0-b00.8-Binf-P0 | B | 20 | 0.0307 | 0.087 | 6.44e-05 | -1.16e-05 | -0.3089 | -0.0491 | 20 | objective NOT comparable (different ridge prior) |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P0 | A | 20 | 0.0109 | 0.084 | 3.47e-06 | -3.04e-06 | -5.23e-12 | 0.0019 | 20 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P0 | C | 20 | 0.011 | 0.2205 | 2.8e-06 | -4.84e-06 | -2.47e-07 | 0.0119 | 20 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P1 | A | 20 | 0.0262 | 0.3407 | 7.65e-06 | -2.16e-06 | -5.46e-12 | 0.0063 | 20 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P1 | C | 20 | 0.0102 | 0.1033 | 1.4e-06 | 6.28e-07 | -8.76e-10 | 0.0026 | 20 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.2-Binf-P0 | A | 20 | 0.0154 | 0.213 | -4.54e-06 | -3.35e-06 | -1.66e-08 | 0.0254 | 20 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.2-Binf-P0 | C | 20 | 0.0107 | 0.213 | 6.38e-07 | -2.86e-06 | -5.49e-09 | 0.0254 | 20 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.8-Binf-P0 | A | 20 | 0.0253 | 0.2373 | 2.8e-06 | 1.96e-05 | -1.73e-11 | 0.0064 | 20 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.8-Binf-P0 | C | 20 | 0.0184 | 0.2373 | 3.33e-06 | 1.65e-05 | -7.51e-10 | 0.0064 | 20 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P0 | A | 20 | 0.0109 | 0.1523 | 7.41e-06 | -6.05e-06 | -3.27e-10 | 0.0016 | 20 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P0 | C | 20 | 0.016 | 0.2205 | 2.28e-06 | -6.76e-06 | -1.01e-09 | 0.0119 | 20 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P1 | A | 20 | 0.0171 | 0.3407 | 7.67e-06 | -5.6e-06 | 4.09e-12 | 0.0063 | 20 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P1 | C | 20 | 0.0105 | 0.2045 | 4.18e-06 | -7.19e-06 | -3.02e-10 | 0.0021 | 20 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.2-Binf-P0 | A | 20 | 0.0093 | 0.1496 | 3.22e-06 | -2.48e-06 | -1.16e-08 | 0.0056 | 20 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.2-Binf-P0 | C | 20 | 0.0077 | 0.1496 | 3.38e-06 | -2.81e-06 | -2.27e-13 | 0.0056 | 20 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.8-Binf-P0 | A | 20 | 0.032 | 0.2373 | 1.1e-05 | 1.59e-05 | -8.92e-10 | 0.0077 | 20 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.8-Binf-P0 | C | 20 | 0.0213 | 0.2373 | 7.87e-06 | 1.58e-05 | -3.41e-12 | 0.0064 | 20 | objective comparable |


## [exploratory] Convergence flags (fits kept, never dropped)


**table**

| fit_group | estimator | n_fits | n_not_converged | cells_not_converged | clarke_inf_max | starts_within_tol_min |
|---|---|---|---|---|---|---|
| matched | A | 1040 | 6 | ["recency-a0-b00.8-B3-P0", "recency-a0-b00.8-B3-P1", "recency-a0.05-b00.2-B3-P1", "recency-a0.05-b00.2-Binf-P0", "recency-a0.3-b00.8-B3-P0", "recency-a0.3-b00.8-Binf-P1"] | 0.05 | 1 |
| matched | B | 1040 | 5 | ["betabern-s2-m00.5-Binf-P0", "recency-a0.05-b00.8-Binf-P1", "recency-a0.3-b00.2-B3-P0", "recency-a0.3-b00.2-B3-P1", "recency-a0.3-b00.8-B3-P0"] | 0.0221 | 1 |
| matched | C | 1040 | 8 | ["betabern-s2-m00.8-Binf-P1", "betabern-s20-m00.2-Binf-P1", "betabern-s20-m00.8-Binf-P0", "recency-a0-b00.2-B6-P1", "recency-a0.05-b00.2-B6-P0", "recency-a0.05-b00.8-B3-P0", "recency-a0.3-b00.2-Binf-P1", "recency-a0.3-b00.8-B3-P1"] | 1.267 | 1 |
| matched | D | 1040 | 1 | ["recency-a0.3-b00.8-B3-P0"] | 0.0431 | 3 |
| mismatch_b0.5_c0.5 | A | 60 | 1 | ["betabern-s2-m00.5-Binf-P1"] | 0.8192 | 4 |
| mismatch_b0.5_c0.5 | B | 60 | 0 | [] | 0.0302 | 2 |
| mismatch_b0.5_c0.5 | C | 60 | 0 | [] | 0.0713 | 1 |
| mismatch_b0.5_c0.5 | D | 60 | 0 | [] | 0.0014 | 3 |
| mismatch_b0.5_c1 | A | 60 | 0 | [] | 0.0219 | 3 |
| mismatch_b0.5_c1 | B | 60 | 0 | [] | 0.1497 | 1 |
| mismatch_b0.5_c1 | C | 60 | 0 | [] | 0.1539 | 1 |
| mismatch_b0.5_c1 | D | 60 | 0 | [] | 0.1881 | 2 |
| mismatch_b0.5_c2 | A | 60 | 0 | [] | 0.0012 | 1 |
| mismatch_b0.5_c2 | B | 60 | 0 | [] | 0.227 | 1 |
| mismatch_b0.5_c2 | C | 60 | 0 | [] | 0.0021 | 1 |
| mismatch_b0.5_c2 | D | 60 | 0 | [] | 0.0068 | 2 |
| mismatch_b1_c0.5 | A | 60 | 0 | [] | 0.0129 | 3 |
| mismatch_b1_c0.5 | B | 60 | 0 | [] | 0.0036 | 5 |
| mismatch_b1_c0.5 | C | 60 | 1 | ["betabern-s2-m00.5-Binf-P1"] | 0.0297 | 1 |
| mismatch_b1_c0.5 | D | 60 | 0 | [] | 0.0074 | 1 |
| mismatch_b1_c1 | A | 60 | 0 | [] | 0.05 | 1 |
| mismatch_b1_c1 | B | 60 | 1 | ["betabern-s2-m00.5-Binf-P0"] | 0.0084 | 2 |
| mismatch_b1_c1 | C | 60 | 0 | [] | 0.2471 | 3 |
| mismatch_b1_c1 | D | 60 | 0 | [] | 0.004 | 5 |
| mismatch_b1_c2 | A | 60 | 0 | [] | 0.0032 | 2 |
| mismatch_b1_c2 | B | 60 | 0 | [] | 0.0987 | 1 |
| mismatch_b1_c2 | C | 60 | 0 | [] | 0.0023 | 1 |
| mismatch_b1_c2 | D | 60 | 0 | [] | 0.0048 | 1 |
| mismatch_b2_c0.5 | A | 60 | 1 | ["recency-a0-b00.2-Binf-P0"] | 0.1139 | 3 |
| mismatch_b2_c0.5 | B | 60 | 0 | [] | 0.0197 | 2 |
| mismatch_b2_c0.5 | C | 60 | 1 | ["betabern-s2-m00.5-Binf-P0"] | 0.0558 | 3 |
| mismatch_b2_c0.5 | D | 60 | 0 | [] | 0.3575 | 2 |
| mismatch_b2_c1 | A | 60 | 0 | [] | 0.0015 | 1 |
| mismatch_b2_c1 | B | 60 | 0 | [] | 0.0028 | 1 |
| mismatch_b2_c1 | C | 60 | 0 | [] | 0.0468 | 1 |
| mismatch_b2_c1 | D | 60 | 0 | [] | 0.0012 | 3 |
| mismatch_b2_c2 | A | 60 | 0 | [] | 0.0041 | 2 |
| mismatch_b2_c2 | B | 60 | 0 | [] | 0.0045 | 1 |
| mismatch_b2_c2 | C | 60 | 0 | [] | 0.0051 | 1 |
| mismatch_b2_c2 | D | 60 | 0 | [] | 0.0043 | 1 |
| sens_sigma_gamma_0.3 | B | 80 | 0 | [] | 0.004 | 1 |
| sens_sigma_gamma_3 | B | 80 | 0 | [] | 0.0033 | 3 |
| sens_tau_0.01 | A | 80 | 0 | [] | 0.2808 | 2 |
| sens_tau_0.01 | C | 80 | 0 | [] | 0.2115 | 4 |
| sens_tau_0.05 | A | 80 | 0 | [] | 0.9925 | 7 |
| sens_tau_0.05 | C | 80 | 0 | [] | 0.2866 | 1 |


## [exploratory] Intervention rate by round


## [exploratory] Shared-data hash check (main vs mismatch)


**summary**

| n_shared_datasets | n_hash_mismatch |
|---|---|
| 60 | 0 |


## [exploratory] Executed (assisted) vs autonomous success and the assisted-outcome confound (descriptive)

Exploratory, descriptive (DESIGN §0 condition 3). Executed success = the outcome the supervisor observed, human interventions included; autonomous success = counterfactual robot-only rollout of the same episode (same initial state, robot uniforms and policy weight; no supervisor). rescued = executed 1 & autonomous 0; harmed = executed 0 & autonomous 1. The supervisor's belief is updated from EXECUTED outcomes, so rescues by the supervisor raise its own belief in robot competence (assisted-outcome confound); r = per-seed Pearson correlation over episodes of the true belief before episode e with that episode's executed / autonomous success. Not an input to any estimator or supervisor.


**by_cell**

| cell | n | executed_success_mean | autonomous_success_mean | rescued_frac_mean | harmed_frac_mean | r_belief_executed_mean | r_belief_executed_min | r_belief_executed_max | r_belief_executed_n_nonfinite | r_belief_autonomous_mean | r_belief_autonomous_min | r_belief_autonomous_max | r_belief_autonomous_n_nonfinite | r_exec_minus_auto_mean | r_exec_minus_auto_min | r_exec_minus_auto_max | r_exec_minus_auto_n_nonfinite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | 20 | 0.7465 | 0.5292 | 0.227 | 0.0097 | 0.3551 | 0.2368 | 0.4192 | 0 | 0.5822 | 0.5321 | 0.6686 | 0 | -0.2271 | -0.3255 | -0.1421 | 0 |
| betabern-s2-m00.2-Binf-P1 | 20 | 0.7467 | 0.534 | 0.224 | 0.0112 | 0.3219 | 0.1911 | 0.4117 | 0 | 0.5344 | 0.4167 | 0.6373 | 0 | -0.2126 | -0.3317 | -0.1246 | 0 |
| betabern-s2-m00.5-Binf-P0 | 20 | 0.7438 | 0.5292 | 0.2243 | 0.0097 | 0.3611 | 0.2295 | 0.4135 | 0 | 0.5905 | 0.5256 | 0.676 | 0 | -0.2294 | -0.3382 | -0.1557 | 0 |
| betabern-s2-m00.5-Binf-P1 | 20 | 0.7435 | 0.534 | 0.2213 | 0.0118 | 0.3309 | 0.1804 | 0.4016 | 0 | 0.5436 | 0.4271 | 0.6422 | 0 | -0.2126 | -0.3504 | -0.1531 | 0 |
| betabern-s2-m00.8-Binf-P0 | 20 | 0.7405 | 0.5292 | 0.221 | 0.0097 | 0.3326 | 0.1955 | 0.3952 | 0 | 0.563 | 0.4966 | 0.6443 | 0 | -0.2304 | -0.3011 | -0.1609 | 0 |
| betabern-s2-m00.8-Binf-P1 | 20 | 0.7405 | 0.534 | 0.2182 | 0.0118 | 0.3031 | 0.146 | 0.3839 | 0 | 0.517 | 0.3865 | 0.614 | 0 | -0.2139 | -0.318 | -0.1457 | 0 |
| betabern-s20-m00.2-Binf-P0 | 20 | 0.7642 | 0.5292 | 0.244 | 0.009 | 0.3563 | 0.1943 | 0.4482 | 0 | 0.6033 | 0.5508 | 0.6817 | 0 | -0.247 | -0.3863 | -0.1296 | 0 |
| betabern-s20-m00.2-Binf-P1 | 20 | 0.7635 | 0.534 | 0.2398 | 0.0103 | 0.3252 | 0.144 | 0.4338 | 0 | 0.5533 | 0.4562 | 0.6498 | 0 | -0.2281 | -0.3948 | -0.1246 | 0 |
| betabern-s20-m00.5-Binf-P0 | 20 | 0.7422 | 0.5292 | 0.2228 | 0.0097 | 0.3854 | 0.2619 | 0.4383 | 0 | 0.6021 | 0.5462 | 0.6736 | 0 | -0.2166 | -0.3287 | -0.15 | 0 |
| betabern-s20-m00.5-Binf-P1 | 20 | 0.742 | 0.534 | 0.2193 | 0.0112 | 0.3573 | 0.2123 | 0.4225 | 0 | 0.5571 | 0.4649 | 0.6389 | 0 | -0.1997 | -0.3428 | -0.1288 | 0 |
| betabern-s20-m00.8-Binf-P0 | 20 | 0.7195 | 0.5292 | 0.2005 | 0.0103 | 0.2278 | 0.1333 | 0.2775 | 0 | 0.4265 | 0.2982 | 0.5193 | 0 | -0.1988 | -0.2769 | -0.0834 | 0 |
| betabern-s20-m00.8-Binf-P1 | 20 | 0.7215 | 0.534 | 0.199 | 0.0115 | 0.2035 | 0.0894 | 0.2703 | 0 | 0.3921 | 0.2169 | 0.4998 | 0 | -0.1886 | -0.2592 | -0.047 | 0 |
| lapse-s2-m00.5-Binf-P0 | 20 | 0.7257 | 0.5292 | 0.207 | 0.0105 | 0.3797 | 0.2384 | 0.4711 | 0 | 0.5869 | 0.481 | 0.6716 | 0 | -0.2072 | -0.3399 | -0.1146 | 0 |
| lapse-s2-m00.5-Binf-P1 | 20 | 0.7258 | 0.534 | 0.204 | 0.0123 | 0.3484 | 0.1906 | 0.4388 | 0 | 0.5425 | 0.4552 | 0.6378 | 0 | -0.1941 | -0.3487 | -0.1057 | 0 |
| recency-a0-b00.2-B3-P0 | 20 | 0.666 | 0.5292 | 0.1547 | 0.018 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.2-B3-P1 | 20 | 0.6705 | 0.534 | 0.1565 | 0.02 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.2-B6-P0 | 20 | 0.8085 | 0.5292 | 0.2855 | 0.0063 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.2-B6-P1 | 20 | 0.8145 | 0.534 | 0.2865 | 0.006 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.2-Binf-P0 | 20 | 0.8408 | 0.5292 | 0.3165 | 0.005 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.2-Binf-P1 | 20 | 0.8432 | 0.534 | 0.3147 | 0.0055 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-B3-P0 | 20 | 0.624 | 0.5292 | 0.1087 | 0.014 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-B3-P1 | 20 | 0.633 | 0.534 | 0.114 | 0.015 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-B6-P0 | 20 | 0.6415 | 0.5292 | 0.1242 | 0.012 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-B6-P1 | 20 | 0.6492 | 0.534 | 0.1288 | 0.0135 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-Binf-P0 | 20 | 0.6413 | 0.5292 | 0.124 | 0.012 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0-b00.8-Binf-P1 | 20 | 0.649 | 0.534 | 0.1285 | 0.0135 | nan | nan | nan | 20 | nan | nan | nan | 20 | nan | nan | nan | 20 |
| recency-a0.05-b00.2-B3-P0 | 20 | 0.658 | 0.5292 | 0.1435 | 0.0148 | 0.5203 | 0.4412 | 0.5997 | 0 | 0.6159 | 0.5639 | 0.6796 | 0 | -0.0956 | -0.1751 | -0.0313 | 0 |
| recency-a0.05-b00.2-B3-P1 | 20 | 0.6625 | 0.534 | 0.144 | 0.0155 | 0.4814 | 0.3438 | 0.5643 | 0 | 0.5642 | 0.4803 | 0.6442 | 0 | -0.0828 | -0.177 | 0.00078 | 0 |
| recency-a0.05-b00.2-B6-P0 | 20 | 0.729 | 0.5292 | 0.2108 | 0.011 | 0.3676 | 0.2155 | 0.4649 | 0 | 0.6043 | 0.5456 | 0.6802 | 0 | -0.2367 | -0.3403 | -0.1493 | 0 |
| recency-a0.05-b00.2-B6-P1 | 20 | 0.7302 | 0.534 | 0.209 | 0.0128 | 0.3341 | 0.1807 | 0.4369 | 0 | 0.5523 | 0.4356 | 0.6396 | 0 | -0.2183 | -0.314 | -0.1261 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 20 | 0.736 | 0.5292 | 0.218 | 0.0112 | 0.3474 | 0.2031 | 0.4378 | 0 | 0.6028 | 0.5514 | 0.6718 | 0 | -0.2554 | -0.3613 | -0.1806 | 0 |
| recency-a0.05-b00.2-Binf-P1 | 20 | 0.7368 | 0.534 | 0.2155 | 0.0128 | 0.3119 | 0.1615 | 0.4264 | 0 | 0.5507 | 0.4356 | 0.637 | 0 | -0.2388 | -0.3517 | -0.1498 | 0 |
| recency-a0.05-b00.8-B3-P0 | 20 | 0.6548 | 0.5292 | 0.14 | 0.0145 | 0.4376 | 0.3577 | 0.5056 | 0 | 0.5482 | 0.4878 | 0.6296 | 0 | -0.1106 | -0.2002 | -0.0356 | 0 |
| recency-a0.05-b00.8-B3-P1 | 20 | 0.6587 | 0.534 | 0.1405 | 0.0158 | 0.3977 | 0.2788 | 0.4864 | 0 | 0.4982 | 0.4102 | 0.5735 | 0 | -0.1005 | -0.1811 | -0.0175 | 0 |
| recency-a0.05-b00.8-B6-P0 | 20 | 0.707 | 0.5292 | 0.189 | 0.0112 | 0.3511 | 0.2269 | 0.4035 | 0 | 0.559 | 0.4848 | 0.6426 | 0 | -0.2079 | -0.2649 | -0.1367 | 0 |
| recency-a0.05-b00.8-B6-P1 | 20 | 0.7095 | 0.534 | 0.1888 | 0.0133 | 0.3147 | 0.1899 | 0.3796 | 0 | 0.5086 | 0.4014 | 0.5909 | 0 | -0.1939 | -0.2519 | -0.1009 | 0 |
| recency-a0.05-b00.8-Binf-P0 | 20 | 0.7112 | 0.5292 | 0.1937 | 0.0118 | 0.3426 | 0.2269 | 0.396 | 0 | 0.56 | 0.4848 | 0.6394 | 0 | -0.2174 | -0.2757 | -0.1552 | 0 |
| recency-a0.05-b00.8-Binf-P1 | 20 | 0.713 | 0.534 | 0.1918 | 0.0128 | 0.3075 | 0.1899 | 0.37 | 0 | 0.5096 | 0.4014 | 0.5944 | 0 | -0.2022 | -0.2816 | -0.1009 | 0 |
| recency-a0.3-b00.2-B3-P0 | 20 | 0.6453 | 0.5292 | 0.1325 | 0.0165 | 0.4467 | 0.3337 | 0.5317 | 0 | 0.5403 | 0.4703 | 0.6087 | 0 | -0.0936 | -0.1794 | -0.0145 | 0 |
| recency-a0.3-b00.2-B3-P1 | 20 | 0.6532 | 0.534 | 0.136 | 0.0168 | 0.4041 | 0.2574 | 0.5338 | 0 | 0.4827 | 0.3664 | 0.6018 | 0 | -0.0786 | -0.1859 | 0.0096 | 0 |
| recency-a0.3-b00.2-B6-P0 | 20 | 0.7072 | 0.5292 | 0.1908 | 0.0128 | 0.2555 | 0.1075 | 0.3968 | 0 | 0.4959 | 0.4177 | 0.5878 | 0 | -0.2404 | -0.3257 | -0.1468 | 0 |
| recency-a0.3-b00.2-B6-P1 | 20 | 0.7108 | 0.534 | 0.1905 | 0.0138 | 0.2204 | 0.0634 | 0.371 | 0 | 0.4376 | 0.3004 | 0.5907 | 0 | -0.2171 | -0.3222 | -0.1032 | 0 |
| recency-a0.3-b00.2-Binf-P0 | 20 | 0.715 | 0.5292 | 0.1985 | 0.0128 | 0.2255 | 0.0791 | 0.3809 | 0 | 0.4915 | 0.4009 | 0.5772 | 0 | -0.266 | -0.3396 | -0.16 | 0 |
| recency-a0.3-b00.2-Binf-P1 | 20 | 0.7177 | 0.534 | 0.1975 | 0.0138 | 0.1901 | 0.0417 | 0.355 | 0 | 0.4339 | 0.3004 | 0.5813 | 0 | -0.2437 | -0.3229 | -0.1126 | 0 |
| recency-a0.3-b00.8-B3-P0 | 20 | 0.6455 | 0.5292 | 0.1328 | 0.0165 | 0.4297 | 0.3059 | 0.5303 | 0 | 0.5265 | 0.4553 | 0.5966 | 0 | -0.0968 | -0.19 | -0.0123 | 0 |
| recency-a0.3-b00.8-B3-P1 | 20 | 0.6542 | 0.534 | 0.1368 | 0.0165 | 0.3823 | 0.2426 | 0.5328 | 0 | 0.4685 | 0.3583 | 0.5902 | 0 | -0.0862 | -0.193 | -0.0054 | 0 |
| recency-a0.3-b00.8-B6-P0 | 20 | 0.7045 | 0.5292 | 0.188 | 0.0128 | 0.246 | 0.0657 | 0.3892 | 0 | 0.4854 | 0.3885 | 0.5769 | 0 | -0.2394 | -0.3336 | -0.1441 | 0 |
| recency-a0.3-b00.8-B6-P1 | 20 | 0.7082 | 0.534 | 0.1878 | 0.0135 | 0.2082 | 0.0131 | 0.3505 | 0 | 0.4256 | 0.2897 | 0.5809 | 0 | -0.2174 | -0.3165 | -0.109 | 0 |
| recency-a0.3-b00.8-Binf-P0 | 20 | 0.712 | 0.5292 | 0.1955 | 0.0128 | 0.2168 | 0.0544 | 0.373 | 0 | 0.4815 | 0.3866 | 0.5659 | 0 | -0.2647 | -0.335 | -0.1704 | 0 |
| recency-a0.3-b00.8-Binf-P1 | 20 | 0.7145 | 0.534 | 0.1942 | 0.0138 | 0.1814 | 0.0131 | 0.3387 | 0 | 0.4234 | 0.2897 | 0.5707 | 0 | -0.242 | -0.3175 | -0.1201 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | 20 | 0.6678 | 0.5292 | 0.144 | 0.0055 | 0.3636 | 0.3051 | 0.4492 | 0 | 0.572 | 0.4886 | 0.6464 | 0 | -0.2084 | -0.2634 | -0.1395 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 20 | 0.6678 | 0.534 | 0.14 | 0.0063 | 0.3261 | 0.2324 | 0.428 | 0 | 0.5209 | 0.3582 | 0.6241 | 0 | -0.1948 | -0.2591 | -0.1258 | 0 |


**by_round (key cells; all cells in the CSV)**

| cell | round | n | checkpoint_weight | mean_true_belief | success_rate | autonomous_success_rate | rescued_frac | harmed_frac | success_rate_ordinary | autonomous_success_rate_ordinary | rescued_frac_ordinary | harmed_frac_ordinary |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | 0 | 20 | 0 | 0.4313 | 0.3975 | 0.0725 | 0.325 | 0 | 0.3975 | 0.0725 | 0.325 | 0 |
| betabern-s2-m00.5-Binf-P0 | 1 | 20 | 0.1111 | 0.4311 | 0.4875 | 0.115 | 0.3775 | 0.005 | 0.4875 | 0.115 | 0.3775 | 0.005 |
| betabern-s2-m00.5-Binf-P0 | 2 | 20 | 0.2222 | 0.4759 | 0.605 | 0.22 | 0.3975 | 0.0125 | 0.605 | 0.22 | 0.3975 | 0.0125 |
| betabern-s2-m00.5-Binf-P0 | 3 | 20 | 0.3333 | 0.518 | 0.6625 | 0.335 | 0.335 | 0.0075 | 0.6625 | 0.335 | 0.335 | 0.0075 |
| betabern-s2-m00.5-Binf-P0 | 4 | 20 | 0.4444 | 0.5613 | 0.7675 | 0.4925 | 0.2825 | 0.0075 | 0.7675 | 0.4925 | 0.2825 | 0.0075 |
| betabern-s2-m00.5-Binf-P0 | 5 | 20 | 0.5556 | 0.6018 | 0.8 | 0.6075 | 0.215 | 0.0225 | 0.8 | 0.6075 | 0.215 | 0.0225 |
| betabern-s2-m00.5-Binf-P0 | 6 | 20 | 0.6667 | 0.6356 | 0.8775 | 0.7625 | 0.125 | 0.01 | 0.8775 | 0.7625 | 0.125 | 0.01 |
| betabern-s2-m00.5-Binf-P0 | 7 | 20 | 0.7778 | 0.6692 | 0.9025 | 0.8075 | 0.1125 | 0.0175 | 0.9025 | 0.8075 | 0.1125 | 0.0175 |
| betabern-s2-m00.5-Binf-P0 | 8 | 20 | 0.8889 | 0.6998 | 0.955 | 0.9225 | 0.0425 | 0.01 | 0.955 | 0.9225 | 0.0425 | 0.01 |
| betabern-s2-m00.5-Binf-P0 | 9 | 20 | 1 | 0.7279 | 0.9825 | 0.9575 | 0.03 | 0.005 | 0.9825 | 0.9575 | 0.03 | 0.005 |
| recency-a0.05-b00.2-Binf-P0 | 0 | 20 | 0 | 0.3139 | 0.48 | 0.0725 | 0.4075 | 0 | 0.48 | 0.0725 | 0.4075 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 1 | 20 | 0.1111 | 0.4106 | 0.49 | 0.115 | 0.38 | 0.005 | 0.49 | 0.115 | 0.38 | 0.005 |
| recency-a0.05-b00.2-Binf-P0 | 2 | 20 | 0.2222 | 0.5093 | 0.6025 | 0.22 | 0.395 | 0.0125 | 0.6025 | 0.22 | 0.395 | 0.0125 |
| recency-a0.05-b00.2-Binf-P0 | 3 | 20 | 0.3333 | 0.5695 | 0.6275 | 0.335 | 0.3 | 0.0075 | 0.6275 | 0.335 | 0.3 | 0.0075 |
| recency-a0.05-b00.2-Binf-P0 | 4 | 20 | 0.4444 | 0.6416 | 0.7225 | 0.4925 | 0.2475 | 0.0175 | 0.7225 | 0.4925 | 0.2475 | 0.0175 |
| recency-a0.05-b00.2-Binf-P0 | 5 | 20 | 0.5556 | 0.7195 | 0.78 | 0.6075 | 0.1875 | 0.015 | 0.78 | 0.6075 | 0.1875 | 0.015 |
| recency-a0.05-b00.2-Binf-P0 | 6 | 20 | 0.6667 | 0.7757 | 0.855 | 0.7625 | 0.1125 | 0.02 | 0.855 | 0.7625 | 0.1125 | 0.02 |
| recency-a0.05-b00.2-Binf-P0 | 7 | 20 | 0.7778 | 0.8377 | 0.8825 | 0.8075 | 0.09 | 0.015 | 0.8825 | 0.8075 | 0.09 | 0.015 |
| recency-a0.05-b00.2-Binf-P0 | 8 | 20 | 0.8889 | 0.892 | 0.9425 | 0.9225 | 0.035 | 0.015 | 0.9425 | 0.9225 | 0.035 | 0.015 |
| recency-a0.05-b00.2-Binf-P0 | 9 | 20 | 1 | 0.9352 | 0.9775 | 0.9575 | 0.025 | 0.005 | 0.9775 | 0.9575 | 0.025 | 0.005 |
| recency-a0.05-b00.8-Binf-P0 | 0 | 20 | 0 | 0.6123 | 0.28 | 0.0725 | 0.21 | 0.0025 | 0.28 | 0.0725 | 0.21 | 0.0025 |
| recency-a0.05-b00.8-Binf-P0 | 1 | 20 | 0.1111 | 0.4602 | 0.455 | 0.115 | 0.345 | 0.005 | 0.455 | 0.115 | 0.345 | 0.005 |
| recency-a0.05-b00.8-Binf-P0 | 2 | 20 | 0.2222 | 0.5146 | 0.5925 | 0.22 | 0.385 | 0.0125 | 0.5925 | 0.22 | 0.385 | 0.0125 |
| recency-a0.05-b00.8-Binf-P0 | 3 | 20 | 0.3333 | 0.5708 | 0.6275 | 0.335 | 0.3025 | 0.01 | 0.6275 | 0.335 | 0.3025 | 0.01 |
| recency-a0.05-b00.8-Binf-P0 | 4 | 20 | 0.4444 | 0.6403 | 0.72 | 0.4925 | 0.245 | 0.0175 | 0.72 | 0.4925 | 0.245 | 0.0175 |
| recency-a0.05-b00.8-Binf-P0 | 5 | 20 | 0.5556 | 0.719 | 0.78 | 0.6075 | 0.1875 | 0.015 | 0.78 | 0.6075 | 0.1875 | 0.015 |
| recency-a0.05-b00.8-Binf-P0 | 6 | 20 | 0.6667 | 0.7755 | 0.855 | 0.7625 | 0.1125 | 0.02 | 0.855 | 0.7625 | 0.1125 | 0.02 |
| recency-a0.05-b00.8-Binf-P0 | 7 | 20 | 0.7778 | 0.8376 | 0.8825 | 0.8075 | 0.09 | 0.015 | 0.8825 | 0.8075 | 0.09 | 0.015 |
| recency-a0.05-b00.8-Binf-P0 | 8 | 20 | 0.8889 | 0.8919 | 0.9425 | 0.9225 | 0.035 | 0.015 | 0.9425 | 0.9225 | 0.035 | 0.015 |
| recency-a0.05-b00.8-Binf-P0 | 9 | 20 | 1 | 0.9352 | 0.9775 | 0.9575 | 0.025 | 0.005 | 0.9775 | 0.9575 | 0.025 | 0.005 |


## [prespecified-estimation] Interval-method agreement: percentile (primary) vs BCa vs t on decision-relevant endpoints

Percentile intervals are PRIMARY (prespecified) and alone decide; BCa and t are sensitivity checks (DESIGN §1, condition 9). A row with agree = no is reported as method-fragile; the decision is never changed. Effect-size intervals are not decision-relevant and are not listed.

Checked 116 decision-relevant endpoint/decision rows; **5 where percentile, BCa and t disagree** (listed first).

**Complete interval-method agreement table (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** 278 rows, 21 where percentile, BCa and t disagree on the stated criterion. The frozen table (section interval_agreement) checked 116 rows (5 disagreements); this adds H2_budget and the beta/c mismatch rows. Only the H1 and H3 decision rows are decision-relevant; all of them agree. 9 mismatch disagreements are numerically zero differences (|mean| < 1e-6, C collapsed to A). Percentile intervals remain primary; nothing is re-decided. Full table: section R1_interval_agreement_complete.


**disagreements**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2 | recency-a0.05-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | yes | no | no | -6.22e-05 | -0.000145 | 6.21e-06 | -0.000164 | -2.93e-06 | -0.000145 | 2.05e-05 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0041 | 2.46e-05 | 0.008 | -0.000229 | 0.0078 | -0.000247 | 0.0085 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0113 | -0.0238 | -0.0013 | -0.0275 | -0.0025 | -0.0235 | 0.001 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | yes | no | no | -0.000717 | -0.0017 | 5.16e-05 | -0.0019 | -5.78e-05 | -0.0016 | 0.000214 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | no | no | -0.0055 | -0.0105 | -0.0005 | -0.01 | -2.78e-18 | -0.0111 | 7.39e-05 |


**all**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1_primary | betabern-s2-m00.5-Binf-P0 | nll | 95% lower bound > 0 | yes | yes | yes | yes | 0.0063 | 0.0034 | 0.0095 | 0.0036 | 0.0099 | 0.003 | 0.0097 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | cos | 95% lower bound > 0 | yes | yes | yes | yes | 0.000468 | 0.000184 | 0.000783 | 0.000211 | 0.000827 | 0.000138 | 0.000798 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | DECISION (both endpoints) | H1 rule | yes | yes | yes | yes |  |  |  |  |  |  |  |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | nll | 95% lower bound > 0 | yes | yes | yes | yes | 0.0058 | 0.0029 | 0.0089 | 0.0031 | 0.0092 | 0.0025 | 0.009 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | cos | 95% lower bound > 0 | yes | yes | yes | yes | 0.000531 | 0.000207 | 0.000892 | 0.000235 | 0.000943 | 0.000151 | 0.00091 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | DECISION (both endpoints) | H1 rule | yes | yes | yes | yes |  |  |  |  |  |  |  |
| H3 | recency-a0-b00.2-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | -0.000137 | -0.000223 | -6.32e-05 | -0.00024 | -7.13e-05 | -0.000223 | -5.17e-05 |
| H3 | recency-a0-b00.2-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | 8.06e-06 | 1.89e-06 | 1.48e-05 | 2.6e-06 | 1.61e-05 | 1.05e-06 | 1.51e-05 |
| H3 | recency-a0-b00.8-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | -0.000136 | -0.000346 | 4.37e-05 | -0.000426 | 2.02e-05 | -0.000351 | 7.88e-05 |
| H3 | recency-a0-b00.8-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | -3.7e-06 | -1.11e-05 | 2.88e-06 | -1.23e-05 | 2.16e-06 | -1.12e-05 | 3.83e-06 |
| H3 | all (IUT) | DECISION (IUT) | H3 rule | yes | yes | yes | yes |  |  |  |  |  |  |  |
| H2 | betabern-s2-m00.5-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | yes | yes | 0.0019 | 0.000652 | 0.003 | 0.00056 | 0.0029 | 0.000545 | 0.0032 |
| H2 | betabern-s2-m00.5-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -5.88e-05 | -0.000158 | 1.64e-05 | -0.000196 | 4.42e-06 | -0.000156 | 3.86e-05 |
| H2 | betabern-s2-m00.5-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.62e-05 | -0.000163 | 0.000129 | -0.00016 | 0.000133 | -0.000175 | 0.000143 |
| H2 | betabern-s2-m00.5-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 7.6 | -0.9 | 15.55 | -1.45 | 15.05 | -1.394 | 16.594 |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0093 | 0.004 | 0.0148 | 0.0042 | 0.0151 | 0.0034 | 0.0151 |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0138 | 0.01 | 0.0181 | 0.0104 | 0.0186 | 0.0095 | 0.0182 |
| H2 | betabern-s2-m00.5-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -4.25e-05 | -0.000172 | 8.34e-05 | -0.000177 | 7.94e-05 | -0.000183 | 9.84e-05 |
| H2 | betabern-s2-m00.5-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.00055 | -0.0012 | 0.000118 | -0.0012 | 0.000104 | -0.0013 | 0.000176 |
| H2 | betabern-s2-m00.5-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0246 | 0.0053 | -0.028 | 0.0036 | -0.0245 | 0.0082 |
| H2 | recency-a0-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -8.16e-05 | -0.000315 | 0.000137 | -0.000324 | 0.00013 | -0.000328 | 0.000165 |
| H2 | recency-a0-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.69e-05 | -4.8e-05 | 1.23e-05 | -4.84e-05 | 1.2e-05 | -5.02e-05 | 1.64e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -4.55e-05 | -0.00014 | 4.11e-05 | -0.000144 | 3.61e-05 | -0.000144 | 5.34e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 3.4 | -4.5512 | 10.95 | -5.05 | 10.65 | -5.097 | 11.897 |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | 6.57e-06 | 1.01e-06 | 1.23e-05 | 1.18e-06 | 1.26e-05 | 3.17e-07 | 1.28e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000474 | -0.000792 | -0.000195 | -0.000837 | -0.000222 | -0.000807 | -0.000142 |
| H2 | recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0175 | 0.0015 | -0.0169 | 0.0022 | -0.0187 | 0.0024 |
| H2 | recency-a0-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -2.38e-05 | -0.000168 | 0.000114 | -0.000176 | 0.000109 | -0.000177 | 0.000129 |
| H2 | recency-a0-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 2.53e-05 | -5.02e-05 | 0.000123 | -3.78e-05 | 0.000153 | -7.03e-05 | 0.000121 |
| H2 | recency-a0-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -2.76e-05 | -8.75e-05 | 3.15e-05 | -9e-05 | 2.99e-05 | -9.37e-05 | 3.84e-05 |
| H2 | recency-a0-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 4.3 | -4.35 | 12.4 | -4.9155 | 11.961 | -4.8713 | 13.4713 |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000134 | -0.000177 | -9.25e-05 | -0.000181 | -9.56e-05 | -0.000181 | -8.68e-05 |
| H2 | recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000963 | -0.0019 | 0.000109 | -0.0018 | 0.000224 | -0.0021 | 0.000139 |
| H2 | recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000927 | -0.0148 | 0.0126 | -0.0143 | 0.0131 | -0.016 | 0.0142 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -0.000317 | -0.0021 | 0.0014 | -0.0022 | 0.0013 | -0.0022 | 0.0016 |
| H2 | recency-a0.05-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -2.55e-05 | -0.000103 | 4.65e-05 | -0.000108 | 4.33e-05 | -0.000107 | 5.64e-05 |
| H2 | recency-a0.05-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.65e-05 | -0.000124 | 4.93e-05 | -0.000127 | 4.78e-05 | -0.000134 | 6.06e-05 |
| H2 | recency-a0.05-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 5.65 | -2.55 | 13.65 | -2.8 | 13.35 | -3.1638 | 14.4638 |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0031 | -0.0016 | 0.0077 | -0.0018 | 0.0076 | -0.0019 | 0.0082 |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0171 | 0.0146 | 0.0196 | 0.0147 | 0.0196 | 0.0144 | 0.0198 |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000128 | -0.000451 | 0.000757 | -0.000421 | 0.000795 | -0.000532 | 0.000787 |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000858 | -0.0028 | 0.0012 | -0.0027 | 0.0014 | -0.0031 | 0.0014 |
| H2 | recency-a0.05-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0051 | -0.0196 | 0.0116 | -0.0176 | 0.0153 | -0.0224 | 0.0123 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000472 | -0.000979 | 0.0019 | -0.001 | 0.0019 | -0.0011 | 0.0021 |
| H2 | recency-a0.05-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | yes | no | no | -6.22e-05 | -0.000145 | 6.21e-06 | -0.000164 | -2.93e-06 | -0.000145 | 2.05e-05 |
| H2 | recency-a0.05-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.87e-05 | -9.91e-05 | 2.81e-05 | -9.37e-05 | 3.54e-05 | -0.000108 | 3.04e-05 |
| H2 | recency-a0.05-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 5.7 | -2.7 | 13.7 | -3.45 | 13.1 | -3.2782 | 14.6782 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0041 | 2.46e-05 | 0.008 | -0.000229 | 0.0078 | -0.000247 | 0.0085 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0181 | 0.0159 | 0.0203 | 0.0158 | 0.0202 | 0.0156 | 0.0205 |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000368 | -0.000959 | 0.000167 | -0.000992 | 0.00014 | -0.000975 | 0.00024 |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.00075 | -0.0034 | 0.0014 | -0.0042 | 0.0011 | -0.0034 | 0.0019 |
| H2 | recency-a0.05-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0095 | -0.0221 | 0.0036 | -0.0213 | 0.0047 | -0.0236 | 0.0047 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000557 | -0.0023 | 0.0032 | -0.0024 | 0.003 | -0.0025 | 0.0036 |
| H2 | recency-a0.3-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.29e-05 | -7.07e-05 | 4.22e-05 | -7.16e-05 | 4.16e-05 | -7.61e-05 | 5.04e-05 |
| H2 | recency-a0.3-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.4e-05 | -0.000114 | 8.67e-05 | -0.000112 | 8.95e-05 | -0.000124 | 9.57e-05 |
| H2 | recency-a0.3-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 6.8 | -2.3 | 15.25 | -3.15 | 14.55 | -2.8006 | 16.4006 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0032 | -0.0021 | 0.0083 | -0.0024 | 0.008 | -0.0025 | 0.0089 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0287 | 0.0252 | 0.0324 | 0.0253 | 0.0326 | 0.0247 | 0.0327 |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000313 | -0.000869 | 0.000239 | -0.000889 | 0.00022 | -0.000922 | 0.000296 |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0016 | -0.0055 | 0.0018 | -0.0061 | 0.0015 | -0.0056 | 0.0024 |
| H2 | recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0172 | -0.0364 | 0.0044 | -0.0343 | 0.0083 | -0.0401 | 0.0056 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000239 | -0.0025 | 0.0028 | -0.0026 | 0.0027 | -0.0027 | 0.0032 |
| H2 | recency-a0.3-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.5e-05 | -6.71e-05 | 3.9e-05 | -6.41e-05 | 4.21e-05 | -7.35e-05 | 4.35e-05 |
| H2 | recency-a0.3-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 9.59e-06 | -9e-05 | 0.000112 | -8.64e-05 | 0.000115 | -0.0001 | 0.00012 |
| H2 | recency-a0.3-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 7.2 | -2.05 | 15.85 | -3 | 15.2 | -2.6261 | 17.0261 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.003 | -0.0026 | 0.0082 | -0.0029 | 0.0079 | -0.0029 | 0.0089 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0284 | 0.0246 | 0.0322 | 0.0249 | 0.0325 | 0.0242 | 0.0325 |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.000934 | 0.00036 | -0.000934 | 0.000361 | -0.000998 | 0.000423 |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0015 | -0.003 | 0.0068 | -0.0024 | 0.008 | -0.004 | 0.0069 |
| H2 | recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0158 | -0.0356 | 0.0062 | -0.0331 | 0.0101 | -0.0391 | 0.0074 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000125 | -0.000875 | 0.00075 | -0.000875 | 0.000875 | -0.001 | 0.000763 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0038 | -0.01 | 0.0025 | -0.01 | 0.0025 | -0.0106 | 0.0031 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -1.25e-05 | -0.000141 | 0.000119 | -0.000134 | 0.000125 | -0.000151 | 0.000126 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -4.25e-05 | -0.000174 | 8.67e-05 | -0.000176 | 8.47e-05 | -0.000183 | 9.84e-05 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.00055 | -0.0012 | 0.000116 | -0.0012 | 0.000109 | -0.0013 | 0.000176 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0246 | 0.0053 | -0.0285 | 0.0035 | -0.0245 | 0.0082 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0025 | -0.0037 | 0.0088 | -0.0037 | 0.0088 | -0.004 | 0.009 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -1.56e-06 | -9.38e-06 | 6.25e-06 | -9.38e-06 | 6.25e-06 | -1.04e-05 | 7.28e-06 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | yes | yes | 6.57e-06 | 9.28e-07 | 1.22e-05 | 1.09e-06 | 1.24e-05 | 3.17e-07 | 1.28e-05 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | yes | yes | -0.000474 | -0.000797 | -0.000191 | -0.000857 | -0.000223 | -0.000807 | -0.000142 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0175 | 0.0019 | -0.0169 | 0.0027 | -0.0187 | 0.0024 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | yes | yes | -0.0005 | -0.001 | -0.000125 | -0.0011 | -0.000125 | -0.00098 | -1.98e-05 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | yes | yes | -0.0112 | -0.0212 | -0.0038 | -0.0237 | -0.005 | -0.0209 | -0.0016 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | yes | yes | yes | yes | -5.78e-05 | -9.69e-05 | -2.34e-05 | -0.000103 | -2.66e-05 | -9.79e-05 | -1.78e-05 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | yes | yes | -0.000134 | -0.000178 | -9.33e-05 | -0.000182 | -9.6e-05 | -0.000181 | -8.68e-05 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.000963 | -0.0019 | 8.58e-05 | -0.0019 | 0.000185 | -0.0021 | 0.000139 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.000927 | -0.0149 | 0.0126 | -0.0149 | 0.0126 | -0.016 | 0.0142 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0.000375 | -0.0016 | 0.0025 | -0.0015 | 0.0026 | -0.0019 | 0.0026 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0038 | -0.0137 | 0.005 | -0.0138 | 0.005 | -0.014 | 0.0065 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | 9.45e-05 | -0.000691 | 0.000888 | -0.000675 | 0.000899 | -0.000757 | 0.000946 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | 0.000128 | -0.000452 | 0.000752 | -0.000406 | 0.000812 | -0.000532 | 0.000787 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.000858 | -0.0028 | 0.0013 | -0.0027 | 0.0015 | -0.0031 | 0.0014 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0051 | -0.0197 | 0.0117 | -0.0182 | 0.0145 | -0.0224 | 0.0123 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0015 | -0.0041 | 0.000875 | -0.0042 | 0.00075 | -0.0042 | 0.0012 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0113 | -0.0238 | -0.0013 | -0.0275 | -0.0025 | -0.0235 | 0.001 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | yes | no | no | -0.000717 | -0.0017 | 5.16e-05 | -0.0019 | -5.78e-05 | -0.0016 | 0.000214 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000368 | -0.000963 | 0.000163 | -0.001 | 0.000127 | -0.000975 | 0.00024 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.00075 | -0.0035 | 0.0014 | -0.0043 | 0.001 | -0.0034 | 0.0019 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0095 | -0.0224 | 0.0037 | -0.0221 | 0.004 | -0.0236 | 0.0047 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0015 | -0.007 | 0.004 | -0.007 | 0.004 | -0.0074 | 0.0044 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -5.55e-18 | -0.0137 | 0.0137 | -0.0138 | 0.0137 | -0.0147 | 0.0147 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.000897 | -0.0032 | 0.0016 | -0.0031 | 0.0016 | -0.0035 | 0.0017 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000313 | -0.000877 | 0.000228 | -0.000896 | 0.000212 | -0.000922 | 0.000296 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0016 | -0.0056 | 0.0018 | -0.0063 | 0.0014 | -0.0056 | 0.0024 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0172 | -0.0368 | 0.0044 | -0.035 | 0.0076 | -0.0401 | 0.0056 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | no | no | -0.0055 | -0.0105 | -0.0005 | -0.01 | -2.78e-18 | -0.0111 | 7.39e-05 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0025 | -0.0338 | 0.0387 | -0.0325 | 0.04 | -0.0369 | 0.0419 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | 0.000812 | -0.0058 | 0.0077 | -0.0055 | 0.0081 | -0.0065 | 0.0082 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.000933 | 0.00037 | -0.000925 | 0.000378 | -0.000998 | 0.000423 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0015 | -0.0032 | 0.0067 | -0.0027 | 0.0077 | -0.004 | 0.0069 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0158 | -0.0359 | 0.0064 | -0.0337 | 0.0097 | -0.0391 | 0.0074 |


## [exploratory] R1: H3 margin discrimination (same TOST on every matched cell)

**H3 margin-discrimination caveat (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The prespecified H3 rule passes, but its margins barely discriminate in this simulator: the same 90% TOST passes in 33 of 52 matched cells, including the H1 primary cell (yes), and in 21 passing cells C is significantly better than A on NLL (exploratory 95% interval > 0). All 19 failures fail on NLL only (19 NLL-only, 0 on cosine). No cell can fail the cosine margin in practice: the largest single-seed |cos_C - cos_A| in any cell is 0.039 (margin 0.05). In the two H3 cells the 90% intervals use at most 1.7% of the NLL margin and 0.03% of the cosine margin. H3 PASS therefore means 'no practically large A/C difference under the prespecified margins', not evidence that the margins separate drifting from stationary supervision. The margins are unchanged (DESIGN §0 condition 5).


**summary**

| n_cells | n_pass | n_fail | n_pass_with_C_better_nll95 | n_pass_with_C_better_nll_or_cos95 | n_fail_nll_only | n_fail_cos | failing_cells | h1_primary_cell | h1_primary_passes_tost | max_abs_seed_dcos_all_cells | cos_margin | nll_margin | h3_cells_max_nll_margin_used | h3_cells_max_cos_margin_used |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 52 | 33 | 19 | 21 | 23 | 19 | 0 | ["recency-a0.05-b00.2-B3-P0", "recency-a0.05-b00.2-B3-P1", "recency-a0.05-b00.2-B6-P0", "recency-a0.05-b00.2-B6-P1", "recency-a0.05-b00.2-Binf-P0", "recency-a0.05-b00.2-Binf-P1", "recency-a0.05-b00.8-B3-P0", "recency-a0.3-b00.2-B3-P0", "recency-a0.3-b00.2-B3-P1", "recency-a0.3-b00.2-B6-P0", "recency-a0.3-b00.2-B6-P1", "recency-a0.3-b00.2-Binf-P0", "recency-a0.3-b00.2-Binf-P1", "recency-a0.3-b00.8-B3-P0", "recency-a0.3-b00.8-B3-P1", "recency-a0.3-b00.8-B6-P0", "recency-a0.3-b00.8-B6-P1", "recency-a0.3-b00.8-Binf-P0", "recency-a0.3-b00.8-Binf-P1"] | betabern-s2-m00.5-Binf-P0 | yes | 0.039 | 0.05 | 0.02 | 0.0173 | 0.000296 |


**table**

| cell | interval_source | pass_tost | nll_within | cos_within | nll90_lo | nll90_hi | cos90_lo | cos90_hi | nll_margin_used | cos_margin_used | max_abs_seed_dcos | C_better_nll95 | C_better_cos95 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0044 | 0.0102 | 0.00034 | 0.0011 | 0.5104 | 0.0214 | 0.0042 | yes | yes |
| betabern-s2-m00.2-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0043 | 0.0098 | 0.000389 | 0.0012 | 0.4897 | 0.0238 | 0.004 | yes | yes |
| betabern-s2-m00.5-Binf-P0 | H3_margin_calibration | yes | yes | yes | 0.0038 | 0.009 | 0.00023 | 0.000729 | 0.4522 | 0.0146 | 0.0021 | yes | yes |
| betabern-s2-m00.5-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0033 | 0.0083 | 0.000256 | 0.000838 | 0.4174 | 0.0168 | 0.0024 | yes | yes |
| betabern-s2-m00.8-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0033 | 0.008 | 0.000133 | 0.000475 | 0.3991 | 0.0095 | 0.0012 | yes | yes |
| betabern-s2-m00.8-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0032 | 0.0074 | 0.000133 | 0.000512 | 0.368 | 0.0102 | 0.0012 | yes | yes |
| betabern-s20-m00.2-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0054 | 0.0118 | 0.000431 | 0.0013 | 0.5912 | 0.0264 | 0.0039 | yes | yes |
| betabern-s20-m00.2-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0048 | 0.0109 | 0.000446 | 0.0015 | 0.5466 | 0.029 | 0.0054 | yes | yes |
| betabern-s20-m00.5-Binf-P0 | H3_margin_calibration | yes | yes | yes | 0.0025 | 0.0066 | 8.51e-05 | 0.000402 | 0.3303 | 0.008 | 0.001 | yes | yes |
| betabern-s20-m00.5-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0021 | 0.006 | 8.35e-05 | 0.000408 | 0.3013 | 0.0082 | 0.0011 | yes | yes |
| betabern-s20-m00.8-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.000951 | 0.004 | -1.22e-05 | 0.000194 | 0.2003 | 0.0039 | 0.000594 | yes | no |
| betabern-s20-m00.8-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.00062 | 0.0033 | -4.92e-05 | 0.000137 | 0.1669 | 0.0027 | 0.00057 | yes | no |
| lapse-s2-m00.5-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0028 | 0.0083 | 0.00048 | 0.0015 | 0.4138 | 0.0303 | 0.0062 | yes | yes |
| lapse-s2-m00.5-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0023 | 0.0074 | 0.000505 | 0.0017 | 0.3719 | 0.0331 | 0.0067 | yes | yes |
| recency-a0-b00.2-B3-P0 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000206 | -8.05e-06 | -1.13e-05 | -7.06e-07 | 0.0103 | 0.000226 | 4.22e-05 | no | no |
| recency-a0-b00.2-B3-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000342 | 2.38e-05 | -1.81e-05 | -3.93e-07 | 0.0171 | 0.000362 | 9.28e-05 | no | no |
| recency-a0-b00.2-B6-P0 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000152 | -3.55e-05 | -7.15e-06 | 1.53e-09 | 0.0076 | 0.000143 | 3.32e-05 | no | no |
| recency-a0-b00.2-B6-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.00028 | -4.52e-05 | -1.24e-05 | 2.06e-07 | 0.014 | 0.000247 | 6.15e-05 | no | no |
| recency-a0-b00.2-Binf-P0 | H3 (confirmatory family) | yes | yes | yes | -0.000223 | -6.32e-05 | 1.89e-06 | 1.48e-05 | 0.0111 | 0.000296 | 5.58e-05 | no | yes |
| recency-a0-b00.2-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.00037 | -7.1e-05 | 3.28e-06 | 1.51e-05 | 0.0185 | 0.000301 | 4.66e-05 | no | yes |
| recency-a0-b00.8-B3-P0 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000392 | 7.11e-05 | -3.1e-06 | 1.77e-05 | 0.0196 | 0.000354 | 8.74e-05 | no | no |
| recency-a0-b00.8-B3-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.0003 | 7.15e-05 | -0.000177 | 1.14e-05 | 0.015 | 0.0035 | 0.0012 | no | no |
| recency-a0-b00.8-B6-P0 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000339 | 4.47e-05 | -3.2e-05 | -1.18e-06 | 0.017 | 0.000639 | 0.000193 | no | no |
| recency-a0-b00.8-B6-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000264 | 7.12e-05 | -1.79e-05 | 1.05e-05 | 0.0132 | 0.000358 | 0.000111 | no | no |
| recency-a0-b00.8-Binf-P0 | H3 (confirmatory family) | yes | yes | yes | -0.000346 | 4.37e-05 | -1.11e-05 | 2.88e-06 | 0.0173 | 0.000223 | 6.42e-05 | no | no |
| recency-a0-b00.8-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | -0.000305 | 6.34e-05 | -1.85e-05 | 1.68e-05 | 0.0153 | 0.000371 | 0.000166 | no | no |
| recency-a0.05-b00.2-B3-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0245 | 0.0346 | 0.0013 | 0.0029 | 1.7316 | 0.0589 | 0.006 | yes | yes |
| recency-a0.05-b00.2-B3-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0219 | 0.0315 | 0.000856 | 0.0022 | 1.5757 | 0.0444 | 0.005 | yes | yes |
| recency-a0.05-b00.2-B6-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0165 | 0.025 | 0.0014 | 0.0027 | 1.2486 | 0.0541 | 0.0062 | yes | yes |
| recency-a0.05-b00.2-B6-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0154 | 0.0233 | 0.0012 | 0.0025 | 1.1637 | 0.0509 | 0.0066 | yes | yes |
| recency-a0.05-b00.2-Binf-P0 | H3_margin_calibration | no | no | yes | 0.0159 | 0.0243 | 0.0014 | 0.0027 | 1.2173 | 0.0544 | 0.0062 | yes | yes |
| recency-a0.05-b00.2-Binf-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.015 | 0.0228 | 0.0013 | 0.0026 | 1.1403 | 0.0523 | 0.007 | yes | yes |
| recency-a0.05-b00.8-B3-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0142 | 0.0215 | 0.000393 | 0.000989 | 1.0749 | 0.0198 | 0.0025 | yes | yes |
| recency-a0.05-b00.8-B3-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0125 | 0.0188 | 0.000291 | 0.000744 | 0.9416 | 0.0149 | 0.0017 | yes | yes |
| recency-a0.05-b00.8-B6-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0095 | 0.015 | 0.00042 | 0.000848 | 0.7524 | 0.017 | 0.0018 | yes | yes |
| recency-a0.05-b00.8-B6-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0084 | 0.0131 | 0.000254 | 0.000756 | 0.6566 | 0.0151 | 0.0022 | yes | yes |
| recency-a0.05-b00.8-Binf-P0 | H3_margin_calibration | yes | yes | yes | 0.0091 | 0.0146 | 0.00044 | 0.000896 | 0.7309 | 0.0179 | 0.0018 | yes | yes |
| recency-a0.05-b00.8-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0081 | 0.013 | 0.000263 | 0.000778 | 0.6484 | 0.0156 | 0.0022 | yes | yes |
| recency-a0.3-b00.2-B3-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0312 | 0.0419 | 0.0017 | 0.0032 | 2.0938 | 0.0637 | 0.0072 | yes | yes |
| recency-a0.3-b00.2-B3-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0267 | 0.0362 | 0.000888 | 0.0023 | 1.8098 | 0.0451 | 0.0054 | yes | yes |
| recency-a0.3-b00.2-B6-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0201 | 0.0286 | 0.0013 | 0.0029 | 1.43 | 0.0574 | 0.0078 | yes | yes |
| recency-a0.3-b00.2-B6-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0173 | 0.0253 | 0.0011 | 0.0025 | 1.266 | 0.0506 | 0.0082 | yes | yes |
| recency-a0.3-b00.2-Binf-P0 | H3_margin_calibration | no | no | yes | 0.0192 | 0.0273 | 0.0013 | 0.0033 | 1.3658 | 0.0666 | 0.0119 | yes | yes |
| recency-a0.3-b00.2-Binf-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0169 | 0.0243 | 0.000898 | 0.0031 | 1.2134 | 0.0615 | 0.0133 | yes | yes |
| recency-a0.3-b00.8-B3-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.0289 | 0.0389 | 0.0013 | 0.0026 | 1.9434 | 0.0516 | 0.0056 | yes | yes |
| recency-a0.3-b00.8-B3-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0242 | 0.0329 | 0.000709 | 0.002 | 1.6429 | 0.0391 | 0.0049 | yes | yes |
| recency-a0.3-b00.8-B6-P0 | computed (H3_margin_calibration family) | no | no | yes | 0.019 | 0.0267 | 0.0011 | 0.0023 | 1.3356 | 0.046 | 0.0056 | yes | yes |
| recency-a0.3-b00.8-B6-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0164 | 0.0236 | 0.000745 | 0.0019 | 1.1796 | 0.0372 | 0.0059 | yes | yes |
| recency-a0.3-b00.8-Binf-P0 | H3_margin_calibration | no | no | yes | 0.0178 | 0.0249 | 0.0011 | 0.0024 | 1.2457 | 0.0489 | 0.0068 | yes | yes |
| recency-a0.3-b00.8-Binf-P1 | computed (H3_margin_calibration family) | no | no | yes | 0.0157 | 0.0219 | 0.000689 | 0.0021 | 1.0947 | 0.0415 | 0.0065 | yes | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0015 | 0.0067 | 0.0042 | 0.0119 | 0.3356 | 0.237 | 0.039 | yes | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | computed (H3_margin_calibration family) | yes | yes | yes | 0.0018 | 0.0062 | 0.0027 | 0.0079 | 0.311 | 0.1577 | 0.0209 | yes | yes |


## [exploratory] R1: H2 held-out label artifact (oracle and all estimators, noprobe - probe)

**H2 held-out label artifact (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The raw held-out NLL of the two H2 arms is computed on DIFFERENT label sets: each arm's held-out labels are drawn from its own true belief path, and the arms' belief paths differ when beliefs drift. A raw-NLL difference is a probe benefit only if the oracle NLL (true generator probabilities, same labels) does not move. Excess NLL (raw minus oracle) removes the label-set difference. Positive = probe arm lower; 95% percentile intervals over seeds:

- `betabern-s2-m00.5-Binf`: C raw 0.0019 [0.00061, 0.003]; oracle 0.0023 [0.001, 0.0034]; A raw 0.0024 [0.0012, 0.0036]; D raw 0.0021 [0.00087, 0.0033]; C excess -1.6e-05 [-0.00016, 0.00013]; identical oracle NLL in 0/20 seeds.
- `recency-a0-b00.2-Binf`: C raw -8.2e-05 [-0.00031, 0.00014]; oracle 0 [0, 0]; A raw -7.8e-06 [-0.00017, 0.00017]; D raw 2.3e-05 [-6.7e-05, 0.00014]; C excess -4.6e-05 [-0.00014, 4.3e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0-b00.8-Binf`: C raw -2.4e-05 [-0.00017, 0.00011]; oracle 0 [0, 0]; A raw -5.7e-05 [-0.00018, 5.3e-05]; D raw 2.3e-05 [-4.4e-05, 8.5e-05]; C excess -2.8e-05 [-8.9e-05, 3.1e-05]; identical oracle NLL in 20/20 seeds.
- `recency-a0.05-b00.2-Binf`: C raw -0.00032 [-0.0021, 0.0013]; oracle -0.00017 [-0.002, 0.0016]; A raw 0.00093 [-0.00067, 0.0025]; D raw -0.00024 [-0.0021, 0.0015]; C excess -3.7e-05 [-0.00013, 5.2e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.05-b00.8-Binf`: C raw 0.00047 [-0.001, 0.0019]; oracle 0.00058 [-0.0009, 0.002]; A raw 0.0018 [0.0005, 0.0031]; D raw 0.00053 [-0.00094, 0.002]; C excess -3.9e-05 [-9.8e-05, 2.7e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.2-Binf`: C raw 0.00056 [-0.0023, 0.0032]; oracle 0.00067 [-0.0022, 0.0033]; A raw 0.0033 [0.00062, 0.0058]; D raw 0.00053 [-0.0023, 0.0032]; C excess -1.4e-05 [-0.00011, 8.6e-05]; identical oracle NLL in 0/20 seeds.
- `recency-a0.3-b00.8-Binf`: C raw 0.00024 [-0.0025, 0.0028]; oracle 0.00033 [-0.0025, 0.0029]; A raw 0.0028 [0.00016, 0.0052]; D raw 0.00019 [-0.0026, 0.0028]; C excess 9.6e-06 [-8.9e-05, 0.00011]; identical oracle NLL in 0/20 seeds.

Where the oracle and every estimator shift together and C's excess-NLL difference includes 0, the raw-NLL interval reflects the label sets, not estimation. H2 is reported as null on every estimation endpoint; the prespecified raw-NLL intervals above are unchanged.



**table**

| section | cell_noprobe | quantity | endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | bootstrapped | n_seeds_identical_oracle_nll |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2 | betabern-s2-m00.5-Binf-P0 | nll_A | nll_A | 0.0024 | 0.0012 | 0.0036 | 0.0012 | 0.0035 | 0.0011 | 0.0037 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | nll_B | nll_B | 0.0022 | 0.001 | 0.0033 | 0.000945 | 0.0033 | 0.000936 | 0.0035 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | nll_C | nll_C | 0.0019 | 0.000607 | 0.003 | 0.000453 | 0.0029 | 0.000545 | 0.0032 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | nll_D | nll_D | 0.0021 | 0.000873 | 0.0033 | 0.000737 | 0.0032 | 0.000801 | 0.0035 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.0023 | 0.001 | 0.0034 | 0.000869 | 0.0033 | 0.000928 | 0.0036 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | excess_nll_C | excess_nll_C | -1.62e-05 | -0.00016 | 0.000127 | -0.000158 | 0.000129 | -0.000175 | 0.000143 | yes | 0 |
| H2 | betabern-s2-m00.5-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0022 | -0.0035 | -0.000835 | -0.0035 | -0.000825 | -0.0037 | -0.000696 | yes | 0 |
| H2 | recency-a0-b00.2-Binf-P0 | nll_A | nll_A | -7.81e-06 | -0.00017 | 0.000169 | -0.000158 | 0.000182 | -0.000192 | 0.000177 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | nll_B | nll_B | -8.15e-05 | -0.000287 | 0.000134 | -0.000284 | 0.000139 | -0.000315 | 0.000152 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | nll_C | nll_C | -8.16e-05 | -0.000307 | 0.000138 | -0.000316 | 0.000128 | -0.000328 | 0.000165 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | nll_D | nll_D | 2.33e-05 | -6.69e-05 | 0.000139 | -5.44e-05 | 0.00017 | -9.07e-05 | 0.000137 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | excess_nll_C | excess_nll_C | -4.55e-05 | -0.000137 | 4.26e-05 | -0.000144 | 3.59e-05 | -0.000144 | 5.34e-05 | yes | 20 |
| H2 | recency-a0-b00.2-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | nll_A | nll_A | -5.68e-05 | -0.000181 | 5.28e-05 | -0.000202 | 4.03e-05 | -0.000186 | 7.23e-05 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | nll_B | nll_B | -8.32e-05 | -0.000293 | 0.000113 | -0.000304 | 0.000105 | -0.000308 | 0.000142 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | nll_C | nll_C | -2.38e-05 | -0.000166 | 0.000112 | -0.000172 | 0.000106 | -0.000177 | 0.000129 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | nll_D | nll_D | 2.28e-05 | -4.37e-05 | 8.46e-05 | -4.71e-05 | 8.17e-05 | -4.71e-05 | 9.27e-05 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | excess_nll_C | excess_nll_C | -2.76e-05 | -8.92e-05 | 3.1e-05 | -9.3e-05 | 2.78e-05 | -9.37e-05 | 3.84e-05 | yes | 20 |
| H2 | recency-a0-b00.8-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll_A | nll_A | 0.000932 | -0.000674 | 0.0025 | -0.000641 | 0.0026 | -0.000851 | 0.0027 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll_B | nll_B | 0.000115 | -0.0016 | 0.0017 | -0.0017 | 0.0016 | -0.0017 | 0.0019 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll_C | nll_C | -0.000317 | -0.0021 | 0.0013 | -0.0022 | 0.0012 | -0.0022 | 0.0016 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll_D | nll_D | -0.000242 | -0.0021 | 0.0015 | -0.0021 | 0.0014 | -0.0022 | 0.0017 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | -0.000172 | -0.002 | 0.0016 | -0.0021 | 0.0015 | -0.0021 | 0.0018 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | excess_nll_C | excess_nll_C | -3.65e-05 | -0.000126 | 5.2e-05 | -0.000129 | 4.98e-05 | -0.000134 | 6.06e-05 | yes | 0 |
| H2 | recency-a0.05-b00.2-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0016 | -0.0028 | -0.000309 | -0.0028 | -0.000257 | -0.003 | -0.000194 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll_A | nll_A | 0.0018 | 0.000501 | 0.0031 | 0.000468 | 0.0031 | 0.000371 | 0.0032 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll_B | nll_B | 0.000981 | -0.000454 | 0.0024 | -0.000521 | 0.0023 | -0.000578 | 0.0025 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll_C | nll_C | 0.000472 | -0.000999 | 0.0019 | -0.0011 | 0.0019 | -0.0011 | 0.0021 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll_D | nll_D | 0.000529 | -0.000943 | 0.002 | -0.001 | 0.002 | -0.0011 | 0.0021 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000575 | -0.000904 | 0.002 | -0.00097 | 0.002 | -0.001 | 0.0022 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | excess_nll_C | excess_nll_C | -3.87e-05 | -9.83e-05 | 2.66e-05 | -9.42e-05 | 3.2e-05 | -0.000108 | 3.04e-05 | yes | 0 |
| H2 | recency-a0.05-b00.8-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0019 | -0.0029 | -0.000946 | -0.0028 | -0.000854 | -0.003 | -0.000875 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll_A | nll_A | 0.0033 | 0.000617 | 0.0058 | 0.000306 | 0.0056 | 0.000475 | 0.0062 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll_B | nll_B | 0.0017 | -0.001 | 0.0042 | -0.0015 | 0.004 | -0.0012 | 0.0046 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll_C | nll_C | 0.000557 | -0.0023 | 0.0032 | -0.0026 | 0.003 | -0.0025 | 0.0036 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll_D | nll_D | 0.000525 | -0.0023 | 0.0032 | -0.0027 | 0.0029 | -0.0025 | 0.0036 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000671 | -0.0022 | 0.0033 | -0.0026 | 0.003 | -0.0024 | 0.0037 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | excess_nll_C | excess_nll_C | -1.4e-05 | -0.000115 | 8.63e-05 | -0.000114 | 8.79e-05 | -0.000124 | 9.57e-05 | yes | 0 |
| H2 | recency-a0.3-b00.2-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0016 | -0.0035 | 0.000452 | -0.0033 | 0.000703 | -0.0038 | 0.000544 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll_A | nll_A | 0.0028 | 0.000158 | 0.0052 | -0.000208 | 0.005 | 4.24e-05 | 0.0056 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll_B | nll_B | 0.0014 | -0.0013 | 0.0038 | -0.0019 | 0.0035 | -0.0015 | 0.0042 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll_C | nll_C | 0.000239 | -0.0025 | 0.0028 | -0.0027 | 0.0026 | -0.0027 | 0.0032 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll_D | nll_D | 0.000185 | -0.0026 | 0.0028 | -0.0029 | 0.0025 | -0.0028 | 0.0031 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.00033 | -0.0025 | 0.0029 | -0.0028 | 0.0027 | -0.0027 | 0.0033 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | excess_nll_C | excess_nll_C | 9.59e-06 | -8.9e-05 | 0.000112 | -8.72e-05 | 0.000114 | -0.0001 | 0.00012 | yes | 0 |
| H2 | recency-a0.3-b00.8-Binf-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0015 | -0.0034 | 0.000568 | -0.0033 | 0.000809 | -0.0037 | 0.000675 | yes | 0 |
| H2_budget | recency-a0-b00.2-B3-P0 | nll_A | nll_A | -0.00015 | -0.000381 | 4.43e-05 | -0.000421 | 2.31e-05 | -0.000384 | 8.32e-05 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | nll_B | nll_B | -0.000145 | -0.000427 | 0.000112 | -0.000455 | 9.49e-05 | -0.000436 | 0.000146 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | nll_C | nll_C | -0.000198 | -0.000492 | 4.99e-05 | -0.000565 | 1.5e-05 | -0.000496 | 0.000101 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | nll_D | nll_D | -0.000131 | -0.00028 | 1.89e-06 | -0.000299 | -9.63e-06 | -0.000286 | 2.37e-05 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | excess_nll_C | excess_nll_C | -6.72e-05 | -0.000203 | 3.48e-05 | -0.000253 | 1.86e-05 | -0.000199 | 6.47e-05 | yes | 20 |
| H2_budget | recency-a0-b00.2-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | nll_A | nll_A | -6.23e-05 | -0.000315 | 0.000171 | -0.000336 | 0.000156 | -0.000326 | 0.000202 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | nll_B | nll_B | -0.000112 | -0.000348 | 0.000144 | -0.000334 | 0.000158 | -0.000378 | 0.000154 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | nll_C | nll_C | -0.000125 | -0.000408 | 0.00014 | -0.00043 | 0.000128 | -0.000422 | 0.000173 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | nll_D | nll_D | -7.35e-05 | -0.000222 | 7.8e-05 | -0.000224 | 7.62e-05 | -0.000236 | 8.91e-05 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | excess_nll_C | excess_nll_C | -5.3e-05 | -0.000186 | 4.57e-05 | -0.000243 | 2.92e-05 | -0.000183 | 7.66e-05 | yes | 20 |
| H2_budget | recency-a0-b00.2-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | nll_A | nll_A | -6.83e-05 | -0.000225 | 7.31e-05 | -0.000239 | 6.29e-05 | -0.000234 | 9.71e-05 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | nll_B | nll_B | -0.000161 | -0.000462 | 0.000127 | -0.000477 | 0.000113 | -0.000485 | 0.000163 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | nll_C | nll_C | -3.93e-05 | -0.000213 | 0.000128 | -0.000219 | 0.000124 | -0.000227 | 0.000148 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | nll_D | nll_D | 4.94e-06 | -0.000135 | 0.00014 | -0.00014 | 0.000138 | -0.000147 | 0.000156 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | excess_nll_C | excess_nll_C | -1.21e-05 | -0.000133 | 8.65e-05 | -0.000162 | 7.19e-05 | -0.00013 | 0.000106 | yes | 20 |
| H2_budget | recency-a0-b00.8-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | nll_A | nll_A | -9.31e-05 | -0.000213 | 2.15e-05 | -0.000222 | 1.38e-05 | -0.00022 | 3.41e-05 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | nll_B | nll_B | -7.47e-05 | -0.000317 | 0.000156 | -0.000325 | 0.00015 | -0.000331 | 0.000181 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | nll_C | nll_C | -5.03e-05 | -0.000195 | 0.000105 | -0.000191 | 0.000112 | -0.000214 | 0.000113 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | nll_D | nll_D | -7.28e-06 | -9.46e-05 | 8.48e-05 | -9.28e-05 | 8.75e-05 | -0.000107 | 9.21e-05 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | excess_nll_C | excess_nll_C | -2.94e-05 | -9.6e-05 | 3.62e-05 | -9.7e-05 | 3.53e-05 | -0.000101 | 4.25e-05 | yes | 20 |
| H2_budget | recency-a0-b00.8-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | 0 | 0 | 0 | 0 | 0 | 0 | 0 | yes | 20 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll_A | nll_A | 0.0033 | 0.0011 | 0.0058 | 0.0012 | 0.006 | 0.000719 | 0.0059 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll_B | nll_B | 0.0013 | -0.000686 | 0.0033 | -0.000688 | 0.0033 | -0.000898 | 0.0034 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll_C | nll_C | 0.000419 | -0.0015 | 0.0023 | -0.0015 | 0.0023 | -0.0017 | 0.0025 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll_D | nll_D | 0.000232 | -0.0017 | 0.0021 | -0.0017 | 0.0021 | -0.0019 | 0.0023 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000237 | -0.0017 | 0.0022 | -0.0017 | 0.0022 | -0.0019 | 0.0024 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | excess_nll_C | excess_nll_C | 2.12e-05 | -8.36e-05 | 0.000123 | -8.71e-05 | 0.00012 | -9.31e-05 | 0.000135 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0033 | -0.0053 | -0.0015 | -0.0054 | -0.0015 | -0.0054 | -0.0013 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll_A | nll_A | 0.0018 | 2.68e-05 | 0.0038 | 6.06e-05 | 0.0038 | -0.000184 | 0.0039 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll_B | nll_B | 0.001 | -0.000752 | 0.0029 | -0.000781 | 0.0028 | -0.000916 | 0.003 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll_C | nll_C | 0.000422 | -0.0014 | 0.0023 | -0.0014 | 0.0023 | -0.0016 | 0.0024 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll_D | nll_D | 0.000517 | -0.0013 | 0.0024 | -0.0013 | 0.0024 | -0.0015 | 0.0026 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000603 | -0.0012 | 0.0025 | -0.0013 | 0.0025 | -0.0014 | 0.0026 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | excess_nll_C | excess_nll_C | -4.98e-05 | -0.000133 | 3.28e-05 | -0.000135 | 3.13e-05 | -0.000143 | 4.3e-05 | yes | 0 |
| H2_budget | recency-a0.05-b00.2-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.002 | -0.0033 | -0.000643 | -0.0034 | -0.000672 | -0.0035 | -0.000462 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll_A | nll_A | 0.0028 | 0.00092 | 0.005 | 0.0011 | 0.0053 | 0.000622 | 0.005 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll_B | nll_B | 0.0016 | -0.000107 | 0.0035 | 1.48e-06 | 0.0037 | -0.000362 | 0.0036 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll_C | nll_C | 0.0007 | -0.001 | 0.0025 | -0.00094 | 0.0026 | -0.0012 | 0.0026 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll_D | nll_D | 0.000637 | -0.0011 | 0.0024 | -0.000968 | 0.0025 | -0.0013 | 0.0025 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000772 | -0.000931 | 0.0026 | -0.000875 | 0.0026 | -0.0011 | 0.0027 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | excess_nll_C | excess_nll_C | -5.68e-05 | -0.000194 | 5.35e-05 | -0.000235 | 3.75e-05 | -0.000195 | 8.11e-05 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0026 | -0.0042 | -0.0012 | -0.0044 | -0.0013 | -0.0043 | -0.000959 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll_A | nll_A | 0.0024 | 0.000856 | 0.0039 | 0.000778 | 0.0039 | 0.000704 | 0.0041 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll_B | nll_B | 0.0014 | -0.000222 | 0.0029 | -0.00031 | 0.0028 | -0.000332 | 0.0031 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll_C | nll_C | 0.00082 | -0.000812 | 0.0024 | -0.000848 | 0.0024 | -0.000934 | 0.0026 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll_D | nll_D | 0.000869 | -0.000745 | 0.0025 | -0.000777 | 0.0024 | -0.00089 | 0.0026 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000894 | -0.000763 | 0.0025 | -0.000795 | 0.0025 | -0.000899 | 0.0027 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | excess_nll_C | excess_nll_C | -5.48e-05 | -0.000147 | 3.46e-05 | -0.000149 | 3.32e-05 | -0.000153 | 4.35e-05 | yes | 0 |
| H2_budget | recency-a0.05-b00.8-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0022 | -0.0034 | -0.001 | -0.0034 | -0.0011 | -0.0035 | -0.000907 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll_A | nll_A | 0.005 | 0.0019 | 0.0088 | 0.0024 | 0.0099 | 0.0012 | 0.0088 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll_B | nll_B | 0.0022 | -0.000485 | 0.0052 | -0.000314 | 0.0054 | -0.00088 | 0.0052 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll_C | nll_C | 4.28e-05 | -0.003 | 0.0034 | -0.0027 | 0.0038 | -0.0034 | 0.0035 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll_D | nll_D | 0.000177 | -0.0028 | 0.0035 | -0.0026 | 0.0037 | -0.0032 | 0.0036 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000182 | -0.0029 | 0.0035 | -0.0026 | 0.0038 | -0.0033 | 0.0036 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | excess_nll_C | excess_nll_C | -3.76e-05 | -0.000154 | 8.96e-05 | -0.000144 | 0.000104 | -0.00017 | 9.47e-05 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0038 | -0.0066 | -0.0013 | -0.0069 | -0.0015 | -0.0067 | -0.00093 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll_A | nll_A | 0.0032 | 0.000527 | 0.0056 | 0.000128 | 0.0054 | 0.000331 | 0.006 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll_B | nll_B | 0.0014 | -0.0013 | 0.004 | -0.0015 | 0.0038 | -0.0015 | 0.0043 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll_C | nll_C | 0.000143 | -0.0029 | 0.003 | -0.0031 | 0.0028 | -0.0031 | 0.0034 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll_D | nll_D | 0.000145 | -0.0029 | 0.003 | -0.0031 | 0.0028 | -0.0031 | 0.0034 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000301 | -0.0027 | 0.0032 | -0.003 | 0.0029 | -0.0029 | 0.0036 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | excess_nll_C | excess_nll_C | 3.1e-05 | -6.16e-05 | 0.000128 | -5.67e-05 | 0.000136 | -7.32e-05 | 0.000135 | yes | 0 |
| H2_budget | recency-a0.3-b00.2-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0017 | -0.0037 | 0.000227 | -0.0037 | 0.00022 | -0.0039 | 0.000418 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll_A | nll_A | 0.0056 | 0.0024 | 0.0096 | 0.0029 | 0.0108 | 0.0017 | 0.0096 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll_B | nll_B | 0.0029 | -1.61e-05 | 0.0062 | 0.000257 | 0.0066 | -0.000469 | 0.0063 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll_C | nll_C | 0.000346 | -0.0027 | 0.0038 | -0.0024 | 0.0041 | -0.0032 | 0.0039 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll_D | nll_D | 0.000557 | -0.0024 | 0.0038 | -0.0022 | 0.0041 | -0.0029 | 0.004 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000542 | -0.0025 | 0.0039 | -0.0023 | 0.0041 | -0.0029 | 0.004 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | excess_nll_C | excess_nll_C | 7.7e-07 | -0.000101 | 0.000104 | -0.000101 | 0.000104 | -0.000111 | 0.000113 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B3-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0041 | -0.0069 | -0.0016 | -0.0072 | -0.0018 | -0.007 | -0.0012 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll_A | nll_A | 0.0031 | 0.000663 | 0.0055 | 0.00035 | 0.0052 | 0.000496 | 0.0058 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll_B | nll_B | 0.0014 | -0.0012 | 0.0038 | -0.0014 | 0.0036 | -0.0013 | 0.0041 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll_C | nll_C | 0.000262 | -0.0026 | 0.0029 | -0.0028 | 0.0028 | -0.0028 | 0.0033 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll_D | nll_D | 0.000209 | -0.0027 | 0.0029 | -0.0029 | 0.0027 | -0.0029 | 0.0033 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll_oracle_true_p | nll_oracle_true_p | 0.000342 | -0.0025 | 0.003 | -0.0028 | 0.0028 | -0.0027 | 0.0034 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | excess_nll_C | excess_nll_C | 5.06e-05 | -5.37e-05 | 0.00016 | -4.74e-05 | 0.000168 | -6.44e-05 | 0.000166 | yes | 0 |
| H2_budget | recency-a0.3-b00.8-B6-P0 | label_rate_probe_minus_noprobe | label_rate_probe_minus_noprobe | -0.0019 | -0.0038 | 0.000119 | -0.0038 | 0.000142 | -0.004 | 0.0003 | yes | 0 |


## [exploratory] R1: complete interval-method agreement table (all endpoints with intervals)

**Complete interval-method agreement table (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** 278 rows, 21 where percentile, BCa and t disagree on the stated criterion. The frozen table (section interval_agreement) checked 116 rows (5 disagreements); this adds H2_budget and the beta/c mismatch rows. Only the H1 and H3 decision rows are decision-relevant; all of them agree. 9 mismatch disagreements are numerically zero differences (|mean| < 1e-6, C collapsed to A). Percentile intervals remain primary; nothing is re-decided.


**by_section**

| section | role | n_checked | n_disagree | in_frozen_table |
|---|---|---|---|---|
| H1_primary | decision (confirmatory) | 3 | 0 | yes |
| H1_secondary_arm | estimation (prespecified, no decision) | 3 | 0 | yes |
| H3 | decision (confirmatory) | 5 | 0 | yes |
| H2 | estimation (prespecified, no threshold) | 63 | 2 | yes |
| H2_profiles | estimation (prespecified companion, no threshold) | 42 | 3 | yes |
| H2_budget | exploratory | 108 | 3 | no |
| mismatch | descriptive (core-post-plan) | 54 | 13 | no |


**disagreements**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | role | in_frozen_table |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H2 | recency-a0.05-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | yes | no | no | -6.22e-05 | -0.000145 | 6.21e-06 | -0.000164 | -2.93e-06 | -0.000145 | 2.05e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0041 | 2.46e-05 | 0.008 | -0.000229 | 0.0078 | -0.000247 | 0.0085 | estimation (prespecified, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0113 | -0.0238 | -0.0013 | -0.0275 | -0.0025 | -0.0235 | 0.001 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | yes | no | no | -0.000717 | -0.0017 | 5.16e-05 | -0.0019 | -5.78e-05 | -0.0016 | 0.000214 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | no | no | -0.0055 | -0.0105 | -0.0005 | -0.01 | -2.78e-18 | -0.0111 | 7.39e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_budget | recency-a0-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0086 | -0.0173 | -0.000123 | -0.0173 | -0.000119 | -0.0179 | 0.000653 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | cos | 95% CI excludes 0 | yes | yes | no | no | -6.55e-05 | -0.000142 | -1.19e-06 | -0.00016 | -1.07e-05 | -0.000142 | 1.1e-05 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0049 | 0.000169 | 0.0095 | -0.00012 | 0.0092 | -0.000136 | 0.0099 | exploratory | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | 5.82e-06 | 3.49e-08 | 1.72e-05 | 9.61e-08 | 2.86e-05 | -6.07e-06 | 1.77e-05 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 3.53e-08 | -1.46e-09 | 8.24e-08 | 4.63e-09 | 9.86e-08 | -1.13e-08 | 8.2e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.33e-09 | -6.88e-11 | 2.62e-08 | 7.55e-10 | 4.1e-08 | -7.07e-09 | 2.57e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | yes | no | no | 1.75e-08 | -2.28e-09 | 5.13e-08 | 2.21e-10 | 8.01e-08 | -1.48e-08 | 4.98e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | -4.16e-08 | -1.23e-07 | 5.98e-10 | -2.03e-07 | -7.14e-10 | -1.25e-07 | 4.16e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.71e-08 | -6.79e-09 | 2.44e-07 | 3.81e-09 | 3.09e-07 | -4.7e-08 | 2.41e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 7.39e-09 | -4.85e-10 | 2.03e-08 | 5.89e-10 | 3.02e-08 | -4.85e-09 | 1.96e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | -5.37e-08 | -1.21e-07 | -4.03e-09 | -1.48e-07 | -1.34e-08 | -1.17e-07 | 9.94e-09 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.56e-09 | -1.13e-09 | 2.72e-08 | 3.27e-10 | 4.23e-08 | -7.5e-09 | 2.66e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x2 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | no | no | -0.000465 | -0.0011 | -5.79e-05 | -0.0014 | -0.000137 | -0.0011 | 0.000125 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | 8.06e-06 | 8.45e-07 | 1.62e-05 | 1.71e-06 | 1.78e-05 | -4.19e-07 | 1.65e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 6.48e-09 | -8.58e-10 | 1.54e-08 | 5.15e-10 | 1.86e-08 | -2.66e-09 | 1.56e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | yes | no | no | 8.66e-05 | -3.11e-06 | 0.000211 | 1.18e-05 | 0.000278 | -3.44e-05 | 0.000208 | descriptive (core-post-plan) | no |


**all**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | role | in_frozen_table |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1_primary | betabern-s2-m00.5-Binf-P0 | nll | 95% lower bound > 0 | yes | yes | yes | yes | 0.0063 | 0.0034 | 0.0095 | 0.0036 | 0.0099 | 0.003 | 0.0097 | decision (confirmatory) | yes |
| H1_primary | betabern-s2-m00.5-Binf-P0 | cos | 95% lower bound > 0 | yes | yes | yes | yes | 0.000468 | 0.000184 | 0.000783 | 0.000211 | 0.000827 | 0.000138 | 0.000798 | decision (confirmatory) | yes |
| H1_primary | betabern-s2-m00.5-Binf-P0 | DECISION (both endpoints) | H1 rule | yes | yes | yes | yes |  |  |  |  |  |  |  | decision (confirmatory) | yes |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | nll | 95% lower bound > 0 | yes | yes | yes | yes | 0.0058 | 0.0029 | 0.0089 | 0.0031 | 0.0092 | 0.0025 | 0.009 | estimation (prespecified, no decision) | yes |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | cos | 95% lower bound > 0 | yes | yes | yes | yes | 0.000531 | 0.000207 | 0.000892 | 0.000235 | 0.000943 | 0.000151 | 0.00091 | estimation (prespecified, no decision) | yes |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | DECISION (both endpoints) | H1 rule | yes | yes | yes | yes |  |  |  |  |  |  |  | estimation (prespecified, no decision) | yes |
| H3 | recency-a0-b00.2-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | -0.000137 | -0.000223 | -6.32e-05 | -0.00024 | -7.13e-05 | -0.000223 | -5.17e-05 | decision (confirmatory) | yes |
| H3 | recency-a0-b00.2-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | 8.06e-06 | 1.89e-06 | 1.48e-05 | 2.6e-06 | 1.61e-05 | 1.05e-06 | 1.51e-05 | decision (confirmatory) | yes |
| H3 | recency-a0-b00.8-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | -0.000136 | -0.000346 | 4.37e-05 | -0.000426 | 2.02e-05 | -0.000351 | 7.88e-05 | decision (confirmatory) | yes |
| H3 | recency-a0-b00.8-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | -3.7e-06 | -1.11e-05 | 2.88e-06 | -1.23e-05 | 2.16e-06 | -1.12e-05 | 3.83e-06 | decision (confirmatory) | yes |
| H3 | all (IUT) | DECISION (IUT) | H3 rule | yes | yes | yes | yes |  |  |  |  |  |  |  | decision (confirmatory) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | yes | yes | 0.0019 | 0.000652 | 0.003 | 0.00056 | 0.0029 | 0.000545 | 0.0032 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -5.88e-05 | -0.000158 | 1.64e-05 | -0.000196 | 4.42e-06 | -0.000156 | 3.86e-05 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.62e-05 | -0.000163 | 0.000129 | -0.00016 | 0.000133 | -0.000175 | 0.000143 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 7.6 | -0.9 | 15.55 | -1.45 | 15.05 | -1.394 | 16.594 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0093 | 0.004 | 0.0148 | 0.0042 | 0.0151 | 0.0034 | 0.0151 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0138 | 0.01 | 0.0181 | 0.0104 | 0.0186 | 0.0095 | 0.0182 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -4.25e-05 | -0.000172 | 8.34e-05 | -0.000177 | 7.94e-05 | -0.000183 | 9.84e-05 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.00055 | -0.0012 | 0.000118 | -0.0012 | 0.000104 | -0.0013 | 0.000176 | estimation (prespecified, no threshold) | yes |
| H2 | betabern-s2-m00.5-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0246 | 0.0053 | -0.028 | 0.0036 | -0.0245 | 0.0082 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -8.16e-05 | -0.000315 | 0.000137 | -0.000324 | 0.00013 | -0.000328 | 0.000165 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.69e-05 | -4.8e-05 | 1.23e-05 | -4.84e-05 | 1.2e-05 | -5.02e-05 | 1.64e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -4.55e-05 | -0.00014 | 4.11e-05 | -0.000144 | 3.61e-05 | -0.000144 | 5.34e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 3.4 | -4.5512 | 10.95 | -5.05 | 10.65 | -5.097 | 11.897 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | 6.57e-06 | 1.01e-06 | 1.23e-05 | 1.18e-06 | 1.26e-05 | 3.17e-07 | 1.28e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000474 | -0.000792 | -0.000195 | -0.000837 | -0.000222 | -0.000807 | -0.000142 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0175 | 0.0015 | -0.0169 | 0.0022 | -0.0187 | 0.0024 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -2.38e-05 | -0.000168 | 0.000114 | -0.000176 | 0.000109 | -0.000177 | 0.000129 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 2.53e-05 | -5.02e-05 | 0.000123 | -3.78e-05 | 0.000153 | -7.03e-05 | 0.000121 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -2.76e-05 | -8.75e-05 | 3.15e-05 | -9e-05 | 2.99e-05 | -9.37e-05 | 3.84e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 4.3 | -4.35 | 12.4 | -4.9155 | 11.961 | -4.8713 | 13.4713 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000134 | -0.000177 | -9.25e-05 | -0.000181 | -9.56e-05 | -0.000181 | -8.68e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000963 | -0.0019 | 0.000109 | -0.0018 | 0.000224 | -0.0021 | 0.000139 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000927 | -0.0148 | 0.0126 | -0.0143 | 0.0131 | -0.016 | 0.0142 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -0.000317 | -0.0021 | 0.0014 | -0.0022 | 0.0013 | -0.0022 | 0.0016 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -2.55e-05 | -0.000103 | 4.65e-05 | -0.000108 | 4.33e-05 | -0.000107 | 5.64e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.65e-05 | -0.000124 | 4.93e-05 | -0.000127 | 4.78e-05 | -0.000134 | 6.06e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 5.65 | -2.55 | 13.65 | -2.8 | 13.35 | -3.1638 | 14.4638 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0031 | -0.0016 | 0.0077 | -0.0018 | 0.0076 | -0.0019 | 0.0082 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0171 | 0.0146 | 0.0196 | 0.0147 | 0.0196 | 0.0144 | 0.0198 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000128 | -0.000451 | 0.000757 | -0.000421 | 0.000795 | -0.000532 | 0.000787 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000858 | -0.0028 | 0.0012 | -0.0027 | 0.0014 | -0.0031 | 0.0014 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0051 | -0.0196 | 0.0116 | -0.0176 | 0.0153 | -0.0224 | 0.0123 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000472 | -0.000979 | 0.0019 | -0.001 | 0.0019 | -0.0011 | 0.0021 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | yes | no | no | -6.22e-05 | -0.000145 | 6.21e-06 | -0.000164 | -2.93e-06 | -0.000145 | 2.05e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.87e-05 | -9.91e-05 | 2.81e-05 | -9.37e-05 | 3.54e-05 | -0.000108 | 3.04e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 5.7 | -2.7 | 13.7 | -3.45 | 13.1 | -3.2782 | 14.6782 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0041 | 2.46e-05 | 0.008 | -0.000229 | 0.0078 | -0.000247 | 0.0085 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0181 | 0.0159 | 0.0203 | 0.0158 | 0.0202 | 0.0156 | 0.0205 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000368 | -0.000959 | 0.000167 | -0.000992 | 0.00014 | -0.000975 | 0.00024 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.00075 | -0.0034 | 0.0014 | -0.0042 | 0.0011 | -0.0034 | 0.0019 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.05-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0095 | -0.0221 | 0.0036 | -0.0213 | 0.0047 | -0.0236 | 0.0047 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000557 | -0.0023 | 0.0032 | -0.0024 | 0.003 | -0.0025 | 0.0036 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.29e-05 | -7.07e-05 | 4.22e-05 | -7.16e-05 | 4.16e-05 | -7.61e-05 | 5.04e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.4e-05 | -0.000114 | 8.67e-05 | -0.000112 | 8.95e-05 | -0.000124 | 9.57e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 6.8 | -2.3 | 15.25 | -3.15 | 14.55 | -2.8006 | 16.4006 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0032 | -0.0021 | 0.0083 | -0.0024 | 0.008 | -0.0025 | 0.0089 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0287 | 0.0252 | 0.0324 | 0.0253 | 0.0326 | 0.0247 | 0.0327 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000313 | -0.000869 | 0.000239 | -0.000889 | 0.00022 | -0.000922 | 0.000296 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0016 | -0.0055 | 0.0018 | -0.0061 | 0.0015 | -0.0056 | 0.0024 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0172 | -0.0364 | 0.0044 | -0.0343 | 0.0083 | -0.0401 | 0.0056 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000239 | -0.0025 | 0.0028 | -0.0026 | 0.0027 | -0.0027 | 0.0032 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.5e-05 | -6.71e-05 | 3.9e-05 | -6.41e-05 | 4.21e-05 | -7.35e-05 | 4.35e-05 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 9.59e-06 | -9e-05 | 0.000112 | -8.64e-05 | 0.000115 | -0.0001 | 0.00012 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 7.2 | -2.05 | 15.85 | -3 | 15.2 | -2.6261 | 17.0261 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.003 | -0.0026 | 0.0082 | -0.0029 | 0.0079 | -0.0029 | 0.0089 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0284 | 0.0246 | 0.0322 | 0.0249 | 0.0325 | 0.0242 | 0.0325 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.000934 | 0.00036 | -0.000934 | 0.000361 | -0.000998 | 0.000423 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0015 | -0.003 | 0.0068 | -0.0024 | 0.008 | -0.004 | 0.0069 | estimation (prespecified, no threshold) | yes |
| H2 | recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0158 | -0.0356 | 0.0062 | -0.0331 | 0.0101 | -0.0391 | 0.0074 | estimation (prespecified, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000125 | -0.000875 | 0.00075 | -0.000875 | 0.000875 | -0.001 | 0.000763 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0038 | -0.01 | 0.0025 | -0.01 | 0.0025 | -0.0106 | 0.0031 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -1.25e-05 | -0.000141 | 0.000119 | -0.000134 | 0.000125 | -0.000151 | 0.000126 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -4.25e-05 | -0.000174 | 8.67e-05 | -0.000176 | 8.47e-05 | -0.000183 | 9.84e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.00055 | -0.0012 | 0.000116 | -0.0012 | 0.000109 | -0.0013 | 0.000176 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0246 | 0.0053 | -0.0285 | 0.0035 | -0.0245 | 0.0082 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0025 | -0.0037 | 0.0088 | -0.0037 | 0.0088 | -0.004 | 0.009 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -1.56e-06 | -9.38e-06 | 6.25e-06 | -9.38e-06 | 6.25e-06 | -1.04e-05 | 7.28e-06 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | yes | yes | 6.57e-06 | 9.28e-07 | 1.22e-05 | 1.09e-06 | 1.24e-05 | 3.17e-07 | 1.28e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | yes | yes | -0.000474 | -0.000797 | -0.000191 | -0.000857 | -0.000223 | -0.000807 | -0.000142 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0081 | -0.0175 | 0.0019 | -0.0169 | 0.0027 | -0.0187 | 0.0024 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | yes | yes | -0.0005 | -0.001 | -0.000125 | -0.0011 | -0.000125 | -0.00098 | -1.98e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | yes | yes | -0.0112 | -0.0212 | -0.0038 | -0.0237 | -0.005 | -0.0209 | -0.0016 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | yes | yes | yes | yes | -5.78e-05 | -9.69e-05 | -2.34e-05 | -0.000103 | -2.66e-05 | -9.79e-05 | -1.78e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | yes | yes | -0.000134 | -0.000178 | -9.33e-05 | -0.000182 | -9.6e-05 | -0.000181 | -8.68e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.000963 | -0.0019 | 8.58e-05 | -0.0019 | 0.000185 | -0.0021 | 0.000139 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.000927 | -0.0149 | 0.0126 | -0.0149 | 0.0126 | -0.016 | 0.0142 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0.000375 | -0.0016 | 0.0025 | -0.0015 | 0.0026 | -0.0019 | 0.0026 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0038 | -0.0137 | 0.005 | -0.0138 | 0.005 | -0.014 | 0.0065 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | 9.45e-05 | -0.000691 | 0.000888 | -0.000675 | 0.000899 | -0.000757 | 0.000946 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | 0.000128 | -0.000452 | 0.000752 | -0.000406 | 0.000812 | -0.000532 | 0.000787 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.000858 | -0.0028 | 0.0013 | -0.0027 | 0.0015 | -0.0031 | 0.0014 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0051 | -0.0197 | 0.0117 | -0.0182 | 0.0145 | -0.0224 | 0.0123 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0015 | -0.0041 | 0.000875 | -0.0042 | 0.00075 | -0.0042 | 0.0012 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0113 | -0.0238 | -0.0013 | -0.0275 | -0.0025 | -0.0235 | 0.001 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | yes | no | no | -0.000717 | -0.0017 | 5.16e-05 | -0.0019 | -5.78e-05 | -0.0016 | 0.000214 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000368 | -0.000963 | 0.000163 | -0.001 | 0.000127 | -0.000975 | 0.00024 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.00075 | -0.0035 | 0.0014 | -0.0043 | 0.001 | -0.0034 | 0.0019 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0095 | -0.0224 | 0.0037 | -0.0221 | 0.004 | -0.0236 | 0.0047 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0015 | -0.007 | 0.004 | -0.007 | 0.004 | -0.0074 | 0.0044 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -5.55e-18 | -0.0137 | 0.0137 | -0.0138 | 0.0137 | -0.0147 | 0.0147 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.000897 | -0.0032 | 0.0016 | -0.0031 | 0.0016 | -0.0035 | 0.0017 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000313 | -0.000877 | 0.000228 | -0.000896 | 0.000212 | -0.000922 | 0.000296 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0016 | -0.0056 | 0.0018 | -0.0063 | 0.0014 | -0.0056 | 0.0024 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0172 | -0.0368 | 0.0044 | -0.035 | 0.0076 | -0.0401 | 0.0056 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | no | no | -0.0055 | -0.0105 | -0.0005 | -0.01 | -2.78e-18 | -0.0111 | 7.39e-05 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0025 | -0.0338 | 0.0387 | -0.0325 | 0.04 | -0.0369 | 0.0419 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | 0.000812 | -0.0058 | 0.0077 | -0.0055 | 0.0081 | -0.0065 | 0.0082 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.000933 | 0.00037 | -0.000925 | 0.000378 | -0.000998 | 0.000423 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0015 | -0.0032 | 0.0067 | -0.0027 | 0.0077 | -0.004 | 0.0069 | estimation (prespecified companion, no threshold) | yes |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0158 | -0.0359 | 0.0064 | -0.0337 | 0.0097 | -0.0391 | 0.0074 | estimation (prespecified companion, no threshold) | yes |
| H2_budget | recency-a0-b00.2-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -0.000198 | -0.000495 | 4.54e-05 | -0.000554 | 1.47e-05 | -0.000496 | 0.000101 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -2.82e-05 | -0.000163 | 7.06e-05 | -0.000218 | 5.45e-05 | -0.00016 | 0.000104 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -6.72e-05 | -0.000202 | 3.6e-05 | -0.000247 | 1.88e-05 | -0.000199 | 6.47e-05 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 1.45 | -9.8 | 12.15 | -10.2698 | 11.75 | -10.5182 | 13.4182 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 1.28e-05 | -6.51e-06 | 3.2e-05 | -6.66e-06 | 3.19e-05 | -8.28e-06 | 3.39e-05 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.0012 | -0.0016 | -0.000795 | -0.0017 | -0.000818 | -0.0017 | -0.00074 | exploratory | no |
| H2_budget | recency-a0-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0086 | -0.0173 | -0.000123 | -0.0173 | -0.000119 | -0.0179 | 0.000653 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -0.000125 | -0.000411 | 0.00014 | -0.000431 | 0.000123 | -0.000422 | 0.000173 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | cos | 95% CI excludes 0 | yes | yes | no | no | -6.55e-05 | -0.000142 | -1.19e-06 | -0.00016 | -1.07e-05 | -0.000142 | 1.1e-05 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -5.3e-05 | -0.000188 | 4.82e-05 | -0.000242 | 2.86e-05 | -0.000183 | 7.66e-05 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 25.45 | 14.15 | 35.7 | 13.05 | 35.05 | 13.5678 | 37.3322 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | 1.04e-05 | 2.26e-06 | 1.86e-05 | 2.54e-06 | 1.88e-05 | 1.43e-06 | 1.93e-05 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.00053 | -0.000865 | -0.000239 | -0.000898 | -0.000261 | -0.000873 | -0.000187 | exploratory | no |
| H2_budget | recency-a0-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0077 | -0.0181 | 0.0025 | -0.018 | 0.0026 | -0.0188 | 0.0034 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -3.93e-05 | -0.000212 | 0.000127 | -0.00022 | 0.00012 | -0.000227 | 0.000148 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -4.03e-05 | -0.000318 | 0.000168 | -0.000417 | 0.000132 | -0.000308 | 0.000228 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.21e-05 | -0.00013 | 8.21e-05 | -0.000159 | 6.87e-05 | -0.00013 | 0.000106 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 1.45 | -15.05 | 17.1 | -15.45 | 16.75 | -15.8825 | 18.7825 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000136 | -0.00018 | -9.36e-05 | -0.000183 | -9.51e-05 | -0.000183 | -8.87e-05 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000805 | -0.0017 | 0.000128 | -0.0016 | 0.000185 | -0.0018 | 0.000219 | exploratory | no |
| H2_budget | recency-a0-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0101 | -0.0103 | 0.0326 | -0.0081 | 0.0361 | -0.0136 | 0.0338 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -5.03e-05 | -0.000195 | 0.000102 | -0.00019 | 0.000108 | -0.000214 | 0.000113 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 5.74e-06 | -0.000157 | 0.000155 | -0.00017 | 0.000147 | -0.000168 | 0.000179 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -2.94e-05 | -9.5e-05 | 3.46e-05 | -9.65e-05 | 3.31e-05 | -0.000101 | 4.25e-05 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 14.4 | 3.9 | 23.9 | 2.95 | 23.35 | 3.4069 | 25.3931 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000133 | -0.000179 | -9.1e-05 | -0.000182 | -9.32e-05 | -0.000181 | -8.6e-05 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000996 | -0.002 | 6.39e-05 | -0.0019 | 0.000157 | -0.0021 | 0.000136 | exploratory | no |
| H2_budget | recency-a0-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0019 | -0.0233 | 0.0182 | -0.0242 | 0.0175 | -0.0247 | 0.021 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000419 | -0.0015 | 0.0024 | -0.0015 | 0.0023 | -0.0017 | 0.0025 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -2.22e-06 | -0.000102 | 9.71e-05 | -9.98e-05 | 0.0001 | -0.000113 | 0.000109 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 2.12e-05 | -8.49e-05 | 0.000121 | -9.27e-05 | 0.000116 | -9.31e-05 | 0.000135 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 25.9 | 8.2 | 45.35 | 9.2 | 46.7 | 5.5978 | 46.2022 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0068 | 0.0015 | 0.0123 | 0.0015 | 0.0123 | 0.000875 | 0.0127 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0216 | 0.0182 | 0.0251 | 0.0184 | 0.0252 | 0.0178 | 0.0253 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000554 | -0.000128 | 0.0013 | -5.12e-05 | 0.0014 | -0.000229 | 0.0013 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000148 | -0.002 | 0.0022 | -0.0019 | 0.0023 | -0.0022 | 0.0025 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0074 | -0.0069 | 0.0215 | -0.0066 | 0.0219 | -0.0083 | 0.0231 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000422 | -0.0014 | 0.0023 | -0.0013 | 0.0023 | -0.0016 | 0.0024 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.54e-05 | -0.000187 | 0.000143 | -0.000188 | 0.000141 | -0.000196 | 0.000165 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -4.98e-05 | -0.000134 | 3.07e-05 | -0.000136 | 2.92e-05 | -0.000143 | 4.3e-05 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 51.5 | 35.25 | 68.6512 | 36.0798 | 69.75 | 33.4232 | 69.5768 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0036 | -0.000636 | 0.008 | -0.000642 | 0.008 | -0.0011 | 0.0084 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0163 | 0.0139 | 0.0188 | 0.014 | 0.0189 | 0.0136 | 0.019 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000275 | -0.000432 | 0.000911 | -0.000498 | 0.000859 | -0.00046 | 0.001 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000689 | -0.0033 | 0.0017 | -0.0036 | 0.0015 | -0.0035 | 0.0021 | exploratory | no |
| H2_budget | recency-a0.05-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0033 | -0.0215 | 0.0166 | -0.0196 | 0.019 | -0.0244 | 0.0178 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.0007 | -0.001 | 0.0026 | -0.000941 | 0.0027 | -0.0012 | 0.0026 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -5.9e-05 | -0.000162 | 2.6e-05 | -0.000185 | 1.44e-05 | -0.000162 | 4.44e-05 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -5.68e-05 | -0.000197 | 5.3e-05 | -0.000239 | 3.68e-05 | -0.000195 | 8.11e-05 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 25.65 | 7.6 | 45.7512 | 8.45 | 47.5396 | 4.8689 | 46.4311 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0063 | 0.0011 | 0.0116 | 0.0014 | 0.0118 | 0.00056 | 0.012 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0214 | 0.0182 | 0.0247 | 0.0184 | 0.0249 | 0.0178 | 0.025 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -4.71e-05 | -0.000571 | 0.000463 | -0.00058 | 0.00045 | -0.000614 | 0.00052 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.000724 | -0.0019 | 0.003 | -0.0023 | 0.0028 | -0.002 | 0.0035 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0017 | -0.0123 | 0.0153 | -0.0123 | 0.0154 | -0.0134 | 0.0169 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.00082 | -0.000775 | 0.0024 | -0.000802 | 0.0024 | -0.000934 | 0.0026 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -1.89e-05 | -0.000136 | 0.000107 | -0.000124 | 0.000125 | -0.000152 | 0.000114 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -5.48e-05 | -0.000145 | 3.24e-05 | -0.000148 | 3e-05 | -0.000153 | 4.35e-05 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 51.35 | 33.8488 | 69.2 | 34 | 69.35 | 32.415 | 70.285 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | no | no | no | 0.0049 | 0.000169 | 0.0095 | -0.00012 | 0.0092 | -0.000136 | 0.0099 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0189 | 0.0162 | 0.0215 | 0.0162 | 0.0215 | 0.0159 | 0.0218 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000372 | -0.0012 | 0.000396 | -0.0012 | 0.000359 | -0.0012 | 0.000495 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.00035 | -0.0042 | 0.0027 | -0.0052 | 0.0022 | -0.0042 | 0.0035 | exploratory | no |
| H2_budget | recency-a0.05-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0035 | -0.021 | 0.015 | -0.0194 | 0.0172 | -0.0235 | 0.0165 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 4.28e-05 | -0.003 | 0.0035 | -0.0027 | 0.0039 | -0.0034 | 0.0035 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -0.000114 | -0.000364 | 9.03e-05 | -0.000441 | 5.79e-05 | -0.000368 | 0.00014 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.76e-05 | -0.000153 | 8.86e-05 | -0.000145 | 9.8e-05 | -0.00017 | 9.47e-05 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 32.8 | 9.5 | 56.1 | 9.6 | 56.1878 | 7.2141 | 58.3859 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0084 | 0.0029 | 0.0142 | 0.0029 | 0.0141 | 0.0023 | 0.0146 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0333 | 0.0302 | 0.0366 | 0.0303 | 0.0366 | 0.0298 | 0.0368 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000306 | -0.0017 | 0.0013 | -0.0015 | 0.0015 | -0.0019 | 0.0013 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0042 | -0.0135 | 0.0028 | -0.0167 | 0.0017 | -0.0133 | 0.0049 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.006 | -0.0336 | 0.018 | -0.0386 | 0.0154 | -0.0349 | 0.0228 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000143 | -0.0029 | 0.003 | -0.0031 | 0.0029 | -0.0031 | 0.0034 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 3.86e-05 | -5.64e-05 | 0.000156 | -3.95e-05 | 0.0002 | -7.95e-05 | 0.000157 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 3.1e-05 | -6.25e-05 | 0.000126 | -5.72e-05 | 0.000133 | -7.32e-05 | 0.000135 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 48.55 | 30.5988 | 67.45 | 31.8 | 68.7 | 28.3636 | 68.7364 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.004 | -0.0018 | 0.0097 | -0.0019 | 0.0096 | -0.0024 | 0.0103 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0299 | 0.0262 | 0.0335 | 0.0263 | 0.0336 | 0.0259 | 0.0339 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000235 | -0.000881 | 0.000395 | -0.000894 | 0.000381 | -0.000928 | 0.000457 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0029 | -0.0075 | 0.0014 | -0.0077 | 0.0012 | -0.0077 | 0.002 | exploratory | no |
| H2_budget | recency-a0.3-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0018 | -0.0235 | 0.0239 | -0.0208 | 0.0293 | -0.0281 | 0.0245 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000346 | -0.0027 | 0.0038 | -0.0024 | 0.0042 | -0.0032 | 0.0039 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -8.65e-05 | -0.000312 | 8.48e-05 | -0.0004 | 5.46e-05 | -0.000309 | 0.000136 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 7.7e-07 | -0.000102 | 0.000103 | -0.000101 | 0.000103 | -0.000111 | 0.000113 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 33.85 | 10.9988 | 57.0512 | 11.304 | 57.3599 | 8.5461 | 59.1539 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0092 | 0.0034 | 0.0151 | 0.0033 | 0.015 | 0.0029 | 0.0155 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0336 | 0.0304 | 0.0368 | 0.0305 | 0.037 | 0.0301 | 0.0371 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000327 | -0.0016 | 0.000966 | -0.0015 | 0.0011 | -0.0017 | 0.0011 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0054 | -0.0147 | 0.003 | -0.0153 | 0.0025 | -0.0152 | 0.0043 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000859 | -0.0258 | 0.0228 | -0.0269 | 0.022 | -0.0282 | 0.0264 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000262 | -0.0026 | 0.003 | -0.0028 | 0.0029 | -0.0028 | 0.0033 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 2.67e-05 | -6.84e-05 | 0.00014 | -5.48e-05 | 0.000167 | -8.82e-05 | 0.000142 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 5.06e-05 | -5.37e-05 | 0.000158 | -4.72e-05 | 0.000164 | -6.44e-05 | 0.000166 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | yes | yes | yes | yes | 50.05 | 33 | 67.9 | 34.2427 | 69.45 | 30.8326 | 69.2674 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.0042 | -0.0017 | 0.01 | -0.0019 | 0.0098 | -0.0023 | 0.0107 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | yes | yes | 0.0288 | 0.0251 | 0.0325 | 0.0253 | 0.0327 | 0.0247 | 0.0329 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -8.87e-05 | -0.000827 | 0.000654 | -0.000804 | 0.000683 | -0.000898 | 0.00072 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000419 | -0.0048 | 0.0042 | -0.0046 | 0.0045 | -0.0053 | 0.0044 | exploratory | no |
| H2_budget | recency-a0.3-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0056 | -0.0258 | 0.0186 | -0.0226 | 0.0247 | -0.0301 | 0.0189 | exploratory | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | 1.68e-07 | -2.58e-08 | 5.27e-07 | -1.52e-08 | 8.67e-07 | -1.99e-07 | 5.35e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | 5.82e-06 | 3.49e-08 | 1.72e-05 | 9.61e-08 | 2.86e-05 | -6.07e-06 | 1.77e-05 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0034 | 0.0013 | 0.0056 | 0.0015 | 0.0058 | 0.0011 | 0.0058 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.0033 | 0.0023 | 0.0042 | 0.0023 | 0.0042 | 0.0022 | 0.0043 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -7.6e-09 | -2.31e-08 | 1.61e-09 | -3.65e-08 | 5.55e-10 | -2.3e-08 | 7.79e-09 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x0.5 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 9.66e-09 | -3.3e-09 | 2.89e-08 | -1.32e-09 | 3.86e-08 | -8.81e-09 | 2.81e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 3.53e-08 | -1.46e-09 | 8.24e-08 | 4.63e-09 | 9.86e-08 | -1.13e-08 | 8.2e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -2.71e-08 | -2.72e-07 | 2.27e-07 | -2.73e-07 | 2.25e-07 | -3.02e-07 | 2.48e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0063 | 0.0033 | 0.0095 | 0.0036 | 0.0098 | 0.003 | 0.0097 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.000468 | 0.000192 | 0.000778 | 0.000218 | 0.000818 | 0.000138 | 0.000798 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.33e-09 | -6.88e-11 | 2.62e-08 | 7.55e-10 | 4.1e-08 | -7.07e-09 | 2.57e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x1 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | yes | no | no | 1.75e-08 | -2.28e-09 | 5.13e-08 | 2.21e-10 | 8.01e-08 | -1.48e-08 | 4.98e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | -4.16e-08 | -1.23e-07 | 5.98e-10 | -2.03e-07 | -7.14e-10 | -1.25e-07 | 4.16e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -1.42e-07 | -4.39e-07 | 1.83e-08 | -7.16e-07 | 6.49e-09 | -4.38e-07 | 1.54e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0106 | 0.0056 | 0.0158 | 0.0059 | 0.0164 | 0.005 | 0.0162 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | -0.0017 | -0.0028 | -0.00087 | -0.0032 | -0.00099 | -0.0028 | -0.000616 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | 1.24e-09 | -2.01e-09 | 4.57e-09 | -1.85e-09 | 4.77e-09 | -2.35e-09 | 4.83e-09 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P0 beta x2 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 7.95e-09 | -4.5e-09 | 2.78e-08 | -2.58e-09 | 4.38e-08 | -1.16e-08 | 2.75e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.71e-08 | -6.79e-09 | 2.44e-07 | 3.81e-09 | 3.09e-07 | -4.7e-08 | 2.41e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 4.2e-07 | -8.23e-08 | 1.2e-06 | -3.17e-09 | 1.76e-06 | -3.33e-07 | 1.17e-06 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0031 | 0.000937 | 0.0053 | 0.0011 | 0.0055 | 0.0007 | 0.0055 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.0028 | 0.0016 | 0.0039 | 0.0015 | 0.0038 | 0.0015 | 0.004 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -3.07e-07 | -9.55e-07 | 2.64e-08 | -1.59e-06 | 1.84e-08 | -9.76e-07 | 3.61e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x0.5 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -8.28e-05 | -0.000248 | 1.26e-08 | -0.000414 | 3.72e-09 | -0.000256 | 9.05e-05 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -3.43e-08 | -1.21e-07 | 2.58e-08 | -1.71e-07 | 1.45e-08 | -1.19e-07 | 4.99e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -2.26e-07 | -6.2e-07 | 4.89e-08 | -8.56e-07 | 4.8e-09 | -6.07e-07 | 1.55e-07 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0058 | 0.0029 | 0.0088 | 0.0031 | 0.0091 | 0.0025 | 0.009 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.000531 | 0.000212 | 0.000881 | 0.000247 | 0.000939 | 0.000151 | 0.00091 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 7.39e-09 | -4.85e-10 | 2.03e-08 | 5.89e-10 | 3.02e-08 | -4.85e-09 | 1.96e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x1 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 1.41e-09 | -1.91e-08 | 2.77e-08 | -1.5e-08 | 3.72e-08 | -2.39e-08 | 2.67e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -1.63e-08 | -4.63e-08 | 1.78e-09 | -6.34e-08 | 1.36e-10 | -4.37e-08 | 1.11e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | -5.37e-08 | -1.21e-07 | -4.03e-09 | -1.48e-07 | -1.34e-08 | -1.17e-07 | 9.94e-09 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | 0.0097 | 0.0048 | 0.0148 | 0.0052 | 0.0153 | 0.0042 | 0.0152 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | -0.0018 | -0.0031 | -0.000841 | -0.0036 | -0.000991 | -0.0031 | -0.000531 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 9.56e-09 | -1.13e-09 | 2.72e-08 | 3.27e-10 | 4.23e-08 | -7.5e-09 | 2.66e-08 | descriptive (core-post-plan) | no |
| mismatch | betabern-s2-m00.5-Binf-P1 beta x2 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -1.33e-08 | -3.95e-08 | 4.53e-09 | -5.38e-08 | 1.69e-09 | -3.8e-08 | 1.15e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | 7.18e-06 | -5.55e-08 | 2.16e-05 | -2.69e-08 | 3.59e-05 | -7.86e-06 | 2.22e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -2.13e-05 | -6.45e-05 | 3.57e-07 | -0.000107 | 2.46e-07 | -6.64e-05 | 2.37e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | -0.0018 | -0.0027 | -0.0011 | -0.0028 | -0.0012 | -0.0027 | -0.000987 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.0014 | 0.000985 | 0.0019 | 0.001 | 0.002 | 0.000934 | 0.0019 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x2 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | no | no | -0.000465 | -0.0011 | -5.79e-05 | -0.0014 | -0.000137 | -0.0011 | 0.000125 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x0.5 c x2 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | yes | yes | 0.0021 | 0.000449 | 0.0042 | 0.000577 | 0.0047 | 6.53e-05 | 0.0042 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -1.09e-05 | -3.29e-05 | 1.46e-07 | -5.49e-05 | 1.03e-07 | -3.39e-05 | 1.21e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -3.52e-06 | -1.07e-05 | 1.25e-07 | -1.78e-05 | 7.42e-08 | -1.1e-05 | 3.92e-06 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x1 | nll_A_minus_C | 95% CI excludes 0 | yes | yes | yes | yes | -0.000137 | -0.00024 | -5.16e-05 | -0.00026 | -6.33e-05 | -0.00024 | -3.37e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x1 | cos_C_minus_A | 95% CI excludes 0 | yes | yes | no | no | 8.06e-06 | 8.45e-07 | 1.62e-05 | 1.71e-06 | 1.78e-05 | -4.19e-07 | 1.65e-05 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | yes | no | no | 6.48e-09 | -8.58e-10 | 1.54e-08 | 5.15e-10 | 1.86e-08 | -2.66e-09 | 1.56e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x1 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | -1.4e-08 | -4.17e-08 | 9.15e-09 | -4.93e-08 | 5.31e-09 | -4.22e-08 | 1.42e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x0.5 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | 0.000225 | -5.04e-05 | 0.000506 | -4.02e-05 | 0.000518 | -8e-05 | 0.000531 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x0.5 | cos_C_minus_A | 95% CI excludes 0 | no | yes | no | no | 8.66e-05 | -3.11e-06 | 0.000211 | 1.18e-05 | 0.000278 | -3.44e-05 | 0.000208 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x1 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -8.51e-10 | -3.49e-09 | 2.28e-09 | -3.18e-09 | 2.9e-09 | -3.97e-09 | 2.27e-09 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x1 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 1.39e-08 | -1.35e-09 | 4.23e-08 | -3.81e-10 | 6.86e-08 | -1.45e-08 | 4.22e-08 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x2 | nll_A_minus_C | 95% CI excludes 0 | no | no | no | yes | -2.99e-09 | -1.04e-08 | 1.8e-09 | -1.6e-08 | 9.54e-10 | -1.01e-08 | 4.11e-09 | descriptive (core-post-plan) | no |
| mismatch | recency-a0-b00.2-Binf-P0 beta x2 c x2 | cos_C_minus_A | 95% CI excludes 0 | no | no | no | yes | 3.15e-09 | -4.15e-09 | 1.33e-08 | -2.79e-09 | 1.92e-08 | -6.72e-09 | 1.3e-08 | descriptive (core-post-plan) | no |


## [exploratory] R1: profile grid resolution (alpha widths at alpha* = 0)

**Profile grid-resolution caveat (R1 reporting diagnostic (post-audit; computed from the frozen rows; not a prespecified analysis)).** The approved alpha grid has a smallest step of 0.0025. In the alpha* = 0 cells this step is 1.7-5.1 median Fisher SEs of alpha, and the 1-D 95% alpha interval is a single grid point (width 0) in 58 of 80 profiles there: alpha widths in these cells are below grid resolution and NOT interpretable (cells/arms flagged unreliable: 4). The grid minimum lies > 0.1 nats above the fitted NLL in 67 of 280 profiles (max 1.94 nats), so 2dNLL relative to the grid minimum is understated there. Widths are descriptive, arm-relative comparisons on identical grids.


**table**

| cell | probes | n | alpha_true | alpha_grid_step_min | median_fisher_se_alpha | step_over_median_se | n_width95_alpha_zero | n_width95_alpha_le_one_step | median_width95_alpha | n_gridmin_gap_gt_tol | max_gridmin_gap | alpha_width_reliable |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | no | 20 |  | 0.0025 | 0.0024 | 1.055 | 0 | 0 | 0.0075 | 5 | 0.1918 | yes |
| betabern-s2-m00.5-Binf-P1 | yes | 20 |  | 0.0025 | 0.0024 | 1.0465 | 0 | 0 | 0.0075 | 6 | 0.1605 | yes |
| recency-a0-b00.2-Binf-P0 | no | 20 | 0 | 0.0025 | 0.000503 | 4.971 | 20 | 20 | 0 | 15 | 1.9376 | no |
| recency-a0-b00.2-Binf-P1 | yes | 20 | 0 | 0.0025 | 0.000495 | 5.0535 | 20 | 20 | 0 | 16 | 1.8704 | no |
| recency-a0-b00.8-Binf-P0 | no | 20 | 0 | 0.0025 | 0.0014 | 1.7792 | 9 | 18 | 0.0025 | 12 | 0.3511 | no |
| recency-a0-b00.8-Binf-P1 | yes | 20 | 0 | 0.0025 | 0.0015 | 1.6733 | 9 | 14 | 0.0025 | 13 | 0.3725 | no |
| recency-a0.05-b00.2-Binf-P0 | no | 20 | 0.05 | 0.0025 | 0.0093 | 0.2687 | 0 | 0 | 0.0325 | 0 | 0.0339 | yes |
| recency-a0.05-b00.2-Binf-P1 | yes | 20 | 0.05 | 0.0025 | 0.009 | 0.2772 | 0 | 0 | 0.0325 | 0 | 0.0332 | yes |
| recency-a0.05-b00.8-Binf-P0 | no | 20 | 0.05 | 0.0025 | 0.0093 | 0.2699 | 0 | 0 | 0.035 | 0 | 0.0426 | yes |
| recency-a0.05-b00.8-Binf-P1 | yes | 20 | 0.05 | 0.0025 | 0.0106 | 0.2357 | 0 | 0 | 0.0375 | 0 | 0.0421 | yes |
| recency-a0.3-b00.2-Binf-P0 | no | 20 | 0.3 | 0.0025 | 0.0316 | 0.0792 | 0 | 0 | 0.11 | 0 | 0.0429 | yes |
| recency-a0.3-b00.2-Binf-P1 | yes | 20 | 0.3 | 0.0025 | 0.0325 | 0.077 | 0 | 0 | 0.115 | 0 | 0.0481 | yes |
| recency-a0.3-b00.8-Binf-P0 | no | 20 | 0.3 | 0.0025 | 0.0319 | 0.0784 | 0 | 0 | 0.11 | 0 | 0.0498 | yes |
| recency-a0.3-b00.8-Binf-P1 | yes | 20 | 0.3 | 0.0025 | 0.032 | 0.078 | 0 | 0 | 0.11 | 0 | 0.0526 | yes |
