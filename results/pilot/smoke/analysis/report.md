# PILOT SMOKE (pilot seeds; not evidence)

**PILOT SMOKE (pilot seeds; not evidence). These numbers are a pipeline smoke test, NOT evidence for H1-H3.**

# Phase 3 analysis report

Seeds: [1000, 1001, 1002] (n = 3); bootstrap resamples: 10000. Categories: confirmatory / prespecified-estimation / core-post-plan / exploratory (docs/DESIGN.md §1). Positive differences favour C (or the probe arm).


## [confirmatory] H1 decision (primary cell only)

_PILOT SMOKE (pilot seeds; not evidence)_

Cell `betabern-s2-m00.5-Binf-P0`. Rule: both 95% percentile lower bounds > 0. Result: **PASS** (percentile); BCa yes, t no; fragile yes. Non-converged fits: A 0, C 0.


**endpoints**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | positive_pct | positive_bca | positive_t | fragile | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nll | 0.0063 | 0.0021 | 0.0086 | 0.0021 | 0.0085 | -0.0027 | 0.0154 | yes | yes | no | yes | 3 |
| cos | 0.00093 | 0.000496 | 0.0017 | 0.000543 | 0.0017 | -0.000642 | 0.0025 | yes | yes | no | yes | 3 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0063 | 1.7445 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | cos | 0.00093 | 1.4691 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | angle_A_minus_C_deg | 1.4509 | 3.2766 | 1.0777 | 1.9402 | 1.0777 | 1.9402 | 0.3509 | 2.5509 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.9073 | 1.9626 | 0.7851 | 2.471 | 0.7851 | 2.4692 | -0.5069 | 4.3214 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0048 | 1.563 | 0.0017 | 0.0079 | 0.0017 | 0.0079 | -0.0028 | 0.0125 | 0.95 | 3 |


**per_seed**

| seed | nll_A | nll_C | d_nll | cos_A | cos_C | d_cos | angle_A | angle_C |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.2737 | 0.2716 | 0.0021 | 0.9978 | 0.9995 | 0.0017 | 3.7732 | 1.8331 |
| 1001 | 0.3321 | 0.3239 | 0.0082 | 0.9992 | 0.9999 | 0.000637 | 2.2341 | 0.8993 |
| 1002 | 0.3506 | 0.342 | 0.0086 | 0.9994 | 0.9999 | 0.000496 | 2.0508 | 0.9731 |


## [prespecified-estimation] H1 rule on the probe arm (secondary; NOT the H1 decision)

_PILOT SMOKE (pilot seeds; not evidence)_

Cell `betabern-s2-m00.5-Binf-P1`. Rule: both 95% percentile lower bounds > 0. Result: **(rule would pass; not a decision)** (percentile); BCa yes, t no; fragile yes. Non-converged fits: A 0, C 0.


**endpoints**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | positive_pct | positive_bca | positive_t | fragile | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| nll | 0.0042 | 0.0023 | 0.0061 | 0.0023 | 0.0061 | -0.000562 | 0.0089 | yes | yes | no | yes | 3 |
| cos | 0.001 | 0.000211 | 0.0023 | 0.000358 | 0.0023 | -0.0017 | 0.0037 | yes | yes | no | yes | 3 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P1 | nll | 0.0042 | 2.1904 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | cos | 0.001 | 0.9624 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | angle_A_minus_C_deg | 1.4163 | 2.1073 | 0.6875 | 2.0117 | 0.6875 | 1.8577 | -0.2533 | 3.0859 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | rel_nll_improvement_pct | 1.3041 | 2.4973 | 0.8363 | 1.8675 | 0.8363 | 1.8675 | 0.0069 | 2.6013 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | excess_nll_A_minus_C | 0.003 | 2.8695 | 0.0018 | 0.0038 | 0.0018 | 0.0037 | 0.0004 | 0.0056 | 0.95 | 3 |


**per_seed**

| seed | nll_A | nll_C | d_nll | cos_A | cos_C | d_cos | angle_A | angle_C |
|---|---|---|---|---|---|---|---|---|
| 1000 | 0.2752 | 0.2729 | 0.0023 | 0.9966 | 0.9989 | 0.0023 | 4.718 | 2.7064 |
| 1001 | 0.328 | 0.3218 | 0.0061 | 0.9993 | 0.9999 | 0.000651 | 2.154 | 0.6043 |
| 1002 | 0.3425 | 0.3384 | 0.0041 | 0.9997 | 0.9999 | 0.000211 | 1.3525 | 0.665 |


## [prespecified-estimation] H2: C probe vs no-probe (estimation, no threshold)

_PILOT SMOKE (pilot seeds; not evidence)_


**intervals**

| cell_noprobe | endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0015 | -0.0013 | 0.0036 | -0.0013 | 0.0031 | -0.0048 | 0.0077 |
| betabern-s2-m00.5-Binf-P0 | cos | -0.000153 | -0.000604 | 7.69e-05 | -0.000604 | 7.38e-05 | -0.0011 | 0.000816 |
| betabern-s2-m00.5-Binf-P0 | excess_nll | -0.000367 | -0.000709 | 6.15e-05 | -0.000624 | 6.15e-05 | -0.0013 | 0.000608 |
| betabern-s2-m00.5-Binf-P0 | eligible_probe_minus_noprobe | 11 | -6 | 35 | -2.6667 | 35 | -42.1048 | 64.1048 |
| betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 0.0064 | 0.002 | 0.0119 | 0.0031 | 0.0119 | -0.0063 | 0.019 |
| betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 0.0115 | 0.002 | 0.0217 | 0.002 | 0.0217 | -0.0129 | 0.036 |
| betabern-s2-m00.5-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000287 | -0.0014 | 0.000484 | -0.0014 | 0.00034 | -0.0027 | 0.0022 |
| betabern-s2-m00.5-Binf-P0 | se_b0_noprobe_minus_probe | -0.0011 | -0.0045 | 0.0022 | -0.0045 | 0.0022 | -0.0094 | 0.0072 |
| betabern-s2-m00.5-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0013 | -0.0053 | 0.0045 | -0.0046 | 0.0045 | -0.0142 | 0.0116 |
| recency-a0-b00.2-Binf-P0 | nll | 0.000111 | -3.3e-05 | 0.000396 | -3.21e-05 | 0.000396 | -0.000503 | 0.000725 |
| recency-a0-b00.2-Binf-P0 | cos | -0.000105 | -0.000139 | -7.07e-05 | -0.000139 | -7.07e-05 | -0.000189 | -2.06e-05 |
| recency-a0-b00.2-Binf-P0 | excess_nll | 1.77e-05 | -7.5e-05 | 0.000122 | -4.8e-05 | 0.000122 | -0.000228 | 0.000264 |
| recency-a0-b00.2-Binf-P0 | eligible_probe_minus_noprobe | -4 | -14 | 4 | -14 | 2 | -26.7675 | 18.7675 |
| recency-a0-b00.2-Binf-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 |
| recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 |
| recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 |
| recency-a0-b00.8-Binf-P0 | nll | 8.88e-05 | -4.1e-05 | 0.000267 | -1.4e-05 | 0.000267 | -0.000308 | 0.000486 |
| recency-a0-b00.8-Binf-P0 | cos | -3.28e-05 | -0.000268 | 0.000116 | -0.000268 | 9.53e-05 | -0.000545 | 0.000479 |
| recency-a0-b00.8-Binf-P0 | excess_nll | -0.000106 | -0.000246 | -1.62e-05 | -0.000246 | -2.92e-05 | -0.000411 | 0.000199 |
| recency-a0-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 5.6667 | -11 | 31 | -8.3333 | 31 | -49.732 | 61.0654 |
| recency-a0-b00.8-Binf-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | -0.000115 | -0.000163 | -7.5e-05 | -0.000163 | -7.5e-05 | -0.000226 | -4.26e-06 |
| recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000632 | -0.003 | 0.000473 |
| recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 |
| recency-a0.05-b00.2-Binf-P0 | nll | -0.0013 | -0.0025 | 0.000149 | -0.0022 | 0.000149 | -0.0046 | 0.002 |
| recency-a0.05-b00.2-Binf-P0 | cos | 2.54e-05 | -4.44e-05 | 0.000122 | -3.01e-05 | 0.000122 | -0.00019 | 0.00024 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll | 5.66e-05 | -5.32e-05 | 0.000113 | -5.32e-05 | 0.000112 | -0.00018 | 0.000293 |
| recency-a0.05-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 8 | -9 | 33 | -6 | 33 | -46.9326 | 62.9326 |
| recency-a0.05-b00.2-Binf-P0 | belief_path_mean_diff | -0.0025 | -0.004 | 5.28e-08 | -0.0038 | 5.28e-08 | -0.0079 | 0.0029 |
| recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 0.0154 | 0.0005 | 0.0255 | 0.0005 | 0.0237 | -0.0173 | 0.048 |
| recency-a0.05-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | -3.32e-08 | -0.0014 | 0.000894 | -0.0014 | 0.000749 | -0.003 | 0.003 |
| recency-a0.05-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.001 | -0.0036 | 0.0018 | -0.0036 | 0.0018 | -0.0078 | 0.0058 |
| recency-a0.05-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0094 | -0.0152 | 0.0022 | -0.0152 | 0.0022 | -0.0343 | 0.0156 |
| recency-a0.05-b00.8-Binf-P0 | nll | -0.0027 | -0.0048 | -0.001 | -0.0048 | -0.0015 | -0.0074 | 0.002 |
| recency-a0.05-b00.8-Binf-P0 | cos | -8.43e-05 | -0.000349 | 0.000164 | -0.000349 | 8.67e-05 | -0.000722 | 0.000554 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll | 0.000137 | 5.8e-05 | 0.000234 | 5.8e-05 | 0.000234 | -8.37e-05 | 0.000358 |
| recency-a0.05-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 10.6667 | -9 | 33 | -3.3333 | 33 | -41.8147 | 63.1481 |
| recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 0.00089 | -0.0035 | 0.006 | -0.0023 | 0.006 | -0.011 | 0.0127 |
| recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 0.0194 | 0.0045 | 0.0344 | 0.0045 | 0.0344 | -0.0177 | 0.0566 |
| recency-a0.05-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 0.0012 | -0.000601 | 0.0033 | -0.000601 | 0.0033 | -0.0036 | 0.006 |
| recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 |
| recency-a0.05-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0278 | -0.0604 | 0.000263 | -0.0604 | 0.000263 | -0.1038 | 0.0481 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.0014 | 0.000294 | 0.0028 | 0.000588 | 0.0028 | -0.0017 | 0.0045 |
| recency-a0.3-b00.2-Binf-P0 | cos | 0.000144 | -3.82e-05 | 0.000236 | -3.82e-05 | 0.000235 | -0.000248 | 0.000535 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll | -3.87e-05 | -0.000177 | 3.93e-05 | -0.000177 | 3.33e-05 | -0.000336 | 0.000259 |
| recency-a0.3-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 8.3333 | -15 | 33 | -15 | 33 | -51.3549 | 68.0216 |
| recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| recency-a0.3-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | -0.001 | -0.0022 | 0.000808 | -0.0021 | 0.000808 | -0.0051 | 0.003 |
| recency-a0.3-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | -0.0035 | -0.0103 | 0.0012 | -0.0103 | 0.00034 | -0.0186 | 0.0115 |
| recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.0014 | 0.000282 | 0.0027 | 0.00059 | 0.0027 | -0.0017 | 0.0045 |
| recency-a0.3-b00.8-Binf-P0 | cos | 0.000158 | -2.67e-05 | 0.000267 | -2.67e-05 | 0.000256 | -0.000242 | 0.000557 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll | -1.39e-05 | -0.000119 | 6.84e-05 | -0.000119 | 4.85e-05 | -0.000252 | 0.000224 |
| recency-a0.3-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 8.3333 | -15 | 33 | -15 | 33 | -51.3549 | 68.0216 |
| recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| recency-a0.3-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | -0.0013 | -0.0022 | 0.000105 | -0.002 | 0.000105 | -0.0043 | 0.0017 |
| recency-a0.3-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | -0.0048 | -0.01 | 0.0017 | -0.0087 | 0.0017 | -0.0196 | 0.01 |
| recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell_noprobe | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0015 | 0.5803 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | cos | -0.000153 | -0.3922 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | angle_noprobe_minus_probe_deg | -0.0901 | -0.1328 | -0.8733 | 0.3081 | -0.8733 | 0.3037 | -1.7751 | 1.595 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 0.4056 | 0.5105 | -0.4766 | 1.0651 | -0.4766 | 0.9195 | -1.5683 | 2.3795 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_noprobe_minus_probe | -0.000367 | -0.9346 | -0.000709 | 6.15e-05 | -0.000624 | 6.15e-05 | -0.0013 | 0.000608 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | nll | 0.000111 | 0.4493 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | cos | -0.000105 | -3.0929 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | -0.282 | -1.7331 | -0.4589 | -0.1386 | -0.4589 | -0.1386 | -0.6863 | 0.1222 | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | rel_nll_improvement_pct | 0.0302 | 0.4476 | -0.0093 | 0.108 | -0.0093 | 0.108 | -0.1373 | 0.1976 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | 1.77e-05 | 0.179 | -7.5e-05 | 0.000122 | -4.8e-05 | 0.000122 | -0.000228 | 0.000264 | 0.95 | 2 |
| recency-a0-b00.8-Binf-P0 | nll | 8.88e-05 | 0.5554 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-Binf-P0 | cos | -3.28e-05 | -0.1593 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | -0.2324 | -0.3314 | -1.0381 | 0.239 | -1.0381 | 0.1933 | -1.974 | 1.5093 | 0.95 | 2 |
| recency-a0-b00.8-Binf-P0 | rel_nll_improvement_pct | 0.0321 | 0.5708 | -0.0149 | 0.0944 | -0.0043 | 0.0944 | -0.1076 | 0.1717 | 0.95 | 2 |
| recency-a0-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | -0.000106 | -0.8603 | -0.000246 | -1.62e-05 | -0.000246 | -2.92e-05 | -0.000411 | 0.000199 | 0.95 | 0 |
| recency-a0.05-b00.2-Binf-P0 | nll | -0.0013 | -0.9771 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.2-Binf-P0 | cos | 2.54e-05 | 0.2934 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | 0.0087 | 0.0413 | -0.1944 | 0.2247 | -0.1944 | 0.2247 | -0.5126 | 0.5299 | 0.95 | 1 |
| recency-a0.05-b00.2-Binf-P0 | rel_nll_improvement_pct | -0.4193 | -0.9605 | -0.8014 | 0.0565 | -0.7053 | 0.0565 | -1.5038 | 0.6652 | 0.95 | 1 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | 5.66e-05 | 0.5953 | -5.32e-05 | 0.000113 | -5.32e-05 | 0.000112 | -0.00018 | 0.000293 | 0.95 | 2 |
| recency-a0.05-b00.8-Binf-P0 | nll | -0.0027 | -1.4316 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0.05-b00.8-Binf-P0 | cos | -8.43e-05 | -0.3282 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | -0.2991 | -0.4551 | -1.0097 | 0.2872 | -1.0097 | 0.1331 | -1.9319 | 1.3336 | 0.95 | 1 |
| recency-a0.05-b00.8-Binf-P0 | rel_nll_improvement_pct | -0.9488 | -1.5206 | -1.5863 | -0.3394 | -1.5863 | -0.3394 | -2.4988 | 0.6012 | 0.95 | 0 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | 0.000137 | 1.5429 | 5.8e-05 | 0.000234 | 5.8e-05 | 0.000234 | -8.37e-05 | 0.000358 | 0.95 | 3 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.0014 | 1.1303 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0.3-b00.2-Binf-P0 | cos | 0.000144 | 0.9125 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.2-Binf-P0 | angle_noprobe_minus_probe_deg | 0.4125 | 0.7734 | -0.1542 | 0.9046 | -0.1542 | 0.7654 | -0.9123 | 1.7373 | 0.95 | 2 |
| recency-a0.3-b00.2-Binf-P0 | rel_nll_improvement_pct | 0.4985 | 1.1965 | 0.1013 | 0.9322 | 0.1013 | 0.7755 | -0.5365 | 1.5336 | 0.95 | 3 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll_noprobe_minus_probe | -3.87e-05 | -0.3232 | -0.000177 | 3.93e-05 | -0.000177 | 3.33e-05 | -0.000336 | 0.000259 | 0.95 | 2 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.0014 | 1.1368 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0.3-b00.8-Binf-P0 | cos | 0.000158 | 0.9818 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.8-Binf-P0 | angle_noprobe_minus_probe_deg | 0.4538 | 0.8287 | -0.1218 | 0.9684 | -0.1218 | 0.8172 | -0.9066 | 1.8142 | 0.95 | 2 |
| recency-a0.3-b00.8-Binf-P0 | rel_nll_improvement_pct | 0.4991 | 1.2027 | 0.0972 | 0.926 | 0.0972 | 0.926 | -0.5318 | 1.53 | 0.95 | 3 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll_noprobe_minus_probe | -1.39e-05 | -0.1449 | -0.000119 | 6.84e-05 | -0.000119 | 4.85e-05 | -0.000252 | 0.000224 | 0.95 | 2 |


## [prespecified-estimation] H2 companion: likelihood profiles over (b0, alpha) and observed-Fisher SEs (C; noprobe - probe, positive = probes tighter)

_PILOT SMOKE (pilot seeds; not evidence)_

**Profile edge and optimisation flags** (42 profiles): 0 TRUNCATED by grid (1-D 95% interval, joint 95% region or minimum at the alpha = 0.6 grid edge; width is then a lower bound), 26 at parameter boundary (alpha = 0, b0 = 0 or 1), 14 with the minimum on a grid edge; nuisance check: 2 profiles with a theta-restart improvement > 0.001 nats (0 at contour / minimum points; 0 95%-membership changes), 0 with a prior-corrected grid value below the fit (< -1e-06), 0 without optimisation checks. Multi-start refinement (fitted theta + Fibonacci seeding + neighbour continuation): 0 not converged, 0 missing; largest lowering vs the single warm start 498 nats (0.171 where 2dNLL <= 20), 1 joint-95% membership changes vs the warm start. The nuisance check above is the independent final check on the refined surface. Counts per cell and arm: tables `profile_checks` and `edge_flags`.

**Limitations of the likelihood-ratio thresholds:**

- The chi-square thresholds (3.84 for the 1-D intervals, 5.99 for the joint (b0, alpha) region) are large-sample approximations, applied to a grid; they are not exact.
- They are invalid at boundary truths: at alpha* = 0 (the H3 cells) the limiting distribution of the likelihood-ratio statistic is a chi-square mixture (e.g. 0.5 chi2_0 + 0.5 chi2_1 for one boundary parameter), and b0* near 0 or 1 is likewise a boundary case; the nominal 95% does not apply there.
- They are invalid under misspecification: in the Beta-Bernoulli cells (the H1 cells) estimator C's recency model is misspecified, so the profile concerns the pseudo-true (b0, alpha) of the recency model, not a true parameter, and nominal coverage is not guaranteed. No sandwich (robust) correction is applied.
- Hence profile widths, the joint-region area and their noprobe - probe differences are reported descriptively, as relative comparisons between the two arms on identical grids, NOT as calibrated confidence sets.
- A profile whose interval or region reaches a grid edge is flagged: at alpha = 0, b0 = 0 or b0 = 1 the set ends at the parameter boundary (the width is then the width inside the parameter space); at the alpha = 0.6 upper grid edge it is TRUNCATED by the grid and its width is only a lower bound.
- Theta is re-optimised at each grid point from several starts (the fitted theta; 6 Fibonacci starts at the contour, interval-end, lattice and minimum points; then the theta of each grid neighbour until no untried start is left). An independent final check re-optimises theta from 11 other deterministic starts at a subset of points of the final surface and reports (does not replace) any remaining improvement. This is a multi-start local search: it cannot certify the global theta optimum.


**intervals**

| cell_noprobe | quantity | mean_noprobe | mean_probe | d_mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | n | bootstrapped | n_edge_noprobe | n_edge_probe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | width95_alpha | 0.01 | 0.0117 | -0.0017 | -0.005 | 8.67e-19 | -0.005 | 5.78e-19 | -0.0088 | 0.0055 | 3 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | width95_b0 | 0.0833 | 0.0833 | -1.85e-17 | -0.025 | 0.025 | -0.025 | 0.025 | -0.0621 | 0.0621 | 3 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | region95_area | 0.0017 | 0.0019 | -0.00025 | -0.001 | 0.000188 | -0.001 | 0.000146 | -0.0019 | 0.0014 | 3 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | se_alpha | 0.0029 | 0.0032 | -0.000287 | -0.0014 | 0.000484 | -0.0014 | 0.00034 | -0.0027 | 0.0022 | 3 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | se_b0 | 0.0286 | 0.0297 | -0.0011 | -0.0045 | 0.0022 | -0.0045 | 0.0022 | -0.0094 | 0.0072 | 3 | yes | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | theta_se_deg | 1.3993 | 1.4006 | -0.0013 | -0.0053 | 0.0045 | -0.0046 | 0.0045 | -0.0142 | 0.0116 | 3 | yes | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | width95_alpha | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | yes | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | width95_b0 | 0.0417 | 0.0417 | -9.25e-18 | -0.025 | 0.025 | -0.025 | 0.025 | -0.0621 | 0.0621 | 3 | yes | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | region95_area | 0.000115 | 0.000115 | 0 | -3.13e-05 | 3.13e-05 | -3.13e-05 | 3.13e-05 | -7.76e-05 | 7.76e-05 | 3 | yes | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | se_alpha | 0.00052 | 0.0005 | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 | 3 | yes | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | se_b0 | 0.0275 | 0.0279 | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 | 3 | yes | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | theta_se_deg | 1.3146 | 1.3282 | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | width95_alpha | 0.000833 | 0.000833 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | width95_b0 | 0.075 | 0.0667 | 0.0083 | 0 | 0.025 | 0 | 0.025 | -0.0275 | 0.0442 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | region95_area | 0.000229 | 0.00024 | -1.04e-05 | -3.13e-05 | 5.42e-19 | -3.13e-05 | 3.61e-19 | -5.52e-05 | 3.44e-05 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | se_alpha | 0.0012 | 0.0014 | -0.000115 | -0.000163 | -7.5e-05 | -0.000163 | -8.56e-05 | -0.000226 | -4.26e-06 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | se_b0 | 0.041 | 0.0423 | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000801 | -0.003 | 0.000473 | 3 | yes | 3 | 3 |
| recency-a0-b00.8-Binf-P0 | theta_se_deg | 1.561 | 1.5721 | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 | 3 | yes | 3 | 3 |
| recency-a0.05-b00.2-Binf-P0 | width95_alpha | 0.04 | 0.0375 | 0.0025 | -0.0025 | 0.005 | -0.0025 | 0.005 | -0.0083 | 0.0133 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | width95_b0 | 0.2167 | 0.225 | -0.0083 | -0.025 | 0 | -0.025 | -9.25e-18 | -0.0442 | 0.0275 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | region95_area | 0.0113 | 0.0115 | -0.000167 | -0.002 | 0.000969 | -0.002 | 0.000833 | -0.0042 | 0.0039 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | se_alpha | 0.0103 | 0.0103 | -3.32e-08 | -0.0014 | 0.000894 | -0.0014 | 0.000749 | -0.003 | 0.003 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | se_b0 | 0.0608 | 0.0618 | -0.001 | -0.0036 | 0.0018 | -0.0036 | 0.0018 | -0.0078 | 0.0058 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | theta_se_deg | 1.4247 | 1.4341 | -0.0094 | -0.0152 | 0.0022 | -0.0152 | 0.0022 | -0.0343 | 0.0156 | 3 | yes | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | width95_alpha | 0.045 | 0.0392 | 0.0058 | 0.005 | 0.0075 | 0.005 | 0.0075 | 0.0022 | 0.0094 | 3 | yes | 1 | 1 |
| recency-a0.05-b00.8-Binf-P0 | width95_b0 | 0.2333 | 0.2083 | 0.025 | 0 | 0.05 | 0 | 0.05 | -0.0371 | 0.0871 | 3 | yes | 1 | 1 |
| recency-a0.05-b00.8-Binf-P0 | region95_area | 0.0126 | 0.0102 | 0.0025 | 0.000313 | 0.0055 | 0.000729 | 0.0055 | -0.0043 | 0.0092 | 3 | yes | 1 | 1 |
| recency-a0.05-b00.8-Binf-P0 | se_alpha | 0.0138 | 0.0126 | 0.0012 | -0.000601 | 0.0033 | -0.000601 | 0.0033 | -0.0036 | 0.006 | 3 | yes | 1 | 1 |
| recency-a0.05-b00.8-Binf-P0 | se_b0 | 0.0865 | 0.0815 | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 | 3 | yes | 1 | 1 |
| recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 1.4132 | 1.441 | -0.0278 | -0.0604 | 0.000263 | -0.0604 | -0.0076 | -0.1038 | 0.0481 | 3 | yes | 1 | 1 |
| recency-a0.3-b00.2-Binf-P0 | width95_alpha | 0.1 | 0.1 | -1.85e-17 | -0.01 | 0.01 | -0.01 | 0.01 | -0.0248 | 0.0248 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.2-Binf-P0 | width95_b0 | 0.375 | 0.3667 | 0.0083 | 0 | 0.025 | 0 | 0.025 | -0.0275 | 0.0442 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.2-Binf-P0 | region95_area | 0.0553 | 0.0562 | -0.000854 | -0.0043 | 0.0049 | -0.0039 | 0.0049 | -0.0132 | 0.0115 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.2-Binf-P0 | se_alpha | 0.0307 | 0.0317 | -0.001 | -0.0022 | 0.000808 | -0.0021 | 0.000808 | -0.0051 | 0.003 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.2-Binf-P0 | se_b0 | 0.1208 | 0.1243 | -0.0035 | -0.0103 | 0.0012 | -0.0103 | 0.00034 | -0.0186 | 0.0115 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 1.419 | 1.4658 | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | width95_alpha | 0.1033 | 0.1067 | -0.0033 | -0.01 | 5.55e-17 | -0.01 | 1.85e-17 | -0.0177 | 0.011 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | width95_b0 | 0.3667 | 0.3417 | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | region95_area | 0.0521 | 0.054 | -0.002 | -0.005 | 0.0014 | -0.005 | 0.0014 | -0.0099 | 0.006 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | se_alpha | 0.0303 | 0.0316 | -0.0013 | -0.0022 | 0.000105 | -0.002 | 0.000105 | -0.0043 | 0.0017 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | se_b0 | 0.1402 | 0.145 | -0.0048 | -0.01 | 0.0017 | -0.0087 | 0.0017 | -0.0196 | 0.01 | 3 | yes | 2 | 2 |
| recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 1.4205 | 1.4726 | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 | 3 | yes | 2 | 2 |


**profile_checks**

| cell | arm | n | n_truncated_by_grid | n_at_parameter_boundary | n_interior | n_truncated_ci95_1d | n_truncated_joint95 | n_argmin_on_grid_edge | n_argmin_truncated | n_truncation_edge_checks | n_missing_optimisation_checks | nuisance_max_improvement | nuisance_max_improvement_near_region | n_nuisance_flagged | n_nuisance_flagged_near_region | n_nuisance_membership_changes | n_nuisance_grid_min_improved | grid_min_minus_fit_nll_min | prior_offset_min | penalised_gap_min | n_grid_below_fit | frac_success_min | frac_success_mean | n_missing_refinement | n_refine_not_converged | refine_max_change | refine_max_change_near_region | n_refine_membership_changes | refine_points_changed_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | noprobe | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 4.43e-05 | 8.53e-07 | 0 | 0 | 0 | 0 | 0.0083 | -0.000498 | 0.0086 | 0 | 0.9882 | 0.9911 | 0 | 0 | 19.7299 | 0.0213 | 0 | 864.6667 |
| betabern-s2-m00.5-Binf-P1 | probe | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 4.83e-05 | 4.83e-05 | 0 | 0 | 0 | 0 | 0.0037 | -0.000476 | 0.0038 | 0 | 0.9837 | 0.9871 | 0 | 0 | 13.6657 | 0.0362 | 0 | 882.3333 |
| recency-a0-b00.2-Binf-P0 | noprobe | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 0.5734 | 1.39e-08 | 1 | 0 | 0 | 0 | 0.0718 | 0.000446 | 0.0697 | 0 | 0.9922 | 0.9969 | 0 | 0 | 255.8987 | 0.0017 | 0 | 1784.3333 |
| recency-a0-b00.2-Binf-P1 | probe | 3 | 0 | 3 | 0 | 0 | 0 | 3 | 0 | 3 | 0 | 0.0023 | 2.62e-06 | 1 | 0 | 0 | 0 | 0.0034 | -0.0036 | 0.003 | 0 | 0.9985 | 0.9991 | 0 | 0 | 237.4793 | 0.0339 | 0 | 2268 |
| recency-a0-b00.8-Binf-P0 | noprobe | 3 | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 3 | 0 | 0.00011 | 3.3e-09 | 0 | 0 | 0 | 0 | 0.0116 | -0.0066 | 0.0109 | 0 | 0.8984 | 0.9157 | 0 | 0 | 497.813 | 0.015 | 0 | 1909 |
| recency-a0-b00.8-Binf-P1 | probe | 3 | 0 | 3 | 0 | 0 | 0 | 2 | 0 | 3 | 0 | 7.94e-05 | 5.56e-09 | 0 | 0 | 0 | 0 | 0.0488 | -0.0028 | 0.0503 | 0 | 0.949 | 0.9515 | 0 | 0 | 420.0526 | 0.0166 | 0 | 1728.6667 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 1.71e-05 | 3.36e-07 | 0 | 0 | 0 | 0 | 0.0118 | -0.0021 | 0.0104 | 0 | 0.9948 | 0.9949 | 0 | 0 | 89.6613 | 0.0576 | 0 | 897 |
| recency-a0.05-b00.2-Binf-P1 | probe | 3 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 3 | 0 | 3.4e-05 | 3.4e-05 | 0 | 0 | 0 | 0 | 0.011 | -0.0028 | 0.0102 | 0 | 0.9908 | 0.9929 | 0 | 0 | 116.2738 | 0.0602 | 0 | 941.3333 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | 3 | 0 | 3 | 0 | 0 | 0 | 1 | 0 | 3 | 0 | 1.44e-05 | 1.44e-05 | 0 | 0 | 0 | 0 | 0.0129 | -0.0055 | 0.0137 | 0 | 0.9549 | 0.9756 | 0 | 0 | 133.5656 | 0.1712 | 0 | 1166.6667 |
| recency-a0.05-b00.8-Binf-P1 | probe | 3 | 0 | 1 | 2 | 0 | 0 | 1 | 0 | 3 | 0 | 2.41e-06 | 1.36e-06 | 0 | 0 | 0 | 0 | 0.000246 | -0.000878 | 0.000507 | 0 | 0.9605 | 0.9766 | 0 | 0 | 165.9732 | 0.0556 | 0 | 1114 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0.000128 | 1.29e-06 | 0 | 0 | 0 | 0 | 0.004 | -0.006 | 0.0024 | 0 | 0.993 | 0.9943 | 0 | 0 | 170.7649 | 0.024 | 0 | 956.6667 |
| recency-a0.3-b00.2-Binf-P1 | probe | 3 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 3.14e-07 | 2.55e-07 | 0 | 0 | 0 | 0 | 0.0023 | -0.0093 | 0.0051 | 0 | 0.9911 | 0.9927 | 0 | 0 | 202.3847 | 0.0196 | 1 | 1188.3333 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | 3 | 0 | 2 | 1 | 0 | 0 | 1 | 0 | 3 | 0 | 5.75e-05 | 1.23e-06 | 0 | 0 | 0 | 0 | 0.0054 | -0.0041 | 0.0058 | 0 | 0.9852 | 0.9892 | 0 | 0 | 179.635 | 0.0153 | 0 | 1111.6667 |
| recency-a0.3-b00.8-Binf-P1 | probe | 3 | 0 | 2 | 1 | 0 | 0 | 1 | 0 | 3 | 0 | 0.000178 | 1.77e-05 | 0 | 0 | 0 | 0 | 0.0056 | -0.01 | 0.0044 | 0 | 0.9863 | 0.9911 | 0 | 0 | 210.8402 | 0.0408 | 0 | 1065 |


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
| recency-a0-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 3 | 3 | 3 |
| recency-a0-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 3 | 3 | 3 |
| recency-a0-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 3 | 3 | 2 |
| recency-a0-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 3 | 3 | 2 |
| recency-a0-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 1 | 3 | 1 |
| recency-a0.05-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.05-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 1 | 1 | 1 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 2 | 3 | 0 |
| recency-a0.3-b00.2-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 2 | 3 | 0 |
| recency-a0.3-b00.2-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | noprobe | b0_upper (1) | at parameter boundary | 2 | 2 | 1 |
| recency-a0.3-b00.8-Binf-P1 | probe | alpha_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | alpha_upper (0.6) | TRUNCATED by grid | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | b0_lower (0) | at parameter boundary | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | probe | b0_upper (1) | at parameter boundary | 2 | 2 | 1 |


**per_seed**

| cell_noprobe | seed | width95_alpha_noprobe | width95_alpha_probe | d_width95_alpha | width95_b0_noprobe | width95_b0_probe | d_width95_b0 | region95_area_noprobe | region95_area_probe | d_region95_area | se_alpha_noprobe | se_alpha_probe | d_se_alpha | se_b0_noprobe | se_b0_probe | d_se_b0 | theta_se_deg_noprobe | theta_se_deg_probe | d_theta_se_deg | edge_status_noprobe | nuisance_max_impr_noprobe | edge_status_probe | nuisance_max_impr_probe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | 1000 | 0.0075 | 0.0075 | 8.67e-19 | 0.075 | 0.05 | 0.025 | 0.0011 | 0.000875 | 0.000188 | 0.0023 | 0.0018 | 0.000484 | 0.0245 | 0.0224 | 0.0022 | 1.4924 | 1.4977 | -0.0053 | interior | 4.43e-05 | interior | 4.31e-07 |
| betabern-s2-m00.5-Binf-P0 | 1001 | 0.015 | 0.015 | 0 | 0.1 | 0.1 | 0 | 0.0027 | 0.0027 | 6.25e-05 | 0.0042 | 0.0042 | 5.09e-05 | 0.0345 | 0.0355 | -0.001 | 1.338 | 1.3411 | -0.0032 | interior | 1.22e-05 | interior | 4.83e-05 |
| betabern-s2-m00.5-Binf-P0 | 1002 | 0.0075 | 0.0125 | -0.005 | 0.075 | 0.1 | -0.025 | 0.0012 | 0.0022 | -0.001 | 0.0023 | 0.0037 | -0.0014 | 0.0267 | 0.0312 | -0.0045 | 1.3675 | 1.363 | 0.0045 | interior | 5.97e-09 | interior | 2.64e-05 |
| recency-a0-b00.2-Binf-P0 | 1000 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 0.000125 | 0.000125 | 0 | 0.000525 | 0.000494 | 3.13e-05 | 0.0295 | 0.0295 | 5.58e-05 | 1.3782 | 1.3842 | -0.006 | at parameter boundary | 0.5734 | at parameter boundary | 0.0023 |
| recency-a0-b00.2-Binf-P0 | 1001 | 0 | 0 | 0 | 0.05 | 0.025 | 0.025 | 9.38e-05 | 0.000125 | -3.13e-05 | 0.000524 | 0.000509 | 1.54e-05 | 0.0281 | 0.0284 | -0.00023 | 1.2776 | 1.2828 | -0.0052 | at parameter boundary | 4.85e-07 | at parameter boundary | 2.62e-06 |
| recency-a0-b00.2-Binf-P0 | 1002 | 0 | 0 | 0 | 0.025 | 0.05 | -0.025 | 0.000125 | 9.38e-05 | 3.13e-05 | 0.000509 | 0.000497 | 1.17e-05 | 0.0248 | 0.0259 | -0.0011 | 1.2879 | 1.3175 | -0.0296 | at parameter boundary | 1.39e-08 | at parameter boundary | 8.35e-08 |
| recency-a0-b00.8-Binf-P0 | 1000 | 0.0025 | 0.0025 | 0 | 0.125 | 0.1 | 0.025 | 0.0005 | 0.0005 | 5.42e-19 | 0.0013 | 0.0014 | -7.5e-05 | 0.0435 | 0.0441 | -0.000632 | 1.6264 | 1.6369 | -0.0105 | at parameter boundary | 2.47e-05 | at parameter boundary | 9.65e-06 |
| recency-a0-b00.8-Binf-P0 | 1001 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.37e-05 | 9.37e-05 | 0 | 0.0013 | 0.0014 | -0.000107 | 0.0419 | 0.043 | -0.0011 | 1.6065 | 1.6103 | -0.0038 | at parameter boundary | 1.74e-05 | at parameter boundary | 7.94e-05 |
| recency-a0-b00.8-Binf-P0 | 1002 | 0 | 0 | 0 | 0.05 | 0.05 | 0 | 9.37e-05 | 0.000125 | -3.13e-05 | 0.0011 | 0.0013 | -0.000163 | 0.0377 | 0.0397 | -0.002 | 1.4502 | 1.4691 | -0.019 | at parameter boundary | 0.00011 | at parameter boundary | 5.84e-06 |
| recency-a0.05-b00.2-Binf-P0 | 1000 | 0.035 | 0.0375 | -0.0025 | 0.225 | 0.25 | -0.025 | 0.0092 | 0.0113 | -0.002 | 0.0088 | 0.0101 | -0.0014 | 0.0629 | 0.0666 | -0.0036 | 1.5851 | 1.5828 | 0.0022 | interior | 1.12e-07 | interior | 3.95e-06 |
| recency-a0.05-b00.2-Binf-P0 | 1001 | 0.0325 | 0.0275 | 0.005 | 0.2 | 0.2 | -2.78e-17 | 0.0088 | 0.0079 | 0.000969 | 0.0088 | 0.0079 | 0.000894 | 0.0595 | 0.0577 | 0.0018 | 1.3483 | 1.3634 | -0.0152 | interior | 1.45e-05 | interior | 3.4e-05 |
| recency-a0.05-b00.2-Binf-P0 | 1002 | 0.0525 | 0.0475 | 0.005 | 0.225 | 0.225 | 0 | 0.0159 | 0.0154 | 0.000563 | 0.0134 | 0.0129 | 0.000459 | 0.0598 | 0.061 | -0.0012 | 1.3408 | 1.356 | -0.0152 | interior | 1.71e-05 | interior | 7.3e-07 |
| recency-a0.05-b00.8-Binf-P0 | 1000 | 0.045 | 0.04 | 0.005 | 0.175 | 0.15 | 0.025 | 0.0093 | 0.009 | 0.000313 | 0.0158 | 0.0164 | -0.000601 | 0.1106 | 0.1099 | 0.000748 | 1.56 | 1.5597 | 0.000263 | at parameter boundary | 1.16e-05 | at parameter boundary | 4.43e-08 |
| recency-a0.05-b00.8-Binf-P0 | 1001 | 0.04 | 0.0325 | 0.0075 | 0.25 | 0.25 | 0 | 0.0104 | 0.0088 | 0.0016 | 0.0105 | 0.0095 | 0.000989 | 0.0728 | 0.068 | 0.0048 | 1.3569 | 1.3803 | -0.0234 | at parameter boundary | 6.47e-06 | interior | 2.41e-06 |
| recency-a0.05-b00.8-Binf-P0 | 1002 | 0.05 | 0.045 | 0.005 | 0.275 | 0.225 | 0.05 | 0.0183 | 0.0128 | 0.0055 | 0.0151 | 0.0118 | 0.0033 | 0.0761 | 0.0667 | 0.0094 | 1.3227 | 1.3831 | -0.0604 | at parameter boundary | 1.44e-05 | interior | 4.43e-08 |
| recency-a0.3-b00.2-Binf-P0 | 1000 | 0.1 | 0.1 | -5.55e-17 | 0.4 | 0.375 | 0.025 | 0.0633 | 0.0584 | 0.0049 | 0.0328 | 0.032 | 0.000808 | 0.1491 | 0.1595 | -0.0103 | 1.5738 | 1.5869 | -0.0131 | at parameter boundary | 0.000128 | at parameter boundary | 9.33e-08 |
| recency-a0.3-b00.2-Binf-P0 | 1001 | 0.11 | 0.1 | 0.01 | 0.375 | 0.375 | 0 | 0.0524 | 0.0567 | -0.0043 | 0.0312 | 0.0329 | -0.0017 | 0.1193 | 0.118 | 0.0012 | 1.4284 | 1.4536 | -0.0253 | at parameter boundary | 1.29e-06 | at parameter boundary | 3.14e-07 |
| recency-a0.3-b00.2-Binf-P0 | 1002 | 0.09 | 0.1 | -0.01 | 0.35 | 0.35 | 0 | 0.0502 | 0.0534 | -0.0032 | 0.0281 | 0.0303 | -0.0022 | 0.094 | 0.0954 | -0.0015 | 1.2547 | 1.3567 | -0.102 | at parameter boundary | 1.98e-05 | at parameter boundary | 2.55e-07 |
| recency-a0.3-b00.8-Binf-P0 | 1000 | 0.11 | 0.11 | -5.55e-17 | 0.25 | 0.225 | 0.025 | 0.0384 | 0.0371 | 0.0014 | 0.0317 | 0.0316 | 0.000105 | 0.1728 | 0.1828 | -0.01 | 1.5716 | 1.5868 | -0.0152 | at parameter boundary | 2.85e-08 | at parameter boundary | 6.31e-09 |
| recency-a0.3-b00.8-Binf-P0 | 1001 | 0.1 | 0.11 | -0.01 | 0.4 | 0.375 | 0.025 | 0.062 | 0.0643 | -0.0023 | 0.0316 | 0.0333 | -0.0017 | 0.1064 | 0.1047 | 0.0017 | 1.424 | 1.4539 | -0.03 | interior | 1.23e-06 | interior | 1.77e-05 |
| recency-a0.3-b00.8-Binf-P0 | 1002 | 0.1 | 0.1 | 5.55e-17 | 0.45 | 0.425 | 0.025 | 0.0558 | 0.0608 | -0.005 | 0.0276 | 0.0298 | -0.0022 | 0.1414 | 0.1476 | -0.0062 | 1.2658 | 1.3771 | -0.1113 | at parameter boundary | 5.75e-05 | at parameter boundary | 0.000178 |


## [exploratory] H2 companion: model-free matched-prefix intervention rates by probe round

_PILOT SMOKE (pilot seeds; not evidence)_

Model-free, exploratory. Rates are interventions / eligible decisions on the matched probe prefix (up to and including the first intervention). common_rate is restricted to steps matched in all three probe rounds. Belief is the generator's true belief (context only).


**by_round**

| cell | probe_rank | n | prefix_rate_mean | prefix_rate_n_nonfinite | common_rate_mean | common_rate_n_nonfinite | mean_true_belief_mean | mean_true_belief_n_nonfinite | n_prefix_decisions_mean | n_common_decisions_mean | n_episodes_intervened_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4887 | 0 | 31 | 16 | 5 |
| betabern-s2-m00.2-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6091 | 0 | 32 | 16 | 5 |
| betabern-s2-m00.2-Binf-P1 | 2 | 3 | 0.1711 | 0 | 0.0725 | 0 | 0.6796 | 0 | 33 | 16 | 5 |
| betabern-s2-m00.5-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4959 | 0 | 31 | 16 | 5 |
| betabern-s2-m00.5-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6109 | 0 | 32 | 16 | 5 |
| betabern-s2-m00.5-Binf-P1 | 2 | 3 | 0.1711 | 0 | 0.0725 | 0 | 0.6811 | 0 | 33 | 16 | 5 |
| betabern-s2-m00.8-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4842 | 0 | 31 | 16 | 5 |
| betabern-s2-m00.8-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6107 | 0 | 32 | 16 | 5 |
| betabern-s2-m00.8-Binf-P1 | 2 | 3 | 0.1711 | 0 | 0.0725 | 0 | 0.6807 | 0 | 33 | 16 | 5 |
| betabern-s20-m00.2-Binf-P1 | 0 | 3 | 0.1783 | 0 | 0.156 | 0 | 0.4185 | 0 | 29.3333 | 15.6667 | 5 |
| betabern-s20-m00.2-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1685 | 0 | 0.5929 | 0 | 32 | 15.6667 | 5 |
| betabern-s20-m00.2-Binf-P1 | 2 | 3 | 0.1721 | 0 | 0.075 | 0 | 0.6619 | 0 | 32.6667 | 15.6667 | 5 |
| betabern-s20-m00.5-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4977 | 0 | 31 | 16 | 5 |
| betabern-s20-m00.5-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6021 | 0 | 32 | 16 | 5 |
| betabern-s20-m00.5-Binf-P1 | 2 | 3 | 0.1711 | 0 | 0.0725 | 0 | 0.6672 | 0 | 33 | 16 | 5 |
| betabern-s20-m00.8-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.5574 | 0 | 31 | 16 | 5 |
| betabern-s20-m00.8-Binf-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6088 | 0 | 32 | 16 | 5 |
| betabern-s20-m00.8-Binf-P1 | 2 | 3 | 0.1711 | 0 | 0.0725 | 0 | 0.6727 | 0 | 33 | 16 | 5 |
| lapse-s2-m00.5-Binf-P1 | 0 | 3 | 0.1563 | 0 | 0.167 | 0 | 0.4477 | 0 | 32.3333 | 16.3333 | 5 |
| lapse-s2-m00.5-Binf-P1 | 1 | 3 | 0.1411 | 0 | 0.1474 | 0 | 0.5977 | 0 | 36 | 16.3333 | 5 |
| lapse-s2-m00.5-Binf-P1 | 2 | 3 | 0.1446 | 0 | 0.0802 | 0 | 0.6683 | 0 | 37 | 16.3333 | 5 |
| recency-a0-b00.2-B3-P1 | 0 | 3 | 0.1858 | 0 | 0.1684 | 0 | 0.2 | 0 | 28.6667 | 14.6667 | 5 |
| recency-a0-b00.2-B3-P1 | 1 | 3 | 0.184 | 0 | 0.1749 | 0 | 0.2 | 0 | 27.3333 | 14.6667 | 5 |
| recency-a0-b00.2-B3-P1 | 2 | 3 | 0.223 | 0 | 0.1111 | 0 | 0.2 | 0 | 28 | 14.6667 | 5 |
| recency-a0-b00.2-B6-P1 | 0 | 3 | 0.1858 | 0 | 0.1684 | 0 | 0.2 | 0 | 28.6667 | 14.6667 | 5 |
| recency-a0-b00.2-B6-P1 | 1 | 3 | 0.184 | 0 | 0.1749 | 0 | 0.2 | 0 | 27.3333 | 14.6667 | 5 |
| recency-a0-b00.2-B6-P1 | 2 | 3 | 0.223 | 0 | 0.1111 | 0 | 0.2 | 0 | 28 | 14.6667 | 5 |
| recency-a0-b00.2-Binf-P1 | 0 | 3 | 0.1858 | 0 | 0.1684 | 0 | 0.2 | 0 | 28.6667 | 14.6667 | 5 |
| recency-a0-b00.2-Binf-P1 | 1 | 3 | 0.184 | 0 | 0.1749 | 0 | 0.2 | 0 | 27.3333 | 14.6667 | 5 |
| recency-a0-b00.2-Binf-P1 | 2 | 3 | 0.223 | 0 | 0.1111 | 0 | 0.2 | 0 | 28 | 14.6667 | 5 |
| recency-a0-b00.8-B3-P1 | 0 | 3 | 0.1635 | 0 | 0.1572 | 0 | 0.8 | 0 | 33 | 16 | 5 |
| recency-a0-b00.8-B3-P1 | 1 | 3 | 0.1372 | 0 | 0.1868 | 0 | 0.8 | 0 | 36.6667 | 16 | 5 |
| recency-a0-b00.8-B3-P1 | 2 | 3 | 0.1464 | 0 | 0.0725 | 0 | 0.8 | 0 | 35.6667 | 16 | 5 |
| recency-a0-b00.8-B6-P1 | 0 | 3 | 0.1635 | 0 | 0.1572 | 0 | 0.8 | 0 | 33 | 16 | 5 |
| recency-a0-b00.8-B6-P1 | 1 | 3 | 0.1372 | 0 | 0.1868 | 0 | 0.8 | 0 | 36.6667 | 16 | 5 |
| recency-a0-b00.8-B6-P1 | 2 | 3 | 0.1464 | 0 | 0.0725 | 0 | 0.8 | 0 | 35.6667 | 16 | 5 |
| recency-a0-b00.8-Binf-P1 | 0 | 3 | 0.1635 | 0 | 0.1572 | 0 | 0.8 | 0 | 33 | 16 | 5 |
| recency-a0-b00.8-Binf-P1 | 1 | 3 | 0.1372 | 0 | 0.1868 | 0 | 0.8 | 0 | 36.6667 | 16 | 5 |
| recency-a0-b00.8-Binf-P1 | 2 | 3 | 0.1464 | 0 | 0.0725 | 0 | 0.8 | 0 | 35.6667 | 16 | 5 |
| recency-a0.05-b00.2-B3-P1 | 0 | 3 | 0.1858 | 0 | 0.181 | 0 | 0.2434 | 0 | 28.6667 | 15.3333 | 5 |
| recency-a0.05-b00.2-B3-P1 | 1 | 3 | 0.1564 | 0 | 0.1698 | 0 | 0.6865 | 0 | 32 | 15.3333 | 5 |
| recency-a0.05-b00.2-B3-P1 | 2 | 3 | 0.1366 | 0 | 0.0556 | 0 | 0.8597 | 0 | 40 | 15.3333 | 5 |
| recency-a0.05-b00.2-B6-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4403 | 0 | 31 | 16 | 5 |
| recency-a0.05-b00.2-B6-P1 | 1 | 3 | 0.1478 | 0 | 0.1868 | 0 | 0.7191 | 0 | 34 | 16 | 5 |
| recency-a0.05-b00.2-B6-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8649 | 0 | 40 | 16 | 5 |
| recency-a0.05-b00.2-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4788 | 0 | 31 | 16 | 5 |
| recency-a0.05-b00.2-Binf-P1 | 1 | 3 | 0.1444 | 0 | 0.1868 | 0 | 0.7208 | 0 | 35 | 16 | 5 |
| recency-a0.05-b00.2-Binf-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8662 | 0 | 40 | 16 | 5 |
| recency-a0.05-b00.8-B3-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.4079 | 0 | 31 | 16 | 5 |
| recency-a0.05-b00.8-B3-P1 | 1 | 3 | 0.1564 | 0 | 0.1868 | 0 | 0.6826 | 0 | 32 | 16 | 5 |
| recency-a0.05-b00.8-B3-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.859 | 0 | 40 | 16 | 5 |
| recency-a0.05-b00.8-B6-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.5353 | 0 | 31 | 16 | 5 |
| recency-a0.05-b00.8-B6-P1 | 1 | 3 | 0.1478 | 0 | 0.1868 | 0 | 0.7194 | 0 | 34 | 16 | 5 |
| recency-a0.05-b00.8-B6-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8649 | 0 | 40 | 16 | 5 |
| recency-a0.05-b00.8-Binf-P1 | 0 | 3 | 0.1729 | 0 | 0.1731 | 0 | 0.5495 | 0 | 31 | 16 | 5 |
| recency-a0.05-b00.8-Binf-P1 | 1 | 3 | 0.1478 | 0 | 0.1868 | 0 | 0.7237 | 0 | 34 | 16 | 5 |
| recency-a0.05-b00.8-Binf-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8653 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.2-B3-P1 | 0 | 3 | 0.175 | 0 | 0.1731 | 0 | 0.3207 | 0 | 30.6667 | 16 | 5 |
| recency-a0.3-b00.2-B3-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7625 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.2-B3-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.2-B6-P1 | 0 | 3 | 0.172 | 0 | 0.1731 | 0 | 0.5417 | 0 | 31.3333 | 16 | 5 |
| recency-a0.3-b00.2-B6-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7626 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.2-B6-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.2-Binf-P1 | 0 | 3 | 0.172 | 0 | 0.1731 | 0 | 0.5456 | 0 | 31.3333 | 16 | 5 |
| recency-a0.3-b00.2-Binf-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7626 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.2-Binf-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.8-B3-P1 | 0 | 3 | 0.175 | 0 | 0.1731 | 0 | 0.3208 | 0 | 30.6667 | 16 | 5 |
| recency-a0.3-b00.8-B3-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7625 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.8-B3-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.8-B6-P1 | 0 | 3 | 0.172 | 0 | 0.1731 | 0 | 0.5445 | 0 | 31.3333 | 16 | 5 |
| recency-a0.3-b00.8-B6-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7626 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.8-B6-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| recency-a0.3-b00.8-Binf-P1 | 0 | 3 | 0.172 | 0 | 0.1731 | 0 | 0.5456 | 0 | 31.3333 | 16 | 5 |
| recency-a0.3-b00.8-Binf-P1 | 1 | 3 | 0.1464 | 0 | 0.1868 | 0 | 0.7626 | 0 | 34.3333 | 16 | 5 |
| recency-a0.3-b00.8-Binf-P1 | 2 | 3 | 0.1366 | 0 | 0.0725 | 0 | 0.8924 | 0 | 40 | 16 | 5 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 0 | 3 | 0.0718 | 0 | 0.0718 | 0 | 0.4374 | 0 | 66 | 66 | 4.6667 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 1 | 3 | 0.0325 | 0 | 0.0206 | 0 | 0.5421 | 0 | 92.3333 | 66 | 3 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 2 | 3 | 0.0316 | 0 | 0.0206 | 0 | 0.6186 | 0 | 95 | 66 | 3 |


**early_minus_late**

| cell | ranks | common_rate_d_mean | common_rate_d_pct_lo | common_rate_d_pct_hi | belief_d_mean | belief_d_pct_lo | belief_d_pct_hi |
|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.1909 | -0.295 | -0.1037 |
| betabern-s2-m00.5-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.1853 | -0.2832 | -0.1147 |
| betabern-s2-m00.8-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.1965 | -0.2893 | -0.1315 |
| betabern-s20-m00.2-Binf-P1 | [0, 2] | 0.081 | 0 | 0.1429 | -0.2433 | -0.2927 | -0.19 |
| betabern-s20-m00.5-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.1695 | -0.2049 | -0.1332 |
| betabern-s20-m00.8-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.1154 | -0.1438 | -0.096 |
| lapse-s2-m00.5-Binf-P1 | [0, 2] | 0.0868 | 0 | 0.1429 | -0.2206 | -0.3339 | -0.1481 |
| recency-a0-b00.2-B3-P1 | [0, 2] | 0.0573 | 0 | 0.1053 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P1 | [0, 2] | 0.0573 | 0 | 0.1053 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | [0, 2] | 0.0573 | 0 | 0.1053 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P1 | [0, 2] | 0.0847 | 0.0588 | 0.1 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | [0, 2] | 0.0847 | 0.0588 | 0.1 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | [0, 2] | 0.0847 | 0.0588 | 0.1 | 0 | 0 | 0 |
| recency-a0.05-b00.2-B3-P1 | [0, 2] | 0.1254 | 0.1 | 0.1429 | -0.6163 | -0.7045 | -0.5226 |
| recency-a0.05-b00.2-B6-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.4245 | -0.528 | -0.3453 |
| recency-a0.05-b00.2-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3874 | -0.5189 | -0.2559 |
| recency-a0.05-b00.8-B3-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.4511 | -0.5535 | -0.3477 |
| recency-a0.05-b00.8-B6-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3296 | -0.4063 | -0.2858 |
| recency-a0.05-b00.8-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3158 | -0.4063 | -0.2435 |
| recency-a0.3-b00.2-B3-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.5717 | -0.7691 | -0.448 |
| recency-a0.3-b00.2-B6-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3507 | -0.4698 | -0.2776 |
| recency-a0.3-b00.2-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3468 | -0.4842 | -0.2518 |
| recency-a0.3-b00.8-B3-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.5716 | -0.769 | -0.4479 |
| recency-a0.3-b00.8-B6-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3478 | -0.4698 | -0.2692 |
| recency-a0.3-b00.8-Binf-P1 | [0, 2] | 0.1006 | 0.0588 | 0.1429 | -0.3468 | -0.4842 | -0.2518 |
| threshold_fatigue-s2-m00.5-Binf-P1 | [0, 2] | 0.0512 | 0.0405 | 0.0656 | -0.1812 | -0.2212 | -0.1375 |


## [exploratory] H2 companion under budgets 6/3 (exploratory)

_PILOT SMOKE (pilot seeds; not evidence)_


**intervals**

| cell_noprobe | endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B3-P0 | nll | 0.000249 | 1.79e-05 | 0.000449 | 1.79e-05 | 0.000449 | -0.000291 | 0.000789 |
| recency-a0-b00.2-B3-P0 | cos | -0.000222 | -0.000432 | 3.71e-06 | -0.000432 | 3.71e-06 | -0.000764 | 0.000321 |
| recency-a0-b00.2-B3-P0 | excess_nll | -0.000124 | -0.000193 | 4.86e-06 | -0.00019 | 4.86e-06 | -0.0004 | 0.000153 |
| recency-a0-b00.2-B3-P0 | eligible_probe_minus_noprobe | 1 | -26 | 18 | -26 | 15.6667 | -57.7329 | 59.7329 |
| recency-a0-b00.2-B3-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B3-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 5.34e-05 | 2.44e-05 | 7.79e-05 | 2.44e-05 | 7.13e-05 | -1.38e-05 | 0.000121 |
| recency-a0-b00.2-B3-P0 | se_b0_noprobe_minus_probe | -0.000814 | -0.0016 | 0.000363 | -0.0015 | 0.000363 | -0.0034 | 0.0018 |
| recency-a0-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | -0.0077 | -0.0285 | 0.0125 | -0.0285 | 0.0125 | -0.0586 | 0.0432 |
| recency-a0-b00.2-B6-P0 | nll | 8.01e-05 | -2.25e-05 | 0.000231 | -4.47e-06 | 0.000231 | -0.000252 | 0.000412 |
| recency-a0-b00.2-B6-P0 | cos | -0.000205 | -0.000597 | 1.02e-05 | -0.000597 | -2.59e-06 | -0.0011 | 0.00064 |
| recency-a0-b00.2-B6-P0 | excess_nll | -7.17e-05 | -0.000328 | 9.04e-05 | -0.000328 | 6.77e-05 | -0.000629 | 0.000486 |
| recency-a0-b00.2-B6-P0 | eligible_probe_minus_noprobe | 6 | -59 | 45 | -59 | 40.6667 | -134.7654 | 146.7654 |
| recency-a0-b00.2-B6-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 2.34e-05 | 1.23e-05 | 3.87e-05 | 1.46e-05 | 3.87e-05 | -1.07e-05 | 5.74e-05 |
| recency-a0-b00.2-B6-P0 | se_b0_noprobe_minus_probe | -8.99e-05 | -0.000837 | 0.000528 | -0.000837 | 0.000365 | -0.0018 | 0.0016 |
| recency-a0-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0101 | -0.0236 | 0.0033 | -0.0236 | 0.0033 | -0.0436 | 0.0235 |
| recency-a0-b00.8-B3-P0 | nll | 7.35e-05 | -0.000109 | 0.000229 | -0.000109 | 0.000229 | -0.000351 | 0.000498 |
| recency-a0-b00.8-B3-P0 | cos | -0.000113 | -0.00038 | 3.97e-05 | -0.00038 | 2.65e-05 | -0.000689 | 0.000462 |
| recency-a0-b00.8-B3-P0 | excess_nll | -9.3e-05 | -0.000368 | 6.36e-05 | -0.000368 | 5.08e-05 | -0.000686 | 0.0005 |
| recency-a0-b00.8-B3-P0 | eligible_probe_minus_noprobe | 4.3333 | -28 | 58 | -24.3333 | 58 | -111.9268 | 120.5935 |
| recency-a0-b00.8-B3-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | -9.28e-05 | -0.000121 | -6.94e-05 | -0.000121 | -7.56e-05 | -0.000158 | -2.8e-05 |
| recency-a0-b00.8-B3-P0 | se_b0_noprobe_minus_probe | -0.000785 | -0.0012 | 4.29e-05 | -0.0012 | 4.29e-05 | -0.0026 | 0.000998 |
| recency-a0-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0132 | -0.007 | 0.0443 | -0.0039 | 0.0443 | -0.0547 | 0.0811 |
| recency-a0-b00.8-B6-P0 | nll | 9.36e-05 | -3.02e-05 | 0.000275 | -8.14e-06 | 0.000275 | -0.000305 | 0.000492 |
| recency-a0-b00.8-B6-P0 | cos | -6.29e-05 | -0.000318 | 0.000117 | -0.000318 | 8.23e-05 | -0.000627 | 0.000501 |
| recency-a0-b00.8-B6-P0 | excess_nll | -8.38e-05 | -0.00026 | 5.75e-05 | -0.00026 | 2.2e-05 | -0.000485 | 0.000318 |
| recency-a0-b00.8-B6-P0 | eligible_probe_minus_noprobe | 11.3333 | -4 | 41 | -3.6667 | 41 | -52.5014 | 75.1681 |
| recency-a0-b00.8-B6-P0 | belief_path_mean_diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | belief_path_mean_absdiff | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | -0.000115 | -0.000162 | -7.31e-05 | -0.000162 | -7.31e-05 | -0.000226 | -3.22e-06 |
| recency-a0-b00.8-B6-P0 | se_b0_noprobe_minus_probe | -0.0012 | -0.0017 | -0.000728 | -0.0017 | -0.000728 | -0.0024 | 4.1e-06 |
| recency-a0-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | 0.0035 | -0.0179 | 0.037 | -0.0148 | 0.037 | -0.0694 | 0.0764 |
| recency-a0.05-b00.2-B3-P0 | nll | 0.002 | -0.0059 | 0.0109 | -0.0059 | 0.0109 | -0.0189 | 0.0229 |
| recency-a0.05-b00.2-B3-P0 | cos | 2.38e-05 | -0.000453 | 0.000292 | -0.000453 | 0.000272 | -0.001 | 0.0011 |
| recency-a0.05-b00.2-B3-P0 | excess_nll | -4.61e-06 | -0.000169 | 0.000101 | -0.000169 | 8.56e-05 | -0.000364 | 0.000355 |
| recency-a0.05-b00.2-B3-P0 | eligible_probe_minus_noprobe | 35 | 21 | 44 | 21 | 42.6667 | 4.4744 | 65.5256 |
| recency-a0.05-b00.2-B3-P0 | belief_path_mean_diff | 0.014 | 0.000992 | 0.0295 | 0.000992 | 0.0295 | -0.0218 | 0.0498 |
| recency-a0.05-b00.2-B3-P0 | belief_path_mean_absdiff | 0.0311 | 0.0288 | 0.035 | 0.0288 | 0.035 | 0.0227 | 0.0395 |
| recency-a0.05-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 0.0028 | 0.000818 | 0.0058 | 0.0012 | 0.0058 | -0.0038 | 0.0094 |
| recency-a0.05-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 0.007 | 0.0042 | 0.0106 | 0.0048 | 0.0106 | -0.0011 | 0.0151 |
| recency-a0.05-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0143 | -0.000955 | 0.0305 | -0.000955 | 0.0305 | -0.0248 | 0.0534 |
| recency-a0.05-b00.2-B6-P0 | nll | -0.0022 | -0.0034 | -0.0011 | -0.0034 | -0.0011 | -0.0052 | 0.000722 |
| recency-a0.05-b00.2-B6-P0 | cos | 4.63e-05 | -9.93e-05 | 0.000131 | -9.93e-05 | 0.000123 | -0.000268 | 0.000361 |
| recency-a0.05-b00.2-B6-P0 | excess_nll | 0.00013 | 9.64e-06 | 0.00036 | 1.36e-05 | 0.00036 | -0.000364 | 0.000624 |
| recency-a0.05-b00.2-B6-P0 | eligible_probe_minus_noprobe | 57 | 21 | 76 | 21 | 75.3333 | -20.4876 | 134.4876 |
| recency-a0.05-b00.2-B6-P0 | belief_path_mean_diff | 0.0026 | -0.0035 | 0.0101 | -0.002 | 0.0101 | -0.0147 | 0.0198 |
| recency-a0.05-b00.2-B6-P0 | belief_path_mean_absdiff | 0.0209 | 0.0143 | 0.0289 | 0.016 | 0.0289 | 0.0025 | 0.0393 |
| recency-a0.05-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | 0.0014 | -0.0017 | 0.0034 | -0.0017 | 0.0031 | -0.0053 | 0.008 |
| recency-a0.05-b00.2-B6-P0 | se_b0_noprobe_minus_probe | 0.0012 | -0.0044 | 0.0042 | -0.0044 | 0.004 | -0.0108 | 0.0131 |
| recency-a0.05-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0101 | -0.0157 | -0.0041 | -0.0157 | -0.0041 | -0.0245 | 0.0043 |
| recency-a0.05-b00.8-B3-P0 | nll | -0.00053 | -0.0061 | 0.006 | -0.0046 | 0.006 | -0.0158 | 0.0147 |
| recency-a0.05-b00.8-B3-P0 | cos | -0.000628 | -0.0016 | 5.49e-05 | -0.0016 | -6.29e-05 | -0.0028 | 0.0016 |
| recency-a0.05-b00.8-B3-P0 | excess_nll | -0.0004 | -0.00099 | 2.07e-05 | -0.00099 | -6.35e-05 | -0.0017 | 0.000906 |
| recency-a0.05-b00.8-B3-P0 | eligible_probe_minus_noprobe | 31.6667 | 16 | 42 | 16 | 40.3333 | -2.6048 | 65.9382 |
| recency-a0.05-b00.8-B3-P0 | belief_path_mean_diff | 0.004 | -0.004 | 0.0195 | -0.004 | 0.0195 | -0.0293 | 0.0374 |
| recency-a0.05-b00.8-B3-P0 | belief_path_mean_absdiff | 0.0285 | 0.0259 | 0.0327 | 0.0262 | 0.0327 | 0.0194 | 0.0376 |
| recency-a0.05-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | -0.0015 | -0.0026 | -4.23e-05 | -0.0024 | -4.23e-05 | -0.0048 | 0.0018 |
| recency-a0.05-b00.8-B3-P0 | se_b0_noprobe_minus_probe | -0.0033 | -0.0094 | 0.0018 | -0.0094 | 0.000404 | -0.0173 | 0.0107 |
| recency-a0.05-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | -0.009 | -0.0428 | 0.023 | -0.0428 | 0.023 | -0.0908 | 0.0728 |
| recency-a0.05-b00.8-B6-P0 | nll | -0.0028 | -0.0048 | -0.0012 | -0.0048 | -0.0016 | -0.0074 | 0.0018 |
| recency-a0.05-b00.8-B6-P0 | cos | -9.62e-05 | -0.000286 | 1.04e-05 | -0.000286 | 2.66e-06 | -0.000506 | 0.000314 |
| recency-a0.05-b00.8-B6-P0 | excess_nll | 9.09e-05 | -1.2e-05 | 0.000247 | 4.56e-06 | 0.000247 | -0.000251 | 0.000432 |
| recency-a0.05-b00.8-B6-P0 | eligible_probe_minus_noprobe | 40.3333 | 18 | 63 | 18 | 63 | -15.5644 | 96.231 |
| recency-a0.05-b00.8-B6-P0 | belief_path_mean_diff | -0.000776 | -0.0035 | 0.000995 | -0.0035 | 0.000711 | -0.0067 | 0.0051 |
| recency-a0.05-b00.8-B6-P0 | belief_path_mean_absdiff | 0.0176 | 0.0045 | 0.029 | 0.0045 | 0.029 | -0.0131 | 0.0484 |
| recency-a0.05-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | 0.0013 | -0.000887 | 0.0041 | -0.000402 | 0.0041 | -0.0051 | 0.0076 |
| recency-a0.05-b00.8-B6-P0 | se_b0_noprobe_minus_probe | 0.0028 | -0.0022 | 0.0084 | -0.0022 | 0.0084 | -0.0103 | 0.016 |
| recency-a0.05-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0149 | -0.045 | 0.0035 | -0.045 | 0.0012 | -0.0802 | 0.0503 |
| recency-a0.3-b00.2-B3-P0 | nll | 0.000807 | -0.0077 | 0.0092 | -0.0077 | 0.0092 | -0.0202 | 0.0218 |
| recency-a0.3-b00.2-B3-P0 | cos | -0.000132 | -0.000343 | 3.91e-05 | -0.000343 | 3.91e-05 | -0.000614 | 0.000349 |
| recency-a0.3-b00.2-B3-P0 | excess_nll | -0.000147 | -0.000347 | 2.35e-05 | -0.000347 | 2.35e-05 | -0.000612 | 0.000318 |
| recency-a0.3-b00.2-B3-P0 | eligible_probe_minus_noprobe | 31 | -20 | 69 | -20 | 60.6667 | -83.0271 | 145.0271 |
| recency-a0.3-b00.2-B3-P0 | belief_path_mean_diff | 0.0067 | 4.65e-10 | 0.015 | 0.0017 | 0.015 | -0.0123 | 0.0256 |
| recency-a0.3-b00.2-B3-P0 | belief_path_mean_absdiff | 0.0331 | 0.015 | 0.0503 | 0.015 | 0.0503 | -0.0109 | 0.077 |
| recency-a0.3-b00.2-B3-P0 | se_alpha_noprobe_minus_probe | 0.0023 | 0.000735 | 0.0038 | 0.000735 | 0.0038 | -0.0015 | 0.006 |
| recency-a0.3-b00.2-B3-P0 | se_b0_noprobe_minus_probe | 0.000215 | -0.0017 | 0.0039 | -0.0017 | 0.0039 | -0.0077 | 0.0082 |
| recency-a0.3-b00.2-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0031 | -0.0132 | 0.0135 | -0.0132 | 0.012 | -0.0324 | 0.0386 |
| recency-a0.3-b00.2-B6-P0 | nll | 0.0017 | 5.03e-05 | 0.0038 | 0.000465 | 0.0038 | -0.0031 | 0.0065 |
| recency-a0.3-b00.2-B6-P0 | cos | 2.42e-05 | -0.000119 | 0.000114 | -0.000119 | 0.000102 | -0.000288 | 0.000336 |
| recency-a0.3-b00.2-B6-P0 | excess_nll | -0.00018 | -0.000258 | -0.000103 | -0.000258 | -0.000103 | -0.000372 | 1.23e-05 |
| recency-a0.3-b00.2-B6-P0 | eligible_probe_minus_noprobe | 52.6667 | 27 | 70 | 27 | 67 | -3.6709 | 109.0042 |
| recency-a0.3-b00.2-B6-P0 | belief_path_mean_diff | 0.0067 | 3.36e-08 | 0.01 | 3.36e-08 | 0.01 | -0.0077 | 0.021 |
| recency-a0.3-b00.2-B6-P0 | belief_path_mean_absdiff | 0.0337 | 0.01 | 0.0465 | 0.01 | 0.0459 | -0.0173 | 0.0847 |
| recency-a0.3-b00.2-B6-P0 | se_alpha_noprobe_minus_probe | -0.0013 | -0.0017 | -0.000738 | -0.0016 | -0.000738 | -0.0026 | -5.07e-05 |
| recency-a0.3-b00.2-B6-P0 | se_b0_noprobe_minus_probe | -0.0044 | -0.0121 | 0.0052 | -0.0102 | 0.0052 | -0.0262 | 0.0174 |
| recency-a0.3-b00.2-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0503 | -0.1116 | 0.0067 | -0.1116 | 0.0067 | -0.1976 | 0.097 |
| recency-a0.3-b00.8-B3-P0 | nll | 0.000795 | -0.0078 | 0.0092 | -0.0078 | 0.0092 | -0.0203 | 0.0219 |
| recency-a0.3-b00.8-B3-P0 | cos | -0.000154 | -0.000379 | 1.39e-05 | -0.000379 | -2.34e-05 | -0.000658 | 0.000349 |
| recency-a0.3-b00.8-B3-P0 | excess_nll | -0.000159 | -0.000374 | 1.92e-05 | -0.000374 | 1.92e-05 | -0.000654 | 0.000335 |
| recency-a0.3-b00.8-B3-P0 | eligible_probe_minus_noprobe | 31 | -20 | 69 | -20 | 60.6667 | -83.0271 | 145.0271 |
| recency-a0.3-b00.8-B3-P0 | belief_path_mean_diff | 0.0067 | 4.65e-10 | 0.015 | 0.0017 | 0.015 | -0.0123 | 0.0256 |
| recency-a0.3-b00.8-B3-P0 | belief_path_mean_absdiff | 0.0331 | 0.015 | 0.0503 | 0.015 | 0.0503 | -0.0109 | 0.077 |
| recency-a0.3-b00.8-B3-P0 | se_alpha_noprobe_minus_probe | 0.0022 | 0.000704 | 0.0033 | 0.000704 | 0.0031 | -0.0012 | 0.0056 |
| recency-a0.3-b00.8-B3-P0 | se_b0_noprobe_minus_probe | 0.000656 | -0.000739 | 0.0025 | -0.000416 | 0.0025 | -0.0034 | 0.0048 |
| recency-a0.3-b00.8-B3-P0 | theta_se_deg_noprobe_minus_probe | 0.0094 | 0.0058 | 0.0138 | 0.0067 | 0.0138 | -0.000807 | 0.0195 |
| recency-a0.3-b00.8-B6-P0 | nll | 0.0017 | -0.000105 | 0.0039 | -0.000105 | 0.0039 | -0.0033 | 0.0068 |
| recency-a0.3-b00.8-B6-P0 | cos | 8.8e-06 | -6.35e-05 | 0.000105 | -4.72e-05 | 0.000105 | -0.000206 | 0.000223 |
| recency-a0.3-b00.8-B6-P0 | excess_nll | -0.000217 | -0.000298 | -8e-05 | -0.000289 | -8e-05 | -0.000512 | 7.9e-05 |
| recency-a0.3-b00.8-B6-P0 | eligible_probe_minus_noprobe | 55.6667 | 36 | 70 | 36 | 67 | 11.9054 | 99.4279 |
| recency-a0.3-b00.8-B6-P0 | belief_path_mean_diff | 0.0067 | 3.36e-08 | 0.01 | 3.36e-08 | 0.01 | -0.0077 | 0.021 |
| recency-a0.3-b00.8-B6-P0 | belief_path_mean_absdiff | 0.0337 | 0.01 | 0.0465 | 0.01 | 0.0459 | -0.0173 | 0.0847 |
| recency-a0.3-b00.8-B6-P0 | se_alpha_noprobe_minus_probe | -0.0013 | -0.0024 | -7.28e-05 | -0.0021 | -7.28e-05 | -0.0043 | 0.0016 |
| recency-a0.3-b00.8-B6-P0 | se_b0_noprobe_minus_probe | -0.0059 | -0.011 | 0.0036 | -0.0107 | 0.0036 | -0.0262 | 0.0145 |
| recency-a0.3-b00.8-B6-P0 | theta_se_deg_noprobe_minus_probe | -0.0607 | -0.1165 | 0.0142 | -0.1043 | 0.0142 | -0.2282 | 0.1068 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell_noprobe | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B3-P0 | nll | 0.000249 | 1.1468 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0-b00.2-B3-P0 | cos | -0.000222 | -1.0152 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | -0.4935 | -1.1268 | -0.7549 | 0.0121 | -0.7492 | 0.0121 | -1.5816 | 0.5945 | 0.95 | 1 |
| recency-a0-b00.2-B3-P0 | rel_nll_improvement_pct | 0.0676 | 1.1462 | 0.0051 | 0.1223 | 0.0051 | 0.1223 | -0.079 | 0.2143 | 0.95 | 3 |
| recency-a0-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | -0.000124 | -1.1097 | -0.000193 | 4.86e-06 | -0.00019 | 4.86e-06 | -0.0004 | 0.000153 | 0.95 | 1 |
| recency-a0-b00.2-B6-P0 | nll | 8.01e-05 | 0.5994 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-B6-P0 | cos | -0.000205 | -0.6028 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | -0.2924 | -0.8168 | -0.6633 | 0.051 | -0.6633 | 0.051 | -1.1815 | 0.5968 | 0.95 | 1 |
| recency-a0-b00.2-B6-P0 | rel_nll_improvement_pct | 0.0217 | 0.5946 | -0.0064 | 0.0631 | -0.0014 | 0.0631 | -0.0691 | 0.1125 | 0.95 | 2 |
| recency-a0-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | -7.17e-05 | -0.3197 | -0.000328 | 9.04e-05 | -0.000328 | 6.77e-05 | -0.000629 | 0.000486 | 0.95 | 2 |
| recency-a0-b00.8-B3-P0 | nll | 7.35e-05 | 0.4304 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-B3-P0 | cos | -0.000113 | -0.4895 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.2911 | -0.522 | -0.9342 | 0.0607 | -0.9342 | 0.0405 | -1.6766 | 1.0944 | 0.95 | 2 |
| recency-a0-b00.8-B3-P0 | rel_nll_improvement_pct | 0.0242 | 0.3712 | -0.046 | 0.083 | -0.046 | 0.083 | -0.1379 | 0.1864 | 0.95 | 2 |
| recency-a0-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | -9.3e-05 | -0.3898 | -0.000368 | 6.36e-05 | -0.000368 | 5.08e-05 | -0.000686 | 0.0005 | 0.95 | 2 |
| recency-a0-b00.8-B6-P0 | nll | 9.36e-05 | 0.5829 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-B6-P0 | cos | -6.29e-05 | -0.2768 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | -0.2557 | -0.3752 | -1.0316 | 0.2447 | -1.0316 | 0.1698 | -1.9481 | 1.4368 | 0.95 | 2 |
| recency-a0-b00.8-B6-P0 | rel_nll_improvement_pct | 0.0337 | 0.5984 | -0.011 | 0.097 | -0.0023 | 0.097 | -0.1062 | 0.1737 | 0.95 | 2 |
| recency-a0-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | -8.38e-05 | -0.5188 | -0.00026 | 5.75e-05 | -0.00026 | 2.2e-05 | -0.000485 | 0.000318 | 0.95 | 1 |
| recency-a0.05-b00.2-B3-P0 | nll | 0.002 | 0.2386 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.05-b00.2-B3-P0 | cos | 2.38e-05 | 0.0575 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.05-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | -0.0011 | -0.0018 | -0.6813 | 0.3502 | -0.6813 | 0.3427 | -1.4647 | 1.4625 | 0.95 | 2 |
| recency-a0.05-b00.2-B3-P0 | rel_nll_improvement_pct | 0.7315 | 0.2552 | -1.908 | 3.7812 | -1.908 | 3.7812 | -6.3898 | 7.8527 | 0.95 | 2 |
| recency-a0.05-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | -4.61e-06 | -0.0319 | -0.000169 | 0.000101 | -0.000169 | 8.56e-05 | -0.000364 | 0.000355 | 0.95 | 2 |
| recency-a0.05-b00.2-B6-P0 | nll | -0.0022 | -1.8752 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0.05-b00.2-B6-P0 | cos | 4.63e-05 | 0.3653 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.05-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | 0.008 | 0.0172 | -0.5226 | 0.3141 | -0.5226 | 0.2868 | -1.1379 | 1.1538 | 0.95 | 2 |
| recency-a0.05-b00.2-B6-P0 | rel_nll_improvement_pct | -0.7621 | -1.9451 | -1.1173 | -0.3419 | -1.0206 | -0.3419 | -1.7353 | 0.2112 | 0.95 | 0 |
| recency-a0.05-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | 0.00013 | 0.6553 | 9.64e-06 | 0.00036 | 1.36e-05 | 0.00036 | -0.000364 | 0.000624 | 0.95 | 3 |
| recency-a0.05-b00.8-B3-P0 | nll | -0.00053 | -0.0863 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.8-B3-P0 | cos | -0.000628 | -0.7022 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.7525 | -1.0395 | -1.3213 | 0.0624 | -1.2138 | 0.0624 | -2.5509 | 1.0459 | 0.95 | 1 |
| recency-a0.05-b00.8-B3-P0 | rel_nll_improvement_pct | -0.0666 | -0.031 | -1.9763 | 2.257 | -1.9763 | 1.3445 | -5.3996 | 5.2663 | 0.95 | 1 |
| recency-a0.05-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | -0.0004 | -0.7614 | -0.00099 | 2.07e-05 | -0.00099 | -6.35e-05 | -0.0017 | 0.000906 | 0.95 | 1 |
| recency-a0.05-b00.8-B6-P0 | nll | -0.0028 | -1.4956 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0.05-b00.8-B6-P0 | cos | -9.62e-05 | -0.5832 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.05-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | -0.2885 | -0.5726 | -0.8696 | 0.0251 | -0.8696 | 0.0097 | -1.5399 | 0.963 | 0.95 | 1 |
| recency-a0.05-b00.8-B6-P0 | rel_nll_improvement_pct | -0.9583 | -1.6116 | -1.5717 | -0.3844 | -1.5717 | -0.3844 | -2.4354 | 0.5189 | 0.95 | 0 |
| recency-a0.05-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | 9.09e-05 | 0.6614 | -1.2e-05 | 0.000247 | 4.56e-06 | 0.000247 | -0.000251 | 0.000432 | 0.95 | 2 |
| recency-a0.3-b00.2-B3-P0 | nll | 0.000807 | 0.0954 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.2-B3-P0 | cos | -0.000132 | -0.6834 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.3-b00.2-B3-P0 | angle_noprobe_minus_probe_deg | -0.2099 | -0.5283 | -0.5937 | 0.1997 | -0.5937 | 0.1997 | -1.197 | 0.7772 | 0.95 | 1 |
| recency-a0.3-b00.2-B3-P0 | rel_nll_improvement_pct | 0.286 | 0.0952 | -2.7178 | 3.2931 | -2.7178 | 3.2931 | -7.1798 | 7.7519 | 0.95 | 2 |
| recency-a0.3-b00.2-B3-P0 | excess_nll_noprobe_minus_probe | -0.000147 | -0.784 | -0.000347 | 2.35e-05 | -0.000347 | 2.35e-05 | -0.000612 | 0.000318 | 0.95 | 1 |
| recency-a0.3-b00.2-B6-P0 | nll | 0.0017 | 0.8947 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0.3-b00.2-B6-P0 | cos | 2.42e-05 | 0.1928 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.2-B6-P0 | angle_noprobe_minus_probe_deg | 0.1841 | 0.4713 | -0.2554 | 0.4913 | -0.2554 | 0.433 | -0.7861 | 1.1542 | 0.95 | 2 |
| recency-a0.3-b00.2-B6-P0 | rel_nll_improvement_pct | 0.6458 | 0.8469 | 0.0173 | 1.494 | 0.1535 | 1.494 | -1.2484 | 2.5399 | 0.95 | 3 |
| recency-a0.3-b00.2-B6-P0 | excess_nll_noprobe_minus_probe | -0.00018 | -2.3248 | -0.000258 | -0.000103 | -0.000258 | -0.000103 | -0.000372 | 1.23e-05 | 0.95 | 0 |
| recency-a0.3-b00.8-B3-P0 | nll | 0.000795 | 0.0937 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.8-B3-P0 | cos | -0.000154 | -0.7622 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.3-b00.8-B3-P0 | angle_noprobe_minus_probe_deg | -0.2556 | -0.7838 | -0.5871 | 0.0649 | -0.5871 | 0.0649 | -1.0659 | 0.5546 | 0.95 | 1 |
| recency-a0.3-b00.8-B3-P0 | rel_nll_improvement_pct | 0.2952 | 0.0974 | -2.7397 | 3.3247 | -2.7397 | 3.3247 | -7.2373 | 7.8277 | 0.95 | 2 |
| recency-a0.3-b00.8-B3-P0 | excess_nll_noprobe_minus_probe | -0.000159 | -0.8011 | -0.000374 | 1.92e-05 | -0.000374 | 1.92e-05 | -0.000654 | 0.000335 | 0.95 | 1 |
| recency-a0.3-b00.8-B6-P0 | nll | 0.0017 | 0.862 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0.3-b00.8-B6-P0 | cos | 8.8e-06 | 0.1018 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0.3-b00.8-B6-P0 | angle_noprobe_minus_probe_deg | 0.0607 | 0.2165 | -0.1484 | 0.3793 | -0.1152 | 0.3793 | -0.6358 | 0.7572 | 0.95 | 1 |
| recency-a0.3-b00.8-B6-P0 | rel_nll_improvement_pct | 0.6511 | 0.8205 | -0.0362 | 1.5196 | 0.1325 | 1.5196 | -1.3202 | 2.6225 | 0.95 | 2 |
| recency-a0.3-b00.8-B6-P0 | excess_nll_noprobe_minus_probe | -0.000217 | -1.8202 | -0.000298 | -8e-05 | -0.000289 | -8e-05 | -0.000512 | 7.9e-05 | 0.95 | 0 |


## [confirmatory] H3 equivalence (IUT over both b0 cells)

_PILOT SMOKE (pilot seeds; not evidence)_

Cells ['recency-a0-b00.2-Binf-P0', 'recency-a0-b00.8-Binf-P0']. Rule: every 90% percentile interval strictly inside the margins, in every cell (IUT). Result: **PASS** (percentile); BCa yes, t yes; fragile no.


**intervals**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | within_margin |
|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-Binf-P0/nll | -7.59e-05 | -0.000152 | -5.68e-11 | -0.000228 | -5.68e-11 | -0.000298 | 0.000146 | yes |
| recency-a0-b00.2-Binf-P0/cos | -6.33e-06 | -1.27e-05 | -4.17e-11 | -1.9e-05 | -4.17e-11 | -2.48e-05 | 1.22e-05 | yes |
| recency-a0-b00.8-Binf-P0/nll | 4.51e-05 | -4.4e-08 | 9.03e-05 | -4.4e-08 | 0.000135 | -8.68e-05 | 0.000177 | yes |
| recency-a0-b00.8-Binf-P0/cos | -4.94e-06 | -9.88e-06 | -5.06e-09 | -1.48e-05 | -5.06e-09 | -1.93e-05 | 9.46e-06 | yes |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-Binf-P0 | nll | -7.59e-05 | -0.5774 |  |  |  |  |  |  | 0.9 | 1 |
| recency-a0-b00.2-Binf-P0 | cos | -6.33e-06 | -0.5774 |  |  |  |  |  |  | 0.9 | 1 |
| recency-a0-b00.2-Binf-P0 | angle_A_minus_C_deg | -0.0454 | -0.5774 | -0.0908 | -7.18e-08 | -0.1362 | -7.18e-08 | -0.178 | 0.0872 | 0.9 | 1 |
| recency-a0-b00.2-Binf-P0 | rel_nll_improvement_pct | -0.0207 | -0.5774 | -0.0414 | -1.63e-08 | -0.0621 | -1.63e-08 | -0.0812 | 0.0398 | 0.9 | 1 |
| recency-a0-b00.2-Binf-P0 | excess_nll_A_minus_C | -4.64e-05 | -0.5774 | -9.28e-05 | -9.4e-11 | -0.000139 | -9.4e-11 | -0.000182 | 8.91e-05 | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | nll | 4.51e-05 | 0.5769 |  |  |  |  |  |  | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | cos | -4.94e-06 | -0.5783 |  |  |  |  |  |  | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | angle_A_minus_C_deg | -0.0754 | -0.5775 | -0.1507 | -9.44e-06 | -0.2261 | -9.44e-06 | -0.2954 | 0.1447 | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | rel_nll_improvement_pct | 0.019 | 0.577 | -1.55e-05 | 0.038 | -1.55e-05 | 0.0569 | -0.0365 | 0.0744 | 0.9 | 1 |
| recency-a0-b00.8-Binf-P0 | excess_nll_A_minus_C | -1.01e-05 | -0.5779 | -2.02e-05 | -5.77e-09 | -3.03e-05 | -5.77e-09 | -3.96e-05 | 1.94e-05 | 0.9 | 1 |


## [exploratory] H3 margin calibration: same TOST on drifting cells (labelled, exploratory)

_PILOT SMOKE (pilot seeds; not evidence)_


**intervals**

| endpoint | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | within_margin | cell_pass |
|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0/nll | 0.0063 | 0.0042 | 0.0085 | 0.0021 | 0.0085 | 0.000213 | 0.0125 | yes | yes |
| betabern-s2-m00.5-Binf-P0/cos | 0.00093 | 0.000543 | 0.0013 | 0.000543 | 0.0017 | -0.000137 | 0.002 | yes | yes |
| betabern-s20-m00.5-Binf-P0/nll | 0.0061 | 0.0034 | 0.0089 | 0.0034 | 0.0103 | -0.000828 | 0.013 | yes | yes |
| betabern-s20-m00.5-Binf-P0/cos | 0.000585 | 0.000508 | 0.000663 | 0.000445 | 0.000663 | 0.000377 | 0.000793 | yes | yes |
| recency-a0.05-b00.2-Binf-P0/nll | 0.0203 | 0.01 | 0.0305 | 0.01 | 0.0364 | -0.0058 | 0.0463 | no | no |
| recency-a0.05-b00.2-Binf-P0/cos | 0.0021 | 0.0017 | 0.0025 | 0.0017 | 0.0027 | 0.0012 | 0.003 | yes | no |
| recency-a0.05-b00.8-Binf-P0/nll | 0.0149 | 0.0077 | 0.022 | 0.0077 | 0.027 | -0.0037 | 0.0335 | no | no |
| recency-a0.05-b00.8-Binf-P0/cos | 0.0011 | 0.000993 | 0.0013 | 0.000993 | 0.0014 | 0.000754 | 0.0015 | yes | no |
| recency-a0.3-b00.2-Binf-P0/nll | 0.0246 | 0.0114 | 0.0378 | 0.0114 | 0.0465 | -0.0093 | 0.0585 | no | no |
| recency-a0.3-b00.2-Binf-P0/cos | 0.0017 | 0.000939 | 0.0024 | 0.000939 | 0.003 | -0.000265 | 0.0036 | yes | no |
| recency-a0.3-b00.8-Binf-P0/nll | 0.0242 | 0.0112 | 0.0372 | 0.0112 | 0.0458 | -0.0091 | 0.0575 | no | no |
| recency-a0.3-b00.8-Binf-P0/cos | 0.0015 | 0.000846 | 0.0021 | 0.000846 | 0.0025 | -0.00012 | 0.0031 | yes | no |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | nll | 0.0063 | 1.7445 |  |  |  |  |  |  | 0.9 | 3 |
| betabern-s2-m00.5-Binf-P0 | cos | 0.00093 | 1.4691 |  |  |  |  |  |  | 0.9 | 3 |
| betabern-s2-m00.5-Binf-P0 | angle_A_minus_C_deg | 1.4509 | 3.2766 | 1.1634 | 1.7384 | 1.1634 | 1.7384 | 0.7044 | 2.1974 | 0.9 | 3 |
| betabern-s2-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.9073 | 1.9626 | 1.3453 | 2.4692 | 0.7851 | 2.4692 | 0.2689 | 3.5456 | 0.9 | 3 |
| betabern-s2-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0048 | 1.563 | 0.0028 | 0.0069 | 0.0028 | 0.0069 | -0.000379 | 0.01 | 0.9 | 3 |
| betabern-s20-m00.5-Binf-P0 | nll | 0.0061 | 1.4845 |  |  |  |  |  |  | 0.9 | 3 |
| betabern-s20-m00.5-Binf-P0 | cos | 0.000585 | 4.7431 |  |  |  |  |  |  | 0.9 | 3 |
| betabern-s20-m00.5-Binf-P0 | angle_A_minus_C_deg | 1.2851 | 4.4817 | 1.094 | 1.4763 | 1.094 | 1.4763 | 0.8017 | 1.7686 | 0.9 | 3 |
| betabern-s20-m00.5-Binf-P0 | rel_nll_improvement_pct | 1.8115 | 1.6804 | 1.0932 | 2.5299 | 1.0932 | 2.5299 | -0.0058 | 3.6289 | 0.9 | 3 |
| betabern-s20-m00.5-Binf-P0 | excess_nll_A_minus_C | 0.0044 | 1.3419 | 0.0022 | 0.0066 | 0.0022 | 0.0066 | -0.0011 | 0.0099 | 0.9 | 3 |
| recency-a0.05-b00.2-Binf-P0 | nll | 0.0203 | 1.3126 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.05-b00.2-Binf-P0 | cos | 0.0021 | 3.7503 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.05-b00.2-Binf-P0 | angle_A_minus_C_deg | 2.6532 | 5.1547 | 2.3127 | 2.9937 | 2.1057 | 2.9937 | 1.7855 | 3.5209 | 0.9 | 3 |
| recency-a0.05-b00.2-Binf-P0 | rel_nll_improvement_pct | 6.1425 | 1.4431 | 3.3126 | 8.9723 | 3.3126 | 10.5689 | -1.0332 | 13.3181 | 0.9 | 3 |
| recency-a0.05-b00.2-Binf-P0 | excess_nll_A_minus_C | 0.0199 | 1.5266 | 0.0113 | 0.0285 | 0.006 | 0.0285 | -0.0021 | 0.0418 | 0.9 | 3 |
| recency-a0.05-b00.8-Binf-P0 | nll | 0.0149 | 1.3466 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.05-b00.8-Binf-P0 | cos | 0.0011 | 4.9021 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.05-b00.8-Binf-P0 | angle_A_minus_C_deg | 1.7896 | 3.0407 | 1.4241 | 2.1552 | 1.4241 | 2.4614 | 0.7974 | 2.7819 | 0.9 | 3 |
| recency-a0.05-b00.8-Binf-P0 | rel_nll_improvement_pct | 4.7135 | 1.5162 | 2.7043 | 6.7227 | 2.7043 | 8.1673 | -0.5273 | 9.9543 | 0.9 | 3 |
| recency-a0.05-b00.8-Binf-P0 | excess_nll_A_minus_C | 0.0131 | 1.3809 | 0.0068 | 0.0194 | 0.003 | 0.0194 | -0.0029 | 0.0291 | 0.9 | 3 |
| recency-a0.3-b00.2-Binf-P0 | nll | 0.0246 | 1.2231 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.3-b00.2-Binf-P0 | cos | 0.0017 | 1.4567 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.3-b00.2-Binf-P0 | angle_A_minus_C_deg | 2.1838 | 2.2531 | 1.6094 | 2.7582 | 1.6094 | 2.7582 | 0.5498 | 3.8178 | 0.9 | 3 |
| recency-a0.3-b00.2-Binf-P0 | rel_nll_improvement_pct | 7.6344 | 1.3473 | 3.9202 | 11.3485 | 3.9202 | 13.8023 | -1.9181 | 17.1868 | 0.9 | 3 |
| recency-a0.3-b00.2-Binf-P0 | excess_nll_A_minus_C | 0.0228 | 1.4632 | 0.0124 | 0.0332 | 0.0124 | 0.0332 | -0.0035 | 0.0491 | 0.9 | 3 |
| recency-a0.3-b00.8-Binf-P0 | nll | 0.0242 | 1.2237 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.3-b00.8-Binf-P0 | cos | 0.0015 | 1.559 |  |  |  |  |  |  | 0.9 | 3 |
| recency-a0.3-b00.8-Binf-P0 | angle_A_minus_C_deg | 2 | 2.6075 | 1.5201 | 2.4798 | 1.5201 | 2.4798 | 0.7069 | 3.2931 | 0.9 | 3 |
| recency-a0.3-b00.8-Binf-P0 | rel_nll_improvement_pct | 7.5274 | 1.3469 | 3.8667 | 11.1882 | 3.8667 | 13.6184 | -1.894 | 16.9489 | 0.9 | 3 |
| recency-a0.3-b00.8-Binf-P0 | excess_nll_A_minus_C | 0.0223 | 1.4739 | 0.0122 | 0.0324 | 0.0122 | 0.0324 | -0.0032 | 0.0478 | 0.9 | 3 |


## [core-post-plan] beta/c mismatch grid (descriptive)

_PILOT SMOKE (pilot seeds; not evidence)_

Descriptive (TA addition). Data generated at beta*=10, c*=0.5; only the ASSUMED values vary. logit offset = beta* x (c_assumed - c*). 'C collapsed to A' = alpha_hat <= 1e-8. n_belief_at_bound counts b, b0 or alpha on the [0, 1] box.

Matched-cell determinism: 36 (1,1) rows compared with main, 0 differing, 0 without a main row.


**grid**

| cell | fit_group | estimator | beta_ratio | c_ratio | beta_assumed | c_assumed | logit_offset_beta_true_x_dc | n | cos_mean | cos_min | angle_mean | angle_max | nll_mean | excess_nll_mean | n_converged | n_cos_negative | n_belief_at_bound | n_belief_at_bound_b_or_b0 | n_alpha_at_bound | n_alpha_at_zero | n_alpha_at_one | n_C_collapsed_to_A | C_A_angle_max_deg | n_C_A_within_0.1deg | b_hat_mean | b0_hat_mean | alpha_hat_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9311 | 0.9253 | 21.3763 | 22.2925 | 0.5448 | 0.228 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9921 | 0.9889 | 7.0715 | 8.5497 | 0.3296 | 0.0202 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1657 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9311 | 0.9253 | 21.3763 | 22.2925 | 0.5448 | 0.228 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 3.25e-05 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.5185 | 0.4568 | 58.7196 | 62.8222 | 0.6198 | 0.3064 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9717 | 0.9643 | 13.6115 | 15.3615 | 0.3645 | 0.0521 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7535 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9921 | 0.9884 | 7.0433 | 8.735 | 0.3294 | 0.0201 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1299 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9753 | 0.9657 | 12.6606 | 15.0466 | 0.3607 | 0.0491 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.5875 | 0 |  | 0.7303 | 0.0898 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9721 | 0.9628 | 13.4635 | 15.6698 | 0.3696 | 0.0565 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9496 | 0.9477 | 18.2747 | 18.6171 | 0.3763 | 0.0715 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 0 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9914 | 0.9858 | 7.2849 | 9.6537 | 0.3295 | 0.0205 | 3 | 0 | 1 | 1 |  |  |  |  |  |  | 0.0684 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9496 | 0.9477 | 18.2747 | 18.6171 | 0.3763 | 0.0715 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 9.56e-07 | 3 |  | 0 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.8906 | 0.8807 | 27.0427 | 28.2725 | 0.43 | 0.1249 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.88 | 0.8554 | 28.1789 | 31.1994 | 0.4645 | 0.1489 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.9994 | 0.9991 | 1.9234 | 2.459 | 0.315 | 0.0032 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5658 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.88 | 0.8554 | 28.1786 | 31.1994 | 0.4645 | 0.1489 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 0.000906 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.6365 | 0.4645 | 49.9231 | 62.3243 | 0.5984 | 0.2847 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9988 | 0.9978 | 2.6861 | 3.7732 | 0.3188 | 0.0062 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5303 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9999 | 0.9998 | 0.9486 | 1.0709 | 0.3149 | 0.0034 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5215 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9995 | 1.2352 | 1.8331 | 0.3125 | 0.0014 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.1579 | 0 |  | 0.4511 | 0.0125 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9995 | 1.342 | 1.8763 | 0.3111 | 0.00027 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 3 | -0.4301 | -0.5661 | 115.9257 | 124.4793 | 0.5585 | 0.2539 | 3 | 3 | 1 | 1 |  |  |  |  |  |  | 0.4905 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 3 | 0.9991 | 0.9981 | 2.2368 | 3.549 | 0.3174 | 0.0064 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4243 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 3 | -0.4301 | -0.5661 | 115.9257 | 124.4793 | 0.5585 | 0.2539 | 3 | 3 | 3 | 1 | 3 | 3 | 0 | 3 | 1.3e-06 | 3 |  | 0.4905 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 3 | -0.5078 | -0.5149 | 120.5173 | 120.9903 | 0.5613 | 0.2517 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8411 | 0.835 | 32.7435 | 33.3824 | 0.4138 | 0.1011 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.9908 | 0.9879 | 7.7277 | 8.9122 | 0.3476 | 0.0317 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7449 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8411 | 0.835 | 32.7435 | 33.3825 | 0.4138 | 0.1011 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 3.67e-05 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.6175 | 0.5388 | 51.5409 | 57.3957 | 0.6479 | 0.3349 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9669 | 0.9615 | 14.7267 | 15.9524 | 0.4066 | 0.0912 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4383 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9863 | 0.983 | 9.4551 | 10.5862 | 0.3516 | 0.0359 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.6912 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9641 | 0.9563 | 15.3346 | 16.9985 | 0.3925 | 0.078 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.3806 | 0 |  | 0.3956 | 0.0032 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9784 | 0.9747 | 11.8719 | 12.9225 | 0.3888 | 0.0803 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 3 | -0.508 | -0.6263 | 120.9615 | 128.7741 | 0.9156 | 0.6122 | 3 | 3 | 1 | 1 |  |  |  |  |  |  | 0.4648 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 3 | 0.9687 | 0.9644 | 14.288 | 15.337 | 0.3768 | 0.062 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5416 |  |  |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 3 | -0.508 | -0.6263 | 120.9615 | 128.7741 | 0.9156 | 0.6122 | 3 | 3 | 3 | 1 | 3 | 3 | 0 | 3 | 6.53e-07 | 3 |  | 0.4648 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 3 | -0.5498 | -0.5588 | 123.3526 | 123.9724 | 0.9554 | 0.6423 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9309 | 0.9288 | 21.4136 | 21.7588 | 0.5451 | 0.2286 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9928 | 0.9889 | 6.745 | 8.5365 | 0.3281 | 0.02 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1961 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9309 | 0.9288 | 21.4136 | 21.7588 | 0.5451 | 0.2286 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 3.98e-06 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.5949 | 0.4721 | 52.994 | 61.8285 | 0.6178 | 0.3048 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9704 | 0.9616 | 13.8856 | 15.9322 | 0.363 | 0.0514 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7785 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9927 | 0.9886 | 6.7877 | 8.6523 | 0.3277 | 0.0198 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1597 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9735 | 0.9634 | 13.1023 | 15.5464 | 0.3616 | 0.0502 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.164 | 0 |  | 0.7282 | 0.0906 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9708 | 0.9602 | 13.7745 | 16.2155 | 0.3697 | 0.0571 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9584 | 0.9551 | 16.5733 | 17.2319 | 0.3705 | 0.0678 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 0 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9918 | 0.9854 | 7.0663 | 9.8109 | 0.3275 | 0.0201 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.0802 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9585 | 0.9551 | 16.5505 | 17.2319 | 0.3705 | 0.0678 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 0.0685 | 3 |  | 0 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.8988 | 0.8959 | 25.9964 | 26.3785 | 0.427 | 0.123 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.9011 | 0.8862 | 25.6659 | 27.6023 | 0.4662 | 0.1499 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.9986 | 0.9966 | 2.4344 | 4.7073 | 0.3129 | 0.0028 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5869 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.9011 | 0.8862 | 25.6659 | 27.6023 | 0.4662 | 0.1499 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 4.77e-07 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.6525 | 0.4861 | 48.7033 | 60.9159 | 0.5974 | 0.2836 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9985 | 0.9966 | 2.7415 | 4.718 | 0.3152 | 0.0048 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5454 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9995 | 1.2136 | 1.7915 | 0.3125 | 0.0027 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5421 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9996 | 0.9989 | 1.3252 | 2.7064 | 0.311 | 0.0018 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.051 | 0 |  | 0.4628 | 0.0132 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9991 | 1.2438 | 2.3739 | 0.3096 | 0.000272 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 3 | -0.3216 | -0.5618 | 109.1424 | 124.1834 | 0.5047 | 0.199 | 3 | 3 | 2 | 2 |  |  |  |  |  |  | 0.7082 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 3 | 0.9989 | 0.9971 | 2.3208 | 4.3354 | 0.3145 | 0.0054 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4447 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 3 | -0.3216 | -0.5618 | 109.1424 | 124.1834 | 0.5047 | 0.199 | 3 | 3 | 3 | 2 | 3 | 3 | 0 | 3 | 4.66e-06 | 3 |  | 0.7082 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 3 | -0.4989 | -0.5008 | 119.9294 | 120.0544 | 0.5564 | 0.2483 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8404 | 0.8332 | 32.8076 | 33.5736 | 0.4096 | 0.0985 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.9922 | 0.9907 | 7.1437 | 7.8324 | 0.3439 | 0.0296 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7599 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8404 | 0.8332 | 32.8076 | 33.5736 | 0.4096 | 0.0985 | 3 | 0 | 3 | 3 | 3 | 3 | 0 | 3 | 7.55e-06 | 3 |  | 1 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.6926 | 0.5645 | 45.7542 | 55.6307 | 0.6431 | 0.328 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9647 | 0.9619 | 15.256 | 15.8728 | 0.3988 | 0.0858 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4525 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9879 | 0.9851 | 8.8829 | 9.9111 | 0.3474 | 0.0332 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.7077 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9614 | 0.9576 | 15.9388 | 16.7489 | 0.3882 | 0.0761 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.1232 | 0 |  | 0.403 | 0.0036 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9793 | 0.9755 | 11.6432 | 12.7166 | 0.3865 | 0.0799 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 3 | -0.4151 | -0.6247 | 114.9359 | 128.6636 | 0.802 | 0.4975 | 3 | 3 | 2 | 2 |  |  |  |  |  |  | 0.6963 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 3 | 0.9688 | 0.9628 | 14.2441 | 15.674 | 0.3716 | 0.0584 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5598 |  |  |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 3 | -0.4151 | -0.6247 | 114.9359 | 128.6636 | 0.802 | 0.4975 | 3 | 3 | 3 | 2 | 3 | 3 | 0 | 3 | 7.92e-07 | 3 |  | 0.6963 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 3 | -0.5387 | -0.54 | 122.5925 | 122.6847 | 0.9446 | 0.6341 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | A | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9494 | 0.9301 | 18.1447 | 21.5422 | 0.5523 | 0.1829 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 1 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | B | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9766 | 0.9744 | 12.4184 | 12.9865 | 0.3905 | 0.0253 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | C | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.9489 | 0.9286 | 18.2239 | 21.7798 | 0.553 | 0.1832 | 3 | 0 | 2 | 2 | 2 | 2 | 0 | 2 | 0.4575 | 2 |  | 0.8926 | 0.0562 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | D | 0.5 | 0.5 | 5 | 0.25 | -2.5 | 3 | 0.0296 | 0.0137 | 88.3029 | 89.2158 | 0.6532 | 0.287 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | A | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9674 | 0.9635 | 14.6483 | 15.5276 | 0.4121 | 0.0454 | 2 | 0 | 0 | 0 |  |  |  |  |  |  | 0.327 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | B | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9766 | 0.9745 | 12.4251 | 12.9646 | 0.3906 | 0.0255 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | C | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9688 | 0.9639 | 14.3223 | 15.4498 | 0.4153 | 0.0482 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.1697 | 1 |  | 0.1557 | 0.0048 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | D | 0.5 | 1 | 5 | 0.5 | 0 | 3 | 0.9687 | 0.9642 | 14.3353 | 15.3789 | 0.4116 | 0.0451 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | A | 0.5 | 2 | 5 | 1 | 5 | 3 | -0.6481 | -0.6592 | 130.4047 | 131.2412 | 0.5173 | 0.1481 | 3 | 3 | 0 | 0 |  |  |  |  |  |  | 0.6902 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | B | 0.5 | 2 | 5 | 1 | 5 | 3 | 0.9762 | 0.9746 | 12.5212 | 12.9501 | 0.391 | 0.026 | 3 | 0 | 3 | 3 |  |  |  |  |  |  | 0 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | C | 0.5 | 2 | 5 | 1 | 5 | 3 | -0.6481 | -0.6592 | 130.4047 | 131.2412 | 0.5173 | 0.1481 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 3 | 7.8e-06 | 3 |  | 0.6902 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | D | 0.5 | 2 | 5 | 1 | 5 | 3 | -0.6885 | -0.6946 | 133.5138 | 133.9938 | 0.527 | 0.1578 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | A | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.8998 | 0.8498 | 25.5152 | 31.8055 | 0.4977 | 0.1304 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.9799 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | B | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.999 | 0.9981 | 2.1925 | 3.5262 | 0.3656 | 0.0017 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2676 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | C | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.8997 | 0.8497 | 25.5191 | 31.8172 | 0.4977 | 0.1303 | 3 | 0 | 3 | 0 | 3 | 3 | 0 | 3 | 0.0185 | 3 |  | 0.9799 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | D | 1 | 0.5 | 10 | 0.25 | -2.5 | 3 | 0.0436 | 0.0276 | 87.5023 | 88.4193 | 0.7018 | 0.3351 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | A | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9996 | 1.2331 | 1.7043 | 0.3638 | 0.000304 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2068 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | B | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9996 | 0.9993 | 1.6155 | 2.2127 | 0.3647 | 0.0012 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2112 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | C | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9997 | 0.9996 | 1.2785 | 1.7043 | 0.3639 | 0.000351 | 3 | 0 | 2 | 0 | 2 | 2 | 0 | 2 | 0.1514 | 2 |  | 0.2029 | 0.000108 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | D | 1 | 1 | 10 | 0.5 | 0 | 3 | 0.9998 | 0.9997 | 1.1579 | 1.5097 | 0.3637 | 0.000182 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | A | 1 | 2 | 10 | 1 | 5 | 3 | -0.6492 | -0.6588 | 130.4829 | 131.2071 | 0.6608 | 0.2842 | 3 | 3 | 0 | 0 |  |  |  |  |  |  | 0.5729 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | B | 1 | 2 | 10 | 1 | 5 | 3 | 0.9988 | 0.9977 | 2.3317 | 3.8994 | 0.3655 | 0.003 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.0746 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | C | 1 | 2 | 10 | 1 | 5 | 3 | -0.6492 | -0.6588 | 130.4829 | 131.2071 | 0.6608 | 0.2842 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 3 | 3.87e-06 | 3 |  | 0.5729 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | D | 1 | 2 | 10 | 1 | 5 | 3 | -0.6712 | -0.6781 | 132.1637 | 132.6943 | 0.6817 | 0.3052 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | A | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8383 | 0.83 | 33.0285 | 33.9014 | 0.474 | 0.1105 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.9244 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | B | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.994 | 0.9931 | 6.2757 | 6.7201 | 0.3951 | 0.0288 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.5466 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | C | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.8382 | 0.8299 | 33.0315 | 33.9101 | 0.4732 | 0.1098 | 3 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0.0137 | 3 |  | 0.9438 | 0.0013 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | D | 2 | 0.5 | 20 | 0.25 | -2.5 | 3 | 0.1753 | 0.0454 | 79.7082 | 87.3982 | 0.8879 | 0.52 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | A | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9579 | 0.9511 | 16.654 | 17.9972 | 0.4313 | 0.0676 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.1046 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | B | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9903 | 0.9872 | 7.9317 | 9.1642 | 0.3955 | 0.0302 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.4557 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | C | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9579 | 0.9511 | 16.654 | 17.9972 | 0.4313 | 0.0676 | 3 | 0 | 3 | 0 | 3 | 3 | 0 | 3 | 1.61e-06 | 3 |  | 0.1046 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | D | 2 | 1 | 20 | 0.5 | 0 | 3 | 0.9675 | 0.9645 | 14.6381 | 15.3114 | 0.4328 | 0.071 | 3 | 0 | 0 | 0 |  |  |  |  |  |  |  |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | A | 2 | 2 | 20 | 1 | 5 | 3 | -0.6773 | -0.6872 | 132.6354 | 133.407 | 1.0834 | 0.6921 | 3 | 3 | 0 | 0 |  |  |  |  |  |  | 0.5137 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | B | 2 | 2 | 20 | 1 | 5 | 3 | 0.9662 | 0.9606 | 14.8982 | 16.1347 | 0.4182 | 0.0539 | 3 | 0 | 0 | 0 |  |  |  |  |  |  | 0.2069 |  |  |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | C | 2 | 2 | 20 | 1 | 5 | 3 | -0.6773 | -0.6872 | 132.6354 | 133.407 | 1.0834 | 0.6921 | 3 | 3 | 3 | 0 | 3 | 3 | 0 | 3 | 6.39e-07 | 3 |  | 0.5137 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | D | 2 | 2 | 20 | 1 | 5 | 3 | -0.6929 | -0.701 | 133.8605 | 134.5047 | 1.1214 | 0.7308 | 3 | 3 | 0 | 0 |  |  |  |  |  |  |  |  |  |


**paired_C_vs_A**

| cell | fit_group | beta_ratio | c_ratio | nll_A_minus_C_mean | nll_lo | nll_hi | nll_bca_lo | nll_bca_hi | nll_t_lo | nll_t_hi | cos_C_minus_A_mean | cos_lo | cos_hi | cos_bca_lo | cos_bca_hi | cos_t_lo | cos_t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | 8.65e-09 | 3.65e-10 | 2.44e-08 | 6.47e-10 | 2.44e-08 | -2.52e-08 | 4.25e-08 | -1.73e-08 | -3.77e-08 | -5.64e-09 | -3.77e-08 | -6.65e-09 | -6.12e-08 | 2.66e-08 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | 0.5 | 1 | 0.0038 | 0.00043 | 0.0096 | 0.000784 | 0.0096 | -0.0086 | 0.0162 | 0.0036 | 0.0014 | 0.0059 | 0.0014 | 0.0059 | -0.002 | 0.0092 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | 0.5 | 2 | 1.68e-10 | -2.37e-10 | 6.28e-10 | -1.2e-10 | 6.28e-10 | -9.12e-10 | 1.25e-09 | 1.35e-09 | -1.15e-09 | 3.85e-09 | -1.15e-09 | 3.85e-09 | -4.86e-09 | 7.57e-09 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | 1 | 0.5 | -3.24e-07 | -9.75e-07 | 3.08e-09 | -9.75e-07 | 1.76e-09 | -1.72e-06 | 1.08e-06 | 2.11e-06 | 9.93e-09 | 6.29e-06 | 1.38e-08 | 6.29e-06 | -6.89e-06 | 1.11e-05 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | 1 | 1 | 0.0063 | 0.0021 | 0.0086 | 0.0021 | 0.0085 | -0.0027 | 0.0154 | 0.00093 | 0.000496 | 0.0017 | 0.000543 | 0.0017 | -0.000642 | 0.0025 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | 1 | 2 | -4.88e-10 | -1.65e-09 | 1.23e-09 | -1.45e-09 | 1.23e-09 | -4.25e-09 | 3.28e-09 | 4.35e-09 | -5.51e-12 | 1.07e-08 | 7.71e-10 | 1.07e-08 | -9.7e-09 | 1.84e-08 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | 2 | 0.5 | 4.54e-08 | -3.44e-09 | 1.39e-07 | -2.2e-09 | 1.39e-07 | -1.57e-07 | 2.48e-07 | -1.08e-07 | -3.35e-07 | 8.63e-09 | -3.35e-07 | 6.54e-09 | -5.97e-07 | 3.81e-07 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | 2 | 1 | 0.0141 | -0.000213 | 0.0271 | -0.000213 | 0.0271 | -0.0199 | 0.0481 | -0.0028 | -0.0052 | -0.001 | -0.0052 | -0.0014 | -0.0081 | 0.0025 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | 2 | 2 | -9.36e-10 | -2.76e-09 | -2.09e-11 | -2.76e-09 | -2.41e-11 | -4.85e-09 | 2.98e-09 | 2.81e-09 | -7.57e-10 | 8.59e-09 | -3.03e-10 | 8.59e-09 | -9.73e-09 | 1.54e-08 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | -4.76e-10 | -1.35e-09 | 5.26e-11 | -1.35e-09 | -6.93e-12 | -2.38e-09 | 1.43e-09 | 6.95e-09 | -8.84e-10 | 1.85e-08 | 5.03e-10 | 1.85e-08 | -1.84e-08 | 3.23e-08 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | 0.5 | 1 | 0.0014 | -0.000573 | 0.004 | -0.00013 | 0.004 | -0.0044 | 0.0072 | 0.0031 | 0.0018 | 0.0043 | 0.0018 | 0.0043 | -4.02e-05 | 0.0062 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | 0.5 | 2 | -1.22e-05 | -3.67e-05 | 5.93e-09 | -3.67e-05 | 3.83e-09 | -6.49e-05 | 4.04e-05 | 0.00011 | 3.4e-10 | 0.00033 | 2.57e-09 | 0.00033 | -0.000364 | 0.000584 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | 1 | 0.5 | 1.71e-10 | -1.87e-10 | 6.97e-10 | -1.24e-10 | 6.97e-10 | -9.86e-10 | 1.33e-09 | -1.53e-09 | -2.96e-09 | 6.6e-11 | -2.54e-09 | 6.6e-11 | -5.31e-09 | 2.25e-09 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | 1 | 1 | 0.0042 | 0.0023 | 0.0061 | 0.0023 | 0.0061 | -0.000562 | 0.0089 | 0.001 | 0.000211 | 0.0023 | 0.000358 | 0.0023 | -0.0017 | 0.0037 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | 1 | 2 | 2.46e-09 | -1.29e-10 | 7.15e-09 | 3.41e-11 | 7.15e-09 | -7.65e-09 | 1.26e-08 | 1.87e-08 | -7.82e-09 | 6.21e-08 | -4.57e-09 | 6.21e-08 | -7.53e-08 | 1.13e-07 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | 2 | 0.5 | 6.11e-09 | -8.33e-09 | 3.22e-08 | -7.4e-09 | 3.22e-08 | -5.01e-08 | 6.24e-08 | -1.28e-08 | -7.05e-08 | 1.94e-08 | -7.05e-08 | 1.72e-08 | -1.37e-07 | 1.12e-07 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | 2 | 1 | 0.0106 | -0.000735 | 0.0178 | -0.000735 | 0.0168 | -0.0141 | 0.0352 | -0.0033 | -0.0043 | -0.0014 | -0.0042 | -0.0014 | -0.0072 | 0.000732 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | 2 | 2 | -2.65e-10 | -6.96e-10 | 6.31e-11 | -6.96e-10 | -1.2e-11 | -1.23e-09 | 7.03e-10 | -4.5e-09 | -1.29e-08 | -2.12e-10 | -1.29e-08 | -2.56e-10 | -2.27e-08 | 1.37e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | 0.5 | 0.5 | -0.000681 | -0.002 | 1.1e-08 | -0.002 | 7.47e-09 | -0.0036 | 0.0023 | -0.00051 | -0.0015 | 5.14e-07 | -0.0015 | 3.44e-07 | -0.0027 | 0.0017 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | 0.5 | 1 | -0.0032 | -0.0055 | -0.000345 | -0.0049 | -0.000345 | -0.0098 | 0.0034 | 0.0014 | 0.000363 | 0.0025 | 0.000636 | 0.0025 | -0.0014 | 0.0041 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | 0.5 | 2 | 1.49e-09 | -4.28e-09 | 8.6e-09 | -2.8e-09 | 8.6e-09 | -1.48e-08 | 1.77e-08 | -1.79e-08 | -5.66e-08 | 3.42e-09 | -5.66e-08 | 2.09e-09 | -1.01e-07 | 6.55e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | 1 | 0.5 | 1.5e-05 | -1.54e-07 | 4.53e-05 | -1.03e-07 | 4.53e-05 | -5e-05 | 8.01e-05 | -3.59e-05 | -0.000108 | 4.11e-09 | -0.000108 | 3.74e-09 | -0.00019 | 0.000119 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | 1 | 1 | -7.59e-05 | -0.000228 | 2.86e-11 | -0.000228 | -5.68e-11 | -0.000403 | 0.000251 | -6.33e-06 | -1.9e-05 | 1.07e-10 | -1.9e-05 | -4.17e-11 | -3.36e-05 | 2.09e-05 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | 1 | 2 | -1.05e-08 | -3.7e-08 | 7.65e-09 | -3.7e-08 | 4.39e-09 | -6.88e-08 | 4.78e-08 | -1.77e-08 | -2.22e-08 | -1.44e-08 | -2.22e-08 | -1.51e-08 | -2.77e-08 | -7.76e-09 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | 2 | 0.5 | 0.000826 | -9.16e-10 | 0.0022 | 9.06e-05 | 0.0022 | -0.0022 | 0.0038 | -2.97e-05 | -8.43e-05 | 8.53e-09 | -8.43e-05 | -1.57e-06 | -0.000147 | 8.8e-05 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | 2 | 1 | -1.5e-09 | -5.85e-09 | 1.5e-09 | -5.85e-09 | 9.48e-10 | -1.11e-08 | 8.07e-09 | 1.97e-09 | -1.48e-09 | 7.52e-09 | -1.03e-09 | 7.52e-09 | -1.01e-08 | 1.4e-08 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | 2 | 2 | 1.46e-09 | -2.34e-10 | 2.39e-09 | -2.34e-10 | 2.33e-09 | -2.19e-09 | 5.1e-09 | 1.52e-09 | -3.83e-09 | 7.98e-09 | -2.42e-09 | 7.98e-09 | -1.33e-08 | 1.64e-08 |


**effect sizes (reported alongside; not part of the prespecified decision)**

| cell | fit_group | quantity | mean | cohen_dz | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi | level | n_seeds_positive |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | nll | 8.65e-09 | 0.635 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | cos | -1.73e-08 | -0.9802 |  |  |  |  |  |  | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | -2.74e-06 | -0.9691 | -6e-06 | -9.13e-07 | -6e-06 | -1.05e-06 | -9.76e-06 | 4.28e-06 | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | 1.58e-06 | 0.6345 | 6.85e-08 | 4.46e-06 | 1.18e-07 | 4.46e-06 | -4.62e-06 | 7.78e-06 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | 1.01e-08 | 0.6379 | -3.79e-11 | 2.83e-08 | 6.39e-10 | 2.83e-08 | -2.92e-08 | 4.94e-08 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | nll | 0.0038 | 0.7664 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | cos | 0.0036 | 1.6051 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.9509 | 1.5031 | 0.3149 | 1.5801 | 0.3149 | 1.5801 | -0.6207 | 2.5225 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | rel_nll_improvement_pct | 0.9833 | 0.7876 | 0.1314 | 2.4164 | 0.2216 | 2.4164 | -2.118 | 4.0846 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c1 | excess_nll_A_minus_C | 0.003 | 0.8958 | -0.000289 | 0.0064 | -0.000289 | 0.0064 | -0.0053 | 0.0113 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | nll | 1.68e-10 | 0.3867 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | cos | 1.35e-09 | 0.5403 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | angle_A_minus_C_deg | 2.53e-07 | 0.5468 | -2.07e-07 | 7.18e-07 | -2.07e-07 | 7.18e-07 | -8.96e-07 | 1.4e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | rel_nll_improvement_pct | 3.93e-08 | 0.3235 | -7.51e-08 | 1.67e-07 | -4.14e-08 | 1.67e-07 | -2.63e-07 | 3.41e-07 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b0.5_c2 | excess_nll_A_minus_C | 1.13e-10 | 0.2846 | -2.7e-10 | 5.24e-10 | -1.51e-10 | 5.24e-10 | -8.75e-10 | 1.1e-09 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | nll | -3.24e-07 | -0.5754 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | cos | 2.11e-06 | 0.5817 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | angle_A_minus_C_deg | 0.000302 | 0.5808 | 1.1e-06 | 0.000903 | 1.56e-06 | 0.000903 | -0.00099 | 0.0016 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | rel_nll_improvement_pct | -7.27e-05 | -0.5755 | -0.000218 | 6.43e-07 | -0.000218 | 3.67e-07 | -0.000386 | 0.000241 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c0.5 | excess_nll_A_minus_C | -3.24e-07 | -0.5725 | -9.78e-07 | 5.73e-09 | -9.78e-07 | 3.74e-09 | -1.73e-06 | 1.08e-06 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | nll | 0.0063 | 1.7445 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | cos | 0.00093 | 1.4691 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | angle_A_minus_C_deg | 1.4509 | 3.2766 | 1.0777 | 1.9402 | 1.0777 | 1.9402 | 0.3509 | 2.5509 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | rel_nll_improvement_pct | 1.9073 | 1.9626 | 0.7851 | 2.471 | 0.7851 | 2.4692 | -0.5069 | 4.3214 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c1 | excess_nll_A_minus_C | 0.0048 | 1.563 | 0.0017 | 0.0079 | 0.0017 | 0.0079 | -0.0028 | 0.0125 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | nll | -4.88e-10 | -0.322 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | cos | 4.35e-09 | 0.7698 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | angle_A_minus_C_deg | 2.63e-07 | 0.8067 | -3.75e-10 | 6.26e-07 | 5.36e-08 | 6.26e-07 | -5.46e-07 | 1.07e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | rel_nll_improvement_pct | -8.8e-08 | -0.3273 | -2.56e-07 | 2.22e-07 | -2.47e-07 | 2.22e-07 | -7.56e-07 | 5.8e-07 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b1_c2 | excess_nll_A_minus_C | -5.8e-10 | -0.5146 | -1.75e-09 | 5.02e-10 | -1.75e-09 | 5.02e-10 | -3.38e-09 | 2.22e-09 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | nll | 4.54e-08 | 0.5577 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | cos | -1.08e-07 | -0.5493 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | angle_A_minus_C_deg | -1.12e-05 | -0.5488 | -3.49e-05 | 9.13e-07 | -3.49e-05 | 6.94e-07 | -6.22e-05 | 3.97e-05 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | rel_nll_improvement_pct | 1.22e-05 | 0.5604 | -7.96e-07 | 3.75e-05 | -7.96e-07 | 3.75e-05 | -4.2e-05 | 6.65e-05 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c0.5 | excess_nll_A_minus_C | 3.27e-08 | 0.5624 | -2.23e-09 | 9.99e-08 | -1.31e-09 | 9.99e-08 | -1.12e-07 | 1.77e-07 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | nll | 0.0141 | 1.0287 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | cos | -0.0028 | -1.3133 |  |  |  |  |  |  | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | angle_A_minus_C_deg | -0.6079 | -1.464 | -1.046 | -0.2201 | -1.046 | -0.3326 | -1.6395 | 0.4236 | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | rel_nll_improvement_pct | 3.1135 | 1.0314 | -0.0663 | 5.9402 | -0.0663 | 5.1157 | -4.3857 | 10.6127 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c1 | excess_nll_A_minus_C | 0.0132 | 0.9997 | -0.000369 | 0.0261 | -0.000369 | 0.0261 | -0.0196 | 0.0461 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | nll | -9.36e-10 | -0.5936 |  |  |  |  |  |  | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | cos | 2.81e-09 | 0.557 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | angle_A_minus_C_deg | 2.03e-07 | 0.5712 | -4.56e-08 | 6.11e-07 | -1.55e-08 | 6.11e-07 | -6.81e-07 | 1.09e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | rel_nll_improvement_pct | -7.97e-08 | -0.6047 | -2.32e-07 | -2.19e-09 | -2.32e-07 | -3.14e-09 | -4.07e-07 | 2.48e-07 | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P0 | mismatch_b2_c2 | excess_nll_A_minus_C | -8.22e-10 | -0.5233 | -2.63e-09 | 1.2e-10 | -2.63e-09 | 9.65e-11 | -4.72e-09 | 3.08e-09 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | nll | -4.76e-10 | -0.6213 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | cos | 6.95e-09 | 0.6826 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | 1.09e-06 | 0.6876 | -1.37e-07 | 2.88e-06 | 8.43e-08 | 2.88e-06 | -2.85e-06 | 5.02e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | -8.57e-08 | -0.621 | -2.44e-07 | 9.86e-09 | -2.44e-07 | -1.1e-09 | -4.28e-07 | 2.57e-07 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | 4.11e-10 | 0.5584 | -4.62e-11 | 1.26e-09 | -2.44e-11 | 1.26e-09 | -1.42e-09 | 2.24e-09 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | nll | 0.0014 | 0.5924 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | cos | 0.0031 | 2.452 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.7833 | 2.103 | 0.3857 | 1.1242 | 0.3857 | 1.1242 | -0.142 | 1.7086 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | rel_nll_improvement_pct | 0.3619 | 0.6091 | -0.1553 | 1.0108 | -0.0268 | 1.0108 | -1.114 | 1.8378 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c1 | excess_nll_A_minus_C | 0.0011 | 1.0955 | 3.83e-05 | 0.0021 | 3.83e-05 | 0.0021 | -0.0014 | 0.0037 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | nll | -1.22e-05 | -0.5772 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | cos | 0.00011 | 0.5774 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | angle_A_minus_C_deg | 0.0228 | 0.5774 | 6.89e-08 | 0.0685 | 5e-07 | 0.0685 | -0.0754 | 0.121 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | rel_nll_improvement_pct | -0.0039 | -0.5772 | -0.0116 | 1.6e-06 | -0.0116 | 1.04e-06 | -0.0205 | 0.0128 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b0.5_c2 | excess_nll_A_minus_C | -1.81e-05 | -0.5773 | -5.44e-05 | 4.66e-09 | -5.44e-05 | 3.06e-09 | -9.61e-05 | 5.99e-05 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | nll | 1.71e-10 | 0.3666 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | cos | -1.53e-09 | -1.0069 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | angle_A_minus_C_deg | -2.1e-07 | -1.0163 | -4.02e-07 | 8.16e-09 | -3.47e-07 | 8.16e-09 | -7.23e-07 | 3.03e-07 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | rel_nll_improvement_pct | 3.88e-08 | 0.3762 | -3.96e-08 | 1.56e-07 | -2.63e-08 | 1.56e-07 | -2.17e-07 | 2.95e-07 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c0.5 | excess_nll_A_minus_C | 1.8e-10 | 0.3851 | -1.77e-10 | 7.07e-10 | -1.15e-10 | 7.07e-10 | -9.79e-10 | 1.34e-09 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | nll | 0.0042 | 2.1904 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | cos | 0.001 | 0.9624 |  |  |  |  |  |  | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | angle_A_minus_C_deg | 1.4163 | 2.1073 | 0.6875 | 2.0117 | 0.6875 | 1.8577 | -0.2533 | 3.0859 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | rel_nll_improvement_pct | 1.3041 | 2.4973 | 0.8363 | 1.8675 | 0.9604 | 1.8675 | 0.0069 | 2.6013 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c1 | excess_nll_A_minus_C | 0.003 | 2.8695 | 0.0018 | 0.0038 | 0.0018 | 0.0037 | 0.0004 | 0.0056 | 0.95 | 3 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | nll | 2.46e-09 | 0.6047 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | cos | 1.87e-08 | 0.4948 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | angle_A_minus_C_deg | 1.1e-06 | 0.4986 | -4.59e-07 | 3.62e-06 | -2.61e-07 | 3.62e-06 | -4.38e-06 | 6.58e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | rel_nll_improvement_pct | 5.98e-07 | 0.5975 | -2.35e-08 | 1.75e-06 | 5.98e-09 | 1.75e-06 | -1.89e-06 | 3.08e-06 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b1_c2 | excess_nll_A_minus_C | 8.07e-10 | 0.3133 | -8.64e-10 | 3.77e-09 | -7.39e-10 | 3.77e-09 | -5.59e-09 | 7.21e-09 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | nll | 6.11e-09 | 0.2699 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | cos | -1.28e-08 | -0.2557 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | angle_A_minus_C_deg | -1.29e-06 | -0.246 | -7.3e-06 | 2.12e-06 | -7.3e-06 | 1.86e-06 | -1.43e-05 | 1.17e-05 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | rel_nll_improvement_pct | 1.43e-06 | 0.2635 | -1.92e-06 | 7.68e-06 | -1.77e-06 | 7.68e-06 | -1.2e-05 | 1.49e-05 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c0.5 | excess_nll_A_minus_C | 3.71e-09 | 0.227 | -7.31e-09 | 2.25e-08 | -6.22e-09 | 2.25e-08 | -3.69e-08 | 4.43e-08 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | nll | 0.0106 | 1.0662 |  |  |  |  |  |  | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | cos | -0.0033 | -2.0286 |  |  |  |  |  |  | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | angle_A_minus_C_deg | -0.6828 | -2.1731 | -0.8761 | -0.3203 | -0.8681 | -0.3203 | -1.4633 | 0.0977 | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | rel_nll_improvement_pct | 2.3988 | 1.0443 | -0.2279 | 4.0312 | -0.2279 | 3.8185 | -3.3074 | 8.1051 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c1 | excess_nll_A_minus_C | 0.0097 | 1.0589 | -0.000659 | 0.0167 | -0.000659 | 0.0155 | -0.013 | 0.0324 | 0.95 | 2 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | nll | -2.65e-10 | -0.6797 |  |  |  |  |  |  | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | cos | -4.5e-09 | -0.6152 |  |  |  |  |  |  | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | angle_A_minus_C_deg | -2.72e-07 | -0.6185 | -7.8e-07 | -1.56e-08 | -7.8e-07 | -1.73e-08 | -1.37e-06 | 8.21e-07 | 0.95 | 0 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | rel_nll_improvement_pct | -4.17e-08 | -0.6417 | -1.15e-07 | 7.39e-09 | -1.15e-07 | -7.69e-10 | -2.03e-07 | 1.2e-07 | 0.95 | 1 |
| betabern-s2-m00.5-Binf-P1 | mismatch_b2_c2 | excess_nll_A_minus_C | 4.5e-11 | 1.2741 | 5.66e-12 | 7.39e-11 | 5.66e-12 | 6.77e-11 | -4.27e-11 | 1.33e-10 | 0.95 | 3 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | nll | -0.000681 | -0.5773 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | cos | -0.00051 | -0.5771 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | angle_A_minus_C_deg | -0.0792 | -0.577 | -0.2377 | 0.000108 | -0.2377 | 7.22e-05 | -0.4201 | 0.2618 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | rel_nll_improvement_pct | -0.1222 | -0.5773 | -0.3665 | 2.03e-06 | -0.3665 | 1.37e-06 | -0.6478 | 0.4035 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c0.5 | excess_nll_A_minus_C | -0.00028 | -0.5773 | -0.000839 | 3.71e-08 | -0.000839 | 2.48e-08 | -0.0015 | 0.000924 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | nll | -0.0032 | -1.2159 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | cos | 0.0014 | 1.2392 |  |  |  |  |  |  | 0.95 | 3 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | angle_A_minus_C_deg | 0.326 | 1.1529 | 0.0779 | 0.6338 | 0.1407 | 0.6338 | -0.3764 | 1.0284 | 0.95 | 3 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | rel_nll_improvement_pct | -0.7644 | -1.2101 | -1.3401 | -0.0886 | -1.1816 | -0.0886 | -2.3336 | 0.8048 | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c1 | excess_nll_A_minus_C | -0.0028 | -1.0357 | -0.0052 | 0.000142 | -0.0046 | 0.000142 | -0.0095 | 0.0039 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | nll | 1.49e-09 | 0.2275 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | cos | -1.79e-08 | -0.5338 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | angle_A_minus_C_deg | -1.34e-06 | -0.5329 | -4.24e-06 | 2.6e-07 | -4.24e-06 | 1.6e-07 | -7.59e-06 | 4.91e-06 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | rel_nll_improvement_pct | 1.61e-07 | 0.1463 | -8.73e-07 | 1.32e-06 | -8.73e-07 | 1.32e-06 | -2.58e-06 | 2.9e-06 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b0.5_c2 | excess_nll_A_minus_C | 1.61e-09 | 0.25 | -3.99e-09 | 8.64e-09 | -2.6e-09 | 8.64e-09 | -1.44e-08 | 1.76e-08 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | nll | 1.5e-05 | 0.5744 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | cos | -3.59e-05 | -0.5773 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | angle_A_minus_C_deg | -0.0039 | -0.5773 | -0.0117 | 6.16e-07 | -0.0117 | 5.62e-07 | -0.0207 | 0.0129 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | rel_nll_improvement_pct | 0.0029 | 0.5742 | -3.18e-05 | 0.0088 | -2.12e-05 | 0.0088 | -0.0097 | 0.0156 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c0.5 | excess_nll_A_minus_C | 1.19e-05 | 0.5741 | -1.34e-07 | 3.57e-05 | -8.91e-08 | 3.57e-05 | -3.94e-05 | 6.32e-05 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | nll | -7.59e-05 | -0.5774 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | cos | -6.33e-06 | -0.5774 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | angle_A_minus_C_deg | -0.0454 | -0.5774 | -0.1362 | 2.19e-07 | -0.1362 | -7.18e-08 | -0.2408 | 0.15 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | rel_nll_improvement_pct | -0.0207 | -0.5774 | -0.0621 | 7.7e-09 | -0.0621 | -1.63e-08 | -0.1098 | 0.0684 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c1 | excess_nll_A_minus_C | -4.64e-05 | -0.5774 | -0.000139 | 4.38e-11 | -0.000139 | -9.4e-11 | -0.000246 | 0.000153 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | nll | -1.05e-08 | -0.4471 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | cos | -1.77e-08 | -4.4187 |  |  |  |  |  |  | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | angle_A_minus_C_deg | -1.34e-06 | -4.228 | -1.69e-06 | -1.07e-06 | -1.69e-06 | -1.13e-06 | -2.12e-06 | -5.52e-07 | 0.95 | 0 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | rel_nll_improvement_pct | -1.9e-06 | -0.5106 | -6.12e-06 | 8.63e-07 | -6.12e-06 | 4.31e-07 | -1.11e-05 | 7.33e-06 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b1_c2 | excess_nll_A_minus_C | -9.98e-09 | -0.4363 | -3.58e-08 | 7.92e-09 | -3.58e-08 | 4.58e-09 | -6.68e-08 | 4.68e-08 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | nll | 0.000826 | 0.6866 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | cos | -2.97e-05 | -0.6264 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | angle_A_minus_C_deg | -0.0031 | -0.6297 | -0.0087 | 8.82e-07 | -0.0087 | -0.000172 | -0.0151 | 0.009 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | rel_nll_improvement_pct | 0.175 | 0.6909 | -1.86e-07 | 0.4655 | 0.0199 | 0.4655 | -0.4542 | 0.8043 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c0.5 | excess_nll_A_minus_C | 0.000738 | 0.7011 | -5.1e-10 | 0.0019 | 9.01e-05 | 0.0019 | -0.0019 | 0.0034 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | nll | -1.5e-09 | -0.3897 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | cos | 1.97e-09 | 0.4056 |  |  |  |  |  |  | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | angle_A_minus_C_deg | 4.28e-07 | 0.4149 | -3.01e-07 | 1.61e-06 | -2.08e-07 | 1.61e-06 | -2.13e-06 | 2.99e-06 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | rel_nll_improvement_pct | -3.13e-07 | -0.3693 | -1.26e-06 | 3.63e-07 | -1.26e-06 | 2.29e-07 | -2.42e-06 | 1.79e-06 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c1 | excess_nll_A_minus_C | -1e-09 | -0.2679 | -5.02e-09 | 2.4e-09 | -5.02e-09 | 2.4e-09 | -1.03e-08 | 8.3e-09 | 0.95 | 1 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | nll | 1.46e-09 | 0.993 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | cos | 1.52e-09 | 0.2539 |  |  |  |  |  |  | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | angle_A_minus_C_deg | 1.16e-07 | 0.249 | -3.02e-07 | 6.19e-07 | -1.91e-07 | 6.19e-07 | -1.04e-06 | 1.27e-06 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | rel_nll_improvement_pct | 1.69e-07 | 1.0476 | -1.59e-08 | 2.81e-07 | -1.59e-08 | 2.68e-07 | -2.32e-07 | 5.7e-07 | 0.95 | 2 |
| recency-a0-b00.2-Binf-P0 | mismatch_b2_c2 | excess_nll_A_minus_C | 1.22e-09 | 0.9564 | -2.12e-10 | 2.23e-09 | -2.12e-10 | 2.03e-09 | -1.95e-09 | 4.38e-09 | 0.95 | 2 |


## [exploratory] Secondary metrics per cell and estimator

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | estimator | n | n_converged | nll_mean | nll_sd | nll_n_nonfinite | cosine_mean | cosine_sd | cosine_n_nonfinite | angle_deg_mean | angle_deg_sd | angle_deg_n_nonfinite | excess_nll_mean | excess_nll_sd | excess_nll_n_nonfinite | brier_mean | brier_sd | brier_n_nonfinite | ranking_accuracy_mean | ranking_accuracy_sd | ranking_accuracy_n_nonfinite | regret_mean | regret_sd | regret_n_nonfinite | regret_recovery_mean | regret_recovery_sd | regret_recovery_n_nonfinite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | A | 3 | 3 | 0.3188 | 0.0403 | 0 | 0.999 | 0.00077 | 0 | 2.5088 | 0.9135 | 0 | 0.0067 | 0.0042 | 0 | 0.0946 | 0.0142 | 0 | 0.984 | 0.0076 | 0 | 0.000245 | 0.000415 | 0 | 0.000364 | 0.000619 | 0 |
| betabern-s2-m00.2-Binf-P0 | B | 3 | 3 | 0.3151 | 0.0365 | 0 | 0.9999 | 0.00013 | 0 | 0.7506 | 0.4838 | 0 | 0.0033 | 0.0014 | 0 | 0.0927 | 0.0125 | 0 | 0.9937 | 0.004 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s2-m00.2-Binf-P0 | C | 3 | 3 | 0.3123 | 0.0362 | 0 | 0.9998 | 0.000243 | 0 | 1.0434 | 0.6489 | 0 | 0.0014 | 0.00092 | 0 | 0.0917 | 0.0124 | 0 | 0.9905 | 0.0075 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.2-Binf-P0 | D | 3 | 3 | 0.3116 | 0.0349 | 0 | 0.9997 | 0.000209 | 0 | 1.2287 | 0.5444 | 0 | 0.000197 | 4.04e-05 | 0 | 0.0915 | 0.012 | 0 | 0.99 | 0.0069 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.2-Binf-P1 | A | 3 | 3 | 0.3156 | 0.0366 | 0 | 0.9989 | 0.0013 | 0 | 2.3928 | 1.5155 | 0 | 0.0055 | 0.0026 | 0 | 0.0934 | 0.0127 | 0 | 0.9844 | 0.0143 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s2-m00.2-Binf-P1 | B | 3 | 3 | 0.313 | 0.0345 | 0 | 0.9997 | 0.000243 | 0 | 1.2556 | 0.7681 | 0 | 0.003 | 0.0011 | 0 | 0.0918 | 0.0116 | 0 | 0.9927 | 0.0064 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| betabern-s2-m00.2-Binf-P1 | C | 3 | 3 | 0.311 | 0.0346 | 0 | 0.9996 | 0.000509 | 0 | 1.3075 | 1.102 | 0 | 0.0022 | 0.0013 | 0 | 0.0912 | 0.0117 | 0 | 0.9912 | 0.01 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| betabern-s2-m00.2-Binf-P1 | D | 3 | 3 | 0.3099 | 0.033 | 0 | 0.9997 | 0.000338 | 0 | 1.2376 | 0.7867 | 0 | 0.000207 | 0.000208 | 0 | 0.0908 | 0.0112 | 0 | 0.9909 | 0.0071 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.5-Binf-P0 | A | 3 | 3 | 0.3188 | 0.0401 | 0 | 0.9988 | 0.000849 | 0 | 2.6861 | 0.946 | 0 | 0.0062 | 0.0036 | 0 | 0.0947 | 0.0141 | 0 | 0.9835 | 0.0099 | 0 | 0.000563 | 0.000965 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s2-m00.5-Binf-P0 | B | 3 | 3 | 0.3149 | 0.0367 | 0 | 0.9999 | 3.83e-05 | 0 | 0.9486 | 0.1349 | 0 | 0.0034 | 0.0012 | 0 | 0.0927 | 0.0127 | 0 | 0.9924 | 0.0031 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.5-Binf-P0 | C | 3 | 3 | 0.3125 | 0.0366 | 0 | 0.9997 | 0.000219 | 0 | 1.2352 | 0.5191 | 0 | 0.0014 | 0.001 | 0 | 0.0918 | 0.0125 | 0 | 0.9896 | 0.0066 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.5-Binf-P0 | D | 3 | 3 | 0.3111 | 0.0352 | 0 | 0.9997 | 0.000217 | 0 | 1.342 | 0.5159 | 0 | 0.00027 | 5.25e-05 | 0 | 0.0913 | 0.0121 | 0 | 0.9897 | 0.0062 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.5-Binf-P1 | A | 3 | 3 | 0.3152 | 0.0354 | 0 | 0.9985 | 0.0017 | 0 | 2.7415 | 1.758 | 0 | 0.0048 | 0.0018 | 0 | 0.0933 | 0.0122 | 0 | 0.9813 | 0.015 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s2-m00.5-Binf-P1 | B | 3 | 3 | 0.3125 | 0.0336 | 0 | 0.9997 | 0.000209 | 0 | 1.2136 | 0.5175 | 0 | 0.0027 | 0.00065 | 0 | 0.0916 | 0.0113 | 0 | 0.9911 | 0.0069 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| betabern-s2-m00.5-Binf-P1 | C | 3 | 3 | 0.311 | 0.0341 | 0 | 0.9996 | 0.000608 | 0 | 1.3252 | 1.1965 | 0 | 0.0018 | 0.00076 | 0 | 0.0913 | 0.0115 | 0 | 0.9905 | 0.0095 | 0 | 5.21e-05 | 5.38e-05 | 0 | 7.27e-05 | 8.1e-05 | 0 |
| betabern-s2-m00.5-Binf-P1 | D | 3 | 3 | 0.3096 | 0.0328 | 0 | 0.9997 | 0.000452 | 0 | 1.2438 | 1.02 | 0 | 0.000272 | 0.000323 | 0 | 0.0907 | 0.0112 | 0 | 0.9903 | 0.008 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| betabern-s2-m00.8-Binf-P0 | A | 3 | 3 | 0.3202 | 0.0406 | 0 | 0.9987 | 0.0012 | 0 | 2.7284 | 1.2335 | 0 | 0.0068 | 0.004 | 0 | 0.0951 | 0.0142 | 0 | 0.9823 | 0.012 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s2-m00.8-Binf-P0 | B | 3 | 3 | 0.316 | 0.0369 | 0 | 0.9998 | 0.000119 | 0 | 1.0742 | 0.3767 | 0 | 0.0035 | 0.0016 | 0 | 0.0931 | 0.0126 | 0 | 0.9917 | 0.0041 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.8-Binf-P0 | C | 3 | 3 | 0.3132 | 0.0365 | 0 | 0.9996 | 0.000448 | 0 | 1.3701 | 0.9145 | 0 | 0.0013 | 0.000904 | 0 | 0.092 | 0.0124 | 0 | 0.9889 | 0.0086 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.8-Binf-P0 | D | 3 | 3 | 0.312 | 0.035 | 0 | 0.9997 | 0.000236 | 0 | 1.33 | 0.5554 | 0 | 0.000216 | 5.4e-05 | 0 | 0.0916 | 0.0119 | 0 | 0.9892 | 0.0066 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.8-Binf-P1 | A | 3 | 3 | 0.3158 | 0.0365 | 0 | 0.9985 | 0.0018 | 0 | 2.8003 | 1.8288 | 0 | 0.0052 | 0.0023 | 0 | 0.0936 | 0.0126 | 0 | 0.981 | 0.0146 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s2-m00.8-Binf-P1 | B | 3 | 3 | 0.3128 | 0.0344 | 0 | 0.9997 | 0.000201 | 0 | 1.3965 | 0.5151 | 0 | 0.0028 | 0.000981 | 0 | 0.0918 | 0.0115 | 0 | 0.9889 | 0.0071 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s2-m00.8-Binf-P1 | C | 3 | 3 | 0.3108 | 0.0343 | 0 | 0.9995 | 0.000797 | 0 | 1.5321 | 1.3594 | 0 | 0.0019 | 0.000909 | 0 | 0.0912 | 0.0116 | 0 | 0.9896 | 0.0102 | 0 | 0.00016 | 0.000236 | 0 | 0.000233 | 0.000355 | 0 |
| betabern-s2-m00.8-Binf-P1 | D | 3 | 3 | 0.3096 | 0.033 | 0 | 0.9997 | 0.000357 | 0 | 1.2929 | 0.8427 | 0 | 0.000189 | 0.000159 | 0 | 0.0908 | 0.0112 | 0 | 0.9898 | 0.008 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.2-Binf-P0 | A | 3 | 3 | 0.3273 | 0.042 | 0 | 0.9988 | 0.000656 | 0 | 2.714 | 0.7408 | 0 | 0.0084 | 0.0051 | 0 | 0.0977 | 0.0149 | 0 | 0.9834 | 0.007 | 0 | 0.000245 | 0.000415 | 0 | 0.000364 | 0.000619 | 0 |
| betabern-s20-m00.2-Binf-P0 | B | 3 | 3 | 0.3222 | 0.0374 | 0 | 0.9999 | 2.06e-05 | 0 | 0.7249 | 0.0912 | 0 | 0.0038 | 0.0017 | 0 | 0.0954 | 0.0128 | 0 | 0.9945 | 0.0016 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.2-Binf-P0 | C | 3 | 3 | 0.3182 | 0.0362 | 0 | 0.9998 | 5.4e-05 | 0 | 1.0615 | 0.1749 | 0 | 0.0011 | 0.000829 | 0 | 0.0938 | 0.0123 | 0 | 0.9921 | 0.0043 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.2-Binf-P0 | D | 3 | 3 | 0.3175 | 0.0354 | 0 | 0.9998 | 5.21e-05 | 0 | 1.2235 | 0.1364 | 0 | 0.000246 | 0.00013 | 0 | 0.0936 | 0.0121 | 0 | 0.9907 | 0.0032 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.2-Binf-P1 | A | 3 | 3 | 0.3276 | 0.0421 | 0 | 0.9988 | 0.0011 | 0 | 2.603 | 1.2969 | 0 | 0.0077 | 0.0042 | 0 | 0.0979 | 0.0149 | 0 | 0.9832 | 0.0126 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s20-m00.2-Binf-P1 | B | 3 | 3 | 0.3235 | 0.0384 | 0 | 0.9998 | 0.000272 | 0 | 1.0816 | 0.717 | 0 | 0.0036 | 0.0015 | 0 | 0.0957 | 0.0131 | 0 | 0.9936 | 0.005 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.2-Binf-P1 | C | 3 | 3 | 0.32 | 0.0376 | 0 | 0.9998 | 0.000129 | 0 | 1.1214 | 0.4124 | 0 | 0.0015 | 0.0011 | 0 | 0.0944 | 0.0128 | 0 | 0.9927 | 0.0045 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.2-Binf-P1 | D | 3 | 3 | 0.3184 | 0.0361 | 0 | 0.9998 | 0.000105 | 0 | 1.0577 | 0.3263 | 0 | 0.000188 | 8.94e-05 | 0 | 0.0939 | 0.0123 | 0 | 0.9935 | 0.0026 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.5-Binf-P0 | A | 3 | 3 | 0.3218 | 0.0409 | 0 | 0.9993 | 0.000143 | 0 | 2.1492 | 0.2145 | 0 | 0.0049 | 0.0035 | 0 | 0.0956 | 0.0144 | 0 | 0.9856 | 0.0049 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.5-Binf-P0 | B | 3 | 3 | 0.3183 | 0.0381 | 0 | 0.9999 | 5.84e-05 | 0 | 0.5095 | 0.3224 | 0 | 0.0026 | 0.001 | 0 | 0.0939 | 0.0131 | 0 | 0.9959 | 0.0014 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.5-Binf-P0 | C | 3 | 2 | 0.3157 | 0.037 | 0 | 0.9999 | 7.31e-05 | 0 | 0.8641 | 0.299 | 0 | 0.000492 | 0.000358 | 0 | 0.0929 | 0.0127 | 0 | 0.9942 | 0.0023 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.5-Binf-P0 | D | 3 | 3 | 0.3151 | 0.0363 | 0 | 0.9998 | 9.23e-05 | 0 | 1.0472 | 0.3163 | 0 | 0.000156 | 2.41e-05 | 0 | 0.0927 | 0.0124 | 0 | 0.9932 | 0.0023 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| betabern-s20-m00.5-Binf-P1 | A | 3 | 3 | 0.316 | 0.0354 | 0 | 0.9989 | 0.0012 | 0 | 2.4102 | 1.3835 | 0 | 0.0041 | 0.002 | 0 | 0.0935 | 0.0123 | 0 | 0.9844 | 0.0135 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| betabern-s20-m00.5-Binf-P1 | B | 3 | 3 | 0.3134 | 0.0338 | 0 | 0.9999 | 3.02e-05 | 0 | 0.6664 | 0.1429 | 0 | 0.0022 | 0.000788 | 0 | 0.092 | 0.0113 | 0 | 0.9955 | 0.0021 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.5-Binf-P1 | C | 3 | 3 | 0.3112 | 0.0331 | 0 | 0.9998 | 0.000341 | 0 | 0.9031 | 0.9728 | 0 | 0.000873 | 0.000489 | 0 | 0.0913 | 0.0112 | 0 | 0.9922 | 0.0083 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.5-Binf-P1 | D | 3 | 3 | 0.3104 | 0.0325 | 0 | 0.9998 | 0.000286 | 0 | 1.0202 | 0.8564 | 0 | 0.000157 | 0.000202 | 0 | 0.091 | 0.011 | 0 | 0.992 | 0.0082 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P0 | A | 3 | 3 | 0.312 | 0.0391 | 0 | 0.9995 | 0.000309 | 0 | 1.8012 | 0.5205 | 0 | 0.0031 | 0.0027 | 0 | 0.092 | 0.0135 | 0 | 0.9885 | 0.0078 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.8-Binf-P0 | B | 3 | 3 | 0.3101 | 0.0377 | 0 | 0.9999 | 7.73e-05 | 0 | 0.6562 | 0.4916 | 0 | 0.0022 | 0.00065 | 0 | 0.0909 | 0.0128 | 0 | 0.9953 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P0 | C | 3 | 3 | 0.3084 | 0.0374 | 0 | 0.9998 | 0.000183 | 0 | 0.9869 | 0.6154 | 0 | 0.000907 | 0.000451 | 0 | 0.0904 | 0.0127 | 0 | 0.9931 | 0.0042 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P0 | D | 3 | 3 | 0.3074 | 0.0363 | 0 | 0.9997 | 0.000268 | 0 | 1.403 | 0.5877 | 0 | 0.000146 | 0.000142 | 0 | 0.09 | 0.0123 | 0 | 0.9903 | 0.0078 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P1 | A | 3 | 3 | 0.3102 | 0.0382 | 0 | 0.9995 | 0.000405 | 0 | 1.6524 | 0.7268 | 0 | 0.0021 | 0.0012 | 0 | 0.0912 | 0.0131 | 0 | 0.989 | 0.0078 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| betabern-s20-m00.8-Binf-P1 | B | 3 | 3 | 0.309 | 0.0374 | 0 | 0.9999 | 9.36e-05 | 0 | 0.9518 | 0.2973 | 0 | 0.0019 | 0.000379 | 0 | 0.0903 | 0.0126 | 0 | 0.9933 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P1 | C | 3 | 3 | 0.308 | 0.0374 | 0 | 0.9997 | 0.000351 | 0 | 1.1341 | 0.872 | 0 | 0.0011 | 0.000933 | 0 | 0.0901 | 0.0126 | 0 | 0.9913 | 0.0081 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| betabern-s20-m00.8-Binf-P1 | D | 3 | 3 | 0.3069 | 0.0367 | 0 | 0.9997 | 0.000353 | 0 | 1.318 | 0.7999 | 0 | 0.000177 | 0.000218 | 0 | 0.0897 | 0.0124 | 0 | 0.9905 | 0.0083 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| lapse-s2-m00.5-Binf-P0 | A | 3 | 3 | 0.3215 | 0.0495 | 0 | 0.9984 | 0.000694 | 0 | 3.1637 | 0.6995 | 0 | 0.007 | 0.0043 | 0 | 0.095 | 0.017 | 0 | 0.9803 | 0.0073 | 0 | 0.0011 | 0.0014 | 0 | 0.0011 | 0.0013 | 0 |
| lapse-s2-m00.5-Binf-P0 | B | 3 | 3 | 0.3169 | 0.047 | 0 | 0.9998 | 0.000189 | 0 | 0.8687 | 0.5984 | 0 | 0.0042 | 0.0025 | 0 | 0.093 | 0.0157 | 0 | 0.9931 | 0.0051 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| lapse-s2-m00.5-Binf-P0 | C | 3 | 3 | 0.3143 | 0.0454 | 0 | 0.9996 | 0.000197 | 0 | 1.5939 | 0.3845 | 0 | 0.0033 | 0.0023 | 0 | 0.0918 | 0.0149 | 0 | 0.9886 | 0.0056 | 0 | 9.1e-05 | 0.000158 | 0 | 0.000108 | 0.000188 | 0 |
| lapse-s2-m00.5-Binf-P0 | D | 3 | 3 | 0.3155 | 0.045 | 0 | 0.9996 | 0.000149 | 0 | 1.4943 | 0.3194 | 0 | 0.003 | 0.0021 | 0 | 0.0924 | 0.0148 | 0 | 0.9889 | 0.0058 | 0 | 9.1e-05 | 0.000158 | 0 | 0.000108 | 0.000188 | 0 |
| lapse-s2-m00.5-Binf-P1 | A | 3 | 3 | 0.3182 | 0.0493 | 0 | 0.9983 | 0.0012 | 0 | 3.1833 | 1.1564 | 0 | 0.006 | 0.0028 | 0 | 0.0938 | 0.017 | 0 | 0.9804 | 0.0113 | 0 | 0.000895 | 0.0015 | 0 | 0.000836 | 0.0014 | 0 |
| lapse-s2-m00.5-Binf-P1 | B | 3 | 3 | 0.3147 | 0.0485 | 0 | 0.9998 | 0.00023 | 0 | 0.9918 | 0.6419 | 0 | 0.0037 | 0.002 | 0 | 0.0921 | 0.0163 | 0 | 0.9938 | 0.0052 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| lapse-s2-m00.5-Binf-P1 | C | 3 | 3 | 0.3133 | 0.0475 | 0 | 0.9996 | 0.000285 | 0 | 1.5875 | 0.6063 | 0 | 0.0034 | 0.0023 | 0 | 0.0915 | 0.016 | 0 | 0.9883 | 0.0054 | 0 | 5.21e-05 | 5.38e-05 | 0 | 7.27e-05 | 8.1e-05 | 0 |
| lapse-s2-m00.5-Binf-P1 | D | 3 | 3 | 0.314 | 0.0475 | 0 | 0.9997 | 0.000183 | 0 | 1.4539 | 0.4515 | 0 | 0.0028 | 0.002 | 0 | 0.092 | 0.0161 | 0 | 0.9908 | 0.0012 | 0 | 5.21e-05 | 5.38e-05 | 0 | 7.27e-05 | 8.1e-05 | 0 |
| recency-a0-b00.2-B3-P0 | A | 3 | 3 | 0.3636 | 0.009 | 0 | 0.9998 | 0.000168 | 0 | 1.0527 | 0.5032 | 0 | 0.000189 | 8.8e-05 | 0 | 0.1112 | 0.0031 | 0 | 0.9936 | 0.0026 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P0 | B | 3 | 3 | 0.3661 | 0.0112 | 0 | 0.9997 | 0.000377 | 0 | 1.2226 | 0.9617 | 0 | 0.0022 | 0.000291 | 0 | 0.1118 | 0.0038 | 0 | 0.9916 | 0.0053 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0-b00.2-B3-P0 | C | 3 | 3 | 0.364 | 0.0093 | 0 | 0.9998 | 0.000156 | 0 | 1.0714 | 0.4551 | 0 | 0.000399 | 0.000232 | 0 | 0.1113 | 0.0032 | 0 | 0.9937 | 0.0028 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P0 | D | 3 | 3 | 0.3637 | 0.009 | 0 | 0.9998 | 0.000168 | 0 | 1.0668 | 0.4961 | 0 | 0.000179 | 0.000109 | 0 | 0.1112 | 0.0031 | 0 | 0.9936 | 0.0026 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P1 | A | 3 | 3 | 0.3636 | 0.0091 | 0 | 0.9996 | 0.000351 | 0 | 1.517 | 0.6847 | 0 | 0.000459 | 0.000199 | 0 | 0.1113 | 0.0032 | 0 | 0.9905 | 0.0061 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P1 | B | 3 | 3 | 0.3662 | 0.0107 | 0 | 0.9993 | 0.000773 | 0 | 1.987 | 1.1178 | 0 | 0.0024 | 5.13e-05 | 0 | 0.1119 | 0.0038 | 0 | 0.989 | 0.0065 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P1 | C | 3 | 3 | 0.3637 | 0.0091 | 0 | 0.9996 | 0.00034 | 0 | 1.5649 | 0.6626 | 0 | 0.000523 | 0.000303 | 0 | 0.1113 | 0.0032 | 0 | 0.9905 | 0.0061 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B3-P1 | D | 3 | 3 | 0.3636 | 0.009 | 0 | 0.9996 | 0.000347 | 0 | 1.5275 | 0.6771 | 0 | 0.00032 | 0.000104 | 0 | 0.1112 | 0.0031 | 0 | 0.9905 | 0.0061 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-B6-P0 | A | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9996 | 0.000685 | 0 | 1.23 | 1.4121 | 0 | 0.000292 | 0.000388 | 0 | 0.1112 | 0.0032 | 0 | 0.9935 | 0.0083 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | B | 3 | 3 | 0.365 | 0.0103 | 0 | 0.9994 | 0.0009 | 0 | 1.3797 | 1.6365 | 0 | 0.0015 | 0.000555 | 0 | 0.1114 | 0.0035 | 0 | 0.9933 | 0.0086 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | C | 3 | 3 | 0.3638 | 0.0094 | 0 | 0.9996 | 0.000585 | 0 | 1.1745 | 1.2788 | 0 | 0.00032 | 0.000339 | 0 | 0.1112 | 0.0032 | 0 | 0.9935 | 0.0083 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P0 | D | 3 | 3 | 0.3637 | 0.0092 | 0 | 0.9996 | 0.000689 | 0 | 1.2398 | 1.4135 | 0 | 0.000265 | 0.000338 | 0 | 0.1112 | 0.0032 | 0 | 0.9935 | 0.0083 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P1 | A | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9994 | 0.000924 | 0 | 1.4669 | 1.5805 | 0 | 0.000392 | 0.000561 | 0 | 0.1112 | 0.0032 | 0 | 0.9925 | 0.0078 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P1 | B | 3 | 3 | 0.3654 | 0.0101 | 0 | 0.9992 | 0.0012 | 0 | 1.7485 | 1.7953 | 0 | 0.0016 | 0.000781 | 0 | 0.1116 | 0.0036 | 0 | 0.9914 | 0.0101 | 0 | 0.000121 | 0.000209 | 0 | 0.000167 | 0.000289 | 0 |
| recency-a0-b00.2-B6-P1 | C | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9994 | 0.000924 | 0 | 1.4669 | 1.5805 | 0 | 0.000392 | 0.000562 | 0 | 0.1112 | 0.0032 | 0 | 0.9925 | 0.0078 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-B6-P1 | D | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9994 | 0.000928 | 0 | 1.4634 | 1.5883 | 0 | 0.000377 | 0.000554 | 0 | 0.1112 | 0.0032 | 0 | 0.9925 | 0.0078 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | A | 3 | 3 | 0.3638 | 0.0093 | 0 | 0.9997 | 0.000229 | 0 | 1.2331 | 0.7323 | 0 | 0.000304 | 0.000245 | 0 | 0.1113 | 0.0032 | 0 | 0.9921 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | B | 3 | 3 | 0.3647 | 0.01 | 0 | 0.9996 | 0.000318 | 0 | 1.6155 | 0.6921 | 0 | 0.0012 | 0.000222 | 0 | 0.1114 | 0.0033 | 0 | 0.9894 | 0.0042 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0-b00.2-Binf-P0 | C | 3 | 3 | 0.3639 | 0.0093 | 0 | 0.9997 | 0.000218 | 0 | 1.2785 | 0.6539 | 0 | 0.000351 | 0.00018 | 0 | 0.1112 | 0.0032 | 0 | 0.9921 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P0 | D | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9998 | 0.000178 | 0 | 1.1579 | 0.5938 | 0 | 0.000182 | 0.000139 | 0 | 0.1112 | 0.0032 | 0 | 0.9926 | 0.0041 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.2-Binf-P1 | A | 3 | 3 | 0.3637 | 0.0092 | 0 | 0.9996 | 0.000224 | 0 | 1.5605 | 0.5097 | 0 | 0.000333 | 0.000276 | 0 | 0.1113 | 0.0032 | 0 | 0.9895 | 0.0031 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-Binf-P1 | B | 3 | 3 | 0.365 | 0.01 | 0 | 0.9994 | 0.000283 | 0 | 2.0083 | 0.4363 | 0 | 0.0012 | 0.000366 | 0 | 0.1116 | 0.0035 | 0 | 0.9884 | 0.0026 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0-b00.2-Binf-P1 | C | 3 | 3 | 0.3637 | 0.0092 | 0 | 0.9996 | 0.000224 | 0 | 1.5605 | 0.5097 | 0 | 0.000333 | 0.000276 | 0 | 0.1113 | 0.0032 | 0 | 0.9895 | 0.0031 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.2-Binf-P1 | D | 3 | 3 | 0.3637 | 0.0093 | 0 | 0.9996 | 0.000194 | 0 | 1.4782 | 0.4549 | 0 | 0.00025 | 0.000182 | 0 | 0.1112 | 0.0032 | 0 | 0.9899 | 0.0028 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0-b00.8-B3-P0 | A | 3 | 3 | 0.2656 | 0.0244 | 0 | 0.9997 | 0.000352 | 0 | 1.3092 | 0.8292 | 0 | 0.00036 | 0.000273 | 0 | 0.0746 | 0.0072 | 0 | 0.9923 | 0.0046 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0-b00.8-B3-P0 | B | 3 | 3 | 0.2669 | 0.0252 | 0 | 0.9998 | 0.000293 | 0 | 0.9433 | 0.8253 | 0 | 0.0014 | 0.000418 | 0 | 0.0749 | 0.0074 | 0 | 0.9937 | 0.0041 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P0 | C | 3 | 3 | 0.2656 | 0.0245 | 0 | 0.9996 | 0.000323 | 0 | 1.423 | 0.6778 | 0 | 0.000368 | 0.000266 | 0 | 0.0746 | 0.0072 | 0 | 0.9915 | 0.0038 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0-b00.8-B3-P0 | D | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9997 | 0.000351 | 0 | 1.3578 | 0.8123 | 0 | 0.000243 | 0.000292 | 0 | 0.0745 | 0.0071 | 0 | 0.9925 | 0.0048 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0-b00.8-B3-P1 | A | 3 | 3 | 0.2655 | 0.0243 | 0 | 0.9996 | 0.00025 | 0 | 1.5627 | 0.4851 | 0 | 0.00043 | 0.000217 | 0 | 0.0746 | 0.0071 | 0 | 0.9921 | 0.0052 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P1 | B | 3 | 3 | 0.2673 | 0.0255 | 0 | 0.9997 | 0.00028 | 0 | 1.3274 | 0.8057 | 0 | 0.0017 | 0.000277 | 0 | 0.075 | 0.0075 | 0 | 0.9922 | 0.006 | 0 | 3.58e-05 | 6.21e-05 | 0 | 5.33e-05 | 9.24e-05 | 0 |
| recency-a0-b00.8-B3-P1 | C | 3 | 3 | 0.2655 | 0.0243 | 0 | 0.9995 | 0.000229 | 0 | 1.7142 | 0.4548 | 0 | 0.000461 | 0.000236 | 0 | 0.0746 | 0.0071 | 0 | 0.9898 | 0.0068 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B3-P1 | D | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9996 | 0.000241 | 0 | 1.5952 | 0.4582 | 0 | 0.000358 | 0.000205 | 0 | 0.0745 | 0.0071 | 0 | 0.9917 | 0.005 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | A | 3 | 3 | 0.2654 | 0.0242 | 0 | 0.9997 | 0.000301 | 0 | 1.3171 | 0.9073 | 0 | 0.000217 | 0.000268 | 0 | 0.0745 | 0.0071 | 0 | 0.9923 | 0.002 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | B | 3 | 3 | 0.2664 | 0.0249 | 0 | 0.9998 | 0.000253 | 0 | 0.7509 | 0.8365 | 0 | 0.0011 | 0.000258 | 0 | 0.0747 | 0.0072 | 0 | 0.9948 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | C | 3 | 3 | 0.2654 | 0.0243 | 0 | 0.9996 | 0.000286 | 0 | 1.3886 | 0.7851 | 0 | 0.000226 | 0.000259 | 0 | 0.0745 | 0.0071 | 0 | 0.9918 | 0.0014 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P0 | D | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9997 | 0.0003 | 0 | 1.2783 | 0.9463 | 0 | 0.000198 | 0.000264 | 0 | 0.0745 | 0.0071 | 0 | 0.9934 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | A | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9996 | 0.000198 | 0 | 1.5096 | 0.4172 | 0 | 0.000269 | 0.000172 | 0 | 0.0745 | 0.0071 | 0 | 0.9928 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | B | 3 | 3 | 0.2668 | 0.0252 | 0 | 0.9997 | 0.000225 | 0 | 1.3818 | 0.6003 | 0 | 0.0014 | 0.000174 | 0 | 0.0748 | 0.0073 | 0 | 0.9929 | 0.0049 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | C | 3 | 3 | 0.2653 | 0.0242 | 0 | 0.9996 | 0.000141 | 0 | 1.6443 | 0.2692 | 0 | 0.00031 | 0.00016 | 0 | 0.0745 | 0.0071 | 0 | 0.9923 | 0.0037 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-B6-P1 | D | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9996 | 0.000201 | 0 | 1.4967 | 0.4202 | 0 | 0.000249 | 0.00019 | 0 | 0.0745 | 0.0071 | 0 | 0.9928 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | A | 3 | 3 | 0.2654 | 0.0242 | 0 | 0.9997 | 0.000265 | 0 | 1.1919 | 0.9441 | 0 | 0.000186 | 0.000217 | 0 | 0.0745 | 0.0071 | 0 | 0.9939 | 0.003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | B | 3 | 3 | 0.2662 | 0.0249 | 0 | 0.9999 | 0.000191 | 0 | 0.6334 | 0.7453 | 0 | 0.0011 | 0.000242 | 0 | 0.0746 | 0.0072 | 0 | 0.9974 | 0.004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | C | 3 | 3 | 0.2653 | 0.0242 | 0 | 0.9997 | 0.000256 | 0 | 1.2673 | 0.8136 | 0 | 0.000196 | 0.000206 | 0 | 0.0745 | 0.0071 | 0 | 0.993 | 0.0015 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P0 | D | 3 | 3 | 0.2654 | 0.0241 | 0 | 0.9997 | 0.000259 | 0 | 1.1641 | 0.9553 | 0 | 0.000175 | 0.000217 | 0 | 0.0745 | 0.0071 | 0 | 0.9944 | 0.0039 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | A | 3 | 3 | 0.2653 | 0.0241 | 0 | 0.9997 | 0.000169 | 0 | 1.3025 | 0.4653 | 0 | 0.000259 | 0.000163 | 0 | 0.0745 | 0.0071 | 0 | 0.9943 | 0.0019 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | B | 3 | 3 | 0.2665 | 0.0251 | 0 | 0.9998 | 0.000163 | 0 | 0.9845 | 0.4823 | 0 | 0.0012 | 0.000256 | 0 | 0.0747 | 0.0072 | 0 | 0.9945 | 0.0031 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | C | 3 | 3 | 0.2652 | 0.0242 | 0 | 0.9997 | 6.66e-05 | 0 | 1.4997 | 0.1443 | 0 | 0.000302 | 0.000142 | 0 | 0.0745 | 0.0071 | 0 | 0.9935 | 0.003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0-b00.8-Binf-P1 | D | 3 | 3 | 0.2653 | 0.0242 | 0 | 0.9997 | 0.000172 | 0 | 1.2791 | 0.4749 | 0 | 0.000241 | 0.000173 | 0 | 0.0745 | 0.0071 | 0 | 0.9942 | 0.0021 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.05-b00.2-B3-P0 | A | 3 | 3 | 0.3371 | 0.0354 | 0 | 0.9961 | 0.0025 | 0 | 4.8875 | 1.528 | 0 | 0.0328 | 0.0172 | 0 | 0.1019 | 0.0128 | 0 | 0.971 | 0.0172 | 0 | 0.0019 | 0.0021 | 0 | 0.0015 | 0.0012 | 0 |
| recency-a0.05-b00.2-B3-P0 | B | 3 | 3 | 0.3173 | 0.0222 | 0 | 0.9987 | 0.0013 | 0 | 2.512 | 1.936 | 0 | 0.0124 | 0.0064 | 0 | 0.0937 | 0.0069 | 0 | 0.9828 | 0.0143 | 0 | 0.000891 | 0.0015 | 0 | 0.000832 | 0.0014 | 0 |
| recency-a0.05-b00.2-B3-P0 | C | 3 | 3 | 0.3053 | 0.0169 | 0 | 0.9991 | 0.000478 | 0 | 2.4265 | 0.63 | 0 | 0.000863 | 0.000294 | 0 | 0.0895 | 0.005 | 0 | 0.9838 | 0.0046 | 0 | 0.000271 | 0.000269 | 0 | 0.000376 | 0.000403 | 0 |
| recency-a0.05-b00.2-B3-P0 | D | 3 | 3 | 0.3054 | 0.017 | 0 | 0.9991 | 0.000374 | 0 | 2.3974 | 0.5051 | 0 | 0.0007 | 0.000194 | 0 | 0.0896 | 0.005 | 0 | 0.9839 | 0.0038 | 0 | 0.000226 | 0.000304 | 0 | 0.00028 | 0.000356 | 0 |
| recency-a0.05-b00.2-B3-P1 | A | 3 | 3 | 0.3297 | 0.0393 | 0 | 0.9966 | 0.0038 | 0 | 4.1962 | 2.6804 | 0 | 0.028 | 0.0137 | 0 | 0.0991 | 0.0139 | 0 | 0.9741 | 0.021 | 0 | 0.0016 | 0.0023 | 0 | 0.0012 | 0.0015 | 0 |
| recency-a0.05-b00.2-B3-P1 | B | 3 | 3 | 0.3134 | 0.0281 | 0 | 0.9982 | 0.0015 | 0 | 3.2448 | 1.4251 | 0 | 0.0109 | 0.005 | 0 | 0.0921 | 0.009 | 0 | 0.9799 | 0.0131 | 0 | 0.000907 | 0.0015 | 0 | 0.000851 | 0.0014 | 0 |
| recency-a0.05-b00.2-B3-P1 | C | 3 | 3 | 0.3033 | 0.0235 | 0 | 0.9991 | 0.000283 | 0 | 2.4276 | 0.3929 | 0 | 0.000867 | 0.00041 | 0 | 0.0886 | 0.0073 | 0 | 0.9842 | 0.0033 | 0 | 0.000226 | 0.000304 | 0 | 0.00028 | 0.000356 | 0 |
| recency-a0.05-b00.2-B3-P1 | D | 3 | 3 | 0.3035 | 0.0235 | 0 | 0.9992 | 0.00021 | 0 | 2.3351 | 0.3062 | 0 | 0.00078 | 0.000349 | 0 | 0.0887 | 0.0072 | 0 | 0.9842 | 0.0033 | 0 | 0.000226 | 0.000304 | 0 | 0.00028 | 0.000356 | 0 |
| recency-a0.05-b00.2-B6-P0 | A | 3 | 3 | 0.314 | 0.0392 | 0 | 0.9973 | 0.000669 | 0 | 4.1615 | 0.5134 | 0 | 0.0216 | 0.0133 | 0 | 0.0933 | 0.0139 | 0 | 0.9762 | 0.0103 | 0 | 0.0012 | 0.0013 | 0 | 0.0012 | 0.0012 | 0 |
| recency-a0.05-b00.2-B6-P0 | B | 3 | 3 | 0.3018 | 0.029 | 0 | 0.9998 | 0.000124 | 0 | 0.9765 | 0.4243 | 0 | 0.0086 | 0.0045 | 0 | 0.0881 | 0.0096 | 0 | 0.9945 | 0.004 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.05-b00.2-B6-P0 | C | 3 | 3 | 0.2932 | 0.025 | 0 | 0.9997 | 0.000209 | 0 | 1.1721 | 0.7028 | 0 | 0.000675 | 0.000435 | 0 | 0.0851 | 0.008 | 0 | 0.9931 | 0.0025 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.05-b00.2-B6-P0 | D | 3 | 3 | 0.2925 | 0.0245 | 0 | 0.9997 | 0.000187 | 0 | 1.2512 | 0.564 | 0 | 0.000319 | 0.000214 | 0 | 0.085 | 0.0078 | 0 | 0.9926 | 0.0019 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.2-B6-P1 | A | 3 | 3 | 0.3126 | 0.0362 | 0 | 0.9981 | 0.0014 | 0 | 3.3738 | 1.275 | 0 | 0.0179 | 0.0101 | 0 | 0.0928 | 0.0128 | 0 | 0.9785 | 0.0135 | 0 | 0.00096 | 0.0015 | 0 | 0.000927 | 0.0014 | 0 |
| recency-a0.05-b00.2-B6-P1 | B | 3 | 3 | 0.3032 | 0.0286 | 0 | 0.9997 | 0.000286 | 0 | 1.226 | 0.6665 | 0 | 0.0073 | 0.0035 | 0 | 0.0885 | 0.0094 | 0 | 0.9936 | 0.0016 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0.05-b00.2-B6-P1 | C | 3 | 3 | 0.2954 | 0.025 | 0 | 0.9998 | 8.85e-05 | 0 | 1.1641 | 0.2574 | 0 | 0.000545 | 0.000239 | 0 | 0.0859 | 0.008 | 0 | 0.9937 | 0.0024 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0.05-b00.2-B6-P1 | D | 3 | 3 | 0.2948 | 0.0245 | 0 | 0.9997 | 0.000106 | 0 | 1.4217 | 0.2337 | 0 | 0.000337 | 8.99e-05 | 0 | 0.0857 | 0.0078 | 0 | 0.992 | 0.0034 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.2-Binf-P0 | A | 3 | 3 | 0.3131 | 0.0385 | 0 | 0.9976 | 0.00063 | 0 | 3.9392 | 0.5312 | 0 | 0.0203 | 0.013 | 0 | 0.093 | 0.0137 | 0 | 0.977 | 0.0084 | 0 | 0.0013 | 0.0012 | 0 | 0.0013 | 0.001 | 0 |
| recency-a0.05-b00.2-Binf-P0 | B | 3 | 3 | 0.301 | 0.029 | 0 | 0.9998 | 0.000337 | 0 | 0.941 | 0.9185 | 0 | 0.0083 | 0.0043 | 0 | 0.0879 | 0.0096 | 0 | 0.9939 | 0.006 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.05-b00.2-Binf-P0 | C | 3 | 3 | 0.2929 | 0.0246 | 0 | 0.9997 | 0.000244 | 0 | 1.286 | 0.6236 | 0 | 0.000379 | 4.43e-05 | 0 | 0.085 | 0.0079 | 0 | 0.9911 | 0.002 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.2-Binf-P0 | D | 3 | 3 | 0.2926 | 0.0246 | 0 | 0.9997 | 0.00019 | 0 | 1.4392 | 0.4119 | 0 | 0.000371 | 8.16e-05 | 0 | 0.085 | 0.0078 | 0 | 0.9898 | 0.0011 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.2-Binf-P1 | A | 3 | 3 | 0.3112 | 0.0367 | 0 | 0.9978 | 0.0014 | 0 | 3.5803 | 1.4579 | 0 | 0.0169 | 0.0097 | 0 | 0.0923 | 0.013 | 0 | 0.9774 | 0.013 | 0 | 0.0011 | 0.0014 | 0 | 0.0011 | 0.0013 | 0 |
| recency-a0.05-b00.2-Binf-P1 | B | 3 | 3 | 0.3014 | 0.0292 | 0 | 0.9996 | 0.000313 | 0 | 1.444 | 0.813 | 0 | 0.0069 | 0.0033 | 0 | 0.088 | 0.0096 | 0 | 0.9934 | 0.005 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0.05-b00.2-Binf-P1 | C | 3 | 3 | 0.2942 | 0.0259 | 0 | 0.9997 | 0.000159 | 0 | 1.2774 | 0.4148 | 0 | 0.000322 | 7.36e-05 | 0 | 0.0855 | 0.0083 | 0 | 0.9928 | 0.0012 | 0 | 1.24e-05 | 2.15e-05 | 0 | 1.48e-05 | 2.56e-05 | 0 |
| recency-a0.05-b00.2-Binf-P1 | D | 3 | 3 | 0.2939 | 0.0258 | 0 | 0.9996 | 7.85e-05 | 0 | 1.5219 | 0.1715 | 0 | 0.000307 | 0.000136 | 0 | 0.0855 | 0.0083 | 0 | 0.9913 | 0.001 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-B3-P0 | A | 3 | 3 | 0.317 | 0.0389 | 0 | 0.9969 | 0.0017 | 0 | 4.394 | 1.1529 | 0 | 0.0202 | 0.0107 | 0 | 0.0939 | 0.0131 | 0 | 0.9735 | 0.0154 | 0 | 0.0015 | 0.0021 | 0 | 0.0011 | 0.0012 | 0 |
| recency-a0.05-b00.8-B3-P0 | B | 3 | 3 | 0.3046 | 0.0287 | 0 | 0.999 | 0.0008 | 0 | 2.2392 | 1.4063 | 0 | 0.0091 | 0.004 | 0 | 0.0887 | 0.0094 | 0 | 0.9868 | 0.0102 | 0 | 3.58e-05 | 6.21e-05 | 0 | 5.33e-05 | 9.24e-05 | 0 |
| recency-a0.05-b00.8-B3-P0 | C | 3 | 3 | 0.2955 | 0.0244 | 0 | 0.999 | 0.0009 | 0 | 2.2734 | 1.571 | 0 | 0.000738 | 0.000679 | 0 | 0.0859 | 0.0077 | 0 | 0.9851 | 0.0094 | 0 | 0.000183 | 0.000308 | 0 | 0.000272 | 0.000459 | 0 |
| recency-a0.05-b00.8-B3-P0 | D | 3 | 3 | 0.2956 | 0.0245 | 0 | 0.9991 | 0.000772 | 0 | 2.1782 | 1.4217 | 0 | 0.00054 | 0.000501 | 0 | 0.0859 | 0.0078 | 0 | 0.9862 | 0.008 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.05-b00.8-B3-P1 | A | 3 | 3 | 0.3126 | 0.0402 | 0 | 0.9972 | 0.0028 | 0 | 3.8636 | 2.3196 | 0 | 0.0168 | 0.0079 | 0 | 0.0923 | 0.0136 | 0 | 0.9756 | 0.0199 | 0 | 0.0015 | 0.0022 | 0 | 0.001 | 0.0013 | 0 |
| recency-a0.05-b00.8-B3-P1 | B | 3 | 3 | 0.3042 | 0.0333 | 0 | 0.9982 | 0.0016 | 0 | 3.2144 | 1.4729 | 0 | 0.0083 | 0.0026 | 0 | 0.0886 | 0.0107 | 0 | 0.9786 | 0.0143 | 0 | 0.000903 | 0.0015 | 0 | 0.000846 | 0.0014 | 0 |
| recency-a0.05-b00.8-B3-P1 | C | 3 | 3 | 0.2961 | 0.0303 | 0 | 0.9983 | 0.0016 | 0 | 3.0259 | 1.6357 | 0 | 0.0011 | 0.0012 | 0 | 0.0859 | 0.0096 | 0 | 0.9788 | 0.0137 | 0 | 0.000907 | 0.0015 | 0 | 0.000851 | 0.0014 | 0 |
| recency-a0.05-b00.8-B3-P1 | D | 3 | 3 | 0.2961 | 0.0302 | 0 | 0.9984 | 0.0015 | 0 | 2.918 | 1.6344 | 0 | 0.000906 | 0.00097 | 0 | 0.0859 | 0.0096 | 0 | 0.9798 | 0.0129 | 0 | 0.000907 | 0.0015 | 0 | 0.000851 | 0.0014 | 0 |
| recency-a0.05-b00.8-B6-P0 | A | 3 | 3 | 0.3023 | 0.0376 | 0 | 0.9983 | 0.000402 | 0 | 3.2902 | 0.4077 | 0 | 0.0138 | 0.0092 | 0 | 0.0886 | 0.0128 | 0 | 0.9821 | 0.000916 | 0 | 0.000298 | 0.000256 | 0 | 0.000378 | 0.000285 | 0 |
| recency-a0.05-b00.8-B6-P0 | B | 3 | 3 | 0.294 | 0.0316 | 0 | 0.9994 | 0.000405 | 0 | 1.8496 | 0.7728 | 0 | 0.0064 | 0.0031 | 0 | 0.0852 | 0.0105 | 0 | 0.9897 | 0.0047 | 0 | 8.77e-05 | 0.000142 | 0 | 0.000129 | 0.000212 | 0 |
| recency-a0.05-b00.8-B6-P0 | C | 3 | 3 | 0.2874 | 0.0291 | 0 | 0.9997 | 0.000272 | 0 | 1.3371 | 0.6745 | 0 | 0.000614 | 0.000289 | 0 | 0.083 | 0.0093 | 0 | 0.9904 | 0.0028 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-B6-P0 | D | 3 | 3 | 0.2874 | 0.0285 | 0 | 0.9997 | 0.000288 | 0 | 1.3058 | 0.6782 | 0 | 0.000293 | 0.00012 | 0 | 0.083 | 0.0091 | 0 | 0.9914 | 0.0035 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-B6-P1 | A | 3 | 3 | 0.3018 | 0.0353 | 0 | 0.9988 | 0.000767 | 0 | 2.7367 | 0.9874 | 0 | 0.0107 | 0.0065 | 0 | 0.0884 | 0.0119 | 0 | 0.9847 | 0.0054 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.05-b00.8-B6-P1 | B | 3 | 3 | 0.2962 | 0.0313 | 0 | 0.9996 | 0.000345 | 0 | 1.557 | 0.8643 | 0 | 0.0055 | 0.0025 | 0 | 0.0859 | 0.0103 | 0 | 0.99 | 0.0029 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-B6-P1 | C | 3 | 3 | 0.2902 | 0.0295 | 0 | 0.9996 | 0.00018 | 0 | 1.6256 | 0.3472 | 0 | 0.000523 | 0.000152 | 0 | 0.0839 | 0.0094 | 0 | 0.9891 | 0.0015 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-B6-P1 | D | 3 | 3 | 0.2902 | 0.0291 | 0 | 0.9996 | 0.000216 | 0 | 1.5699 | 0.4214 | 0 | 0.000316 | 7.62e-05 | 0 | 0.0839 | 0.0093 | 0 | 0.9893 | 0.0015 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-Binf-P0 | A | 3 | 3 | 0.3009 | 0.0371 | 0 | 0.9986 | 0.0003 | 0 | 3.0744 | 0.3218 | 0 | 0.0137 | 0.0097 | 0 | 0.0882 | 0.0128 | 0 | 0.9834 | 0.0023 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.05-b00.8-Binf-P0 | B | 3 | 3 | 0.2926 | 0.0308 | 0 | 0.9995 | 0.000484 | 0 | 1.6072 | 1.1626 | 0 | 0.0064 | 0.0033 | 0 | 0.0848 | 0.0103 | 0 | 0.9892 | 0.0049 | 0 | 8.77e-05 | 0.000142 | 0 | 0.000129 | 0.000212 | 0 |
| recency-a0.05-b00.8-Binf-P0 | C | 3 | 3 | 0.2861 | 0.0279 | 0 | 0.9997 | 0.00029 | 0 | 1.2848 | 0.7009 | 0 | 0.00061 | 0.000306 | 0 | 0.0826 | 0.0089 | 0 | 0.9908 | 0.0029 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-Binf-P0 | D | 3 | 3 | 0.286 | 0.0272 | 0 | 0.9997 | 0.000312 | 0 | 1.296 | 0.7767 | 0 | 0.000275 | 0.000166 | 0 | 0.0825 | 0.0087 | 0 | 0.9913 | 0.0037 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.05-b00.8-Binf-P1 | A | 3 | 3 | 0.2998 | 0.034 | 0 | 0.9991 | 0.000506 | 0 | 2.2904 | 0.7925 | 0 | 0.0103 | 0.0064 | 0 | 0.0877 | 0.0115 | 0 | 0.9857 | 0.0054 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.05-b00.8-Binf-P1 | B | 3 | 3 | 0.2943 | 0.0296 | 0 | 0.9993 | 0.000301 | 0 | 2.0885 | 0.4738 | 0 | 0.0053 | 0.0025 | 0 | 0.0852 | 0.0097 | 0 | 0.9901 | 0.000514 | 0 | 9.62e-05 | 0.000136 | 0 | 0.00014 | 0.000205 | 0 |
| recency-a0.05-b00.8-Binf-P1 | C | 3 | 3 | 0.2888 | 0.0282 | 0 | 0.9996 | 8.75e-05 | 0 | 1.5839 | 0.1856 | 0 | 0.000472 | 0.000246 | 0 | 0.0834 | 0.009 | 0 | 0.9895 | 0.000954 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.05-b00.8-Binf-P1 | D | 3 | 3 | 0.2887 | 0.0276 | 0 | 0.9997 | 0.000137 | 0 | 1.4137 | 0.3024 | 0 | 0.000251 | 5.76e-05 | 0 | 0.0833 | 0.0088 | 0 | 0.9903 | 0.0023 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.3-b00.2-B3-P0 | A | 3 | 3 | 0.3336 | 0.0396 | 0 | 0.9971 | 0.000796 | 0 | 4.3352 | 0.6136 | 0 | 0.0424 | 0.0249 | 0 | 0.1001 | 0.014 | 0 | 0.9758 | 0.0059 | 0 | 0.0013 | 0.0013 | 0 | 0.0013 | 0.0012 | 0 |
| recency-a0.3-b00.2-B3-P0 | B | 3 | 3 | 0.3138 | 0.0281 | 0 | 0.9995 | 0.000546 | 0 | 1.6416 | 0.946 | 0 | 0.0204 | 0.0118 | 0 | 0.0922 | 0.0086 | 0 | 0.9905 | 0.0076 | 0 | 0.000188 | 0.000326 | 0 | 0.00026 | 0.000451 | 0 |
| recency-a0.3-b00.2-B3-P0 | C | 3 | 3 | 0.2934 | 0.0207 | 0 | 0.9998 | 0.000153 | 0 | 1.1757 | 0.4278 | 0 | 0.000654 | 0.000741 | 0 | 0.0849 | 0.006 | 0 | 0.9925 | 0.0019 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.2-B3-P0 | D | 3 | 3 | 0.2931 | 0.0204 | 0 | 0.9998 | 0.000151 | 0 | 1.0756 | 0.4609 | 0 | 0.000144 | 9.46e-05 | 0 | 0.0847 | 0.0057 | 0 | 0.9935 | 0.0015 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.2-B3-P1 | A | 3 | 3 | 0.3257 | 0.042 | 0 | 0.9971 | 0.000563 | 0 | 4.3558 | 0.4231 | 0 | 0.0368 | 0.0223 | 0 | 0.0975 | 0.0146 | 0 | 0.9758 | 0.0087 | 0 | 0.0012 | 0.0013 | 0 | 0.0012 | 0.0011 | 0 |
| recency-a0.3-b00.2-B3-P1 | B | 3 | 3 | 0.3115 | 0.0326 | 0 | 0.9993 | 0.000719 | 0 | 1.8759 | 1.0928 | 0 | 0.0193 | 0.0114 | 0 | 0.0915 | 0.0104 | 0 | 0.9907 | 0.0073 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B3-P1 | C | 3 | 3 | 0.2926 | 0.0229 | 0 | 0.9996 | 0.000346 | 0 | 1.3856 | 0.8251 | 0 | 0.0008 | 0.000926 | 0 | 0.0847 | 0.0068 | 0 | 0.9915 | 0.0063 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B3-P1 | D | 3 | 3 | 0.292 | 0.0224 | 0 | 0.9997 | 0.000329 | 0 | 1.3102 | 0.8201 | 0 | 0.000226 | 0.000191 | 0 | 0.0845 | 0.0066 | 0 | 0.9921 | 0.0055 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B6-P0 | A | 3 | 3 | 0.3093 | 0.0398 | 0 | 0.9979 | 0.000676 | 0 | 3.6954 | 0.6089 | 0 | 0.0235 | 0.0156 | 0 | 0.0912 | 0.0138 | 0 | 0.9806 | 0.0013 | 0 | 0.000472 | 0.000555 | 0 | 0.000585 | 0.000642 | 0 |
| recency-a0.3-b00.2-B6-P0 | B | 3 | 3 | 0.2978 | 0.0302 | 0 | 0.9998 | 0.000197 | 0 | 1.0183 | 0.6147 | 0 | 0.0124 | 0.0063 | 0 | 0.0864 | 0.0094 | 0 | 0.9942 | 0.0034 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B6-P0 | C | 3 | 3 | 0.2837 | 0.0241 | 0 | 0.9998 | 8.83e-05 | 0 | 1.126 | 0.2429 | 0 | 0.000115 | 0.000115 | 0 | 0.0815 | 0.0069 | 0 | 0.9935 | 0.0028 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B6-P0 | D | 3 | 3 | 0.2838 | 0.0242 | 0 | 0.9998 | 0.0001 | 0 | 1.1416 | 0.2704 | 0 | 0.000101 | 9.23e-05 | 0 | 0.0815 | 0.007 | 0 | 0.9933 | 0.0029 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-B6-P1 | A | 3 | 3 | 0.3017 | 0.0369 | 0 | 0.9985 | 0.000652 | 0 | 3.0423 | 0.7515 | 0 | 0.0196 | 0.0124 | 0 | 0.0885 | 0.0127 | 0 | 0.9858 | 0.0055 | 0 | 0.000298 | 0.000256 | 0 | 0.000378 | 0.000285 | 0 |
| recency-a0.3-b00.2-B6-P1 | B | 3 | 3 | 0.2944 | 0.0317 | 0 | 0.9996 | 0.000331 | 0 | 1.5628 | 0.715 | 0 | 0.0115 | 0.0062 | 0 | 0.085 | 0.0098 | 0 | 0.9914 | 0.0028 | 0 | 9.62e-05 | 0.000136 | 0 | 0.00014 | 0.000205 | 0 |
| recency-a0.3-b00.2-B6-P1 | C | 3 | 3 | 0.282 | 0.0257 | 0 | 0.9998 | 0.000213 | 0 | 0.9419 | 0.6257 | 0 | 0.000295 | 0.000184 | 0 | 0.0808 | 0.0076 | 0 | 0.9939 | 0.002 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.3-b00.2-B6-P1 | D | 3 | 3 | 0.2821 | 0.026 | 0 | 0.9997 | 0.000213 | 0 | 1.3448 | 0.5941 | 0 | 0.000228 | 8.52e-05 | 0 | 0.0808 | 0.0078 | 0 | 0.9932 | 0.0013 | 0 | 0.0001 | 0.000133 | 0 | 0.000144 | 0.000202 | 0 |
| recency-a0.3-b00.2-Binf-P0 | A | 3 | 3 | 0.3047 | 0.0388 | 0 | 0.998 | 0.0012 | 0 | 3.4711 | 1.1478 | 0 | 0.0231 | 0.0155 | 0 | 0.0895 | 0.0136 | 0 | 0.9815 | 0.0053 | 0 | 0.000406 | 0.000613 | 0 | 0.000494 | 0.000722 | 0 |
| recency-a0.3-b00.2-Binf-P0 | B | 3 | 3 | 0.2941 | 0.0277 | 0 | 0.9999 | 0.000101 | 0 | 0.7868 | 0.387 | 0 | 0.012 | 0.0057 | 0 | 0.0849 | 0.0086 | 0 | 0.9961 | 0.0012 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | C | 3 | 3 | 0.2801 | 0.0222 | 0 | 0.9997 | 0.000212 | 0 | 1.2872 | 0.5422 | 0 | 0.000233 | 0.000122 | 0 | 0.08 | 0.0062 | 0 | 0.9916 | 0.0073 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P0 | D | 3 | 3 | 0.28 | 0.0222 | 0 | 0.9997 | 0.000186 | 0 | 1.2959 | 0.4562 | 0 | 0.000138 | 0.000118 | 0 | 0.08 | 0.0062 | 0 | 0.9915 | 0.0072 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.2-Binf-P1 | A | 3 | 3 | 0.2976 | 0.0337 | 0 | 0.9988 | 0.000519 | 0 | 2.7264 | 0.5934 | 0 | 0.0188 | 0.0113 | 0 | 0.0871 | 0.0116 | 0 | 0.9844 | 0.0043 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.3-b00.2-Binf-P1 | B | 3 | 3 | 0.2915 | 0.0274 | 0 | 0.9995 | 0.000445 | 0 | 1.7545 | 0.8763 | 0 | 0.0112 | 0.0053 | 0 | 0.0838 | 0.0083 | 0 | 0.9915 | 0.0034 | 0 | 0.0001 | 0.000133 | 0 | 0.000144 | 0.000202 | 0 |
| recency-a0.3-b00.2-Binf-P1 | C | 3 | 3 | 0.2787 | 0.0219 | 0 | 0.9999 | 0.000124 | 0 | 0.8748 | 0.4647 | 0 | 0.000271 | 0.000225 | 0 | 0.0795 | 0.0061 | 0 | 0.9942 | 0.0037 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.2-Binf-P1 | D | 3 | 3 | 0.2788 | 0.0221 | 0 | 0.9999 | 0.000101 | 0 | 0.8594 | 0.4124 | 0 | 0.000146 | 8.81e-05 | 0 | 0.0796 | 0.0063 | 0 | 0.9945 | 0.0032 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B3-P0 | A | 3 | 3 | 0.3312 | 0.0411 | 0 | 0.9974 | 0.000484 | 0 | 4.1355 | 0.3872 | 0 | 0.04 | 0.0228 | 0 | 0.0992 | 0.0144 | 0 | 0.9761 | 0.0071 | 0 | 0.0014 | 0.0012 | 0 | 0.0015 | 0.000998 | 0 |
| recency-a0.3-b00.8-B3-P0 | B | 3 | 3 | 0.3124 | 0.0298 | 0 | 0.9994 | 0.000663 | 0 | 1.7028 | 1.1614 | 0 | 0.02 | 0.0112 | 0 | 0.0918 | 0.0093 | 0 | 0.9905 | 0.008 | 0 | 0.000187 | 0.000325 | 0 | 0.000259 | 0.000449 | 0 |
| recency-a0.3-b00.8-B3-P0 | C | 3 | 3 | 0.2921 | 0.0212 | 0 | 0.9997 | 0.000218 | 0 | 1.2504 | 0.549 | 0 | 0.000563 | 0.000569 | 0 | 0.0844 | 0.0061 | 0 | 0.9913 | 0.0035 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B3-P0 | D | 3 | 3 | 0.2918 | 0.0212 | 0 | 0.9997 | 0.000223 | 0 | 1.2765 | 0.5551 | 0 | 0.000171 | 8.44e-05 | 0 | 0.0842 | 0.006 | 0 | 0.9913 | 0.0035 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B3-P1 | A | 3 | 3 | 0.3233 | 0.0435 | 0 | 0.9971 | 0.000981 | 0 | 4.2874 | 0.7249 | 0 | 0.0343 | 0.0206 | 0 | 0.0966 | 0.015 | 0 | 0.9739 | 0.0103 | 0 | 0.0011 | 0.0013 | 0 | 0.0011 | 0.0012 | 0 |
| recency-a0.3-b00.8-B3-P1 | B | 3 | 3 | 0.3102 | 0.0344 | 0 | 0.9993 | 0.000773 | 0 | 1.8326 | 1.2625 | 0 | 0.0189 | 0.011 | 0 | 0.0911 | 0.0112 | 0 | 0.9908 | 0.008 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.8-B3-P1 | C | 3 | 3 | 0.2913 | 0.0239 | 0 | 0.9996 | 0.000421 | 0 | 1.5061 | 0.8747 | 0 | 0.000722 | 0.000766 | 0 | 0.0842 | 0.0072 | 0 | 0.9909 | 0.0058 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B3-P1 | D | 3 | 3 | 0.2907 | 0.0237 | 0 | 0.9996 | 0.000425 | 0 | 1.4777 | 0.8788 | 0 | 0.000249 | 0.000196 | 0 | 0.084 | 0.0071 | 0 | 0.9911 | 0.0058 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B6-P0 | A | 3 | 3 | 0.3102 | 0.0406 | 0 | 0.9979 | 0.000682 | 0 | 3.6788 | 0.6299 | 0 | 0.0239 | 0.0157 | 0 | 0.0916 | 0.014 | 0 | 0.9806 | 0.0013 | 0 | 0.000533 | 0.000662 | 0 | 0.000659 | 0.000769 | 0 |
| recency-a0.3-b00.8-B6-P0 | B | 3 | 3 | 0.2983 | 0.0309 | 0 | 0.9998 | 0.000211 | 0 | 1.1304 | 0.5484 | 0 | 0.0125 | 0.0067 | 0 | 0.0867 | 0.0097 | 0 | 0.9926 | 0.0045 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.8-B6-P0 | C | 3 | 3 | 0.284 | 0.0244 | 0 | 0.9998 | 6.57e-05 | 0 | 1.1287 | 0.1867 | 0 | 0.00017 | 0.000176 | 0 | 0.0816 | 0.0071 | 0 | 0.9933 | 0.0021 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B6-P0 | D | 3 | 3 | 0.284 | 0.0245 | 0 | 0.9998 | 7.48e-05 | 0 | 1.1467 | 0.2067 | 0 | 9.47e-05 | 8.03e-05 | 0 | 0.0816 | 0.0071 | 0 | 0.993 | 0.002 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-B6-P1 | A | 3 | 3 | 0.3027 | 0.0378 | 0 | 0.9984 | 0.000502 | 0 | 3.2544 | 0.5129 | 0 | 0.0201 | 0.0128 | 0 | 0.0889 | 0.0129 | 0 | 0.9816 | 0.000931 | 0 | 0.000359 | 0.000361 | 0 | 0.000451 | 0.000411 | 0 |
| recency-a0.3-b00.8-B6-P1 | B | 3 | 3 | 0.2951 | 0.0325 | 0 | 0.9994 | 0.000106 | 0 | 1.9613 | 0.1803 | 0 | 0.0118 | 0.0067 | 0 | 0.0853 | 0.0102 | 0 | 0.9888 | 0.0014 | 0 | 0.0001 | 0.000133 | 0 | 0.000144 | 0.000202 | 0 |
| recency-a0.3-b00.8-B6-P1 | C | 3 | 3 | 0.2822 | 0.026 | 0 | 0.9998 | 0.000131 | 0 | 1.068 | 0.385 | 0 | 0.000386 | 0.000258 | 0 | 0.0809 | 0.0078 | 0 | 0.9946 | 0.000735 | 0 | 1.62e-05 | 2.81e-05 | 0 | 1.93e-05 | 3.35e-05 | 0 |
| recency-a0.3-b00.8-B6-P1 | D | 3 | 3 | 0.2824 | 0.0263 | 0 | 0.9997 | 0.000182 | 0 | 1.3171 | 0.5032 | 0 | 0.00023 | 7.35e-05 | 0 | 0.0809 | 0.0079 | 0 | 0.9933 | 0.0011 | 0 | 0.0001 | 0.000133 | 0 | 0.000144 | 0.000202 | 0 |
| recency-a0.3-b00.8-Binf-P0 | A | 3 | 3 | 0.3043 | 0.0384 | 0 | 0.9983 | 0.0011 | 0 | 3.2646 | 1.095 | 0 | 0.0225 | 0.015 | 0 | 0.0893 | 0.0134 | 0 | 0.9822 | 0.0047 | 0 | 0.000406 | 0.000613 | 0 | 0.000494 | 0.000722 | 0 |
| recency-a0.3-b00.8-Binf-P0 | B | 3 | 3 | 0.2936 | 0.0278 | 0 | 0.9999 | 9.4e-05 | 0 | 0.7193 | 0.3736 | 0 | 0.0117 | 0.0057 | 0 | 0.0848 | 0.0086 | 0 | 0.9964 | 0.003 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P0 | C | 3 | 3 | 0.2801 | 0.0222 | 0 | 0.9997 | 0.000199 | 0 | 1.2646 | 0.5524 | 0 | 0.000238 | 0.000141 | 0 | 0.08 | 0.0062 | 0 | 0.9914 | 0.0064 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-Binf-P0 | D | 3 | 3 | 0.28 | 0.0222 | 0 | 0.9997 | 0.00015 | 0 | 1.2674 | 0.4135 | 0 | 0.000108 | 7.77e-05 | 0 | 0.08 | 0.0063 | 0 | 0.9928 | 0.0043 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| recency-a0.3-b00.8-Binf-P1 | A | 3 | 3 | 0.2973 | 0.0335 | 0 | 0.999 | 0.000628 | 0 | 2.5493 | 0.7493 | 0 | 0.0183 | 0.0109 | 0 | 0.0869 | 0.0115 | 0 | 0.9862 | 0.006 | 0 | 3.97e-05 | 5.9e-05 | 0 | 5.79e-05 | 8.87e-05 | 0 |
| recency-a0.3-b00.8-Binf-P1 | B | 3 | 3 | 0.2911 | 0.0275 | 0 | 0.9995 | 0.00055 | 0 | 1.6648 | 1.114 | 0 | 0.0109 | 0.0053 | 0 | 0.0838 | 0.0084 | 0 | 0.9928 | 0.0052 | 0 | 0.0001 | 0.000133 | 0 | 0.000144 | 0.000202 | 0 |
| recency-a0.3-b00.8-Binf-P1 | C | 3 | 3 | 0.2786 | 0.0219 | 0 | 0.9999 | 0.000103 | 0 | 0.8108 | 0.4041 | 0 | 0.000251 | 0.000203 | 0 | 0.0795 | 0.0062 | 0 | 0.9947 | 0.0038 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| recency-a0.3-b00.8-Binf-P1 | D | 3 | 3 | 0.2788 | 0.0222 | 0 | 0.9999 | 8.8e-05 | 0 | 0.813 | 0.366 | 0 | 0.000113 | 4.43e-05 | 0 | 0.0796 | 0.0063 | 0 | 0.9947 | 0.0028 | 0 | 3.83e-06 | 6.64e-06 | 0 | 4.56e-06 | 7.91e-06 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | A | 3 | 3 | 0.1226 | 0.0303 | 0 | 0.9531 | 0.0167 | 0 | 17.4118 | 3.3695 | 0 | 0.1226 | 0.0303 | 0 | 0.0285 | 0.0104 | 0 | 0.9084 | 0.0288 | 0 | 0.0062 | 0.0043 | 0 | 0.0067 | 0.0041 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | B | 3 | 3 | 0.0824 | 0.0258 | 0 | 0.9911 | 0.0064 | 0 | 7.2006 | 3.2457 | 0 | 0.0824 | 0.0258 | 0 | 0.0211 | 0.0078 | 0 | 0.9565 | 0.0267 | 0 | 0.0023 | 0.0024 | 0 | 0.0022 | 0.0018 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | C | 3 | 3 | 0.1157 | 0.0251 | 0 | 0.9545 | 0.0158 | 0 | 17.1525 | 3.2043 | 0 | 0.1157 | 0.0251 | 0 | 0.0246 | 0.0091 | 0 | 0.9093 | 0.0283 | 0 | 0.0056 | 0.0034 | 0 | 0.0058 | 0.003 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | D | 3 | 3 | 0.1403 | 0.0352 | 0 | 0.9456 | 0.0307 | 0 | 18.3273 | 6.1775 | 0 | 0.1403 | 0.0352 | 0 | 0.0315 | 0.0115 | 0 | 0.9046 | 0.0399 | 0 | 0.0068 | 0.0051 | 0 | 0.0068 | 0.005 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | A | 3 | 3 | 0.1184 | 0.0283 | 0 | 0.9549 | 0.0159 | 0 | 17.0664 | 3.26 | 0 | 0.1184 | 0.0283 | 0 | 0.0271 | 0.0097 | 0 | 0.9085 | 0.0286 | 0 | 0.0062 | 0.0043 | 0 | 0.0067 | 0.0041 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | B | 3 | 3 | 0.0806 | 0.0248 | 0 | 0.9919 | 0.0059 | 0 | 6.9118 | 2.8473 | 0 | 0.0806 | 0.0248 | 0 | 0.0205 | 0.0077 | 0 | 0.9586 | 0.0261 | 0 | 0.0024 | 0.0024 | 0 | 0.0023 | 0.0017 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | C | 3 | 3 | 0.114 | 0.0252 | 0 | 0.9561 | 0.0153 | 0 | 16.8451 | 3.1378 | 0 | 0.114 | 0.0252 | 0 | 0.0245 | 0.0082 | 0 | 0.9091 | 0.0284 | 0 | 0.0057 | 0.0044 | 0 | 0.0061 | 0.004 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | D | 3 | 3 | 0.1417 | 0.0364 | 0 | 0.9488 | 0.0258 | 0 | 17.9283 | 5.1804 | 0 | 0.1417 | 0.0364 | 0 | 0.0321 | 0.0122 | 0 | 0.9055 | 0.0379 | 0 | 0.0068 | 0.0051 | 0 | 0.0068 | 0.005 | 0 |


## [exploratory] C vs A, all cells and metrics (positive = C better)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | A | 0.0065 | 0.0023 | 0.0107 | 3 | yes | 0.000835 | 0.000504 | 0.0014 | 3 | yes | 1.4654 | 1.2976 | 1.7704 | 3 | yes | 0.0053 | 0.0017 | 0.0087 | 3 | yes | 0.0029 | 0.000922 | 0.0044 | 3 | yes | 0.0065 | 0.0039 | 0.0088 | 3 | yes | 0.000229 | -3.72e-05 | 0.000725 | 1 | yes | 0.000345 | -4.43e-05 | 0.0011 | 1 | yes |
| betabern-s2-m00.2-Binf-P1 | A | 0.0045 | 0.0022 | 0.0059 | 3 | yes | 0.000721 | 0.000131 | 0.0016 | 3 | yes | 1.0854 | 0.3522 | 1.6199 | 3 | yes | 0.0033 | 0.0017 | 0.0042 | 3 | yes | 0.0022 | 0.000901 | 0.003 | 3 | yes | 0.0068 | 0.000491 | 0.0121 | 3 | yes | 0.000882 | -2.57e-05 | 0.0027 | 1 | yes | 0.000822 | -3.06e-05 | 0.0025 | 1 | yes |
| betabern-s2-m00.5-Binf-P0 | A | 0.0063 | 0.0021 | 0.0086 | 3 | yes | 0.00093 | 0.000496 | 0.0017 | 3 | yes | 1.4509 | 1.0777 | 1.9402 | 3 | yes | 0.0048 | 0.0017 | 0.0079 | 3 | yes | 0.0029 | 0.000861 | 0.0043 | 3 | yes | 0.0061 | -0.000491 | 0.0105 | 2 | yes | 0.000546 | -3.72e-05 | 0.0017 | 1 | yes | 0.000817 | -4.43e-05 | 0.0025 | 1 | yes |
| betabern-s2-m00.5-Binf-P1 | A | 0.0042 | 0.0023 | 0.0061 | 3 | yes | 0.001 | 0.000211 | 0.0023 | 3 | yes | 1.4163 | 0.6875 | 2.0117 | 3 | yes | 0.003 | 0.0018 | 0.0038 | 3 | yes | 0.002 | 0.000957 | 0.0033 | 3 | yes | 0.0092 | 0.0034 | 0.0152 | 3 | yes | 0.000842 | -3.72e-05 | 0.0026 | 1 | yes | 0.000764 | -4.43e-05 | 0.0023 | 1 | yes |
| betabern-s2-m00.8-Binf-P0 | A | 0.007 | 0.0023 | 0.0104 | 3 | yes | 0.000917 | 0.000454 | 0.0017 | 3 | yes | 1.3583 | 0.9981 | 1.7398 | 3 | yes | 0.0055 | 0.0018 | 0.0088 | 3 | yes | 0.0031 | 0.000928 | 0.0043 | 3 | yes | 0.0066 | 0 | 0.011 | 2 | yes | 0.000878 | -3.72e-05 | 0.0027 | 1 | yes | 0.000817 | -4.43e-05 | 0.0025 | 1 | yes |
| betabern-s2-m00.8-Binf-P1 | A | 0.0051 | 0.0022 | 0.0075 | 3 | yes | 0.000988 | 0.000246 | 0.0022 | 3 | yes | 1.2682 | 0.739 | 1.7828 | 3 | yes | 0.0034 | 0.0018 | 0.0046 | 3 | yes | 0.0024 | 0.000929 | 0.0039 | 3 | yes | 0.0086 | 0.0034 | 0.0137 | 3 | yes | 0.000735 | -3.72e-05 | 0.0022 | 1 | yes | 0.000603 | -4.43e-05 | 0.0019 | 1 | yes |
| betabern-s20-m00.2-Binf-P0 | A | 0.0091 | 0.0028 | 0.0146 | 3 | yes | 0.001 | 0.000513 | 0.0017 | 3 | yes | 1.6525 | 1.0026 | 2.4158 | 3 | yes | 0.0072 | 0.0026 | 0.0116 | 3 | yes | 0.004 | 0.001 | 0.0059 | 3 | yes | 0.0087 | 0.000491 | 0.0152 | 3 | yes | 0.000229 | -3.72e-05 | 0.000725 | 1 | yes | 0.000345 | -4.43e-05 | 0.0011 | 1 | yes |
| betabern-s20-m00.2-Binf-P1 | A | 0.0076 | 0.0029 | 0.0125 | 3 | yes | 0.000994 | 3.3e-05 | 0.0022 | 3 | yes | 1.4816 | 0.0734 | 2.7687 | 3 | yes | 0.0063 | 0.0028 | 0.0087 | 3 | yes | 0.0035 | 0.0011 | 0.0053 | 3 | yes | 0.0095 | -0.0034 | 0.0215 | 2 | yes | 0.000878 | -3.72e-05 | 0.0027 | 1 | yes | 0.000817 | -4.43e-05 | 0.0025 | 1 | yes |
| betabern-s20-m00.5-Binf-P0 | A | 0.0061 | 0.0021 | 0.0103 | 3 | yes | 0.000585 | 0.000445 | 0.000679 | 3 | yes | 1.2851 | 1.0019 | 1.5752 | 3 | yes | 0.0044 | 0.001 | 0.0076 | 3 | yes | 0.0027 | 0.000832 | 0.0042 | 3 | yes | 0.0086 | 0.0059 | 0.0116 | 3 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.5-Binf-P1 | A | 0.0048 | 0.0021 | 0.0065 | 3 | yes | 0.000858 | 0.000362 | 0.0018 | 3 | yes | 1.5071 | 1.1445 | 1.9986 | 3 | yes | 0.0032 | 0.0014 | 0.0041 | 3 | yes | 0.0022 | 0.000919 | 0.0029 | 3 | yes | 0.0078 | 0.0039 | 0.0137 | 3 | yes | 0.000895 | 0 | 0.0027 | 2 | yes | 0.000836 | 0 | 0.0025 | 2 | yes |
| betabern-s20-m00.8-Binf-P0 | A | 0.0036 | 0.002 | 0.0064 | 3 | yes | 0.000335 | 0.000185 | 0.000497 | 3 | yes | 0.8143 | 0.4805 | 1.1432 | 3 | yes | 0.0022 | -1.66e-05 | 0.0047 | 2 | yes | 0.0016 | 0.00069 | 0.0026 | 3 | yes | 0.0046 | 0.0021 | 0.0089 | 3 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| betabern-s20-m00.8-Binf-P1 | A | 0.0023 | 0.0014 | 0.0028 | 3 | yes | 0.000196 | 0.000158 | 0.000259 | 3 | yes | 0.5183 | 0.3708 | 0.6831 | 3 | yes | 0.0011 | 0.000444 | 0.0016 | 3 | yes | 0.0011 | 0.000484 | 0.0015 | 3 | yes | 0.0024 | 0.0021 | 0.0026 | 3 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| lapse-s2-m00.5-Binf-P0 | A | 0.0072 | 0.0034 | 0.0121 | 3 | yes | 0.0012 | 0.000725 | 0.0017 | 3 | yes | 1.5698 | 1.2434 | 1.891 | 3 | yes | 0.0038 | 0.0021 | 0.0063 | 3 | yes | 0.0032 | 0.000952 | 0.0052 | 3 | yes | 0.0082 | 0.0064 | 0.0105 | 3 | yes | 0.0011 | 0 | 0.0027 | 2 | yes | 0.001 | 0 | 0.0025 | 2 | yes |
| lapse-s2-m00.5-Binf-P1 | A | 0.0049 | 0.003 | 0.0063 | 3 | yes | 0.0013 | 0.000608 | 0.0023 | 3 | yes | 1.5959 | 1.215 | 2.3085 | 3 | yes | 0.0026 | 0.002 | 0.0031 | 3 | yes | 0.0023 | 0.000984 | 0.0031 | 3 | yes | 0.0079 | 0.0034 | 0.0147 | 3 | yes | 0.000842 | -3.72e-05 | 0.0026 | 1 | yes | 0.000764 | -4.43e-05 | 0.0023 | 1 | yes |
| recency-a0-b00.2-B3-P0 | A | -0.000377 | -0.000834 | 7.69e-11 | 1 | yes | -1.38e-06 | -1.45e-05 | 1.04e-05 | 2 | yes | -0.0187 | -0.078 | 0.0218 | 2 | yes | -0.00021 | -0.000563 | 3.09e-11 | 1 | yes | -3.83e-05 | -7.48e-05 | 2.48e-11 | 1 | yes | 0.000155 | -0.000517 | 0.000981 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B3-P1 | A | -0.000112 | -0.000337 | 2.63e-11 | 1 | yes | -1.95e-05 | -5.84e-05 | -2.08e-11 | 0 | yes | -0.0479 | -0.1436 | -6.85e-08 | 0 | yes | -6.34e-05 | -0.00019 | 7.07e-11 | 1 | yes | 1.18e-05 | -1.09e-10 | 3.54e-05 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P0 | A | -0.000141 | -0.000214 | -3.04e-11 | 0 | yes | 5.67e-05 | -2.45e-06 | 0.000173 | 1 | yes | 0.0554 | -0.0412 | 0.2075 | 1 | yes | -2.78e-05 | -0.000107 | 2.39e-05 | 1 | yes | -4.91e-06 | -2.54e-05 | 1.07e-05 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P1 | A | -3.33e-06 | -9.98e-06 | 1.22e-13 | 1 | yes | 1.44e-11 | -5.41e-11 | 1.17e-10 | 1 | yes | -1.18e-07 | -3.69e-07 | 1.16e-07 | 1 | yes | 4.56e-07 | -1.84e-10 | 1.37e-06 | 2 | yes | 2.35e-06 | -3.06e-10 | 7.04e-06 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P0 | A | -7.59e-05 | -0.000228 | 2.86e-11 | 1 | yes | -6.33e-06 | -1.9e-05 | 1.07e-10 | 1 | yes | -0.0454 | -0.1362 | 2.19e-07 | 1 | yes | -4.64e-05 | -0.000139 | 4.38e-11 | 1 | yes | 3.96e-06 | -6.81e-11 | 1.19e-05 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P1 | A | 1e-09 | -9.39e-10 | 3.83e-09 | 2 | yes | 4.58e-09 | -1.48e-10 | 1.31e-08 | 2 | yes | 8.17e-06 | -2.79e-07 | 2.19e-05 | 2 | yes | 3.85e-09 | -8.29e-10 | 1.18e-08 | 2 | yes | 7.62e-10 | -5.06e-10 | 2.3e-09 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P0 | A | 2.35e-05 | -5.52e-10 | 7.05e-05 | 1 | yes | -2.42e-05 | -7.26e-05 | 1.86e-09 | 2 | yes | -0.1138 | -0.3415 | 2.8e-06 | 2 | yes | -7.77e-06 | -2.33e-05 | 3.48e-10 | 1 | yes | -2.41e-06 | -7.23e-06 | -1.38e-10 | 0 | yes | -0.000876 | -0.0026 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P1 | A | 3.24e-05 | 1.51e-10 | 9.72e-05 | 3 | yes | -7.27e-05 | -0.000218 | 7.75e-11 | 1 | yes | -0.1515 | -0.4545 | 1.2e-07 | 1 | yes | -3.07e-05 | -9.22e-05 | 4.82e-11 | 1 | yes | -1.61e-06 | -4.83e-06 | 8e-11 | 1 | yes | -0.0023 | -0.0068 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P0 | A | 4.35e-05 | -2.35e-11 | 0.00013 | 2 | yes | -8.47e-06 | -2.54e-05 | 5.59e-11 | 1 | yes | -0.0715 | -0.2145 | 1.08e-07 | 1 | yes | -9.13e-06 | -2.74e-05 | 4.13e-11 | 2 | yes | 8.17e-06 | -5e-12 | 2.45e-05 | 2 | yes | -0.000525 | -0.0016 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P1 | A | 4.5e-05 | -2.29e-08 | 0.000135 | 1 | yes | -5.44e-05 | -0.000163 | -1.26e-11 | 0 | yes | -0.1347 | -0.4041 | -2.84e-08 | 0 | yes | -4.08e-05 | -0.000122 | 3.01e-09 | 2 | yes | 5.48e-06 | -7.6e-09 | 1.65e-05 | 1 | yes | -0.000525 | -0.0016 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P0 | A | 4.51e-05 | -6.58e-08 | 0.000135 | 1 | yes | -4.94e-06 | -1.48e-05 | 1.08e-09 | 1 | yes | -0.0754 | -0.2261 | 2.06e-06 | 1 | yes | -1.01e-05 | -3.03e-05 | 3.33e-10 | 1 | yes | 9.03e-06 | -2.15e-08 | 2.71e-05 | 1 | yes | -0.000876 | -0.0026 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P1 | A | 4.07e-05 | -9.09e-10 | 0.000122 | 1 | yes | -6.43e-05 | -0.000193 | 1.11e-10 | 1 | yes | -0.1972 | -0.5916 | 2.47e-07 | 1 | yes | -4.27e-05 | -0.000128 | 5.66e-10 | 2 | yes | 1.27e-06 | -3.21e-10 | 3.82e-06 | 1 | yes | -0.000876 | -0.0026 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P0 | A | 0.0318 | 0.0089 | 0.0492 | 3 | yes | 0.0029 | 0.0018 | 0.0053 | 3 | yes | 2.4609 | 1.7795 | 3.5539 | 3 | yes | 0.0319 | 0.0118 | 0.0429 | 3 | yes | 0.0123 | 0.0029 | 0.0186 | 3 | yes | 0.0128 | 0.0052 | 0.0273 | 3 | yes | 0.0016 | 0.0005 | 0.0037 | 3 | yes | 0.0011 | 0.000596 | 0.0021 | 3 | yes |
| recency-a0.05-b00.2-B3-P1 | A | 0.0264 | 0.0082 | 0.0432 | 3 | yes | 0.0025 | -0.000479 | 0.0065 | 2 | yes | 1.7686 | -0.7293 | 4.3217 | 2 | yes | 0.0271 | 0.0108 | 0.0355 | 3 | yes | 0.0104 | 0.0029 | 0.0166 | 3 | yes | 0.0101 | -0.0054 | 0.031 | 2 | yes | 0.0014 | -0.000299 | 0.0042 | 2 | yes | 0.00088 | -0.000356 | 0.0027 | 2 | yes |
| recency-a0.05-b00.2-B6-P0 | A | 0.0208 | 0.0058 | 0.037 | 3 | yes | 0.0024 | 0.0021 | 0.003 | 3 | yes | 2.9895 | 2.4563 | 3.3966 | 3 | yes | 0.021 | 0.0066 | 0.032 | 3 | yes | 0.0082 | 0.0018 | 0.0143 | 3 | yes | 0.017 | 0.0114 | 0.0263 | 3 | yes | 0.0011 | 0.000197 | 0.0027 | 3 | yes | 0.0012 | 0.000272 | 0.0025 | 3 | yes |
| recency-a0.05-b00.2-B6-P1 | A | 0.0172 | 0.0052 | 0.0311 | 3 | yes | 0.0017 | 0.00063 | 0.0031 | 3 | yes | 2.2097 | 1.3332 | 3.3496 | 3 | yes | 0.0174 | 0.0061 | 0.0251 | 3 | yes | 0.0069 | 0.0018 | 0.0123 | 3 | yes | 0.0152 | 0.0054 | 0.0279 | 3 | yes | 0.000948 | -2.57e-05 | 0.0027 | 2 | yes | 0.000912 | -3.06e-05 | 0.0025 | 2 | yes |
| recency-a0.05-b00.2-Binf-P0 | A | 0.0203 | 0.0056 | 0.0364 | 3 | yes | 0.0021 | 0.0017 | 0.0027 | 3 | yes | 2.6532 | 2.1057 | 3.1272 | 3 | yes | 0.0199 | 0.006 | 0.0319 | 3 | yes | 0.008 | 0.0018 | 0.014 | 3 | yes | 0.0141 | 0.0083 | 0.0236 | 3 | yes | 0.0013 | 0.000539 | 0.0027 | 3 | yes | 0.0013 | 0.000643 | 0.0025 | 3 | yes |
| recency-a0.05-b00.2-Binf-P1 | A | 0.017 | 0.0058 | 0.031 | 3 | yes | 0.0019 | 0.000457 | 0.0031 | 3 | yes | 2.303 | 1.0819 | 3.3741 | 3 | yes | 0.0165 | 0.006 | 0.0253 | 3 | yes | 0.0068 | 0.0019 | 0.0121 | 3 | yes | 0.0154 | 0.0034 | 0.0279 | 3 | yes | 0.0011 | -2.57e-05 | 0.0027 | 2 | yes | 0.0011 | -3.06e-05 | 0.0025 | 2 | yes |
| recency-a0.05-b00.8-B3-P0 | A | 0.0214 | 0.006 | 0.0396 | 3 | yes | 0.002 | 0.000952 | 0.0032 | 3 | yes | 2.1206 | 0.9242 | 3.1366 | 3 | yes | 0.0194 | 0.0065 | 0.028 | 3 | yes | 0.0081 | 0.0023 | 0.0145 | 3 | yes | 0.0116 | 0.0036 | 0.0205 | 3 | yes | 0.0013 | 0.000225 | 0.0035 | 3 | yes | 0.000821 | 0.000268 | 0.0017 | 3 | yes |
| recency-a0.05-b00.8-B3-P1 | A | 0.0166 | 0.0051 | 0.0296 | 3 | yes | 0.0012 | 2.76e-05 | 0.0024 | 3 | yes | 0.8377 | 0.06 | 1.4409 | 3 | yes | 0.0156 | 0.0052 | 0.021 | 3 | yes | 0.0064 | 0.0018 | 0.0111 | 3 | yes | 0.0032 | -0.0034 | 0.0095 | 2 | yes | 0.000551 | -3.72e-05 | 0.0013 | 2 | yes | 0.000152 | -4.43e-05 | 0.000501 | 1 | yes |
| recency-a0.05-b00.8-B6-P0 | A | 0.0149 | 0.0056 | 0.0261 | 3 | yes | 0.0013 | 0.000953 | 0.0017 | 3 | yes | 1.9531 | 1.4807 | 2.7125 | 3 | yes | 0.0131 | 0.0031 | 0.0205 | 3 | yes | 0.0056 | 0.0017 | 0.0096 | 3 | yes | 0.0083 | 0.0052 | 0.0103 | 3 | yes | 0.000281 | 0.000108 | 0.000539 | 3 | yes | 0.000358 | 0.00016 | 0.000643 | 3 | yes |
| recency-a0.05-b00.8-B6-P1 | A | 0.0116 | 0.0049 | 0.0202 | 3 | yes | 0.000825 | 5.9e-05 | 0.0013 | 3 | yes | 1.1111 | 0.1229 | 1.6741 | 3 | yes | 0.0102 | 0.0029 | 0.0146 | 3 | yes | 0.0045 | 0.0017 | 0.0076 | 3 | yes | 0.0044 | -0.0015 | 0.0105 | 2 | yes | 2.35e-05 | -3.72e-05 | 0.000108 | 1 | yes | 3.86e-05 | -4.43e-05 | 0.00016 | 1 | yes |
| recency-a0.05-b00.8-Binf-P0 | A | 0.0149 | 0.0056 | 0.027 | 3 | yes | 0.0011 | 0.000927 | 0.0014 | 3 | yes | 1.7896 | 1.3647 | 2.4614 | 3 | yes | 0.0131 | 0.003 | 0.0219 | 3 | yes | 0.0057 | 0.0017 | 0.0101 | 3 | yes | 0.0073 | 0.0041 | 0.0105 | 3 | yes | 2.35e-05 | -3.72e-05 | 0.000108 | 1 | yes | 3.86e-05 | -4.43e-05 | 0.00016 | 1 | yes |
| recency-a0.05-b00.8-Binf-P1 | A | 0.0111 | 0.0049 | 0.0197 | 3 | yes | 0.000477 | -0.000115 | 0.000805 | 2 | yes | 0.7065 | -0.2489 | 1.2236 | 2 | yes | 0.0098 | 0.0028 | 0.0151 | 3 | yes | 0.0043 | 0.0016 | 0.0073 | 3 | yes | 0.0037 | -0.0029 | 0.0095 | 2 | yes | 2.35e-05 | -3.72e-05 | 0.000108 | 1 | yes | 3.86e-05 | -4.43e-05 | 0.00016 | 1 | yes |
| recency-a0.3-b00.2-B3-P0 | A | 0.0402 | 0.0087 | 0.0658 | 3 | yes | 0.0027 | 0.0017 | 0.0036 | 3 | yes | 3.1595 | 2.0787 | 4.1482 | 3 | yes | 0.0418 | 0.0137 | 0.061 | 3 | yes | 0.0152 | 0.0025 | 0.0248 | 3 | yes | 0.0167 | 0.0093 | 0.0215 | 3 | yes | 0.0013 | 0 | 0.0027 | 2 | yes | 0.0013 | 0 | 0.0025 | 2 | yes |
| recency-a0.3-b00.2-B3-P1 | A | 0.0331 | 0.0068 | 0.054 | 3 | yes | 0.0025 | 0.0016 | 0.0032 | 3 | yes | 2.9702 | 1.7541 | 3.7888 | 3 | yes | 0.036 | 0.0106 | 0.0499 | 3 | yes | 0.0128 | 0.0023 | 0.0208 | 3 | yes | 0.0157 | 0.0057 | 0.0252 | 3 | yes | 0.0012 | 0.000362 | 0.0027 | 3 | yes | 0.0012 | 0.000501 | 0.0025 | 3 | yes |
| recency-a0.3-b00.2-B6-P0 | A | 0.0255 | 0.0064 | 0.0454 | 3 | yes | 0.0019 | 0.0013 | 0.0026 | 3 | yes | 2.5694 | 2.0431 | 3.3006 | 3 | yes | 0.0233 | 0.0062 | 0.0366 | 3 | yes | 0.0098 | 0.0017 | 0.0175 | 3 | yes | 0.0128 | 0.0105 | 0.0172 | 3 | yes | 0.000472 | 0.000108 | 0.0011 | 3 | yes | 0.000585 | 0.00016 | 0.0013 | 3 | yes |
| recency-a0.3-b00.2-B6-P1 | A | 0.0197 | 0.0059 | 0.0333 | 3 | yes | 0.0013 | 0.000686 | 0.0017 | 3 | yes | 2.1004 | 1.6658 | 2.7134 | 3 | yes | 0.0193 | 0.0052 | 0.0274 | 3 | yes | 0.0077 | 0.0014 | 0.0134 | 3 | yes | 0.0081 | 0.0037 | 0.0118 | 3 | yes | 0.000281 | 0.000108 | 0.000539 | 3 | yes | 0.000358 | 0.00016 | 0.000643 | 3 | yes |
| recency-a0.3-b00.2-Binf-P0 | A | 0.0246 | 0.007 | 0.0465 | 3 | yes | 0.0017 | 0.000733 | 0.003 | 3 | yes | 2.1838 | 1.5785 | 3.3017 | 3 | yes | 0.0228 | 0.0071 | 0.0383 | 3 | yes | 0.0095 | 0.0019 | 0.018 | 3 | yes | 0.0101 | 0.0042 | 0.0172 | 3 | yes | 0.000406 | 0 | 0.0011 | 2 | yes | 0.000494 | 0 | 0.0013 | 2 | yes |
| recency-a0.3-b00.2-Binf-P1 | A | 0.0189 | 0.0063 | 0.0344 | 3 | yes | 0.001 | 0.00067 | 0.0015 | 3 | yes | 1.8517 | 1.3893 | 2.0982 | 3 | yes | 0.0185 | 0.0062 | 0.0286 | 3 | yes | 0.0075 | 0.0017 | 0.0139 | 3 | yes | 0.0098 | 0.0069 | 0.0114 | 3 | yes | 3.58e-05 | 0 | 0.000108 | 1 | yes | 5.33e-05 | 0 | 0.00016 | 1 | yes |
| recency-a0.3-b00.8-B3-P0 | A | 0.0391 | 0.0081 | 0.063 | 3 | yes | 0.0024 | 0.0016 | 0.0029 | 3 | yes | 2.8851 | 1.9003 | 3.4472 | 3 | yes | 0.0394 | 0.0135 | 0.0554 | 3 | yes | 0.0148 | 0.0024 | 0.0238 | 3 | yes | 0.0152 | 0.0067 | 0.0236 | 3 | yes | 0.0014 | 0.000362 | 0.0027 | 3 | yes | 0.0015 | 0.000501 | 0.0025 | 3 | yes |
| recency-a0.3-b00.8-B3-P1 | A | 0.032 | 0.0061 | 0.0512 | 3 | yes | 0.0024 | 0.0016 | 0.0036 | 3 | yes | 2.7813 | 1.635 | 3.6666 | 3 | yes | 0.0336 | 0.0102 | 0.0463 | 3 | yes | 0.0124 | 0.0022 | 0.0198 | 3 | yes | 0.017 | 0.0088 | 0.0284 | 3 | yes | 0.0011 | 0.000345 | 0.0027 | 3 | yes | 0.0011 | 0.000411 | 0.0025 | 3 | yes |
| recency-a0.3-b00.8-B6-P0 | A | 0.0262 | 0.0062 | 0.0451 | 3 | yes | 0.0019 | 0.0012 | 0.0025 | 3 | yes | 2.5501 | 2.0158 | 3.1017 | 3 | yes | 0.0237 | 0.0061 | 0.0361 | 3 | yes | 0.01 | 0.0017 | 0.0173 | 3 | yes | 0.0127 | 0.0105 | 0.0157 | 3 | yes | 0.00053 | 0.000108 | 0.0013 | 3 | yes | 0.000654 | 0.00016 | 0.0015 | 3 | yes |
| recency-a0.3-b00.8-B6-P1 | A | 0.0205 | 0.0059 | 0.033 | 3 | yes | 0.0015 | 0.000968 | 0.0018 | 3 | yes | 2.1864 | 1.7055 | 2.5952 | 3 | yes | 0.0197 | 0.0051 | 0.027 | 3 | yes | 0.0081 | 0.0016 | 0.0132 | 3 | yes | 0.013 | 0.0119 | 0.0147 | 3 | yes | 0.000343 | 0.000108 | 0.000724 | 3 | yes | 0.000432 | 0.00016 | 0.000863 | 3 | yes |
| recency-a0.3-b00.8-Binf-P0 | A | 0.0242 | 0.0069 | 0.0458 | 3 | yes | 0.0015 | 0.000601 | 0.0025 | 3 | yes | 2 | 1.4332 | 2.8728 | 3 | yes | 0.0223 | 0.007 | 0.0373 | 3 | yes | 0.0093 | 0.0019 | 0.0177 | 3 | yes | 0.0092 | 0.0047 | 0.0142 | 3 | yes | 0.000402 | 0 | 0.0011 | 2 | yes | 0.00049 | 0 | 0.0013 | 2 | yes |
| recency-a0.3-b00.8-Binf-P1 | A | 0.0186 | 0.0063 | 0.0341 | 3 | yes | 0.00093 | 0.000531 | 0.0015 | 3 | yes | 1.7385 | 1.243 | 2.179 | 3 | yes | 0.0181 | 0.0062 | 0.0278 | 3 | yes | 0.0074 | 0.0017 | 0.0137 | 3 | yes | 0.0085 | 0.0067 | 0.011 | 3 | yes | 3.58e-05 | 0 | 0.000108 | 1 | yes | 5.33e-05 | 0 | 0.00016 | 1 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | A | 0.0069 | -0.0049 | 0.0257 | 2 | yes | 0.0014 | -0.000164 | 0.0045 | 2 | yes | 0.2593 | -0.0279 | 0.8058 | 2 | yes | 0.0069 | -0.0049 | 0.0257 | 2 | yes | 0.0039 | -0.000682 | 0.0124 | 2 | yes | 0.000864 | 0 | 0.0021 | 2 | yes | 0.000585 | 0 | 0.0018 | 1 | yes | 0.000871 | 0 | 0.0026 | 1 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | A | 0.0043 | 9.9e-12 | 0.013 | 3 | yes | 0.0012 | -1.26e-09 | 0.0036 | 2 | yes | 0.2213 | -2.18e-07 | 0.6638 | 2 | yes | 0.0043 | 9.9e-12 | 0.013 | 3 | yes | 0.0026 | 3.67e-12 | 0.0078 | 3 | yes | 0.000689 | 0 | 0.0021 | 1 | yes | 0.000447 | 0 | 0.0013 | 1 | yes | 0.000618 | 0 | 0.0019 | 1 | yes |


## [exploratory] C vs B (positive = C better)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | B | 0.0028 | 0.0022 | 0.004 | 3 | yes | -9.9e-05 | -0.00023 | -1.56e-05 | 0 | yes | -0.2928 | -0.4869 | -0.088 | 0 | yes | 0.0019 | 0.0013 | 0.0025 | 3 | yes | 0.001 | 0.000654 | 0.0017 | 3 | yes | -0.0031 | -0.0074 | -0.000981 | 0 | yes | -1.24e-05 | -3.72e-05 | 0 | 0 | yes | -1.48e-05 | -4.43e-05 | 0 | 0 | yes |
| betabern-s2-m00.2-Binf-P1 | B | 0.0019 | 0.000871 | 0.0032 | 3 | yes | -8.36e-05 | -0.000549 | 0.000298 | 2 | yes | -0.0518 | -0.8657 | 0.7004 | 2 | yes | 0.000748 | 8.53e-05 | 0.0011 | 3 | yes | 0.000557 | -8.48e-05 | 0.0012 | 2 | yes | -0.0015 | -0.0068 | 0.0025 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.5-Binf-P0 | B | 0.0024 | 0.0013 | 0.0042 | 3 | yes | -0.000121 | -0.000413 | 3.04e-05 | 2 | yes | -0.2865 | -1.0292 | 0.0977 | 2 | yes | 0.0019 | 0.0014 | 0.0028 | 3 | yes | 0.000881 | 0.000366 | 0.0018 | 3 | yes | -0.0028 | -0.01 | 0.000981 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.5-Binf-P1 | B | 0.0014 | 0.000223 | 0.0025 | 3 | yes | -0.000161 | -0.000627 | 0.000103 | 2 | yes | -0.1116 | -0.9148 | 0.3911 | 2 | yes | 0.000863 | 0.000534 | 0.0011 | 3 | yes | 0.000355 | -0.000262 | 0.000871 | 2 | yes | -0.000563 | -0.0037 | 0.0015 | 2 | yes | -3.97e-05 | -0.000108 | 0 | 0 | yes | -5.79e-05 | -0.00016 | 0 | 0 | yes |
| betabern-s2-m00.8-Binf-P0 | B | 0.0029 | 0.0021 | 0.0043 | 3 | yes | -0.000181 | -0.000581 | 4.61e-05 | 1 | yes | -0.2959 | -0.9965 | 0.1422 | 1 | yes | 0.0022 | 0.0012 | 0.0031 | 3 | yes | 0.001 | 0.000577 | 0.0018 | 3 | yes | -0.0028 | -0.0095 | 0.000981 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.8-Binf-P1 | B | 0.002 | 0.000912 | 0.0035 | 3 | yes | -0.000221 | -0.00097 | 0.000296 | 2 | yes | -0.1356 | -1.2997 | 0.8462 | 2 | yes | 0.000929 | 0.00057 | 0.0013 | 3 | yes | 0.000616 | -1.31e-05 | 0.0014 | 2 | yes | 0.000745 | -0.0037 | 0.0054 | 2 | yes | -0.000144 | -0.000431 | 0 | 0 | yes | -0.000214 | -0.000642 | 0 | 0 | yes |
| betabern-s20-m00.2-Binf-P0 | B | 0.004 | 0.0023 | 0.006 | 3 | yes | -9.38e-05 | -0.000148 | -8.96e-06 | 0 | yes | -0.3366 | -0.5316 | -0.0349 | 0 | yes | 0.0027 | 0.0016 | 0.0033 | 3 | yes | 0.0016 | 0.000877 | 0.0024 | 3 | yes | -0.0025 | -0.0069 | 0.0015 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.2-Binf-P1 | B | 0.0035 | 0.0023 | 0.0056 | 3 | yes | 2.16e-05 | -0.000137 | 0.000227 | 1 | yes | -0.0398 | -0.4245 | 0.4474 | 1 | yes | 0.0021 | 0.0016 | 0.003 | 3 | yes | 0.0013 | 0.000932 | 0.002 | 3 | yes | -0.000881 | -0.0021 | 0.000491 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.5-Binf-P0 | B | 0.0026 | 0.0011 | 0.0044 | 3 | yes | -7.27e-05 | -0.000174 | -2.14e-05 | 0 | yes | -0.3546 | -0.8271 | -0.0813 | 0 | yes | 0.0021 | 0.0013 | 0.0026 | 3 | yes | 0.000965 | 0.000374 | 0.0017 | 3 | yes | -0.0018 | -0.0058 | 0.000491 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.5-Binf-P1 | B | 0.0022 | 0.00096 | 0.0043 | 3 | yes | -0.000151 | -0.00051 | 4.09e-05 | 2 | yes | -0.2367 | -1.183 | 0.3729 | 2 | yes | 0.0013 | 0.000951 | 0.002 | 3 | yes | 0.000688 | 0.000287 | 0.0014 | 3 | yes | -0.0033 | -0.0105 | 0.000981 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.8-Binf-P0 | B | 0.0017 | 0.0012 | 0.0027 | 3 | yes | -9.67e-05 | -0.00024 | -1.79e-05 | 0 | yes | -0.3307 | -0.6176 | -0.1099 | 0 | yes | 0.0013 | 0.000914 | 0.0016 | 3 | yes | 0.000485 | 0.00023 | 0.000974 | 3 | yes | -0.0022 | -0.0034 | -0.000517 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.8-Binf-P1 | B | 0.001 | 0.000268 | 0.002 | 3 | yes | -0.000126 | -0.00042 | 5.91e-05 | 1 | yes | -0.1823 | -0.8121 | 0.3322 | 1 | yes | 0.000864 | 0.000218 | 0.0013 | 3 | yes | 0.000244 | -9.54e-05 | 0.00073 | 2 | yes | -0.002 | -0.0074 | 0.0025 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| lapse-s2-m00.5-Binf-P0 | B | 0.0026 | 0.000614 | 0.0036 | 3 | yes | -0.000251 | -0.000575 | 4.42e-05 | 1 | yes | -0.7252 | -1.4523 | 0.0962 | 1 | yes | 0.000992 | 0.000523 | 0.0015 | 3 | yes | 0.0012 | 6.77e-05 | 0.002 | 3 | yes | -0.0046 | -0.01 | 0.000981 | 1 | yes | -7.48e-05 | -0.000224 | 0 | 0 | yes | -8.91e-05 | -0.000267 | 0 | 0 | yes |
| lapse-s2-m00.5-Binf-P1 | B | 0.0014 | -3.73e-05 | 0.0028 | 2 | yes | -0.000229 | -0.000644 | 0.00032 | 1 | yes | -0.5956 | -1.5121 | 0.7849 | 1 | yes | 0.00036 | -4.7e-05 | 0.000607 | 2 | yes | 0.000655 | -1.45e-05 | 0.0014 | 2 | yes | -0.0055 | -0.0126 | 0.0029 | 1 | yes | -3.58e-05 | -0.000108 | 0 | 0 | yes | -5.33e-05 | -0.00016 | 0 | 0 | yes |
| recency-a0-b00.2-B3-P0 | B | 0.0021 | -0.000214 | 0.0036 | 2 | yes | 0.000126 | -5.21e-05 | 0.000374 | 2 | yes | 0.1513 | -0.3655 | 0.6525 | 2 | yes | 0.0018 | 0.0013 | 0.0023 | 3 | yes | 0.00053 | -0.000185 | 0.0009 | 2 | yes | 0.0021 | -0.000491 | 0.0052 | 2 | yes | -1.24e-05 | -3.72e-05 | 0 | 0 | yes | -1.48e-05 | -4.43e-05 | 0 | 0 | yes |
| recency-a0-b00.2-B3-P1 | B | 0.0024 | 0.000456 | 0.004 | 3 | yes | 0.000311 | 5.23e-05 | 0.000816 | 3 | yes | 0.4221 | 0.1415 | 0.9652 | 3 | yes | 0.0018 | 0.0016 | 0.002 | 3 | yes | 0.000646 | -6.86e-05 | 0.0012 | 2 | yes | 0.0015 | 0.000491 | 0.0026 | 3 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P0 | B | 0.0012 | 0.000125 | 0.0017 | 3 | yes | 0.000186 | -2.73e-06 | 0.000549 | 2 | yes | 0.2052 | -0.0465 | 0.6151 | 2 | yes | 0.0012 | 0.001 | 0.0014 | 3 | yes | 0.000214 | -0.000109 | 0.000504 | 2 | yes | 0.000172 | 0 | 0.000517 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P1 | B | 0.0017 | 0.000705 | 0.0022 | 3 | yes | 0.000211 | 2.37e-05 | 0.000575 | 3 | yes | 0.2816 | 0.1134 | 0.5313 | 3 | yes | 0.0012 | 0.000889 | 0.0014 | 3 | yes | 0.000354 | -5.12e-06 | 0.000635 | 2 | yes | 0.001 | -0.000525 | 0.0036 | 1 | yes | 0.000121 | 0 | 0.000362 | 1 | yes | 0.000167 | 0 | 0.000501 | 1 | yes |
| recency-a0-b00.2-Binf-P0 | B | 0.000796 | 0.000172 | 0.0018 | 3 | yes | 0.000154 | 6.98e-05 | 0.000303 | 3 | yes | 0.337 | 0.1712 | 0.5084 | 3 | yes | 0.000814 | 0.000729 | 0.000893 | 3 | yes | 0.000151 | -2.8e-05 | 0.000478 | 2 | yes | 0.0027 | 0.000525 | 0.0046 | 3 | yes | 1.24e-05 | 0 | 3.72e-05 | 1 | yes | 1.48e-05 | 0 | 4.43e-05 | 1 | yes |
| recency-a0-b00.2-Binf-P1 | B | 0.0012 | 0.000422 | 0.0021 | 3 | yes | 0.000236 | -8.87e-06 | 0.000379 | 2 | yes | 0.4478 | -0.0168 | 0.8022 | 2 | yes | 0.000896 | 0.000756 | 0.001 | 3 | yes | 0.000299 | -7.84e-06 | 0.000596 | 2 | yes | 0.0012 | 0 | 0.002 | 2 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P0 | B | 0.0013 | 0.000628 | 0.0024 | 3 | yes | -0.00015 | -0.000208 | -6.19e-05 | 0 | yes | -0.4797 | -0.8683 | -0.2785 | 0 | yes | 0.0011 | 0.000888 | 0.0012 | 3 | yes | 0.000247 | -0.000113 | 0.000686 | 2 | yes | -0.0022 | -0.0029 | -0.0016 | 0 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P1 | B | 0.0018 | 0.000726 | 0.0037 | 3 | yes | -0.000134 | -0.000201 | -9.32e-05 | 0 | yes | -0.3867 | -0.806 | -0.1755 | 0 | yes | 0.0012 | 0.000951 | 0.0014 | 3 | yes | 0.000398 | -9.1e-05 | 0.0011 | 2 | yes | -0.0024 | -0.0053 | -0.000517 | 0 | yes | 3.58e-05 | 0 | 0.000108 | 1 | yes | 5.33e-05 | 0 | 0.00016 | 1 | yes |
| recency-a0-b00.8-B6-P0 | B | 0.001 | 0.000349 | 0.0015 | 3 | yes | -0.000199 | -0.000429 | -2.55e-05 | 0 | yes | -0.6377 | -1.4427 | -0.2153 | 0 | yes | 0.000905 | 0.00078 | 0.0011 | 3 | yes | 0.000124 | -4.82e-05 | 0.000305 | 2 | yes | -0.003 | -0.0059 | -0.0015 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P1 | B | 0.0015 | 0.00055 | 0.0028 | 3 | yes | -9.17e-05 | -0.000248 | 4.97e-05 | 1 | yes | -0.2625 | -0.7562 | 0.1033 | 1 | yes | 0.001 | 0.000843 | 0.0014 | 3 | yes | 0.000265 | -6.14e-05 | 0.000661 | 2 | yes | -0.000651 | -0.002 | 0.000525 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P0 | B | 0.000913 | 0.000213 | 0.0014 | 3 | yes | -0.000194 | -0.000439 | -1.33e-05 | 0 | yes | -0.6339 | -1.4522 | -0.1857 | 0 | yes | 0.000861 | 0.00073 | 0.0011 | 3 | yes | 9.81e-05 | -6.48e-05 | 0.000283 | 2 | yes | -0.0044 | -0.0069 | -0.001 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P1 | B | 0.0012 | 0.000297 | 0.0022 | 3 | yes | -0.000173 | -0.000273 | -5.78e-05 | 0 | yes | -0.5151 | -0.8504 | -0.1191 | 0 | yes | 0.000939 | 0.000689 | 0.0013 | 3 | yes | 0.000176 | -6.73e-05 | 0.000492 | 2 | yes | -0.001 | -0.0021 | 0.000517 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P0 | B | 0.012 | 0.0051 | 0.0165 | 3 | yes | 0.000404 | -0.000492 | 0.0012 | 2 | yes | 0.0854 | -1.4414 | 1.1081 | 2 | yes | 0.0115 | 0.004 | 0.0163 | 3 | yes | 0.0041 | 0.0016 | 0.0059 | 3 | yes | 0.000926 | -0.0103 | 0.01 | 2 | yes | 0.00062 | -0.000273 | 0.0021 | 1 | yes | 0.000456 | -0.000325 | 0.0017 | 1 | yes |
| recency-a0.05-b00.2-B3-P1 | B | 0.0101 | 0.0046 | 0.0163 | 3 | yes | 0.000896 | 4.32e-05 | 0.0024 | 3 | yes | 0.8172 | 0.0698 | 2.0638 | 3 | yes | 0.01 | 0.0038 | 0.0131 | 3 | yes | 0.0035 | 0.0015 | 0.006 | 3 | yes | 0.0043 | -0.0039 | 0.0163 | 2 | yes | 0.00068 | -0.000523 | 0.0026 | 1 | yes | 0.000571 | -0.000623 | 0.0023 | 1 | yes |
| recency-a0.05-b00.2-B6-P0 | B | 0.0086 | 0.004 | 0.0109 | 3 | yes | -9.59e-05 | -0.000248 | 2.42e-05 | 1 | yes | -0.1956 | -0.619 | 0.1761 | 1 | yes | 0.0079 | 0.003 | 0.0106 | 3 | yes | 0.003 | 0.0012 | 0.004 | 3 | yes | -0.0013 | -0.0034 | 0.000517 | 1 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.05-b00.2-B6-P1 | B | 0.0078 | 0.0037 | 0.0107 | 3 | yes | 6.09e-05 | -0.000204 | 0.000485 | 1 | yes | 0.0619 | -0.6176 | 1.1065 | 1 | yes | 0.0068 | 0.0029 | 0.009 | 3 | yes | 0.0027 | 0.0011 | 0.004 | 3 | yes | 0.000126 | -0.0021 | 0.002 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-Binf-P0 | B | 0.0081 | 0.0031 | 0.012 | 3 | yes | -7.09e-05 | -0.000237 | 6.11e-05 | 1 | yes | -0.345 | -0.9152 | 0.1029 | 1 | yes | 0.0079 | 0.0031 | 0.0113 | 3 | yes | 0.0028 | 0.000869 | 0.0044 | 3 | yes | -0.0028 | -0.0084 | 0.0015 | 1 | yes | -1.24e-05 | -3.72e-05 | 0 | 0 | yes | -1.48e-05 | -4.43e-05 | 0 | 0 | yes |
| recency-a0.05-b00.2-Binf-P1 | B | 0.0073 | 0.0035 | 0.0111 | 3 | yes | 0.000119 | -0.00022 | 0.000548 | 2 | yes | 0.1667 | -0.7847 | 1.2315 | 2 | yes | 0.0066 | 0.0029 | 0.0096 | 3 | yes | 0.0024 | 0.001 | 0.0039 | 3 | yes | -0.000587 | -0.0063 | 0.0026 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.8-B3-P0 | B | 0.0091 | 0.0043 | 0.0157 | 3 | yes | -7.32e-05 | -0.000524 | 0.00028 | 2 | yes | -0.0341 | -0.5479 | 0.2998 | 2 | yes | 0.0084 | 0.003 | 0.0114 | 3 | yes | 0.0029 | 0.0011 | 0.0054 | 3 | yes | -0.0017 | -0.0034 | 0.0015 | 1 | yes | -0.000148 | -0.000431 | 0 | 0 | yes | -0.000219 | -0.000642 | 0 | 0 | yes |
| recency-a0.05-b00.8-B3-P1 | B | 0.0081 | 0.0044 | 0.0131 | 3 | yes | 0.000128 | -0.000171 | 0.00034 | 2 | yes | 0.1885 | -0.2039 | 0.6233 | 2 | yes | 0.0071 | 0.0028 | 0.0093 | 3 | yes | 0.0027 | 0.0013 | 0.0046 | 3 | yes | 0.000192 | -0.000981 | 0.001 | 2 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.05-b00.8-B6-P0 | B | 0.0065 | 0.0036 | 0.0089 | 3 | yes | 0.000263 | 3.17e-05 | 0.00067 | 3 | yes | 0.5124 | 0.0516 | 1.1339 | 3 | yes | 0.0058 | 0.0025 | 0.0078 | 3 | yes | 0.0021 | 0.000748 | 0.0033 | 3 | yes | 0.000747 | -0.002 | 0.0042 | 1 | yes | 7.15e-05 | -3.72e-05 | 0.000252 | 1 | yes | 0.00011 | -4.43e-05 | 0.000374 | 1 | yes |
| recency-a0.05-b00.8-B6-P1 | B | 0.006 | 0.004 | 0.0073 | 3 | yes | 3.03e-05 | -0.000229 | 0.000314 | 2 | yes | -0.0686 | -0.7872 | 0.5717 | 2 | yes | 0.005 | 0.0022 | 0.0068 | 3 | yes | 0.002 | 0.0011 | 0.0027 | 3 | yes | -0.000876 | -0.0026 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.8-Binf-P0 | B | 0.0065 | 0.0034 | 0.0098 | 3 | yes | 0.000229 | -4.65e-05 | 0.000752 | 1 | yes | 0.3224 | -0.3287 | 1.3242 | 1 | yes | 0.0058 | 0.0024 | 0.0086 | 3 | yes | 0.0022 | 0.000764 | 0.0036 | 3 | yes | 0.0016 | -0.0015 | 0.0063 | 1 | yes | 7.15e-05 | -3.72e-05 | 0.000252 | 1 | yes | 0.00011 | -4.43e-05 | 0.000374 | 1 | yes |
| recency-a0.05-b00.8-Binf-P1 | B | 0.0056 | 0.0039 | 0.0075 | 3 | yes | 0.000301 | -6.47e-05 | 0.000586 | 2 | yes | 0.5045 | -0.127 | 0.9179 | 2 | yes | 0.0048 | 0.0023 | 0.0071 | 3 | yes | 0.0018 | 0.000953 | 0.0026 | 3 | yes | -0.000668 | -0.0015 | 0.000525 | 1 | yes | 8e-05 | -1.15e-05 | 0.000252 | 1 | yes | 0.00012 | -1.37e-05 | 0.000374 | 1 | yes |
| recency-a0.3-b00.2-B3-P0 | B | 0.0204 | 0.005 | 0.0324 | 3 | yes | 0.000272 | 1.49e-05 | 0.000741 | 3 | yes | 0.4659 | 0.0406 | 1.1263 | 3 | yes | 0.0197 | 0.0064 | 0.028 | 3 | yes | 0.0074 | 0.0016 | 0.0122 | 3 | yes | 0.0019 | -0.0029 | 0.0088 | 1 | yes | 0.000184 | -1.15e-05 | 0.000564 | 1 | yes | 0.000256 | -1.37e-05 | 0.00078 | 1 | yes |
| recency-a0.3-b00.2-B3-P1 | B | 0.0189 | 0.0049 | 0.0289 | 3 | yes | 0.000296 | 1.31e-06 | 0.000753 | 3 | yes | 0.4902 | 0.003 | 0.9304 | 3 | yes | 0.0185 | 0.0058 | 0.0254 | 3 | yes | 0.0068 | 0.0015 | 0.0108 | 3 | yes | 0.000864 | 0 | 0.0021 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B6-P0 | B | 0.0141 | 0.0065 | 0.0195 | 3 | yes | -2.8e-06 | -0.000129 | 0.000112 | 2 | yes | -0.1077 | -0.5919 | 0.2411 | 2 | yes | 0.0122 | 0.005 | 0.0159 | 3 | yes | 0.0049 | 0.0018 | 0.0073 | 3 | yes | -0.000689 | -0.0032 | 0.0021 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B6-P1 | B | 0.0124 | 0.0051 | 0.0172 | 3 | yes | 0.000249 | -1.2e-05 | 0.000722 | 2 | yes | 0.6209 | -0.0238 | 1.7196 | 2 | yes | 0.0112 | 0.0044 | 0.0158 | 3 | yes | 0.0042 | 0.0014 | 0.0062 | 3 | yes | 0.0025 | 0 | 0.0074 | 1 | yes | 8e-05 | -1.15e-05 | 0.000252 | 1 | yes | 0.00012 | -1.37e-05 | 0.000374 | 1 | yes |
| recency-a0.3-b00.2-Binf-P0 | B | 0.014 | 0.0074 | 0.0197 | 3 | yes | -0.000173 | -0.000473 | -7.67e-06 | 0 | yes | -0.5004 | -1.3685 | -0.0351 | 0 | yes | 0.0118 | 0.0053 | 0.0163 | 3 | yes | 0.0049 | 0.0023 | 0.0074 | 3 | yes | -0.0045 | -0.0116 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-Binf-P1 | B | 0.0128 | 0.0065 | 0.0185 | 3 | yes | 0.000408 | -1.9e-05 | 0.000967 | 2 | yes | 0.8797 | -0.0732 | 2.149 | 2 | yes | 0.0109 | 0.0049 | 0.0143 | 3 | yes | 0.0043 | 0.0018 | 0.0066 | 3 | yes | 0.0027 | 0 | 0.0054 | 2 | yes | 9.62e-05 | 0 | 0.000252 | 2 | yes | 0.00014 | 0 | 0.000374 | 2 | yes |
| recency-a0.3-b00.8-B3-P0 | B | 0.0203 | 0.0047 | 0.0318 | 3 | yes | 0.00031 | -1.66e-05 | 0.000818 | 2 | yes | 0.4523 | -0.0785 | 1.1248 | 2 | yes | 0.0195 | 0.0067 | 0.0263 | 3 | yes | 0.0075 | 0.0015 | 0.0122 | 3 | yes | 0.000764 | -0.0039 | 0.0052 | 2 | yes | 0.000184 | -1.15e-05 | 0.000562 | 1 | yes | 0.000255 | -1.37e-05 | 0.000778 | 1 | yes |
| recency-a0.3-b00.8-B3-P1 | B | 0.0189 | 0.0047 | 0.0282 | 3 | yes | 0.00025 | 3.33e-06 | 0.000657 | 3 | yes | 0.3265 | 0.0162 | 0.771 | 3 | yes | 0.0182 | 0.0061 | 0.0259 | 3 | yes | 0.0069 | 0.0014 | 0.0107 | 3 | yes | 4.61e-05 | -0.0025 | 0.0021 | 2 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P0 | B | 0.0143 | 0.0063 | 0.0193 | 3 | yes | 2.76e-05 | -6.41e-05 | 0.000197 | 1 | yes | 0.0017 | -0.2517 | 0.4204 | 1 | yes | 0.0123 | 0.0047 | 0.0165 | 3 | yes | 0.0051 | 0.0018 | 0.0073 | 3 | yes | 0.000714 | -0.002 | 0.0057 | 1 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P1 | B | 0.0129 | 0.0049 | 0.018 | 3 | yes | 0.0004 | 0.000139 | 0.000539 | 3 | yes | 0.8933 | 0.2821 | 1.2981 | 3 | yes | 0.0114 | 0.0041 | 0.0164 | 3 | yes | 0.0044 | 0.0014 | 0.0066 | 3 | yes | 0.0058 | 0.0046 | 0.0074 | 3 | yes | 8.39e-05 | 0 | 0.000252 | 1 | yes | 0.000125 | 0 | 0.000374 | 1 | yes |
| recency-a0.3-b00.8-Binf-P0 | B | 0.0135 | 0.0069 | 0.0193 | 3 | yes | -0.000182 | -0.000421 | -3.11e-05 | 0 | yes | -0.5453 | -1.217 | -0.1787 | 0 | yes | 0.0115 | 0.0049 | 0.016 | 3 | yes | 0.0048 | 0.0021 | 0.0073 | 3 | yes | -0.005 | -0.0089 | -0.0026 | 0 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-Binf-P1 | B | 0.0124 | 0.0059 | 0.0183 | 3 | yes | 0.000431 | -5.44e-05 | 0.0011 | 2 | yes | 0.854 | -0.2779 | 2.3034 | 2 | yes | 0.0106 | 0.0045 | 0.0141 | 3 | yes | 0.0042 | 0.0017 | 0.0066 | 3 | yes | 0.0019 | -0.0011 | 0.0074 | 1 | yes | 9.62e-05 | 0 | 0.000252 | 2 | yes | 0.00014 | 0 | 0.000374 | 2 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | B | -0.0333 | -0.0375 | -0.0265 | 0 | yes | -0.0365 | -0.0436 | -0.0258 | 0 | yes | -9.9519 | -10.004 | -9.868 | 0 | yes | -0.0333 | -0.0375 | -0.0265 | 0 | yes | -0.0034 | -0.006 | -0.000182 | 0 | yes | -0.0472 | -0.0511 | -0.0442 | 0 | yes | -0.0032 | -0.0045 | -0.0016 | 0 | yes | -0.0036 | -0.0052 | -0.0019 | 0 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | B | -0.0334 | -0.038 | -0.0306 | 0 | yes | -0.0358 | -0.0426 | -0.0246 | 0 | yes | -9.9333 | -10.704 | -9.3644 | 0 | yes | -0.0334 | -0.038 | -0.0306 | 0 | yes | -0.004 | -0.0043 | -0.0034 | 0 | yes | -0.0494 | -0.0558 | -0.0442 | 0 | yes | -0.0033 | -0.0054 | -0.0014 | 0 | yes | -0.0038 | -0.0063 | -0.0017 | 0 | yes |


## [exploratory] C vs D belief oracle (positive = C better)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | other | nll_mean | nll_lo | nll_hi | nll_n_pos | nll_bootstrapped | cosine_mean | cosine_lo | cosine_hi | cosine_n_pos | cosine_bootstrapped | angle_deg_mean | angle_deg_lo | angle_deg_hi | angle_deg_n_pos | angle_deg_bootstrapped | excess_nll_mean | excess_nll_lo | excess_nll_hi | excess_nll_n_pos | excess_nll_bootstrapped | brier_mean | brier_lo | brier_hi | brier_n_pos | brier_bootstrapped | ranking_accuracy_mean | ranking_accuracy_lo | ranking_accuracy_hi | ranking_accuracy_n_pos | ranking_accuracy_bootstrapped | regret_mean | regret_lo | regret_hi | regret_n_pos | regret_bootstrapped | regret_recovery_mean | regret_recovery_lo | regret_recovery_hi | regret_recovery_n_pos | regret_recovery_bootstrapped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | D | -0.000693 | -0.0023 | 0.0011 | 1 | yes | 5.15e-05 | -2.84e-06 | 0.00016 | 1 | yes | 0.1853 | -0.0132 | 0.5736 | 1 | yes | -0.0012 | -0.0021 | -0.000184 | 0 | yes | -0.000238 | -0.000718 | 0.000323 | 1 | yes | 0.000517 | 0 | 0.0015 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.2-Binf-P1 | D | -0.0012 | -0.0025 | 0.000871 | 1 | yes | -8.75e-05 | -0.000282 | 0.00013 | 1 | yes | -0.0698 | -0.4414 | 0.6311 | 1 | yes | -0.002 | -0.0032 | -0.000304 | 0 | yes | -0.000409 | -0.000795 | 0.000221 | 1 | yes | 0.000338 | -0.0026 | 0.0041 | 1 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| betabern-s2-m00.5-Binf-P0 | D | -0.0014 | -0.0027 | 0.000388 | 1 | yes | 4.16e-05 | -3.5e-05 | 0.000135 | 2 | yes | 0.1069 | -0.1265 | 0.4039 | 2 | yes | -0.0012 | -0.0023 | -0.000187 | 0 | yes | -0.000504 | -0.00083 | -2.82e-06 | 0 | yes | -0.000138 | -0.002 | 0.0015 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.5-Binf-P1 | D | -0.0014 | -0.0028 | 0.000161 | 1 | yes | -7.16e-05 | -0.000257 | 8.65e-05 | 1 | yes | -0.0815 | -0.3325 | 0.3618 | 1 | yes | -0.0015 | -0.0023 | -0.000307 | 0 | yes | -0.000548 | -0.000903 | -8.33e-05 | 0 | yes | 0.000146 | -0.0016 | 0.001 | 2 | yes | -1.24e-05 | -3.72e-05 | 0 | 0 | yes | -1.48e-05 | -4.43e-05 | 0 | 0 | yes |
| betabern-s2-m00.8-Binf-P0 | D | -0.0012 | -0.0029 | 0.000749 | 1 | yes | -7.01e-05 | -0.000325 | 0.000164 | 1 | yes | -0.0401 | -0.4929 | 0.5491 | 1 | yes | -0.0011 | -0.0021 | -0.000273 | 0 | yes | -0.000414 | -0.00096 | 0.000155 | 1 | yes | -0.00033 | -0.0021 | 0.0026 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s2-m00.8-Binf-P1 | D | -0.0012 | -0.0024 | 0.000425 | 1 | yes | -0.000218 | -0.000738 | 0.000124 | 1 | yes | -0.2392 | -0.9177 | 0.4157 | 1 | yes | -0.0017 | -0.0023 | -0.000439 | 0 | yes | -0.000417 | -0.000663 | 4.79e-05 | 1 | yes | -0.000178 | -0.0026 | 0.0026 | 1 | yes | -0.000156 | -0.000431 | 0 | 0 | yes | -0.000229 | -0.000642 | 0 | 0 | yes |
| betabern-s20-m00.2-Binf-P0 | D | -0.000673 | -0.0017 | 0.000329 | 1 | yes | 5.51e-05 | -2.27e-05 | 9.9e-05 | 2 | yes | 0.1619 | -0.0651 | 0.3188 | 2 | yes | -0.000874 | -0.0016 | -7.91e-05 | 0 | yes | -0.000153 | -0.000459 | 0.000161 | 1 | yes | 0.0014 | 0.000491 | 0.0026 | 3 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.2-Binf-P1 | D | -0.0016 | -0.0036 | 0.000391 | 1 | yes | -2.76e-05 | -0.000235 | 0.000108 | 2 | yes | -0.0637 | -0.7126 | 0.4107 | 2 | yes | -0.0013 | -0.0023 | -5.09e-05 | 0 | yes | -0.000503 | -0.0013 | 0.000216 | 1 | yes | -0.000775 | -0.0049 | 0.0026 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.5-Binf-P0 | D | -0.000594 | -0.0018 | 0.000384 | 1 | yes | 5.44e-05 | 2.84e-05 | 9.85e-05 | 3 | yes | 0.1831 | 0.1031 | 0.2925 | 3 | yes | -0.000336 | -0.000649 | 1.69e-05 | 1 | yes | -0.000209 | -0.000661 | 0.000152 | 1 | yes | 0.001 | 0.000491 | 0.0015 | 3 | yes | 1.24e-05 | 0 | 3.72e-05 | 1 | yes | 1.48e-05 | 0 | 4.43e-05 | 1 | yes |
| betabern-s20-m00.5-Binf-P1 | D | -0.000791 | -0.002 | 0.000197 | 1 | yes | 1.27e-05 | -5.93e-05 | 9.59e-05 | 2 | yes | 0.1172 | -0.0994 | 0.425 | 2 | yes | -0.000716 | -0.0013 | 3.19e-05 | 1 | yes | -0.000276 | -0.000763 | 8.43e-05 | 1 | yes | 0.000181 | -0.000491 | 0.001 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.8-Binf-P0 | D | -0.000993 | -0.0027 | 0.000127 | 1 | yes | 0.000148 | 8.91e-05 | 0.000254 | 3 | yes | 0.4161 | 0.2541 | 0.534 | 3 | yes | -0.000761 | -0.0014 | -0.000395 | 0 | yes | -0.000372 | -0.001 | -1.46e-05 | 0 | yes | 0.0028 | 0 | 0.0068 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| betabern-s20-m00.8-Binf-P1 | D | -0.0011 | -0.0024 | -0.000249 | 0 | yes | 5.64e-05 | 3.04e-05 | 8.57e-05 | 3 | yes | 0.1839 | 0.0815 | 0.2767 | 3 | yes | -0.000891 | -0.0021 | -8.22e-05 | 0 | yes | -0.000358 | -0.000884 | 2.19e-05 | 1 | yes | 0.000858 | 0.000491 | 0.0011 | 3 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| lapse-s2-m00.5-Binf-P0 | D | 0.0012 | 0.000403 | 0.0017 | 3 | yes | -5.15e-05 | -0.000114 | -3.74e-06 | 0 | yes | -0.0995 | -0.1946 | -0.0084 | 0 | yes | -0.000235 | -0.000927 | 0.000192 | 2 | yes | 0.000594 | 0.00012 | 0.0013 | 3 | yes | -0.000356 | -0.001 | 0.000491 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| lapse-s2-m00.5-Binf-P1 | D | 0.000678 | 0.000454 | 0.000897 | 3 | yes | -7.85e-05 | -0.000235 | 2.95e-06 | 1 | yes | -0.1335 | -0.394 | 0.0058 | 1 | yes | -0.000534 | -0.000822 | -0.000132 | 0 | yes | 0.000481 | 0.000141 | 0.000885 | 3 | yes | -0.0025 | -0.0079 | 0.000981 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B3-P0 | D | -0.00034 | -0.000797 | 7.27e-05 | 1 | yes | 2.47e-06 | -9.97e-06 | 1.54e-05 | 2 | yes | -0.0046 | -0.0524 | 0.0321 | 2 | yes | -0.000221 | -0.000586 | 1.71e-05 | 1 | yes | -5.36e-05 | -0.000129 | 2.53e-05 | 1 | yes | 0.000155 | -0.000517 | 0.000981 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B3-P1 | D | -0.000144 | -0.000424 | 2.16e-07 | 1 | yes | -1.56e-05 | -4.45e-05 | -3.02e-07 | 0 | yes | -0.0374 | -0.1082 | -0.000996 | 0 | yes | -0.000202 | -0.000612 | 5.87e-06 | 1 | yes | -7.73e-05 | -0.000233 | 4.42e-06 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P0 | D | -0.00014 | -0.000264 | 8.98e-05 | 1 | yes | 6.08e-05 | -2.46e-06 | 0.000181 | 2 | yes | 0.0653 | -0.0414 | 0.2168 | 2 | yes | -5.47e-05 | -0.000115 | 1.53e-05 | 1 | yes | -5.13e-06 | -7.3e-05 | 3.16e-05 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-B6-P1 | D | -7.38e-06 | -3.78e-05 | 2.62e-05 | 1 | yes | 9.44e-07 | -1.9e-06 | 5.59e-06 | 1 | yes | -0.0034 | -0.01 | 0.0056 | 1 | yes | -1.49e-05 | -2.44e-05 | -6.61e-06 | 0 | yes | -1.53e-05 | -1.76e-05 | -1.31e-05 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P0 | D | -0.000199 | -0.000385 | -7.34e-05 | 0 | yes | -5.24e-05 | -9.53e-05 | -8.11e-06 | 0 | yes | -0.1206 | -0.1947 | -0.0533 | 0 | yes | -0.000168 | -0.000283 | -4.42e-05 | 0 | yes | -4.45e-05 | -0.000116 | 3.82e-05 | 1 | yes | -0.00052 | -0.001 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.2-Binf-P1 | D | -9.77e-05 | -0.000252 | 9.47e-06 | 1 | yes | -4.35e-05 | -7.48e-05 | -2.67e-06 | 0 | yes | -0.0824 | -0.147 | -0.0089 | 0 | yes | -8.36e-05 | -0.000189 | -5.06e-06 | 0 | yes | -6.42e-05 | -9.44e-05 | -7.82e-06 | 0 | yes | -0.000347 | -0.000525 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P0 | D | -0.000254 | -0.000561 | 7.76e-05 | 1 | yes | -7.27e-06 | -6.45e-05 | 3.01e-05 | 2 | yes | -0.0652 | -0.2929 | 0.0784 | 2 | yes | -0.000125 | -0.000169 | -9.71e-05 | 0 | yes | -0.000114 | -0.000182 | -3.77e-05 | 0 | yes | -0.0011 | -0.0032 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B3-P1 | D | -0.000157 | -0.000436 | 6.9e-05 | 1 | yes | -5.97e-05 | -0.000211 | 2.88e-05 | 2 | yes | -0.119 | -0.4368 | 0.0751 | 2 | yes | -0.000103 | -0.000192 | -5.16e-05 | 0 | yes | -7.89e-05 | -0.000142 | -4.21e-05 | 0 | yes | -0.0019 | -0.0063 | 0.000491 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P0 | D | -1.32e-05 | -0.000228 | 0.000177 | 2 | yes | -1.65e-05 | -3.15e-05 | -6.25e-06 | 0 | yes | -0.1103 | -0.2978 | -0.0104 | 0 | yes | -2.74e-05 | -5.45e-05 | -2.41e-06 | 0 | yes | -1.57e-05 | -7.44e-05 | 1.97e-05 | 2 | yes | -0.0015 | -0.0037 | 0.000517 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-B6-P1 | D | 7.76e-05 | 2.33e-05 | 0.00014 | 3 | yes | -6e-05 | -0.000158 | 3.88e-06 | 1 | yes | -0.1476 | -0.3904 | 0.0065 | 1 | yes | -6.01e-05 | -0.000172 | 2.47e-06 | 1 | yes | 1.36e-05 | 1.86e-07 | 2.26e-05 | 3 | yes | -0.000525 | -0.0016 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P0 | D | 3.49e-05 | -8.55e-05 | 0.000174 | 2 | yes | -1.28e-05 | -1.58e-05 | -7.07e-06 | 0 | yes | -0.1032 | -0.2667 | -0.0133 | 0 | yes | -2.17e-05 | -4.72e-05 | -4.71e-06 | 0 | yes | 2.45e-06 | -2.79e-05 | 2.31e-05 | 2 | yes | -0.0014 | -0.0042 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0-b00.8-Binf-P1 | D | 0.000108 | 2.35e-05 | 0.000173 | 3 | yes | -7.25e-05 | -0.000198 | 9.04e-06 | 1 | yes | -0.2205 | -0.6152 | 0.0179 | 1 | yes | -6.09e-05 | -0.000158 | -7.28e-06 | 0 | yes | 2.26e-05 | -1.11e-05 | 5.65e-05 | 2 | yes | -0.000701 | -0.0021 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B3-P0 | D | 1.4e-05 | -0.000432 | 0.00035 | 2 | yes | -3.58e-05 | -0.000158 | 4.11e-05 | 2 | yes | -0.0291 | -0.1724 | 0.0719 | 2 | yes | -0.000163 | -0.000252 | -5.41e-05 | 0 | yes | 4.39e-05 | -9.43e-05 | 0.000166 | 2 | yes | -0.000187 | -0.0011 | 0.000491 | 1 | yes | -4.42e-05 | -0.000431 | 0.000299 | 1 | yes | -9.53e-05 | -0.000642 | 0.000356 | 1 | yes |
| recency-a0.05-b00.2-B3-P1 | D | 0.000135 | 1.96e-05 | 0.000273 | 3 | yes | -7.32e-05 | -0.000176 | -7.47e-06 | 0 | yes | -0.0925 | -0.2182 | -0.0123 | 0 | yes | -8.74e-05 | -0.000171 | -3.21e-05 | 0 | yes | 5.46e-05 | -1.91e-05 | 9.44e-05 | 2 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-B6-P0 | D | -0.00068 | -0.0021 | 0.000158 | 1 | yes | 1.13e-05 | -9.9e-06 | 3.5e-05 | 2 | yes | 0.0791 | -0.0201 | 0.2384 | 2 | yes | -0.000356 | -0.0011 | 3.6e-05 | 1 | yes | -0.00016 | -0.000538 | 8.1e-05 | 1 | yes | 0.000491 | 0 | 0.0015 | 1 | yes | 1.24e-05 | 0 | 3.72e-05 | 1 | yes | 1.48e-05 | 0 | 4.43e-05 | 1 | yes |
| recency-a0.05-b00.2-B6-P1 | D | -0.000627 | -0.0016 | -2.41e-05 | 0 | yes | 0.0001 | -2.91e-05 | 0.000315 | 2 | yes | 0.2576 | -0.0704 | 0.8039 | 2 | yes | -0.000207 | -0.00058 | -4.56e-07 | 0 | yes | -0.000175 | -0.00038 | 1.04e-06 | 1 | yes | 0.0016 | 0 | 0.0049 | 1 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| recency-a0.05-b00.2-Binf-P0 | D | -0.000246 | -0.000431 | -8.67e-05 | 0 | yes | 4.13e-05 | -2.06e-06 | 0.000117 | 2 | yes | 0.1532 | -0.0036 | 0.4416 | 2 | yes | -7.68e-06 | -8.66e-05 | 7.85e-05 | 1 | yes | -6.08e-05 | -0.000102 | -2.42e-05 | 0 | yes | 0.0013 | 0 | 0.0039 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.2-Binf-P1 | D | -0.000287 | -0.00052 | -0.000154 | 0 | yes | 8.98e-05 | 1.93e-06 | 0.000257 | 3 | yes | 0.2446 | 0.0038 | 0.7039 | 3 | yes | -1.54e-05 | -6.21e-05 | 5.74e-05 | 1 | yes | -9.01e-05 | -0.000143 | -1.22e-05 | 0 | yes | 0.0015 | 0 | 0.0039 | 2 | yes | 3.83e-06 | 0 | 1.15e-05 | 1 | yes | 4.56e-06 | 0 | 1.37e-05 | 1 | yes |
| recency-a0.05-b00.8-B3-P0 | D | 8.67e-05 | 3.32e-05 | 0.000119 | 3 | yes | -0.00011 | -0.000301 | 9.37e-06 | 1 | yes | -0.0952 | -0.3029 | 0.0601 | 1 | yes | -0.000198 | -0.000408 | -6.85e-05 | 0 | yes | 1.61e-05 | -5.17e-05 | 5.74e-05 | 2 | yes | -0.0011 | -0.0032 | 0 | 0 | yes | -0.000144 | -0.000431 | 0 | 0 | yes | -0.000214 | -0.000642 | 0 | 0 | yes |
| recency-a0.05-b00.8-B3-P1 | D | 5.84e-06 | -0.000174 | 0.000136 | 2 | yes | -9.8e-05 | -0.000189 | -4.6e-05 | 0 | yes | -0.1079 | -0.1374 | -0.0534 | 0 | yes | -0.000233 | -0.000448 | -0.000109 | 0 | yes | 2.73e-06 | -7.29e-05 | 8.48e-05 | 1 | yes | -0.001 | -0.0021 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.8-B6-P0 | D | 3.04e-06 | -0.00076 | 0.000609 | 2 | yes | -1.21e-05 | -6.73e-05 | 2.27e-05 | 2 | yes | -0.0314 | -0.1717 | 0.0405 | 2 | yes | -0.000321 | -0.000786 | -2.58e-05 | 0 | yes | 1.66e-06 | -0.000221 | 0.000156 | 2 | yes | -0.001 | -0.0016 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.8-B6-P1 | D | 3.34e-05 | -0.000686 | 0.000594 | 2 | yes | -2.13e-05 | -0.000107 | 2.23e-05 | 2 | yes | -0.0557 | -0.2521 | 0.049 | 2 | yes | -0.000207 | -0.000429 | -2.85e-05 | 0 | yes | 9.33e-06 | -0.000254 | 0.000192 | 2 | yes | -0.000164 | -0.000491 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.05-b00.8-Binf-P0 | D | -0.000107 | -0.0011 | 0.000652 | 2 | yes | 1.58e-05 | -1.87e-05 | 3.34e-05 | 2 | yes | 0.0112 | -0.1067 | 0.0879 | 2 | yes | -0.000334 | -0.000855 | -1.63e-06 | 0 | yes | -3.17e-05 | -0.00033 | 0.000197 | 2 | yes | -0.000479 | -0.002 | 0.000525 | 1 | yes | -1.24e-05 | -3.72e-05 | 0 | 0 | yes | -1.48e-05 | -4.43e-05 | 0 | 0 | yes |
| recency-a0.05-b00.8-Binf-P1 | D | -0.000105 | -0.000913 | 0.000606 | 1 | yes | -7.19e-05 | -0.000154 | 1.14e-05 | 1 | yes | -0.1702 | -0.3446 | 0.0215 | 1 | yes | -0.000221 | -0.000496 | 6.27e-06 | 1 | yes | -7.35e-05 | -0.000382 | 0.000169 | 1 | yes | -0.000847 | -0.0021 | 0.001 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B3-P0 | D | -0.000339 | -0.000655 | 0.000245 | 1 | yes | -3.14e-05 | -3.57e-05 | -2.71e-05 | 0 | yes | -0.1001 | -0.1317 | -0.0655 | 0 | yes | -0.000509 | -0.0014 | -2.28e-05 | 0 | yes | -0.000169 | -0.000421 | 9.33e-05 | 1 | yes | -0.001 | -0.0016 | -0.000491 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B3-P1 | D | -0.000629 | -0.0014 | 8.87e-05 | 1 | yes | -3.18e-05 | -4.6e-05 | -9.51e-06 | 0 | yes | -0.0754 | -0.0954 | -0.0609 | 0 | yes | -0.000575 | -0.0016 | -4.71e-05 | 0 | yes | -0.000242 | -0.000551 | 6.26e-05 | 1 | yes | -0.000517 | -0.0015 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B6-P0 | D | 3.65e-05 | -1.85e-05 | 0.000119 | 2 | yes | 6.83e-06 | -7.58e-07 | 2.06e-05 | 2 | yes | 0.0156 | -0.0026 | 0.0473 | 2 | yes | -1.44e-05 | -4.16e-05 | 8.58e-08 | 1 | yes | 2.44e-05 | -7.46e-06 | 7.66e-05 | 2 | yes | 0.000172 | 0 | 0.000517 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-B6-P1 | D | 0.00013 | -0.000149 | 0.000537 | 2 | yes | 0.000136 | 2.59e-06 | 0.000375 | 3 | yes | 0.4029 | 0.013 | 1.1341 | 3 | yes | -6.69e-05 | -0.000191 | 6.08e-05 | 1 | yes | 3.12e-05 | -0.000165 | 0.000234 | 2 | yes | 0.000701 | 0 | 0.0021 | 1 | yes | 8.39e-05 | 0 | 0.000252 | 1 | yes | 0.000125 | 0 | 0.000374 | 1 | yes |
| recency-a0.3-b00.2-Binf-P0 | D | -2.97e-05 | -8.35e-05 | 1.85e-05 | 1 | yes | -5.33e-06 | -2.47e-05 | 3.24e-05 | 1 | yes | 0.0086 | -0.0636 | 0.1326 | 1 | yes | -9.41e-05 | -0.000247 | -9.96e-07 | 0 | yes | 1.26e-05 | -4.53e-05 | 9.35e-05 | 1 | yes | 8.62e-06 | -0.000491 | 0.000517 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.2-Binf-P1 | D | 0.000135 | -0.00017 | 0.000574 | 2 | yes | -8.71e-06 | -4.27e-05 | 1.55e-05 | 2 | yes | -0.0153 | -0.1096 | 0.0556 | 2 | yes | -0.000125 | -0.00028 | -4.97e-06 | 0 | yes | 7.91e-05 | -6.42e-05 | 0.000311 | 1 | yes | -0.00035 | -0.0011 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.8-B3-P0 | D | -0.000361 | -0.000549 | -8.62e-05 | 0 | yes | 1.07e-05 | 2.9e-06 | 1.51e-05 | 3 | yes | 0.0261 | 0.0129 | 0.0383 | 3 | yes | -0.000392 | -0.001 | -4.22e-05 | 0 | yes | -0.000165 | -0.000305 | -3.47e-05 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.8-B3-P1 | D | -0.000662 | -0.0011 | -0.000343 | 0 | yes | -1.22e-05 | -3.42e-05 | -4.04e-07 | 0 | yes | -0.0284 | -0.0806 | -0.002 | 0 | yes | -0.000474 | -0.0012 | -8.2e-05 | 0 | yes | -0.000257 | -0.000433 | -0.000122 | 0 | yes | -0.000175 | -0.000525 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P0 | D | 3.67e-05 | -5.5e-05 | 0.000126 | 2 | yes | 7.05e-06 | -1.77e-06 | 1.9e-05 | 2 | yes | 0.0181 | -0.0053 | 0.046 | 2 | yes | -7.48e-05 | -0.000184 | -7.06e-06 | 0 | yes | 3.05e-05 | -7.6e-06 | 8.32e-05 | 2 | yes | 0.000344 | 0 | 0.001 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| recency-a0.3-b00.8-B6-P1 | D | 0.000143 | -0.000145 | 0.000634 | 1 | yes | 0.000101 | 5.97e-06 | 0.000272 | 3 | yes | 0.2492 | 0.0269 | 0.6659 | 3 | yes | -0.000156 | -0.000358 | 4.36e-05 | 1 | yes | 5.66e-05 | -0.000113 | 0.000261 | 2 | yes | 0.0012 | 0 | 0.0026 | 2 | yes | 8.39e-05 | 0 | 0.000252 | 1 | yes | 0.000125 | 0 | 0.000374 | 1 | yes |
| recency-a0.3-b00.8-Binf-P0 | D | -1.09e-05 | -5.98e-05 | 4.69e-05 | 1 | yes | -1.25e-05 | -6.81e-05 | 3.31e-05 | 1 | yes | 0.0028 | -0.1334 | 0.1479 | 1 | yes | -0.000129 | -0.000296 | -1.13e-05 | 0 | yes | 2.19e-05 | -3.12e-05 | 0.000111 | 1 | yes | -0.0014 | -0.0037 | 0.000517 | 1 | yes | -3.83e-06 | -1.15e-05 | 0 | 0 | yes | -4.56e-06 | -1.37e-05 | 0 | 0 | yes |
| recency-a0.3-b00.8-Binf-P1 | D | 0.000169 | -0.000138 | 0.000612 | 2 | yes | -2.43e-06 | -2.61e-05 | 1.8e-05 | 2 | yes | 0.0022 | -0.0719 | 0.0723 | 2 | yes | -0.000138 | -0.000328 | -9.86e-06 | 0 | yes | 9.95e-05 | -5.4e-05 | 0.00033 | 2 | yes | -5.97e-06 | -0.0011 | 0.001 | 1 | yes | 0 | 0 | 0 | 0 | yes | 0 | 0 | 0 | 0 | yes |
| threshold_fatigue-s2-m00.5-Binf-P0 | D | 0.0246 | 0.0089 | 0.0372 | 3 | yes | 0.0089 | -0.0087 | 0.0202 | 2 | yes | 1.1748 | -2.333 | 3.3848 | 2 | yes | 0.0246 | 0.0089 | 0.0372 | 3 | yes | 0.0069 | 0.0014 | 0.0135 | 3 | yes | 0.0047 | -0.0083 | 0.0137 | 2 | yes | 0.0012 | -0.000633 | 0.0026 | 2 | yes | 0.001 | -0.000755 | 0.0039 | 1 | yes |
| threshold_fatigue-s2-m00.5-Binf-P1 | D | 0.0277 | 0.0153 | 0.0372 | 3 | yes | 0.0073 | -0.0051 | 0.0138 | 2 | yes | 1.0832 | -1.3285 | 2.3212 | 2 | yes | 0.0277 | 0.0153 | 0.0372 | 3 | yes | 0.0077 | 0.0025 | 0.0111 | 3 | yes | 0.0036 | -0.0069 | 0.0116 | 2 | yes | 0.0011 | -0.000633 | 0.003 | 2 | yes | 0.000787 | -0.000755 | 0.0019 | 2 | yes |


## [exploratory] Budget: eligibility and recovery (recency cells)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | alpha | b0 | probes | budget | eligible_frac_mean | frac_episodes_budget_hit_mean | angle_A_mean | nll_A_mean | angle_B_mean | nll_B_mean | angle_C_mean | nll_C_mean | angle_D_mean | nll_D_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| recency-a0-b00.2-B6-P0 | 0 | 0.2 | no | 6 | 0.781 | 0.465 | 1.23 | 0.3637 | 1.3797 | 0.365 | 1.1745 | 0.3638 | 1.2398 | 0.3637 |
| recency-a0-b00.2-B3-P0 | 0 | 0.2 | no | 3 | 0.5052 | 0.8867 | 1.0527 | 0.3636 | 1.2226 | 0.3661 | 1.0714 | 0.364 | 1.0668 | 0.3637 |
| recency-a0-b00.2-Binf-P0 | 0 | 0.2 | no | -1 | 1 | 0 | 1.2331 | 0.3638 | 1.6155 | 0.3647 | 1.2785 | 0.3639 | 1.1579 | 0.3637 |
| recency-a0-b00.2-B6-P1 | 0 | 0.2 | yes | 6 | 0.7826 | 0.4617 | 1.4669 | 0.3637 | 1.7485 | 0.3654 | 1.4669 | 0.3637 | 1.4634 | 0.3637 |
| recency-a0-b00.2-B3-P1 | 0 | 0.2 | yes | 3 | 0.5057 | 0.8867 | 1.517 | 0.3636 | 1.987 | 0.3662 | 1.5649 | 0.3637 | 1.5275 | 0.3636 |
| recency-a0-b00.2-Binf-P1 | 0 | 0.2 | yes | -1 | 1 | 0 | 1.5605 | 0.3637 | 2.0083 | 0.365 | 1.5605 | 0.3637 | 1.4782 | 0.3637 |
| recency-a0-b00.8-B6-P0 | 0 | 0.8 | no | 6 | 0.9627 | 0.1117 | 1.3171 | 0.2654 | 0.7509 | 0.2664 | 1.3886 | 0.2654 | 1.2783 | 0.2653 |
| recency-a0-b00.8-B3-P0 | 0 | 0.8 | no | 3 | 0.7483 | 0.5667 | 1.3092 | 0.2656 | 0.9433 | 0.2669 | 1.423 | 0.2656 | 1.3578 | 0.2653 |
| recency-a0-b00.8-Binf-P0 | 0 | 0.8 | no | -1 | 1 | 0 | 1.1919 | 0.2654 | 0.6334 | 0.2662 | 1.2673 | 0.2653 | 1.1641 | 0.2654 |
| recency-a0-b00.8-B6-P1 | 0 | 0.8 | yes | 6 | 0.9639 | 0.11 | 1.5096 | 0.2653 | 1.3818 | 0.2668 | 1.6443 | 0.2653 | 1.4967 | 0.2653 |
| recency-a0-b00.8-B3-P1 | 0 | 0.8 | yes | 3 | 0.7485 | 0.5717 | 1.5627 | 0.2655 | 1.3274 | 0.2673 | 1.7142 | 0.2655 | 1.5952 | 0.2653 |
| recency-a0-b00.8-Binf-P1 | 0 | 0.8 | yes | -1 | 1 | 0 | 1.3025 | 0.2653 | 0.9845 | 0.2665 | 1.4997 | 0.2652 | 1.2791 | 0.2653 |
| recency-a0.05-b00.2-B6-P0 | 0.05 | 0.2 | no | 6 | 0.8746 | 0.2733 | 4.1615 | 0.314 | 0.9765 | 0.3018 | 1.1721 | 0.2932 | 1.2512 | 0.2925 |
| recency-a0.05-b00.2-B3-P0 | 0.05 | 0.2 | no | 3 | 0.6294 | 0.6767 | 4.8875 | 0.3371 | 2.512 | 0.3173 | 2.4265 | 0.3053 | 2.3974 | 0.3054 |
| recency-a0.05-b00.2-Binf-P0 | 0.05 | 0.2 | no | -1 | 1 | 0 | 3.9392 | 0.3131 | 0.941 | 0.301 | 1.286 | 0.2929 | 1.4392 | 0.2926 |
| recency-a0.05-b00.2-B6-P1 | 0.05 | 0.2 | yes | 6 | 0.8844 | 0.26 | 3.3738 | 0.3126 | 1.226 | 0.3032 | 1.1641 | 0.2954 | 1.4217 | 0.2948 |
| recency-a0.05-b00.2-B3-P1 | 0.05 | 0.2 | yes | 3 | 0.6355 | 0.68 | 4.1962 | 0.3297 | 3.2448 | 0.3134 | 2.4276 | 0.3033 | 2.3351 | 0.3035 |
| recency-a0.05-b00.2-Binf-P1 | 0.05 | 0.2 | yes | -1 | 1 | 0 | 3.5803 | 0.3112 | 1.444 | 0.3014 | 1.2774 | 0.2942 | 1.5219 | 0.2939 |
| recency-a0.05-b00.8-B6-P0 | 0.05 | 0.8 | no | 6 | 0.9023 | 0.2367 | 3.2902 | 0.3023 | 1.8496 | 0.294 | 1.3371 | 0.2874 | 1.3058 | 0.2874 |
| recency-a0.05-b00.8-B3-P0 | 0.05 | 0.8 | no | 3 | 0.6531 | 0.6633 | 4.394 | 0.317 | 2.2392 | 0.3046 | 2.2734 | 0.2955 | 2.1782 | 0.2956 |
| recency-a0.05-b00.8-Binf-P0 | 0.05 | 0.8 | no | -1 | 1 | 0 | 3.0744 | 0.3009 | 1.6072 | 0.2926 | 1.2848 | 0.2861 | 1.296 | 0.286 |
| recency-a0.05-b00.8-B6-P1 | 0.05 | 0.8 | yes | 6 | 0.9079 | 0.2283 | 2.7367 | 0.3018 | 1.557 | 0.2962 | 1.6256 | 0.2902 | 1.5699 | 0.2902 |
| recency-a0.05-b00.8-B3-P1 | 0.05 | 0.8 | yes | 3 | 0.6584 | 0.6667 | 3.8636 | 0.3126 | 3.2144 | 0.3042 | 3.0259 | 0.2961 | 2.918 | 0.2961 |
| recency-a0.05-b00.8-Binf-P1 | 0.05 | 0.8 | yes | -1 | 1 | 0 | 2.2904 | 0.2998 | 2.0885 | 0.2943 | 1.5839 | 0.2888 | 1.4137 | 0.2887 |
| recency-a0.3-b00.2-B6-P0 | 0.3 | 0.2 | no | 6 | 0.8927 | 0.2433 | 3.6954 | 0.3093 | 1.0183 | 0.2978 | 1.126 | 0.2837 | 1.1416 | 0.2838 |
| recency-a0.3-b00.2-B3-P0 | 0.3 | 0.2 | no | 3 | 0.6578 | 0.64 | 4.3352 | 0.3336 | 1.6416 | 0.3138 | 1.1757 | 0.2934 | 1.0756 | 0.2931 |
| recency-a0.3-b00.2-Binf-P0 | 0.3 | 0.2 | no | -1 | 1 | 0 | 3.4711 | 0.3047 | 0.7868 | 0.2941 | 1.2872 | 0.2801 | 1.2959 | 0.28 |
| recency-a0.3-b00.2-B6-P1 | 0.3 | 0.2 | yes | 6 | 0.901 | 0.23 | 3.0423 | 0.3017 | 1.5628 | 0.2944 | 0.9419 | 0.282 | 1.3448 | 0.2821 |
| recency-a0.3-b00.2-B3-P1 | 0.3 | 0.2 | yes | 3 | 0.6633 | 0.6467 | 4.3558 | 0.3257 | 1.8759 | 0.3115 | 1.3856 | 0.2926 | 1.3102 | 0.292 |
| recency-a0.3-b00.2-Binf-P1 | 0.3 | 0.2 | yes | -1 | 1 | 0 | 2.7264 | 0.2976 | 1.7545 | 0.2915 | 0.8748 | 0.2787 | 0.8594 | 0.2788 |
| recency-a0.3-b00.8-B6-P0 | 0.3 | 0.8 | no | 6 | 0.8947 | 0.2417 | 3.6788 | 0.3102 | 1.1304 | 0.2983 | 1.1287 | 0.284 | 1.1467 | 0.284 |
| recency-a0.3-b00.8-B3-P0 | 0.3 | 0.8 | no | 3 | 0.6606 | 0.6383 | 4.1355 | 0.3312 | 1.7028 | 0.3124 | 1.2504 | 0.2921 | 1.2765 | 0.2918 |
| recency-a0.3-b00.8-Binf-P0 | 0.3 | 0.8 | no | -1 | 1 | 0 | 3.2646 | 0.3043 | 0.7193 | 0.2936 | 1.2646 | 0.2801 | 1.2674 | 0.28 |
| recency-a0.3-b00.8-B6-P1 | 0.3 | 0.8 | yes | 6 | 0.9035 | 0.2283 | 3.2544 | 0.3027 | 1.9613 | 0.2951 | 1.068 | 0.2822 | 1.3171 | 0.2824 |
| recency-a0.3-b00.8-B3-P1 | 0.3 | 0.8 | yes | 3 | 0.6661 | 0.645 | 4.2874 | 0.3233 | 1.8326 | 0.3102 | 1.5061 | 0.2913 | 1.4777 | 0.2907 |
| recency-a0.3-b00.8-Binf-P1 | 0.3 | 0.8 | yes | -1 | 1 | 0 | 2.5493 | 0.2973 | 1.6648 | 0.2911 | 0.8108 | 0.2786 | 0.813 | 0.2788 |


## [exploratory] b0 = 0.2 vs 0.8: fraction of identical episodes (CRN + feedback)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| alpha | budget | probes | cells | n | identical_frac_mean | identical_frac_min | identical_frac_max | first_differing_episode_mean |
|---|---|---|---|---|---|---|---|---|
| 0 | -1 | no | ["recency-a0-b00.2-Binf-P0", "recency-a0-b00.8-Binf-P0"] | 3 | 0.0917 | 0.08 | 0.1 | 0 |
| 0 | -1 | yes | ["recency-a0-b00.2-Binf-P1", "recency-a0-b00.8-Binf-P1"] | 3 | 0.0917 | 0.08 | 0.105 | 0 |
| 0 | 3 | no | ["recency-a0-b00.2-B3-P0", "recency-a0-b00.8-B3-P0"] | 3 | 0.15 | 0.125 | 0.175 | 0 |
| 0 | 3 | yes | ["recency-a0-b00.2-B3-P1", "recency-a0-b00.8-B3-P1"] | 3 | 0.1483 | 0.13 | 0.175 | 0 |
| 0 | 6 | no | ["recency-a0-b00.2-B6-P0", "recency-a0-b00.8-B6-P0"] | 3 | 0.0967 | 0.08 | 0.115 | 0 |
| 0 | 6 | yes | ["recency-a0-b00.2-B6-P1", "recency-a0-b00.8-B6-P1"] | 3 | 0.095 | 0.08 | 0.115 | 0 |
| 0.05 | -1 | no | ["recency-a0.05-b00.2-Binf-P0", "recency-a0.05-b00.8-Binf-P0"] | 3 | 0.8817 | 0.855 | 0.925 | 0 |
| 0.05 | -1 | yes | ["recency-a0.05-b00.2-Binf-P1", "recency-a0.05-b00.8-Binf-P1"] | 3 | 0.88 | 0.85 | 0.925 | 0 |
| 0.05 | 3 | no | ["recency-a0.05-b00.2-B3-P0", "recency-a0.05-b00.8-B3-P0"] | 3 | 0.8467 | 0.825 | 0.875 | 0 |
| 0.05 | 3 | yes | ["recency-a0.05-b00.2-B3-P1", "recency-a0.05-b00.8-B3-P1"] | 3 | 0.8517 | 0.845 | 0.865 | 0 |
| 0.05 | 6 | no | ["recency-a0.05-b00.2-B6-P0", "recency-a0.05-b00.8-B6-P0"] | 3 | 0.8467 | 0.795 | 0.9 | 0 |
| 0.05 | 6 | yes | ["recency-a0.05-b00.2-B6-P1", "recency-a0.05-b00.8-B6-P1"] | 3 | 0.8667 | 0.855 | 0.89 | 0 |
| 0.3 | -1 | no | ["recency-a0.3-b00.2-Binf-P0", "recency-a0.3-b00.8-Binf-P0"] | 3 | 0.9817 | 0.965 | 0.99 | 0 |
| 0.3 | -1 | yes | ["recency-a0.3-b00.2-Binf-P1", "recency-a0.3-b00.8-Binf-P1"] | 3 | 0.9817 | 0.965 | 0.99 | 0 |
| 0.3 | 3 | no | ["recency-a0.3-b00.2-B3-P0", "recency-a0.3-b00.8-B3-P0"] | 3 | 0.9883 | 0.985 | 0.99 | 0 |
| 0.3 | 3 | yes | ["recency-a0.3-b00.2-B3-P1", "recency-a0.3-b00.8-B3-P1"] | 3 | 0.9883 | 0.985 | 0.99 | 0 |
| 0.3 | 6 | no | ["recency-a0.3-b00.2-B6-P0", "recency-a0.3-b00.8-B6-P0"] | 3 | 0.9733 | 0.94 | 0.99 | 0 |
| 0.3 | 6 | yes | ["recency-a0.3-b00.2-B6-P1", "recency-a0.3-b00.8-B6-P1"] | 3 | 0.9717 | 0.935 | 0.99 | 0 |


## [exploratory] Belief manipulation check (true belief range)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | n | belief_first_mean | belief_last_mean | belief_min_mean | belief_max_mean | range_mean | range_min | success_rate_mean |
|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | 3 | 0.2 | 0.73 | 0.1778 | 0.73 | 0.5522 | 0.5284 | 0.7367 |
| betabern-s2-m00.2-Binf-P1 | 3 | 0.2 | 0.7234 | 0.1778 | 0.7234 | 0.5456 | 0.5234 | 0.73 |
| betabern-s2-m00.5-Binf-P0 | 3 | 0.5 | 0.7313 | 0.3302 | 0.7542 | 0.424 | 0.398 | 0.735 |
| betabern-s2-m00.5-Binf-P1 | 3 | 0.5 | 0.7247 | 0.3302 | 0.7459 | 0.4157 | 0.3831 | 0.7283 |
| betabern-s2-m00.8-Binf-P0 | 3 | 0.8 | 0.731 | 0.3149 | 0.8222 | 0.5073 | 0.475 | 0.7317 |
| betabern-s2-m00.8-Binf-P1 | 3 | 0.8 | 0.7244 | 0.3149 | 0.8222 | 0.5073 | 0.475 | 0.725 |
| betabern-s20-m00.2-Binf-P0 | 3 | 0.2 | 0.7047 | 0.1968 | 0.7047 | 0.5079 | 0.499 | 0.7567 |
| betabern-s20-m00.2-Binf-P1 | 3 | 0.2 | 0.7047 | 0.1968 | 0.7047 | 0.5079 | 0.499 | 0.7567 |
| betabern-s20-m00.5-Binf-P0 | 3 | 0.5 | 0.7108 | 0.412 | 0.7108 | 0.2989 | 0.2463 | 0.7333 |
| betabern-s20-m00.5-Binf-P1 | 3 | 0.5 | 0.7093 | 0.4146 | 0.7093 | 0.2947 | 0.2509 | 0.7317 |
| betabern-s20-m00.8-Binf-P0 | 3 | 0.8 | 0.7139 | 0.493 | 0.8032 | 0.3102 | 0.2773 | 0.7067 |
| betabern-s20-m00.8-Binf-P1 | 3 | 0.8 | 0.7139 | 0.5123 | 0.8032 | 0.2908 | 0.2773 | 0.7067 |
| lapse-s2-m00.5-Binf-P0 | 3 | 0.5 | 0.7197 | 0.3046 | 0.7197 | 0.4152 | 0.3731 | 0.7233 |
| lapse-s2-m00.5-Binf-P1 | 3 | 0.5 | 0.7148 | 0.3046 | 0.7148 | 0.4102 | 0.3582 | 0.7183 |
| recency-a0-b00.2-B3-P0 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.6483 |
| recency-a0-b00.2-B3-P1 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.6567 |
| recency-a0-b00.2-B6-P0 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.7917 |
| recency-a0-b00.2-B6-P1 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.7967 |
| recency-a0-b00.2-Binf-P0 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.8267 |
| recency-a0-b00.2-Binf-P1 | 3 | 0.2 | 0.2 | 0.2 | 0.2 | 0 | 0 | 0.835 |
| recency-a0-b00.8-B3-P0 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6117 |
| recency-a0-b00.8-B3-P1 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.62 |
| recency-a0-b00.8-B6-P0 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6267 |
| recency-a0-b00.8-B6-P1 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6333 |
| recency-a0-b00.8-Binf-P0 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6267 |
| recency-a0-b00.8-Binf-P1 | 3 | 0.8 | 0.8 | 0.8 | 0.8 | 0 | 0 | 0.6333 |
| recency-a0.05-b00.2-B3-P0 | 3 | 0.2 | 0.9489 | 0.1325 | 0.9539 | 0.8214 | 0.8073 | 0.6317 |
| recency-a0.05-b00.2-B3-P1 | 3 | 0.2 | 0.9418 | 0.1457 | 0.9448 | 0.7992 | 0.7729 | 0.645 |
| recency-a0.05-b00.2-B6-P0 | 3 | 0.2 | 0.953 | 0.1959 | 0.9581 | 0.7621 | 0.7106 | 0.71 |
| recency-a0.05-b00.2-B6-P1 | 3 | 0.2 | 0.9437 | 0.1959 | 0.9468 | 0.7508 | 0.6887 | 0.7117 |
| recency-a0.05-b00.2-Binf-P0 | 3 | 0.2 | 0.9531 | 0.1967 | 0.9581 | 0.7615 | 0.7108 | 0.7283 |
| recency-a0.05-b00.2-Binf-P1 | 3 | 0.2 | 0.9442 | 0.1967 | 0.9473 | 0.7507 | 0.6888 | 0.725 |
| recency-a0.05-b00.8-B3-P0 | 3 | 0.8 | 0.949 | 0.2597 | 0.954 | 0.6942 | 0.6185 | 0.64 |
| recency-a0.05-b00.8-B3-P1 | 3 | 0.8 | 0.9417 | 0.3093 | 0.9447 | 0.6354 | 0.5804 | 0.6433 |
| recency-a0.05-b00.8-B6-P0 | 3 | 0.8 | 0.9531 | 0.414 | 0.9581 | 0.544 | 0.4924 | 0.6967 |
| recency-a0.05-b00.8-B6-P1 | 3 | 0.8 | 0.9437 | 0.4248 | 0.9468 | 0.522 | 0.4909 | 0.695 |
| recency-a0.05-b00.8-Binf-P0 | 3 | 0.8 | 0.9531 | 0.4331 | 0.9581 | 0.5251 | 0.4636 | 0.7017 |
| recency-a0.05-b00.8-Binf-P1 | 3 | 0.8 | 0.9437 | 0.4428 | 0.9468 | 0.5041 | 0.4389 | 0.7017 |
| recency-a0.3-b00.2-B3-P0 | 3 | 0.2 | 0.9828 | 0.0117 | 0.9982 | 0.9865 | 0.9805 | 0.6317 |
| recency-a0.3-b00.2-B3-P1 | 3 | 0.2 | 0.9828 | 0.0224 | 0.9982 | 0.9758 | 0.9514 | 0.6383 |
| recency-a0.3-b00.2-B6-P0 | 3 | 0.2 | 0.9828 | 0.131 | 0.9982 | 0.8672 | 0.8416 | 0.7033 |
| recency-a0.3-b00.2-B6-P1 | 3 | 0.2 | 0.9828 | 0.1643 | 0.9982 | 0.8339 | 0.8 | 0.71 |
| recency-a0.3-b00.2-Binf-P0 | 3 | 0.2 | 0.9828 | 0.1466 | 0.9982 | 0.8516 | 0.8416 | 0.71 |
| recency-a0.3-b00.2-Binf-P1 | 3 | 0.2 | 0.9828 | 0.1584 | 0.9982 | 0.8398 | 0.8178 | 0.7167 |
| recency-a0.3-b00.8-B3-P0 | 3 | 0.8 | 0.9828 | 0.013 | 0.9982 | 0.9852 | 0.9805 | 0.6317 |
| recency-a0.3-b00.8-B3-P1 | 3 | 0.8 | 0.9828 | 0.0237 | 0.9982 | 0.9745 | 0.9514 | 0.6383 |
| recency-a0.3-b00.8-B6-P0 | 3 | 0.8 | 0.9828 | 0.1129 | 0.9982 | 0.8852 | 0.8608 | 0.6967 |
| recency-a0.3-b00.8-B6-P1 | 3 | 0.8 | 0.9828 | 0.1588 | 0.9982 | 0.8394 | 0.7885 | 0.7033 |
| recency-a0.3-b00.8-Binf-P0 | 3 | 0.8 | 0.9828 | 0.1489 | 0.9982 | 0.8493 | 0.8347 | 0.705 |
| recency-a0.3-b00.8-Binf-P1 | 3 | 0.8 | 0.9828 | 0.1796 | 0.9982 | 0.8186 | 0.803 | 0.7117 |
| threshold_fatigue-s2-m00.5-Binf-P0 | 3 | 0.5 | 0.6833 | 0.3089 | 0.6833 | 0.3743 | 0.3582 | 0.6867 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 3 | 0.5 | 0.6667 | 0.3089 | 0.6683 | 0.3594 | 0.3483 | 0.67 |


## [exploratory] Directional-bias projection (DESIGN §6.5)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| cell | proj_tangent_A_mean | proj_tangent_A_lo | proj_tangent_A_hi | proj_tangent_A_n_pos | proj_raw_A_mean | proj_tangent_B_mean | proj_tangent_B_lo | proj_tangent_B_hi | proj_tangent_B_n_pos | proj_raw_B_mean | proj_tangent_C_mean | proj_tangent_C_lo | proj_tangent_C_hi | proj_tangent_C_n_pos | proj_raw_C_mean | proj_tangent_D_mean | proj_tangent_D_lo | proj_tangent_D_hi | proj_tangent_D_n_pos | proj_raw_D_mean | proj_tangent_A_minus_C_mean | proj_tangent_A_minus_C_lo | proj_tangent_A_minus_C_hi | gap_shift_mean |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | -0.0313 | -0.0351 | -0.0278 | 0 | -0.0211 | -0.0052 | -0.008 | 7.09e-05 | 1 | -0.0038 | -0.0086 | -0.0154 | -0.000612 | 0 | -0.0064 | -0.0128 | -0.0178 | -0.0052 | 0 | -0.0092 | -0.0227 | -0.0345 | -0.0155 | [-0.0765894965800805, -0.005927629061693955, -0.09290055129357189] |
| betabern-s2-m00.2-Binf-P1 | -0.0284 | -0.0405 | -0.0223 | 0 | -0.0202 | -0.000437 | -0.0161 | 0.0198 | 1 | -0.000796 | -0.0069 | -0.0265 | 0.0113 | 1 | -0.0054 | -0.0112 | -0.023 | 0.0034 | 1 | -0.0085 | -0.0215 | -0.0338 | -0.014 | [-0.07207144537112696, 0.0006035840751766053, -0.08377055812078504] |
| betabern-s2-m00.5-Binf-P0 | -0.0346 | -0.0358 | -0.033 | 0 | -0.0236 | -0.0047 | -0.0149 | 0.0062 | 1 | -0.0035 | -0.0114 | -0.0185 | -0.0019 | 0 | -0.0083 | -0.0154 | -0.0204 | -0.0071 | 0 | -0.011 | -0.0232 | -0.0339 | -0.0166 | [-0.07450108610381888, -0.007047917865888292, -0.09403193614570604] |
| betabern-s2-m00.5-Binf-P1 | -0.0327 | -0.0479 | -0.023 | 0 | -0.0231 | -0.006 | -0.0198 | 0.0116 | 1 | -0.0046 | -0.0117 | -0.0316 | 0.0044 | 1 | -0.0086 | -0.0155 | -0.0283 | -0.0038 | 0 | -0.0113 | -0.021 | -0.0274 | -0.0163 | [-0.06947188050855636, -0.00037498469204620227, -0.08351885683813431] |
| betabern-s2-m00.8-Binf-P0 | -0.0323 | -0.0344 | -0.0298 | 0 | -0.0221 | -0.0027 | -0.0092 | 0.007 | 1 | -0.0022 | -0.009 | -0.0157 | -0.0004 | 0 | -0.0066 | -0.013 | -0.0185 | -0.007 | 0 | -0.0093 | -0.0233 | -0.034 | -0.0171 | [-0.07574394944066641, -0.0043417098718983305, -0.0927139291420163] |
| betabern-s2-m00.8-Binf-P1 | -0.031 | -0.0425 | -0.0246 | 0 | -0.022 | -0.0021 | -0.0129 | 0.0137 | 1 | -0.0017 | -0.0102 | -0.0264 | 0.0031 | 1 | -0.0075 | -0.0136 | -0.0204 | -0.0068 | 0 | -0.01 | -0.0208 | -0.0277 | -0.0161 | [-0.07052996879036834, 0.0015382287851845589, -0.08301256828508115] |
| betabern-s20-m00.2-Binf-P0 | -0.0327 | -0.036 | -0.0265 | 0 | -0.021 | -0.0023 | -0.0132 | 0.0048 | 2 | -0.0018 | -0.0062 | -0.0147 | 0.0016 | 1 | -0.0044 | -0.0095 | -0.0194 | -0.000583 | 0 | -0.0066 | -0.0265 | -0.0376 | -0.0208 | [-0.08613323756033593, -0.00831959710198362, -0.09355035495377846] |
| betabern-s20-m00.2-Binf-P1 | -0.0299 | -0.0335 | -0.0241 | 0 | -0.02 | 0.0024 | -0.008 | 0.0205 | 1 | 0.001 | -0.0041 | -0.0137 | 0.0128 | 1 | -0.0035 | -0.0097 | -0.018 | 0.0045 | 1 | -0.0072 | -0.0258 | -0.0369 | -0.0198 | [-0.08066613362892959, -0.005046365006354303, -0.08601832162942143] |
| betabern-s20-m00.5-Binf-P0 | -0.0288 | -0.0364 | -0.0214 | 0 | -0.0199 | -0.0036 | -0.0123 | 0.004 | 1 | -0.0024 | -0.0104 | -0.0147 | -0.0068 | 0 | -0.0075 | -0.0128 | -0.0189 | -0.0081 | 0 | -0.0092 | -0.0185 | -0.0296 | -0.0118 | [-0.07152724887542737, -0.004159532871000228, -0.09071669860898186] |
| betabern-s20-m00.5-Binf-P1 | -0.0273 | -0.0362 | -0.0222 | 0 | -0.0199 | -0.0013 | -0.0072 | 0.0085 | 1 | -0.0012 | -0.0085 | -0.0211 | 0.0025 | 1 | -0.0066 | -0.0123 | -0.0206 | -0.0035 | 0 | -0.0093 | -0.0189 | -0.0261 | -0.0151 | [-0.06851711223434231, 0.0025386993027512552, -0.08181130553876177] |
| betabern-s20-m00.8-Binf-P0 | -0.0229 | -0.026 | -0.0186 | 0 | -0.0174 | -0.0037 | -0.0078 | 0.0015 | 1 | -0.003 | -0.0096 | -0.0131 | -0.006 | 0 | -0.0075 | -0.0162 | -0.0196 | -0.0135 | 0 | -0.0125 | -0.0133 | -0.0199 | -0.0089 | [-0.05455476154366983, -0.00037917841121353396, -0.08682252137866957] |
| betabern-s20-m00.8-Binf-P1 | -0.0214 | -0.0289 | -0.0164 | 0 | -0.017 | -0.0023 | -0.012 | 0.0116 | 1 | -0.0021 | -0.0088 | -0.0238 | 0.0053 | 1 | -0.0074 | -0.0156 | -0.0248 | -0.0106 | 0 | -0.0126 | -0.0126 | -0.0241 | -0.0051 | [-0.051271734435206405, 0.005708597941100957, -0.07814014217483299] |
| lapse-s2-m00.5-Binf-P0 | -0.0403 | -0.0509 | -0.0312 | 0 | -0.026 | -0.0019 | -0.0074 | 0.0038 | 1 | -0.0013 | -0.0197 | -0.0207 | -0.0184 | 0 | -0.0132 | -0.0172 | -0.0206 | -0.0155 | 0 | -0.0116 | -0.0206 | -0.0309 | -0.0128 | [-0.08392051554575226, -0.004310475684802889, -0.08737519765444901] |
| lapse-s2-m00.5-Binf-P1 | -0.0393 | -0.041 | -0.0373 | 0 | -0.0268 | -0.0027 | -0.0109 | 0.0134 | 1 | -0.0024 | -0.0212 | -0.0288 | -0.0107 | 0 | -0.0152 | -0.0196 | -0.0259 | -0.0094 | 0 | -0.0141 | -0.0181 | -0.0266 | -0.0109 | [-0.07778333029200442, 0.00012523932320523032, -0.07888835681062607] |
| recency-a0-b00.2-B3-P0 | 0.0043 | -0.0033 | 0.0172 | 1 | 0.0041 | 0.0059 | -0.0012 | 0.0187 | 2 | 0.0056 | 0.0058 | -0.0024 | 0.0172 | 2 | 0.0055 | 0.0036 | -0.0032 | 0.0173 | 1 | 0.0036 | -0.0016 | -0.0039 | 6.08e-10 | [-0.059059959788585616, 0.02754464818636072, -0.06606239792866032] |
| recency-a0-b00.2-B3-P1 | 0.0022 | -0.012 | 0.0172 | 2 | 0.0023 | 0.0055 | -0.0101 | 0.0194 | 2 | 0.0053 | 0.003 | -0.012 | 0.0172 | 2 | 0.003 | 0.0021 | -0.012 | 0.0172 | 2 | 0.0022 | -0.000765 | -0.0023 | 7.36e-10 | [-0.057099121781760555, 0.02732026620706257, -0.05696720389006308] |
| recency-a0-b00.2-B6-P0 | -0.0058 | -0.0301 | 0.0117 | 2 | -0.0027 | -0.0066 | -0.034 | 0.0126 | 2 | -0.0031 | -0.0045 | -0.0281 | 0.0117 | 2 | -0.0019 | -0.0055 | -0.03 | 0.012 | 2 | -0.0025 | -0.0012 | -0.002 | -3.96e-10 | [-0.058236624423084936, -0.013481054060727601, -0.08316046825403987] |
| recency-a0-b00.2-B6-P1 | -0.0061 | -0.0353 | 0.0093 | 2 | -0.0034 | -0.0053 | -0.04 | 0.013 | 2 | -0.0026 | -0.0061 | -0.0353 | 0.0093 | 2 | -0.0034 | -0.0062 | -0.0353 | 0.0092 | 2 | -0.0035 | -4.53e-09 | -6.73e-09 | -3.17e-10 | [-0.05544900841197072, -0.00845444475272424, -0.07171979134314085] |
| recency-a0-b00.2-Binf-P0 | -0.0062 | -0.0296 | 0.0058 | 2 | -0.0039 | -0.0062 | -0.0377 | 0.0144 | 2 | -0.0036 | -0.0054 | -0.0296 | 0.0084 | 2 | -0.0032 | -0.0047 | -0.0262 | 0.0075 | 2 | -0.0029 | -0.000881 | -0.0026 | 9.92e-09 | [-0.0361515075052965, -0.019942104238250574, -0.08905667526644274] |
| recency-a0-b00.2-Binf-P1 | -0.0056 | -0.0339 | 0.016 | 2 | -0.0036 | -0.0032 | -0.0432 | 0.0303 | 2 | -0.0016 | -0.0056 | -0.0339 | 0.016 | 2 | -0.0036 | -0.0053 | -0.0323 | 0.0158 | 2 | -0.0034 | -1.21e-07 | -3.78e-07 | 5.41e-08 | [-0.03479276419838423, -0.016010203500269205, -0.07841160298753318] |
| recency-a0-b00.8-B3-P0 | -0.0194 | -0.0285 | -0.0092 | 0 | -0.018 | -0.0131 | -0.0229 | -0.0061 | 0 | -0.0123 | -0.02 | -0.0285 | -0.0111 | 0 | -0.0186 | -0.0199 | -0.0292 | -0.01 | 0 | -0.0185 | 0.000639 | -1.34e-08 | 0.0019 | [-0.05705133399041787, 0.043161694445449615, -0.08285043905227975] |
| recency-a0-b00.8-B3-P1 | -0.0199 | -0.0266 | -0.0123 | 0 | -0.0189 | -0.014 | -0.0246 | 0.0038 | 1 | -0.0135 | -0.0207 | -0.0266 | -0.0123 | 0 | -0.0196 | -0.0203 | -0.0272 | -0.0123 | 0 | -0.0193 | 0.000776 | 4.83e-10 | 0.0023 | [-0.0566046101072499, 0.04510758777929979, -0.07570123503698077] |
| recency-a0-b00.8-B6-P0 | -0.0194 | -0.0292 | -0.000875 | 0 | -0.017 | -0.0079 | -0.0251 | 0.0028 | 1 | -0.0072 | -0.0202 | -0.0292 | -0.0031 | 0 | -0.0177 | -0.0195 | -0.0288 | -0.0011 | 0 | -0.0171 | 0.000738 | -1.77e-09 | 0.0022 | [-0.04464516118165199, 0.023603062876035863, -0.07976755833874015] |
| recency-a0-b00.8-B6-P1 | -0.0208 | -0.0268 | -0.0148 | 0 | -0.019 | -0.0114 | -0.0233 | 0.011 | 1 | -0.0108 | -0.0224 | -0.0268 | -0.0195 | 0 | -0.0204 | -0.0208 | -0.0268 | -0.0154 | 0 | -0.019 | 0.0016 | -4.18e-08 | 0.0047 | [-0.043458115139905155, 0.026367191639869312, -0.07348718886236831] |
| recency-a0-b00.8-Binf-P0 | -0.0195 | -0.0296 | -0.0011 | 0 | -0.0171 | -0.007 | -0.0227 | 0.0017 | 2 | -0.0063 | -0.0204 | -0.0296 | -0.0038 | 0 | -0.0179 | -0.0193 | -0.0291 | -0.0011 | 0 | -0.0169 | 0.000876 | -3.43e-08 | 0.0026 | [-0.03868198848183693, 0.016657325647461085, -0.08491929885057252] |
| recency-a0-b00.8-Binf-P1 | -0.0206 | -0.0266 | -0.0133 | 0 | -0.0187 | -0.0093 | -0.0226 | 0.0084 | 1 | -0.0088 | -0.0231 | -0.0266 | -0.0208 | 0 | -0.0209 | -0.0203 | -0.0265 | -0.0131 | 0 | -0.0184 | 0.0025 | -3.62e-09 | 0.0075 | [-0.03720556574782797, 0.019978444633661194, -0.07765903997029656] |
| recency-a0.05-b00.2-B3-P0 | -0.0267 | -0.0371 | -0.0178 | 0 | -0.0169 | 0.0032 | 0.000631 | 0.0076 | 3 | 0.0032 | -0.0116 | -0.015 | -0.0096 | 0 | -0.0079 | -0.0115 | -0.0155 | -0.0091 | 0 | -0.0078 | -0.0151 | -0.0221 | -0.0076 | [-0.17459244900528947, 0.02183867271660861, -0.09041754258504843] |
| recency-a0.05-b00.2-B3-P1 | -0.0252 | -0.0312 | -0.0183 | 0 | -0.0167 | 0.0026 | -0.000843 | 0.0052 | 2 | 0.003 | -0.0152 | -0.0216 | -0.0115 | 0 | -0.011 | -0.0148 | -0.0203 | -0.0116 | 0 | -0.0108 | -0.0101 | -0.0197 | 0.0033 | [-0.16343384666454855, 0.023294204050695582, -0.08153218347699948] |
| recency-a0.05-b00.2-B6-P0 | -0.0423 | -0.0467 | -0.0394 | 0 | -0.0248 | -0.0088 | -0.0143 | -0.005 | 0 | -0.0056 | -0.0153 | -0.0206 | -0.0055 | 0 | -0.0101 | -0.0139 | -0.0207 | -0.0017 | 0 | -0.0094 | -0.027 | -0.0412 | -0.0195 | [-0.13804104146781135, -0.009786885267414502, -0.10195655407824421] |
| recency-a0.05-b00.2-B6-P1 | -0.0354 | -0.0389 | -0.0284 | 0 | -0.0223 | -0.000589 | -0.0118 | 0.0176 | 1 | -0.000933 | -0.0113 | -0.0196 | 0.0052 | 1 | -0.0081 | -0.0103 | -0.02 | 0.008 | 1 | -0.0073 | -0.024 | -0.0335 | -0.0191 | [-0.12554414323275523, -0.0037115620713315165, -0.09196055293691545] |
| recency-a0.05-b00.2-Binf-P0 | -0.048 | -0.0512 | -0.0429 | 0 | -0.0294 | -0.0104 | -0.0263 | -0.000108 | 0 | -0.0069 | -0.0175 | -0.027 | -0.006 | 0 | -0.0118 | -0.0157 | -0.027 | -0.00045 | 0 | -0.0109 | -0.0305 | -0.0439 | -0.0234 | [-0.11705117992747534, -0.009713690373497813, -0.10636749624977664] |
| recency-a0.05-b00.2-Binf-P1 | -0.0394 | -0.0465 | -0.0257 | 0 | -0.0258 | -0.0026 | -0.0187 | 0.0199 | 1 | -0.0023 | -0.0119 | -0.0209 | 0.006 | 1 | -0.0086 | -0.0108 | -0.0209 | 0.0095 | 1 | -0.0078 | -0.0275 | -0.0317 | -0.0252 | [-0.11048085691470916, -0.002405920668653786, -0.09498608950993265] |
| recency-a0.05-b00.8-B3-P0 | -0.0315 | -0.0363 | -0.024 | 0 | -0.0223 | -0.0064 | -0.0156 | -0.000373 | 0 | -0.0048 | -0.0122 | -0.0209 | -0.0075 | 0 | -0.0092 | -0.0127 | -0.0203 | -0.0083 | 0 | -0.0095 | -0.0193 | -0.028 | -0.0135 | [-0.13605969750250782, 0.023390738060165384, -0.09383014791326909] |
| recency-a0.05-b00.8-B3-P1 | -0.0257 | -0.0354 | -0.0196 | 0 | -0.0189 | -0.0039 | -0.0223 | 0.0112 | 1 | -0.0027 | -0.0111 | -0.0264 | 0.0011 | 1 | -0.0083 | -0.0112 | -0.0257 | 0.000155 | 1 | -0.0084 | -0.0146 | -0.0207 | -0.009 | [-0.1266915856824766, 0.026032514025623302, -0.0842565559581099] |
| recency-a0.05-b00.8-B6-P0 | -0.0431 | -0.0525 | -0.0358 | 0 | -0.0273 | -0.0143 | -0.0207 | -0.0066 | 0 | -0.0089 | -0.0142 | -0.0231 | -0.0047 | 0 | -0.0098 | -0.0166 | -0.0235 | -0.009 | 0 | -0.0114 | -0.0289 | -0.0478 | -0.0179 | [-0.10353582373554959, -0.0032563388607797414, -0.09563920473031452] |
| recency-a0.05-b00.8-B6-P1 | -0.032 | -0.0379 | -0.0264 | 0 | -0.022 | -0.0022 | -0.019 | 0.0181 | 1 | -0.0017 | -0.0093 | -0.0224 | 0.0084 | 1 | -0.0068 | -0.0116 | -0.0228 | 0.0036 | 1 | -0.0084 | -0.0227 | -0.0348 | -0.0155 | [-0.09612083886978466, 0.0037825462745886182, -0.08536963547087402] |
| recency-a0.05-b00.8-Binf-P0 | -0.0436 | -0.0495 | -0.0391 | 0 | -0.0285 | -0.0088 | -0.0236 | -0.000817 | 0 | -0.0057 | -0.0147 | -0.0248 | -0.0013 | 0 | -0.0105 | -0.0177 | -0.0254 | -0.0072 | 0 | -0.0124 | -0.0289 | -0.0482 | -0.0174 | [-0.09529284413453094, -0.005513518194228702, -0.10087458798105203] |
| recency-a0.05-b00.8-Binf-P1 | -0.0307 | -0.0363 | -0.0234 | 0 | -0.0219 | 0.0022 | -0.0162 | 0.0262 | 1 | 0.0014 | -0.0076 | -0.0182 | 0.0127 | 1 | -0.0059 | -0.0097 | -0.0186 | 0.0079 | 1 | -0.0074 | -0.0231 | -0.0361 | -0.0141 | [-0.08790754748952845, 0.003016679974630112, -0.08908358638867424] |
| recency-a0.3-b00.2-B3-P0 | -0.025 | -0.033 | -0.0107 | 0 | -0.0163 | 0.0078 | -0.0097 | 0.0249 | 2 | 0.0056 | -0.0056 | -0.0101 | 0.0022 | 1 | -0.0039 | -0.0067 | -0.0113 | 0.0013 | 1 | -0.0048 | -0.0194 | -0.0229 | -0.0129 | [-0.17280340798265803, 0.02053209981453442, -0.09145357998232617] |
| recency-a0.3-b00.2-B3-P1 | -0.0218 | -0.0312 | -0.0121 | 0 | -0.0148 | 0.0068 | -0.0108 | 0.0167 | 2 | 0.0051 | -0.006 | -0.0115 | -0.0016 | 0 | -0.0045 | -0.0073 | -0.0142 | -0.0028 | 0 | -0.0055 | -0.0158 | -0.0196 | -0.0105 | [-0.15702212588430106, 0.024114699656292506, -0.08182463088298016] |
| recency-a0.3-b00.2-B6-P0 | -0.0408 | -0.0555 | -0.0299 | 0 | -0.0237 | -0.0078 | -0.0125 | -0.0013 | 0 | -0.0045 | -0.0106 | -0.0148 | -0.0035 | 0 | -0.0063 | -0.0107 | -0.0153 | -0.0035 | 0 | -0.0064 | -0.0302 | -0.0421 | -0.0222 | [-0.13158915072677188, -0.006597654640110362, -0.10244587425849931] |
| recency-a0.3-b00.2-B6-P1 | -0.0395 | -0.0468 | -0.0337 | 0 | -0.0256 | -0.0063 | -0.0133 | 0.0052 | 1 | -0.0044 | -0.0121 | -0.0177 | -0.0089 | 0 | -0.0081 | -0.0131 | -0.0182 | -0.0099 | 0 | -0.0087 | -0.0274 | -0.0371 | -0.0159 | [-0.1181448832226033, -0.00016307277409463583, -0.09125402032715668] |
| recency-a0.3-b00.2-Binf-P0 | -0.0423 | -0.0605 | -0.0292 | 0 | -0.0256 | -0.0098 | -0.0138 | -0.0069 | 0 | -0.0062 | -0.0131 | -0.0174 | -0.0098 | 0 | -0.0082 | -0.0131 | -0.0164 | -0.0106 | 0 | -0.0083 | -0.0292 | -0.0431 | -0.0195 | [-0.12125177398983, -0.006900751711303221, -0.10421291881287197] |
| recency-a0.3-b00.2-Binf-P1 | -0.0363 | -0.0383 | -0.0324 | 0 | -0.0242 | 0.000581 | -0.0111 | 0.0238 | 1 | 1.93e-05 | -0.0093 | -0.0154 | -0.0024 | 0 | -0.0065 | -0.0096 | -0.0161 | -0.002 | 0 | -0.0068 | -0.027 | -0.0358 | -0.017 | [-0.10809864867515989, -0.0004218778006857086, -0.0923460962235138] |
| recency-a0.3-b00.8-B3-P0 | -0.0263 | -0.0356 | -0.0117 | 0 | -0.0178 | 0.0042 | -0.0111 | 0.0206 | 2 | 0.0031 | -0.0067 | -0.0119 | 0.0011 | 1 | -0.0048 | -0.0068 | -0.012 | 0.0019 | 1 | -0.0048 | -0.0196 | -0.0237 | -0.0128 | [-0.16727275840661118, 0.0230196751282649, -0.09188440223998418] |
| recency-a0.3-b00.8-B3-P1 | -0.0226 | -0.0287 | -0.0139 | 0 | -0.0157 | 0.003 | -0.0126 | 0.0116 | 2 | 0.0023 | -0.0073 | -0.0123 | -0.003 | 0 | -0.0055 | -0.0079 | -0.0141 | -0.0027 | 0 | -0.0059 | -0.0153 | -0.0184 | -0.0109 | [-0.1520006473984103, 0.026424575582865147, -0.08239774094225459] |
| recency-a0.3-b00.8-B6-P0 | -0.0404 | -0.0534 | -0.0295 | 0 | -0.024 | -0.0085 | -0.0144 | -0.0017 | 0 | -0.0051 | -0.0108 | -0.015 | -0.0032 | 0 | -0.0065 | -0.0108 | -0.015 | -0.0026 | 0 | -0.0064 | -0.0296 | -0.0384 | -0.024 | [-0.13150785349577723, -0.004065555832338669, -0.10231974075514456] |
| recency-a0.3-b00.8-B6-P1 | -0.0392 | -0.0468 | -0.035 | 0 | -0.0256 | -0.0068 | -0.0158 | 0.0068 | 1 | -0.0046 | -0.0128 | -0.0186 | -0.0082 | 0 | -0.0086 | -0.0135 | -0.0186 | -0.0097 | 0 | -0.009 | -0.0263 | -0.035 | -0.0171 | [-0.11839845114831578, 0.002544705379918207, -0.09121537765014613] |
| recency-a0.3-b00.8-Binf-P0 | -0.0397 | -0.0565 | -0.0266 | 0 | -0.0247 | -0.009 | -0.0133 | -0.0066 | 0 | -0.0057 | -0.0129 | -0.0188 | -0.0085 | 0 | -0.0082 | -0.0125 | -0.0186 | -0.009 | 0 | -0.0079 | -0.0268 | -0.0377 | -0.018 | [-0.11944111527153227, -0.004407537946409468, -0.10297693550744098] |
| recency-a0.3-b00.8-Binf-P1 | -0.0343 | -0.0374 | -0.0296 | 0 | -0.0234 | 0.0011 | -0.0105 | 0.0224 | 1 | 0.000599 | -0.0093 | -0.0129 | -0.0061 | 0 | -0.0066 | -0.0097 | -0.0136 | -0.006 | 0 | -0.0068 | -0.025 | -0.03 | -0.0167 | [-0.10628627518071294, 0.0020989156652854355, -0.09109492381879775] |
| threshold_fatigue-s2-m00.5-Binf-P0 | -0.2499 | -0.2624 | -0.2328 | 0 | -0.17 | -0.0885 | -0.1112 | -0.0572 | 0 | -0.0659 | -0.249 | -0.2592 | -0.2328 | 0 | -0.1701 | -0.2619 | -0.3011 | -0.1942 | 0 | -0.1777 | -0.000839 | -0.0072 | 0.0047 | [-0.06851861019937315, -0.003308766828373342, -0.12752315188513222] |
| threshold_fatigue-s2-m00.5-Binf-P1 | -0.2493 | -0.2704 | -0.2304 | 0 | -0.1743 | -0.0873 | -0.1221 | -0.0659 | 0 | -0.0659 | -0.2474 | -0.2704 | -0.2304 | 0 | -0.1734 | -0.2618 | -0.3055 | -0.2078 | 0 | -0.1821 | -0.0019 | -0.0056 | 2.9e-09 | [-0.05641266669892029, -0.004961326397059096, -0.11827326848394086] |


## [exploratory] Sensitivity: B sigma_gamma and tau smoothing vs matched

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| fit_group | cell | estimator | n | angle_change_mean | angle_change_max | nll_change_mean | cos_change_mean | objective_change_min | objective_change_max | n_converged | note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sens_sigma_gamma_0.3 | betabern-s2-m00.5-Binf-P0 | B | 3 | 0.683 | 0.8969 | 9.51e-05 | -0.000112 | 3.4006 | 4.3913 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | betabern-s2-m00.5-Binf-P1 | B | 3 | 0.5686 | 0.8246 | -5.86e-05 | -0.000176 | 2.8839 | 4.4004 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | recency-a0-b00.2-Binf-P0 | B | 3 | 0.1511 | 0.2983 | -0.000195 | 6.76e-05 | 0.6754 | 0.6858 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_0.3 | recency-a0-b00.8-Binf-P0 | B | 3 | 0.4193 | 1.0708 | -0.000399 | -6.31e-05 | 0.8827 | 1.136 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | betabern-s2-m00.5-Binf-P0 | B | 3 | 0.0511 | 0.0832 | 9.1e-06 | -3.94e-07 | -0.4767 | -0.4329 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | betabern-s2-m00.5-Binf-P1 | B | 3 | 0.197 | 0.4685 | 4.21e-05 | -4.28e-05 | -0.4761 | -0.3549 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | recency-a0-b00.2-Binf-P0 | B | 3 | 0.0177 | 0.0341 | 2.35e-05 | -8.06e-06 | -0.0825 | -0.0732 | 3 | objective NOT comparable (different ridge prior) |
| sens_sigma_gamma_3 | recency-a0-b00.8-Binf-P0 | B | 3 | 0.0255 | 0.0447 | 4.56e-05 | -4.3e-07 | -0.1439 | -0.1039 | 3 | objective NOT comparable (different ridge prior) |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P0 | A | 3 | 0.1224 | 0.3645 | -1.59e-05 | 0.000125 | 3.41e-12 | 0.021 | 3 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P0 | C | 3 | 3.09e-05 | 7.67e-05 | 1.83e-09 | 8.15e-09 | 2.07e-11 | 4.44e-09 | 3 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P1 | A | 3 | 0.065 | 0.195 | -1.09e-06 | 3.61e-05 | 2.84e-10 | 0.0024 | 3 | objective comparable |
| sens_tau_0.01 | betabern-s2-m00.5-Binf-P1 | C | 3 | 0.0904 | 0.2704 | 1.71e-05 | -7.27e-05 | 1.36e-12 | 0.003 | 3 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.2-Binf-P0 | A | 3 | 6.12e-07 | 8.52e-07 | 1.98e-10 | 1.35e-10 | -6.82e-13 | 1.36e-11 | 3 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.2-Binf-P0 | C | 3 | 1.7e-06 | 3.29e-06 | 2.4e-10 | 2.37e-10 | 2.05e-12 | 2.11e-11 | 3 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.8-Binf-P0 | A | 3 | 0.0472 | 0.1416 | -1.81e-06 | 1.51e-05 | -3.64e-12 | 0.0024 | 3 | objective comparable |
| sens_tau_0.01 | recency-a0-b00.8-Binf-P0 | C | 3 | 0.0475 | 0.1424 | -1.46e-06 | 1.53e-05 | 2.27e-13 | 0.0024 | 3 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P0 | A | 3 | 0.1215 | 0.3645 | -1.71e-05 | 0.000126 | 1.03e-09 | 0.021 | 3 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P0 | C | 3 | 2.01e-05 | 4.99e-05 | 9.15e-09 | 6.24e-09 | 9.96e-11 | 7.69e-09 | 3 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P1 | A | 3 | 0.065 | 0.195 | -1.09e-06 | 3.61e-05 | 2.63e-09 | 0.0024 | 3 | objective comparable |
| sens_tau_0.05 | betabern-s2-m00.5-Binf-P1 | C | 3 | 0.0052 | 0.0157 | -1.01e-06 | 9.4e-07 | 9.09e-10 | 9.25e-05 | 3 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.2-Binf-P0 | A | 3 | 3.55e-07 | 5.96e-07 | 2.06e-10 | -3.11e-11 | 1.25e-10 | 2.08e-08 | 3 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.2-Binf-P0 | C | 3 | 3.42e-06 | 9.52e-06 | -5.23e-10 | 5.53e-10 | 3.16e-11 | 3.46e-08 | 3 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.8-Binf-P0 | A | 3 | 0.0471 | 0.1412 | -1.9e-06 | 1.5e-05 | 5.05e-11 | 0.0024 | 3 | objective comparable |
| sens_tau_0.05 | recency-a0-b00.8-Binf-P0 | C | 3 | 0.0472 | 0.1416 | -1.83e-06 | 1.51e-05 | 1.32e-09 | 0.0024 | 3 | objective comparable |


## [exploratory] Convergence flags (fits kept, never dropped)

_PILOT SMOKE (pilot seeds; not evidence)_


**table**

| fit_group | estimator | n_fits | n_not_converged | cells_not_converged | clarke_inf_max | starts_within_tol_min |
|---|---|---|---|---|---|---|
| matched | A | 156 | 0 | [] | 0.067 | 3 |
| matched | B | 156 | 0 | [] | 0.0146 | 2 |
| matched | C | 156 | 1 | ["betabern-s20-m00.5-Binf-P0"] | 0.3424 | 1 |
| matched | D | 156 | 0 | [] | 0.0085 | 1 |
| mismatch_b0.5_c0.5 | A | 9 | 0 | [] | 0.000412 | 5 |
| mismatch_b0.5_c0.5 | B | 9 | 0 | [] | 0.0011 | 3 |
| mismatch_b0.5_c0.5 | C | 9 | 0 | [] | 0.0011 | 3 |
| mismatch_b0.5_c0.5 | D | 9 | 0 | [] | 0.000513 | 5 |
| mismatch_b0.5_c1 | A | 9 | 1 | ["recency-a0-b00.2-Binf-P0"] | 0.008 | 9 |
| mismatch_b0.5_c1 | B | 9 | 0 | [] | 0.0085 | 6 |
| mismatch_b0.5_c1 | C | 9 | 0 | [] | 0.2143 | 7 |
| mismatch_b0.5_c1 | D | 9 | 0 | [] | 6.17e-05 | 6 |
| mismatch_b0.5_c2 | A | 9 | 0 | [] | 9.59e-05 | 1 |
| mismatch_b0.5_c2 | B | 9 | 0 | [] | 0.0054 | 2 |
| mismatch_b0.5_c2 | C | 9 | 0 | [] | 0.000206 | 2 |
| mismatch_b0.5_c2 | D | 9 | 0 | [] | 0.000255 | 2 |
| mismatch_b1_c0.5 | A | 9 | 0 | [] | 0.0114 | 6 |
| mismatch_b1_c0.5 | B | 9 | 0 | [] | 0.000691 | 7 |
| mismatch_b1_c0.5 | C | 9 | 0 | [] | 0.5094 | 1 |
| mismatch_b1_c0.5 | D | 9 | 0 | [] | 0.0011 | 7 |
| mismatch_b1_c1 | A | 9 | 0 | [] | 0.0051 | 8 |
| mismatch_b1_c1 | B | 9 | 0 | [] | 0.0146 | 7 |
| mismatch_b1_c1 | C | 9 | 0 | [] | 0.0147 | 1 |
| mismatch_b1_c1 | D | 9 | 0 | [] | 0.0033 | 7 |
| mismatch_b1_c2 | A | 9 | 0 | [] | 0.001 | 4 |
| mismatch_b1_c2 | B | 9 | 0 | [] | 0.0061 | 1 |
| mismatch_b1_c2 | C | 9 | 0 | [] | 0.000255 | 4 |
| mismatch_b1_c2 | D | 9 | 0 | [] | 0.000106 | 2 |
| mismatch_b2_c0.5 | A | 9 | 0 | [] | 0.0028 | 8 |
| mismatch_b2_c0.5 | B | 9 | 0 | [] | 0.00089 | 6 |
| mismatch_b2_c0.5 | C | 9 | 0 | [] | 0.0048 | 9 |
| mismatch_b2_c0.5 | D | 9 | 0 | [] | 0.0037 | 2 |
| mismatch_b2_c1 | A | 9 | 0 | [] | 0.000559 | 5 |
| mismatch_b2_c1 | B | 9 | 0 | [] | 0.0011 | 3 |
| mismatch_b2_c1 | C | 9 | 0 | [] | 0.0022 | 3 |
| mismatch_b2_c1 | D | 9 | 0 | [] | 0.000355 | 4 |
| mismatch_b2_c2 | A | 9 | 0 | [] | 0.000224 | 2 |
| mismatch_b2_c2 | B | 9 | 0 | [] | 0.0022 | 2 |
| mismatch_b2_c2 | C | 9 | 0 | [] | 0.000463 | 4 |
| mismatch_b2_c2 | D | 9 | 0 | [] | 0.000656 | 1 |
| sens_sigma_gamma_0.3 | B | 12 | 0 | [] | 0.0015 | 7 |
| sens_sigma_gamma_3 | B | 12 | 0 | [] | 0.0028 | 5 |
| sens_tau_0.01 | A | 12 | 0 | [] | 0.1825 | 1 |
| sens_tau_0.01 | C | 12 | 0 | [] | 0.0451 | 1 |
| sens_tau_0.05 | A | 12 | 0 | [] | 0.0036 | 8 |
| sens_tau_0.05 | C | 12 | 0 | [] | 0.5107 | 7 |


## [exploratory] Intervention rate by round

_PILOT SMOKE (pilot seeds; not evidence)_


## [exploratory] Shared-data hash check (main vs mismatch)

_PILOT SMOKE (pilot seeds; not evidence)_


**summary**

| n_shared_datasets | n_hash_mismatch |
|---|---|
| 9 | 0 |


## [exploratory] Executed (assisted) vs autonomous success and the assisted-outcome confound (descriptive)

_PILOT SMOKE (pilot seeds; not evidence)_

Exploratory, descriptive (DESIGN §0 condition 3). Executed success = the outcome the supervisor observed, human interventions included; autonomous success = counterfactual robot-only rollout of the same episode (same initial state, robot uniforms and policy weight; no supervisor). rescued = executed 1 & autonomous 0; harmed = executed 0 & autonomous 1. The supervisor's belief is updated from EXECUTED outcomes, so rescues by the supervisor raise its own belief in robot competence (assisted-outcome confound); r = per-seed Pearson correlation over episodes of the true belief before episode e with that episode's executed / autonomous success. Not an input to any estimator or supervisor.


**by_cell**

| cell | n | executed_success_mean | autonomous_success_mean | rescued_frac_mean | harmed_frac_mean | r_belief_executed_mean | r_belief_executed_min | r_belief_executed_max | r_belief_executed_n_nonfinite | r_belief_autonomous_mean | r_belief_autonomous_min | r_belief_autonomous_max | r_belief_autonomous_n_nonfinite | r_exec_minus_auto_mean | r_exec_minus_auto_min | r_exec_minus_auto_max | r_exec_minus_auto_n_nonfinite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.2-Binf-P0 | 3 | 0.7367 | 0.5267 | 0.22 | 0.01 | 0.3236 | 0.2445 | 0.4145 | 0 | 0.5589 | 0.4793 | 0.6588 | 0 | -0.2353 | -0.2444 | -0.2267 | 0 |
| betabern-s2-m00.2-Binf-P1 | 3 | 0.73 | 0.5167 | 0.2233 | 0.01 | 0.2838 | 0.1885 | 0.3406 | 0 | 0.49 | 0.409 | 0.5905 | 0 | -0.2062 | -0.2499 | -0.148 | 0 |
| betabern-s2-m00.5-Binf-P0 | 3 | 0.735 | 0.5267 | 0.2167 | 0.0083 | 0.3355 | 0.271 | 0.4102 | 0 | 0.5529 | 0.487 | 0.6551 | 0 | -0.2174 | -0.2449 | -0.1913 | 0 |
| betabern-s2-m00.5-Binf-P1 | 3 | 0.7283 | 0.5167 | 0.2217 | 0.01 | 0.297 | 0.2207 | 0.3361 | 0 | 0.488 | 0.4305 | 0.5869 | 0 | -0.191 | -0.2526 | -0.1105 | 0 |
| betabern-s2-m00.8-Binf-P0 | 3 | 0.7317 | 0.5267 | 0.2133 | 0.0083 | 0.3227 | 0.2491 | 0.4019 | 0 | 0.5312 | 0.4512 | 0.6421 | 0 | -0.2085 | -0.2402 | -0.1831 | 0 |
| betabern-s2-m00.8-Binf-P1 | 3 | 0.725 | 0.5167 | 0.2183 | 0.01 | 0.2845 | 0.2111 | 0.3239 | 0 | 0.4697 | 0.4053 | 0.5674 | 0 | -0.1852 | -0.2435 | -0.1179 | 0 |
| betabern-s20-m00.2-Binf-P0 | 3 | 0.7567 | 0.5267 | 0.2383 | 0.0083 | 0.3268 | 0.228 | 0.4439 | 0 | 0.5968 | 0.5196 | 0.6792 | 0 | -0.2701 | -0.2916 | -0.2353 | 0 |
| betabern-s20-m00.2-Binf-P1 | 3 | 0.7567 | 0.5167 | 0.2483 | 0.0083 | 0.2844 | 0.1723 | 0.3717 | 0 | 0.5354 | 0.4633 | 0.6182 | 0 | -0.251 | -0.291 | -0.2154 | 0 |
| betabern-s20-m00.5-Binf-P0 | 3 | 0.7333 | 0.5267 | 0.215 | 0.0083 | 0.3646 | 0.2979 | 0.4552 | 0 | 0.5886 | 0.5195 | 0.6656 | 0 | -0.224 | -0.2399 | -0.2105 | 0 |
| betabern-s20-m00.5-Binf-P1 | 3 | 0.7317 | 0.5167 | 0.2233 | 0.0083 | 0.3324 | 0.2491 | 0.3978 | 0 | 0.5231 | 0.464 | 0.6072 | 0 | -0.1907 | -0.2149 | -0.1478 | 0 |
| betabern-s20-m00.8-Binf-P0 | 3 | 0.7067 | 0.5267 | 0.19 | 0.01 | 0.1982 | 0.1607 | 0.26 | 0 | 0.3552 | 0.306 | 0.4033 | 0 | -0.1569 | -0.1955 | -0.132 | 0 |
| betabern-s20-m00.8-Binf-P1 | 3 | 0.7067 | 0.5167 | 0.2 | 0.01 | 0.1691 | 0.1338 | 0.187 | 0 | 0.2935 | 0.251 | 0.3282 | 0 | -0.1244 | -0.1944 | -0.0639 | 0 |
| lapse-s2-m00.5-Binf-P0 | 3 | 0.7233 | 0.5267 | 0.2033 | 0.0067 | 0.3725 | 0.2884 | 0.4485 | 0 | 0.5644 | 0.4963 | 0.6335 | 0 | -0.1919 | -0.2079 | -0.1829 | 0 |
| lapse-s2-m00.5-Binf-P1 | 3 | 0.7183 | 0.5167 | 0.2083 | 0.0067 | 0.3312 | 0.236 | 0.3892 | 0 | 0.5044 | 0.4426 | 0.5754 | 0 | -0.1732 | -0.2066 | -0.1267 | 0 |
| recency-a0-b00.2-B3-P0 | 3 | 0.6483 | 0.5267 | 0.1433 | 0.0217 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.2-B3-P1 | 3 | 0.6567 | 0.5167 | 0.1617 | 0.0217 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.2-B6-P0 | 3 | 0.7917 | 0.5267 | 0.27 | 0.005 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.2-B6-P1 | 3 | 0.7967 | 0.5167 | 0.285 | 0.005 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.2-Binf-P0 | 3 | 0.8267 | 0.5267 | 0.3033 | 0.0033 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.2-Binf-P1 | 3 | 0.835 | 0.5167 | 0.3217 | 0.0033 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-B3-P0 | 3 | 0.6117 | 0.5267 | 0.0983 | 0.0133 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-B3-P1 | 3 | 0.62 | 0.5167 | 0.115 | 0.0117 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-B6-P0 | 3 | 0.6267 | 0.5267 | 0.1133 | 0.0133 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-B6-P1 | 3 | 0.6333 | 0.5167 | 0.13 | 0.0133 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-Binf-P0 | 3 | 0.6267 | 0.5267 | 0.1133 | 0.0133 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0-b00.8-Binf-P1 | 3 | 0.6333 | 0.5167 | 0.13 | 0.0133 | nan | nan | nan | 3 | nan | nan | nan | 3 | nan | nan | nan | 3 |
| recency-a0.05-b00.2-B3-P0 | 3 | 0.6317 | 0.5267 | 0.1267 | 0.0217 | 0.5275 | 0.4934 | 0.5655 | 0 | 0.6013 | 0.548 | 0.6723 | 0 | -0.0737 | -0.1068 | -0.0243 | 0 |
| recency-a0.05-b00.2-B3-P1 | 3 | 0.645 | 0.5167 | 0.1483 | 0.02 | 0.4776 | 0.4665 | 0.4983 | 0 | 0.5364 | 0.4864 | 0.6092 | 0 | -0.0588 | -0.1109 | -0.0183 | 0 |
| recency-a0.05-b00.2-B6-P0 | 3 | 0.71 | 0.5267 | 0.1967 | 0.0133 | 0.3712 | 0.299 | 0.4632 | 0 | 0.5997 | 0.5258 | 0.6751 | 0 | -0.2285 | -0.2469 | -0.2119 | 0 |
| recency-a0.05-b00.2-B6-P1 | 3 | 0.7117 | 0.5167 | 0.2083 | 0.0133 | 0.3256 | 0.2627 | 0.3867 | 0 | 0.5336 | 0.474 | 0.6126 | 0 | -0.208 | -0.2259 | -0.1869 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 3 | 0.7283 | 0.5267 | 0.215 | 0.0133 | 0.3203 | 0.2233 | 0.429 | 0 | 0.5928 | 0.5106 | 0.6725 | 0 | -0.2726 | -0.2874 | -0.2435 | 0 |
| recency-a0.05-b00.2-Binf-P1 | 3 | 0.725 | 0.5167 | 0.2233 | 0.015 | 0.2834 | 0.1823 | 0.36 | 0 | 0.5312 | 0.4647 | 0.6123 | 0 | -0.2478 | -0.2825 | -0.2086 | 0 |
| recency-a0.05-b00.8-B3-P0 | 3 | 0.64 | 0.5267 | 0.1317 | 0.0183 | 0.4128 | 0.3758 | 0.466 | 0 | 0.506 | 0.4671 | 0.569 | 0 | -0.0932 | -0.1029 | -0.0853 | 0 |
| recency-a0.05-b00.8-B3-P1 | 3 | 0.6433 | 0.5167 | 0.145 | 0.0183 | 0.3718 | 0.335 | 0.3953 | 0 | 0.4365 | 0.401 | 0.497 | 0 | -0.0647 | -0.1018 | -0.0265 | 0 |
| recency-a0.05-b00.8-B6-P0 | 3 | 0.6967 | 0.5267 | 0.1833 | 0.0133 | 0.3317 | 0.2795 | 0.4086 | 0 | 0.525 | 0.4627 | 0.5937 | 0 | -0.1933 | -0.2115 | -0.1832 | 0 |
| recency-a0.05-b00.8-B6-P1 | 3 | 0.695 | 0.5167 | 0.1917 | 0.0133 | 0.2921 | 0.2409 | 0.3332 | 0 | 0.4486 | 0.4037 | 0.5133 | 0 | -0.1566 | -0.1801 | -0.1268 | 0 |
| recency-a0.05-b00.8-Binf-P0 | 3 | 0.7017 | 0.5267 | 0.19 | 0.015 | 0.321 | 0.2473 | 0.4086 | 0 | 0.5237 | 0.4587 | 0.5937 | 0 | -0.2027 | -0.2115 | -0.1851 | 0 |
| recency-a0.05-b00.8-Binf-P1 | 3 | 0.7017 | 0.5167 | 0.2 | 0.015 | 0.2778 | 0.2049 | 0.3265 | 0 | 0.45 | 0.4016 | 0.5194 | 0 | -0.1721 | -0.1967 | -0.1268 | 0 |
| recency-a0.3-b00.2-B3-P0 | 3 | 0.6317 | 0.5267 | 0.12 | 0.015 | 0.461 | 0.4103 | 0.5249 | 0 | 0.5256 | 0.4551 | 0.6261 | 0 | -0.0646 | -0.1012 | -0.0072 | 0 |
| recency-a0.3-b00.2-B3-P1 | 3 | 0.6383 | 0.5167 | 0.1367 | 0.015 | 0.4052 | 0.3466 | 0.4631 | 0 | 0.4612 | 0.3988 | 0.5593 | 0 | -0.056 | -0.0962 | 0.0072 | 0 |
| recency-a0.3-b00.2-B6-P0 | 3 | 0.7033 | 0.5267 | 0.19 | 0.0133 | 0.2389 | 0.1655 | 0.3447 | 0 | 0.4924 | 0.3933 | 0.6082 | 0 | -0.2535 | -0.2691 | -0.2278 | 0 |
| recency-a0.3-b00.2-B6-P1 | 3 | 0.71 | 0.5167 | 0.2067 | 0.0133 | 0.1757 | 0.1266 | 0.2355 | 0 | 0.4249 | 0.3266 | 0.5326 | 0 | -0.2492 | -0.2971 | -0.1999 | 0 |
| recency-a0.3-b00.2-Binf-P0 | 3 | 0.71 | 0.5267 | 0.1967 | 0.0133 | 0.2187 | 0.118 | 0.3333 | 0 | 0.4729 | 0.3561 | 0.6074 | 0 | -0.2541 | -0.2741 | -0.2381 | 0 |
| recency-a0.3-b00.2-Binf-P1 | 3 | 0.7167 | 0.5167 | 0.2133 | 0.0133 | 0.1625 | 0.0802 | 0.2213 | 0 | 0.415 | 0.3092 | 0.5298 | 0 | -0.2525 | -0.3085 | -0.2201 | 0 |
| recency-a0.3-b00.8-B3-P0 | 3 | 0.6317 | 0.5267 | 0.12 | 0.015 | 0.4438 | 0.4063 | 0.5032 | 0 | 0.505 | 0.4351 | 0.6113 | 0 | -0.0611 | -0.1081 | -0.0131 | 0 |
| recency-a0.3-b00.8-B3-P1 | 3 | 0.6383 | 0.5167 | 0.1367 | 0.015 | 0.386 | 0.341 | 0.4391 | 0 | 0.4394 | 0.3776 | 0.5414 | 0 | -0.0534 | -0.1024 | 0.000337 | 0 |
| recency-a0.3-b00.8-B6-P0 | 3 | 0.6967 | 0.5267 | 0.1833 | 0.0133 | 0.2505 | 0.1938 | 0.3426 | 0 | 0.4806 | 0.3834 | 0.5987 | 0 | -0.2301 | -0.2561 | -0.1896 | 0 |
| recency-a0.3-b00.8-B6-P1 | 3 | 0.7033 | 0.5167 | 0.2 | 0.0133 | 0.1877 | 0.1568 | 0.2324 | 0 | 0.4129 | 0.317 | 0.5215 | 0 | -0.2252 | -0.2891 | -0.1602 | 0 |
| recency-a0.3-b00.8-Binf-P0 | 3 | 0.705 | 0.5267 | 0.1917 | 0.0133 | 0.2208 | 0.1178 | 0.3313 | 0 | 0.4589 | 0.3395 | 0.5981 | 0 | -0.2381 | -0.2669 | -0.2217 | 0 |
| recency-a0.3-b00.8-Binf-P1 | 3 | 0.7117 | 0.5167 | 0.2083 | 0.0133 | 0.1641 | 0.0795 | 0.2181 | 0 | 0.4005 | 0.2918 | 0.5189 | 0 | -0.2364 | -0.3009 | -0.196 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P0 | 3 | 0.6867 | 0.5267 | 0.1633 | 0.0033 | 0.3605 | 0.3353 | 0.3953 | 0 | 0.5612 | 0.5353 | 0.6129 | 0 | -0.2007 | -0.2176 | -0.1844 | 0 |
| threshold_fatigue-s2-m00.5-Binf-P1 | 3 | 0.67 | 0.5167 | 0.1583 | 0.005 | 0.3015 | 0.2618 | 0.35 | 0 | 0.4906 | 0.4409 | 0.5558 | 0 | -0.189 | -0.2058 | -0.1791 | 0 |


**by_round (key cells; all cells in the CSV)**

| cell | round | n | checkpoint_weight | mean_true_belief | success_rate | autonomous_success_rate | rescued_frac | harmed_frac | success_rate_ordinary | autonomous_success_rate_ordinary | rescued_frac_ordinary | harmed_frac_ordinary |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| betabern-s2-m00.5-Binf-P0 | 0 | 3 | 0 | 0.4545 | 0.4667 | 0.0333 | 0.4333 | 0 | 0.4667 | 0.0333 | 0.4333 | 0 |
| betabern-s2-m00.5-Binf-P0 | 1 | 3 | 0.1111 | 0.473 | 0.4667 | 0.1333 | 0.3333 | 0 | 0.4667 | 0.1333 | 0.3333 | 0 |
| betabern-s2-m00.5-Binf-P0 | 2 | 3 | 0.2222 | 0.4909 | 0.5667 | 0.2667 | 0.3167 | 0.0167 | 0.5667 | 0.2667 | 0.3167 | 0.0167 |
| betabern-s2-m00.5-Binf-P0 | 3 | 3 | 0.3333 | 0.5117 | 0.6333 | 0.3167 | 0.3333 | 0.0167 | 0.6333 | 0.3167 | 0.3333 | 0.0167 |
| betabern-s2-m00.5-Binf-P0 | 4 | 3 | 0.4444 | 0.5558 | 0.7167 | 0.4667 | 0.2667 | 0.0167 | 0.7167 | 0.4667 | 0.2667 | 0.0167 |
| betabern-s2-m00.5-Binf-P0 | 5 | 3 | 0.5556 | 0.5906 | 0.8 | 0.6333 | 0.2 | 0.0333 | 0.8 | 0.6333 | 0.2 | 0.0333 |
| betabern-s2-m00.5-Binf-P0 | 6 | 3 | 0.6667 | 0.6213 | 0.8167 | 0.75 | 0.0667 | 0 | 0.8167 | 0.75 | 0.0667 | 0 |
| betabern-s2-m00.5-Binf-P0 | 7 | 3 | 0.7778 | 0.654 | 0.9167 | 0.8 | 0.1167 | 0 | 0.9167 | 0.8 | 0.1167 | 0 |
| betabern-s2-m00.5-Binf-P0 | 8 | 3 | 0.8889 | 0.6871 | 0.9833 | 0.9 | 0.0833 | 0 | 0.9833 | 0.9 | 0.0833 | 0 |
| betabern-s2-m00.5-Binf-P0 | 9 | 3 | 1 | 0.718 | 0.9833 | 0.9667 | 0.0167 | 0 | 0.9833 | 0.9667 | 0.0167 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 0 | 3 | 0 | 0.3203 | 0.55 | 0.0333 | 0.5167 | 0 | 0.55 | 0.0333 | 0.5167 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 1 | 3 | 0.1111 | 0.4568 | 0.5 | 0.1333 | 0.3667 | 0 | 0.5 | 0.1333 | 0.3667 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 2 | 3 | 0.2222 | 0.5193 | 0.5667 | 0.2667 | 0.3167 | 0.0167 | 0.5667 | 0.2667 | 0.3167 | 0.0167 |
| recency-a0.05-b00.2-Binf-P0 | 3 | 3 | 0.3333 | 0.5348 | 0.5833 | 0.3167 | 0.2833 | 0.0167 | 0.5833 | 0.3167 | 0.2833 | 0.0167 |
| recency-a0.05-b00.2-Binf-P0 | 4 | 3 | 0.4444 | 0.6069 | 0.6667 | 0.4667 | 0.2167 | 0.0167 | 0.6667 | 0.4667 | 0.2167 | 0.0167 |
| recency-a0.05-b00.2-Binf-P0 | 5 | 3 | 0.5556 | 0.6918 | 0.7833 | 0.6333 | 0.1833 | 0.0333 | 0.7833 | 0.6333 | 0.1833 | 0.0333 |
| recency-a0.05-b00.2-Binf-P0 | 6 | 3 | 0.6667 | 0.7367 | 0.7833 | 0.75 | 0.05 | 0.0167 | 0.7833 | 0.75 | 0.05 | 0.0167 |
| recency-a0.05-b00.2-Binf-P0 | 7 | 3 | 0.7778 | 0.8221 | 0.9167 | 0.8 | 0.1167 | 0 | 0.9167 | 0.8 | 0.1167 | 0 |
| recency-a0.05-b00.2-Binf-P0 | 8 | 3 | 0.8889 | 0.8986 | 0.9667 | 0.9 | 0.0833 | 0.0167 | 0.9667 | 0.9 | 0.0833 | 0.0167 |
| recency-a0.05-b00.2-Binf-P0 | 9 | 3 | 1 | 0.9406 | 0.9667 | 0.9667 | 0.0167 | 0.0167 | 0.9667 | 0.9667 | 0.0167 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 0 | 3 | 0 | 0.6095 | 0.3333 | 0.0333 | 0.3 | 0 | 0.3333 | 0.0333 | 0.3 | 0 |
| recency-a0.05-b00.8-Binf-P0 | 1 | 3 | 0.1111 | 0.5159 | 0.4833 | 0.1333 | 0.3667 | 0.0167 | 0.4833 | 0.1333 | 0.3667 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 2 | 3 | 0.2222 | 0.5209 | 0.55 | 0.2667 | 0.3 | 0.0167 | 0.55 | 0.2667 | 0.3 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 3 | 3 | 0.3333 | 0.5267 | 0.5667 | 0.3167 | 0.2667 | 0.0167 | 0.5667 | 0.3167 | 0.2667 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 4 | 3 | 0.4444 | 0.6014 | 0.6667 | 0.4667 | 0.2167 | 0.0167 | 0.6667 | 0.4667 | 0.2167 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 5 | 3 | 0.5556 | 0.6898 | 0.7833 | 0.6333 | 0.1833 | 0.0333 | 0.7833 | 0.6333 | 0.1833 | 0.0333 |
| recency-a0.05-b00.8-Binf-P0 | 6 | 3 | 0.6667 | 0.736 | 0.7833 | 0.75 | 0.05 | 0.0167 | 0.7833 | 0.75 | 0.05 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 7 | 3 | 0.7778 | 0.8218 | 0.9167 | 0.8 | 0.1167 | 0 | 0.9167 | 0.8 | 0.1167 | 0 |
| recency-a0.05-b00.8-Binf-P0 | 8 | 3 | 0.8889 | 0.8986 | 0.9667 | 0.9 | 0.0833 | 0.0167 | 0.9667 | 0.9 | 0.0833 | 0.0167 |
| recency-a0.05-b00.8-Binf-P0 | 9 | 3 | 1 | 0.9406 | 0.9667 | 0.9667 | 0.0167 | 0.0167 | 0.9667 | 0.9667 | 0.0167 | 0.0167 |


## [prespecified-estimation] Interval-method agreement: percentile (primary) vs BCa vs t on decision-relevant endpoints

_PILOT SMOKE (pilot seeds; not evidence)_

Percentile intervals are PRIMARY (prespecified) and alone decide; BCa and t are sensitivity checks (DESIGN §1, condition 9). A row with agree = no is reported as method-fragile; the decision is never changed. Effect-size intervals are not decision-relevant and are not listed.

Checked 116 decision-relevant endpoint/decision rows; **38 where percentile, BCa and t disagree** (listed first).


**disagreements**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1_primary | betabern-s2-m00.5-Binf-P0 | nll | 95% lower bound > 0 | yes | yes | no | no | 0.0063 | 0.0021 | 0.0086 | 0.0021 | 0.0085 | -0.0027 | 0.0154 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | cos | 95% lower bound > 0 | yes | yes | no | no | 0.00093 | 0.000496 | 0.0017 | 0.000543 | 0.0017 | -0.000642 | 0.0025 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | DECISION (both endpoints) | H1 rule | yes | yes | no | no |  |  |  |  |  |  |  |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | nll | 95% lower bound > 0 | yes | yes | no | no | 0.0042 | 0.0023 | 0.0061 | 0.0023 | 0.0061 | -0.000562 | 0.0089 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | cos | 95% lower bound > 0 | yes | yes | no | no | 0.001 | 0.000211 | 0.0023 | 0.000358 | 0.0023 | -0.0017 | 0.0037 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | DECISION (both endpoints) | H1 rule | yes | yes | no | no |  |  |  |  |  |  |  |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0064 | 0.002 | 0.0119 | 0.0031 | 0.0119 | -0.0063 | 0.019 |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0115 | 0.002 | 0.0217 | 0.002 | 0.0217 | -0.0129 | 0.036 |
| H2 | recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | yes | no | no | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 |
| H2 | recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 |
| H2 | recency-a0-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | yes | yes | no | no | -0.000106 | -0.000246 | -1.62e-05 | -0.000246 | -2.92e-05 | -0.000411 | 0.000199 |
| H2 | recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000632 | -0.003 | 0.000473 |
| H2 | recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0154 | 0.0005 | 0.0255 | 0.0005 | 0.0237 | -0.0173 | 0.048 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | -0.0027 | -0.0048 | -0.001 | -0.0048 | -0.0015 | -0.0074 | 0.002 |
| H2 | recency-a0.05-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | yes | yes | no | no | 0.000137 | 5.8e-05 | 0.000234 | 5.8e-05 | 0.000234 | -8.37e-05 | 0.000358 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0194 | 0.0045 | 0.0344 | 0.0045 | 0.0344 | -0.0177 | 0.0566 |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | 0.0014 | 0.000294 | 0.0028 | 0.000588 | 0.0028 | -0.0017 | 0.0045 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| H2 | recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | 0.0014 | 0.000282 | 0.0027 | 0.00059 | 0.0027 | -0.0017 | 0.0045 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| H2 | recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | no | no | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | yes | no | no | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000801 | -0.003 | 0.000473 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | yes | no | no | -0.0083 | -0.025 | 0 | -0.025 | -9.25e-18 | -0.0442 | 0.0275 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | yes | yes | no | no | 0.0025 | 0.000313 | 0.0055 | 0.000729 | 0.0055 | -0.0043 | 0.0092 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | no | no | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | yes | no | no | -0.0278 | -0.0604 | 0.000263 | -0.0604 | -0.0076 | -0.1038 | 0.0481 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 |


**all**

| section | cell | endpoint | criterion | pct | bca | t | agree | mean | pct_lo | pct_hi | bca_lo | bca_hi | t_lo | t_hi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H1_primary | betabern-s2-m00.5-Binf-P0 | nll | 95% lower bound > 0 | yes | yes | no | no | 0.0063 | 0.0021 | 0.0086 | 0.0021 | 0.0085 | -0.0027 | 0.0154 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | cos | 95% lower bound > 0 | yes | yes | no | no | 0.00093 | 0.000496 | 0.0017 | 0.000543 | 0.0017 | -0.000642 | 0.0025 |
| H1_primary | betabern-s2-m00.5-Binf-P0 | DECISION (both endpoints) | H1 rule | yes | yes | no | no |  |  |  |  |  |  |  |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | nll | 95% lower bound > 0 | yes | yes | no | no | 0.0042 | 0.0023 | 0.0061 | 0.0023 | 0.0061 | -0.000562 | 0.0089 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | cos | 95% lower bound > 0 | yes | yes | no | no | 0.001 | 0.000211 | 0.0023 | 0.000358 | 0.0023 | -0.0017 | 0.0037 |
| H1_secondary_arm | betabern-s2-m00.5-Binf-P1 | DECISION (both endpoints) | H1 rule | yes | yes | no | no |  |  |  |  |  |  |  |
| H3 | recency-a0-b00.2-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | -7.59e-05 | -0.000152 | -5.68e-11 | -0.000228 | -5.68e-11 | -0.000298 | 0.000146 |
| H3 | recency-a0-b00.2-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | -6.33e-06 | -1.27e-05 | -4.17e-11 | -1.9e-05 | -4.17e-11 | -2.48e-05 | 1.22e-05 |
| H3 | recency-a0-b00.8-Binf-P0 | nll | 90% CI inside ±0.02 | yes | yes | yes | yes | 4.51e-05 | -4.4e-08 | 9.03e-05 | -4.4e-08 | 0.000135 | -8.68e-05 | 0.000177 |
| H3 | recency-a0-b00.8-Binf-P0 | cos | 90% CI inside ±0.05 | yes | yes | yes | yes | -4.94e-06 | -9.88e-06 | -5.06e-09 | -1.48e-05 | -5.06e-09 | -1.93e-05 | 9.46e-06 |
| H3 | all (IUT) | DECISION (IUT) | H3 rule | yes | yes | yes | yes |  |  |  |  |  |  |  |
| H2 | betabern-s2-m00.5-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.0015 | -0.0013 | 0.0036 | -0.0013 | 0.0031 | -0.0048 | 0.0077 |
| H2 | betabern-s2-m00.5-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -0.000153 | -0.000604 | 7.69e-05 | -0.000604 | 7.38e-05 | -0.0011 | 0.000816 |
| H2 | betabern-s2-m00.5-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -0.000367 | -0.000709 | 6.15e-05 | -0.000624 | 6.15e-05 | -0.0013 | 0.000608 |
| H2 | betabern-s2-m00.5-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 11 | -6 | 35 | -2.6667 | 35 | -42.1048 | 64.1048 |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0064 | 0.002 | 0.0119 | 0.0031 | 0.0119 | -0.0063 | 0.019 |
| H2 | betabern-s2-m00.5-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0115 | 0.002 | 0.0217 | 0.002 | 0.0217 | -0.0129 | 0.036 |
| H2 | betabern-s2-m00.5-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.0014 | 0.000484 | -0.0014 | 0.00034 | -0.0027 | 0.0022 |
| H2 | betabern-s2-m00.5-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0011 | -0.0045 | 0.0022 | -0.0045 | 0.0022 | -0.0094 | 0.0072 |
| H2 | betabern-s2-m00.5-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0013 | -0.0053 | 0.0045 | -0.0046 | 0.0045 | -0.0142 | 0.0116 |
| H2 | recency-a0-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 0.000111 | -3.3e-05 | 0.000396 | -3.21e-05 | 0.000396 | -0.000503 | 0.000725 |
| H2 | recency-a0-b00.2-Binf-P0 | cos | 95% CI excludes 0 | yes | yes | yes | yes | -0.000105 | -0.000139 | -7.07e-05 | -0.000139 | -7.07e-05 | -0.000189 | -2.06e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 1.77e-05 | -7.5e-05 | 0.000122 | -4.8e-05 | 0.000122 | -0.000228 | 0.000264 |
| H2 | recency-a0-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | -4 | -14 | 4 | -14 | 2 | -26.7675 | 18.7675 |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 |
| H2 | recency-a0-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | yes | no | no | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 |
| H2 | recency-a0-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 |
| H2 | recency-a0-b00.8-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | 8.88e-05 | -4.1e-05 | 0.000267 | -1.4e-05 | 0.000267 | -0.000308 | 0.000486 |
| H2 | recency-a0-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -3.28e-05 | -0.000268 | 0.000116 | -0.000268 | 9.53e-05 | -0.000545 | 0.000479 |
| H2 | recency-a0-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | yes | yes | no | no | -0.000106 | -0.000246 | -1.62e-05 | -0.000246 | -2.92e-05 | -0.000411 | 0.000199 |
| H2 | recency-a0-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 5.6667 | -11 | 31 | -8.3333 | 31 | -49.732 | 61.0654 |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2 | recency-a0-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | yes | yes | -0.000115 | -0.000163 | -7.5e-05 | -0.000163 | -7.5e-05 | -0.000226 | -4.26e-06 |
| H2 | recency-a0-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000632 | -0.003 | 0.000473 |
| H2 | recency-a0-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 |
| H2 | recency-a0.05-b00.2-Binf-P0 | nll | 95% CI excludes 0 | no | no | no | yes | -0.0013 | -0.0025 | 0.000149 | -0.0022 | 0.000149 | -0.0046 | 0.002 |
| H2 | recency-a0.05-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 2.54e-05 | -4.44e-05 | 0.000122 | -3.01e-05 | 0.000122 | -0.00019 | 0.00024 |
| H2 | recency-a0.05-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | 5.66e-05 | -5.32e-05 | 0.000113 | -5.32e-05 | 0.000112 | -0.00018 | 0.000293 |
| H2 | recency-a0.05-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 8 | -9 | 33 | -6 | 33 | -46.9326 | 62.9326 |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | -0.0025 | -0.004 | 5.28e-08 | -0.0038 | 5.28e-08 | -0.0079 | 0.0029 |
| H2 | recency-a0.05-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0154 | 0.0005 | 0.0255 | 0.0005 | 0.0237 | -0.0173 | 0.048 |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -3.32e-08 | -0.0014 | 0.000894 | -0.0014 | 0.000749 | -0.003 | 0.003 |
| H2 | recency-a0.05-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.001 | -0.0036 | 0.0018 | -0.0036 | 0.0018 | -0.0078 | 0.0058 |
| H2 | recency-a0.05-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0094 | -0.0152 | 0.0022 | -0.0152 | 0.0022 | -0.0343 | 0.0156 |
| H2 | recency-a0.05-b00.8-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | -0.0027 | -0.0048 | -0.001 | -0.0048 | -0.0015 | -0.0074 | 0.002 |
| H2 | recency-a0.05-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | -8.43e-05 | -0.000349 | 0.000164 | -0.000349 | 8.67e-05 | -0.000722 | 0.000554 |
| H2 | recency-a0.05-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | yes | yes | no | no | 0.000137 | 5.8e-05 | 0.000234 | 5.8e-05 | 0.000234 | -8.37e-05 | 0.000358 |
| H2 | recency-a0.05-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 10.6667 | -9 | 33 | -3.3333 | 33 | -41.8147 | 63.1481 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | no | no | no | yes | 0.00089 | -0.0035 | 0.006 | -0.0023 | 0.006 | -0.011 | 0.0127 |
| H2 | recency-a0.05-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0194 | 0.0045 | 0.0344 | 0.0045 | 0.0344 | -0.0177 | 0.0566 |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | 0.0012 | -0.000601 | 0.0033 | -0.000601 | 0.0033 | -0.0036 | 0.006 |
| H2 | recency-a0.05-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 |
| H2 | recency-a0.05-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0278 | -0.0604 | 0.000263 | -0.0604 | 0.000263 | -0.1038 | 0.0481 |
| H2 | recency-a0.3-b00.2-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | 0.0014 | 0.000294 | 0.0028 | 0.000588 | 0.0028 | -0.0017 | 0.0045 |
| H2 | recency-a0.3-b00.2-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 0.000144 | -3.82e-05 | 0.000236 | -3.82e-05 | 0.000235 | -0.000248 | 0.000535 |
| H2 | recency-a0.3-b00.2-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -3.87e-05 | -0.000177 | 3.93e-05 | -0.000177 | 3.33e-05 | -0.000336 | 0.000259 |
| H2 | recency-a0.3-b00.2-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 8.3333 | -15 | 33 | -15 | 33 | -51.3549 | 68.0216 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| H2 | recency-a0.3-b00.2-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.001 | -0.0022 | 0.000808 | -0.0021 | 0.000808 | -0.0051 | 0.003 |
| H2 | recency-a0.3-b00.2-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0035 | -0.0103 | 0.0012 | -0.0103 | 0.00034 | -0.0186 | 0.0115 |
| H2 | recency-a0.3-b00.2-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 |
| H2 | recency-a0.3-b00.8-Binf-P0 | nll | 95% CI excludes 0 | yes | yes | no | no | 0.0014 | 0.000282 | 0.0027 | 0.00059 | 0.0027 | -0.0017 | 0.0045 |
| H2 | recency-a0.3-b00.8-Binf-P0 | cos | 95% CI excludes 0 | no | no | no | yes | 0.000158 | -2.67e-05 | 0.000267 | -2.67e-05 | 0.000256 | -0.000242 | 0.000557 |
| H2 | recency-a0.3-b00.8-Binf-P0 | excess_nll | 95% CI excludes 0 | no | no | no | yes | -1.39e-05 | -0.000119 | 6.84e-05 | -0.000119 | 4.85e-05 | -0.000252 | 0.000224 |
| H2 | recency-a0.3-b00.8-Binf-P0 | eligible_probe_minus_noprobe | 95% CI excludes 0 | no | no | no | yes | 8.3333 | -15 | 33 | -15 | 33 | -51.3549 | 68.0216 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_diff | 95% CI excludes 0 | yes | yes | no | no | 0.0067 | 0.005 | 0.01 | 0.005 | 0.01 | -0.000504 | 0.0138 |
| H2 | recency-a0.3-b00.8-Binf-P0 | belief_path_mean_absdiff | 95% CI excludes 0 | yes | yes | no | no | 0.0318 | 0.0065 | 0.0446 | 0.0065 | 0.0445 | -0.0226 | 0.0862 |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_alpha_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0013 | -0.0022 | 0.000105 | -0.002 | 0.000105 | -0.0043 | 0.0017 |
| H2 | recency-a0.3-b00.8-Binf-P0 | se_b0_noprobe_minus_probe | 95% CI excludes 0 | no | no | no | yes | -0.0048 | -0.01 | 0.0017 | -0.0087 | 0.0017 | -0.0196 | 0.01 |
| H2 | recency-a0.3-b00.8-Binf-P0 | theta_se_deg_noprobe_minus_probe | 95% CI excludes 0 | yes | yes | no | no | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0017 | -0.005 | 8.67e-19 | -0.005 | 5.78e-19 | -0.0088 | 0.0055 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -1.85e-17 | -0.025 | 0.025 | -0.025 | 0.025 | -0.0621 | 0.0621 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.00025 | -0.001 | 0.000188 | -0.001 | 0.000146 | -0.0019 | 0.0014 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.000287 | -0.0014 | 0.000484 | -0.0014 | 0.00034 | -0.0027 | 0.0022 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0011 | -0.0045 | 0.0022 | -0.0045 | 0.0022 | -0.0094 | 0.0072 |
| H2_profiles | betabern-s2-m00.5-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0013 | -0.0053 | 0.0045 | -0.0046 | 0.0045 | -0.0142 | 0.0116 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | -9.25e-18 | -0.025 | 0.025 | -0.025 | 0.025 | -0.0621 | 0.0621 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | 0 | -3.13e-05 | 3.13e-05 | -3.13e-05 | 3.13e-05 | -7.76e-05 | 7.76e-05 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | no | no | 1.94e-05 | 1.17e-05 | 3.13e-05 | 1.29e-05 | 3.13e-05 | -6.38e-06 | 4.53e-05 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | yes | no | no | -0.00044 | -0.0011 | 5.58e-05 | -0.0011 | -3.95e-05 | -0.002 | 0.0011 |
| H2_profiles | recency-a0-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0136 | -0.0296 | -0.0052 | -0.0296 | -0.0055 | -0.048 | 0.0208 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0083 | 0 | 0.025 | 0 | 0.025 | -0.0275 | 0.0442 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -1.04e-05 | -3.13e-05 | 5.42e-19 | -3.13e-05 | 3.61e-19 | -5.52e-05 | 3.44e-05 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | yes | yes | yes | yes | -0.000115 | -0.000163 | -7.5e-05 | -0.000163 | -8.56e-05 | -0.000226 | -4.26e-06 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | no | no | -0.0013 | -0.002 | -0.000632 | -0.002 | -0.000801 | -0.003 | 0.000473 |
| H2_profiles | recency-a0-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0111 | -0.019 | -0.0038 | -0.019 | -0.0061 | -0.03 | 0.0078 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | 0.0025 | -0.0025 | 0.005 | -0.0025 | 0.005 | -0.0083 | 0.0133 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | yes | no | no | -0.0083 | -0.025 | 0 | -0.025 | -9.25e-18 | -0.0442 | 0.0275 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.000167 | -0.002 | 0.000969 | -0.002 | 0.000833 | -0.0042 | 0.0039 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -3.32e-08 | -0.0014 | 0.000894 | -0.0014 | 0.000749 | -0.003 | 0.003 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.001 | -0.0036 | 0.0018 | -0.0036 | 0.0018 | -0.0078 | 0.0058 |
| H2_profiles | recency-a0.05-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | no | no | yes | -0.0094 | -0.0152 | 0.0022 | -0.0152 | 0.0022 | -0.0343 | 0.0156 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | yes | yes | yes | yes | 0.0058 | 0.005 | 0.0075 | 0.005 | 0.0075 | 0.0022 | 0.0094 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.025 | 0 | 0.05 | 0 | 0.05 | -0.0371 | 0.0871 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | yes | yes | no | no | 0.0025 | 0.000313 | 0.0055 | 0.000729 | 0.0055 | -0.0043 | 0.0092 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | 0.0012 | -0.000601 | 0.0033 | -0.000601 | 0.0033 | -0.0036 | 0.006 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | yes | yes | no | no | 0.005 | 0.000748 | 0.0094 | 0.000748 | 0.0094 | -0.0058 | 0.0158 |
| H2_profiles | recency-a0.05-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | no | yes | no | no | -0.0278 | -0.0604 | 0.000263 | -0.0604 | -0.0076 | -0.1038 | 0.0481 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -1.85e-17 | -0.01 | 0.01 | -0.01 | 0.01 | -0.0248 | 0.0248 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | width95_b0 | 95% CI excludes 0 | no | no | no | yes | 0.0083 | 0 | 0.025 | 0 | 0.025 | -0.0275 | 0.0442 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.000854 | -0.0043 | 0.0049 | -0.0039 | 0.0049 | -0.0132 | 0.0115 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.001 | -0.0022 | 0.000808 | -0.0021 | 0.000808 | -0.0051 | 0.003 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0035 | -0.0103 | 0.0012 | -0.0103 | 0.00034 | -0.0186 | 0.0115 |
| H2_profiles | recency-a0.3-b00.2-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0468 | -0.102 | -0.0131 | -0.102 | -0.0171 | -0.1665 | 0.0729 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0033 | -0.01 | 5.55e-17 | -0.01 | 1.85e-17 | -0.0177 | 0.011 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | width95_b0 | 95% CI excludes 0 | yes | yes | yes | yes | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 | 0.025 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | region95_area | 95% CI excludes 0 | no | no | no | yes | -0.002 | -0.005 | 0.0014 | -0.005 | 0.0014 | -0.0099 | 0.006 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_alpha | 95% CI excludes 0 | no | no | no | yes | -0.0013 | -0.0022 | 0.000105 | -0.002 | 0.000105 | -0.0043 | 0.0017 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | se_b0 | 95% CI excludes 0 | no | no | no | yes | -0.0048 | -0.01 | 0.0017 | -0.0087 | 0.0017 | -0.0196 | 0.01 |
| H2_profiles | recency-a0.3-b00.8-Binf-P0 | theta_se_deg | 95% CI excludes 0 | yes | yes | no | no | -0.0521 | -0.1113 | -0.0152 | -0.1113 | -0.0201 | -0.1806 | 0.0764 |
