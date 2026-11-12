# Expanded benchmark report

Results are descriptive. Each mean and sample SD is calculated across training seeds within one split, task, model, and selection strategy. Test rows, training seeds, and split seeds are not pooled as independent observations, and no significance tests are reported.

## Interpretation caveats

- These benchmark test sets are reused for exploratory model comparison, so reported performance is exploratory rather than a final untouched-test estimate.
- The slope task uses a fixed test group across split seeds; its split-seed results therefore do not represent independent test samples.
- Settlement data provenance is unknown, which limits claims about generalization and external validity.

- For shared models, `selection=task` rows are separate task-specific checkpoint snapshots and cannot be combined into one deployable unified network. Independent models use separate task networks, so their task-selected snapshots can validly be combined.

## Slope

### Split seed 42

| Model | Selection | Runs | balanced_accuracy | roc_auc |
| --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 0.6383 ± 0.0269 | 0.6669 ± 0.0399 |
| A_independent | task | 5 | 0.6461 ± 0.0236 | 0.7060 ± 0.0310 |
| B_independent_prior | aggregate | 5 | 0.6537 ± 0.0327 | 0.8057 ± 0.0271 |
| B_independent_prior | task | 5 | 0.6493 ± 0.0257 | 0.7993 ± 0.0449 |
| C_shared | aggregate | 5 | 0.6523 ± 0.0619 | 0.7146 ± 0.0904 |
| C_shared | task | 5 | 0.6631 ± 0.0645 | 0.7224 ± 0.0914 |
| D_shared_prior | aggregate | 5 | 0.6523 ± 0.0398 | 0.8121 ± 0.0545 |
| D_shared_prior | task | 5 | 0.6523 ± 0.0448 | 0.8196 ± 0.0503 |
| D_shared_weight_0.1 | aggregate | 5 | 0.6435 ± 0.0231 | 0.7527 ± 0.0683 |
| D_shared_weight_0.1 | task | 5 | 0.6528 ± 0.0378 | 0.7781 ± 0.0309 |
| D_shared_weight_0.5 | aggregate | 5 | 0.6525 ± 0.0362 | 0.8630 ± 0.0228 |
| D_shared_weight_0.5 | task | 5 | 0.6466 ± 0.0347 | 0.8604 ± 0.0083 |
| D_shared_weight_0.75 | aggregate | 5 | 0.6947 ± 0.0330 | 0.8777 ± 0.0146 |
| D_shared_weight_0.75 | task | 5 | 0.6546 ± 0.0086 | 0.8749 ± 0.0214 |
| E_shared_prior_gate | aggregate | 5 | 0.6606 ± 0.0560 | 0.7321 ± 0.0748 |
| E_shared_prior_gate | task | 5 | 0.6700 ± 0.0586 | 0.7455 ± 0.0799 |
| F_independent_prior_gate | aggregate | 5 | 0.6358 ± 0.0289 | 0.6896 ± 0.0528 |
| F_independent_prior_gate | task | 5 | 0.6385 ± 0.0290 | 0.6939 ± 0.0541 |
| Pair_slope_rock_C_shared | aggregate | 5 | 0.7110 ± 0.0699 | 0.7932 ± 0.0511 |
| Pair_slope_rock_C_shared | task | 5 | 0.7024 ± 0.0716 | 0.7820 ± 0.0525 |
| Pair_slope_rock_E_shared_prior_gate | aggregate | 5 | 0.7145 ± 0.0607 | 0.7926 ± 0.0536 |
| Pair_slope_rock_E_shared_prior_gate | task | 5 | 0.7145 ± 0.0607 | 0.7925 ± 0.0534 |
| Pair_slope_settlement_C_shared | aggregate | 5 | 0.6525 ± 0.0555 | 0.6835 ± 0.1166 |
| Pair_slope_settlement_C_shared | task | 5 | 0.6572 ± 0.0590 | 0.6855 ± 0.1166 |
| Pair_slope_settlement_E_shared_prior_gate | aggregate | 5 | 0.6356 ± 0.0830 | 0.6967 ± 0.0889 |
| Pair_slope_settlement_E_shared_prior_gate | task | 5 | 0.6530 ± 0.0913 | 0.7128 ± 0.0935 |
| Prior_with_training_mean_fallback | train_only | 1 | 0.7409 (n=1) | 0.8731 (n=1) |
| Tuned_C_shared | aggregate | 5 | 0.6523 ± 0.0619 | 0.7146 ± 0.0904 |
| Tuned_C_shared | task | 5 | 0.6631 ± 0.0645 | 0.7224 ± 0.0914 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 0.6525 ± 0.0542 | 0.6992 ± 0.0411 |
| Tuned_E_shared_prior_gate | task | 5 | 0.6540 ± 0.0604 | 0.7161 ± 0.0565 |
| Tuned_MLP_slope | aggregate | 5 | 0.6355 ± 0.0380 | 0.6938 ± 0.0490 |
| Tuned_MLP_slope | task | 5 | 0.6355 ± 0.0380 | 0.6938 ± 0.0490 |
| dummy | validation | 1 | 0.5000 (n=1) | 0.5000 (n=1) |
| hist_gradient_boosting | validation | 1 | 0.5739 (n=1) | 0.6948 (n=1) |
| logistic_regression | validation | 1 | 0.6749 (n=1) | 0.6836 (n=1) |
| random_forest | validation | 1 | 0.6709 (n=1) | 0.7546 (n=1) |
| rbf_svc | validation | 1 | 0.5628 (n=1) | 0.5019 (n=1) |

### Split seed 137

| Model | Selection | Runs | balanced_accuracy | roc_auc |
| --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 0.6758 ± 0.0253 | 0.7648 ± 0.0323 |
| A_independent | task | 5 | 0.6842 ± 0.0228 | 0.7821 ± 0.0294 |
| B_independent_prior | aggregate | 5 | 0.7231 ± 0.0497 | 0.8560 ± 0.0383 |
| B_independent_prior | task | 5 | 0.6926 ± 0.0134 | 0.8497 ± 0.0350 |
| C_shared | aggregate | 5 | 0.7058 ± 0.0362 | 0.7774 ± 0.0702 |
| C_shared | task | 5 | 0.6842 ± 0.0212 | 0.7936 ± 0.0475 |
| D_shared_prior | aggregate | 5 | 0.7291 ± 0.0416 | 0.8515 ± 0.0356 |
| D_shared_prior | task | 5 | 0.7156 ± 0.0585 | 0.8530 ± 0.0312 |
| E_shared_prior_gate | aggregate | 5 | 0.7095 ± 0.0331 | 0.8277 ± 0.0509 |
| E_shared_prior_gate | task | 5 | 0.7014 ± 0.0669 | 0.8038 ± 0.0352 |
| F_independent_prior_gate | aggregate | 5 | 0.6965 ± 0.0124 | 0.8082 ± 0.0310 |
| F_independent_prior_gate | task | 5 | 0.7012 ± 0.0395 | 0.7826 ± 0.0621 |
| Prior_with_training_mean_fallback | train_only | 1 | 0.7544 (n=1) | 0.8773 (n=1) |
| Tuned_C_shared | aggregate | 5 | 0.6935 ± 0.0063 | 0.7810 ± 0.0531 |
| Tuned_C_shared | task | 5 | 0.6886 ± 0.0151 | 0.7685 ± 0.0531 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 0.6977 ± 0.0478 | 0.8300 ± 0.0425 |
| Tuned_E_shared_prior_gate | task | 5 | 0.6945 ± 0.0455 | 0.8230 ± 0.0486 |
| Tuned_MLP_slope | aggregate | 5 | 0.6824 ± 0.0141 | 0.7580 ± 0.0448 |
| Tuned_MLP_slope | task | 5 | 0.6824 ± 0.0141 | 0.7580 ± 0.0448 |
| dummy | validation | 1 | 0.5000 (n=1) | 0.5000 (n=1) |
| hist_gradient_boosting | validation | 1 | 0.6820 (n=1) | 0.7896 (n=1) |
| logistic_regression | validation | 1 | 0.6479 (n=1) | 0.7144 (n=1) |
| random_forest | validation | 1 | 0.6918 (n=1) | 0.7878 (n=1) |
| rbf_svc | validation | 1 | 0.5554 (n=1) | 0.5093 (n=1) |

### Split seed 271

| Model | Selection | Runs | balanced_accuracy | roc_auc |
| --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 0.6579 ± 0.0161 | 0.7420 ± 0.0385 |
| A_independent | task | 5 | 0.6746 ± 0.0208 | 0.7477 ± 0.0490 |
| B_independent_prior | aggregate | 5 | 0.6871 ± 0.0219 | 0.8499 ± 0.0218 |
| B_independent_prior | task | 5 | 0.6844 ± 0.0216 | 0.8505 ± 0.0212 |
| C_shared | aggregate | 5 | 0.6667 ± 0.0270 | 0.7674 ± 0.0369 |
| C_shared | task | 5 | 0.6667 ± 0.0270 | 0.7663 ± 0.0358 |
| D_shared_prior | aggregate | 5 | 0.6918 ± 0.0446 | 0.8577 ± 0.0283 |
| D_shared_prior | task | 5 | 0.6925 ± 0.0449 | 0.8601 ± 0.0275 |
| E_shared_prior_gate | aggregate | 5 | 0.6825 ± 0.0541 | 0.8286 ± 0.0333 |
| E_shared_prior_gate | task | 5 | 0.6798 ± 0.0571 | 0.8243 ± 0.0412 |
| F_independent_prior_gate | aggregate | 5 | 0.6596 ± 0.0413 | 0.7746 ± 0.0532 |
| F_independent_prior_gate | task | 5 | 0.6596 ± 0.0413 | 0.7740 ± 0.0525 |
| Prior_with_training_mean_fallback | train_only | 1 | 0.7544 (n=1) | 0.8731 (n=1) |
| Tuned_C_shared | aggregate | 5 | 0.6780 ± 0.0178 | 0.8013 ± 0.0384 |
| Tuned_C_shared | task | 5 | 0.6741 ± 0.0136 | 0.8088 ± 0.0478 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 0.6787 ± 0.0264 | 0.8224 ± 0.0416 |
| Tuned_E_shared_prior_gate | task | 5 | 0.6760 ± 0.0311 | 0.8187 ± 0.0480 |
| Tuned_MLP_slope | aggregate | 5 | 0.6999 ± 0.0607 | 0.7894 ± 0.0331 |
| Tuned_MLP_slope | task | 5 | 0.6999 ± 0.0607 | 0.7894 ± 0.0331 |
| dummy | validation | 1 | 0.5000 (n=1) | 0.5000 (n=1) |
| hist_gradient_boosting | validation | 1 | 0.6932 (n=1) | 0.7409 (n=1) |
| logistic_regression | validation | 1 | 0.7252 (n=1) | 0.7477 (n=1) |
| random_forest | validation | 1 | 0.6881 (n=1) | 0.7962 (n=1) |
| rbf_svc | validation | 1 | 0.6094 (n=1) | 0.5877 (n=1) |

## Rock

### Split seed 42

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 60.964 ± 1.771 | 42.111 ± 1.366 | 0.2857 ± 0.0408 |
| A_independent | task | 5 | 55.619 ± 4.274 | 35.087 ± 3.738 | 0.4030 ± 0.0949 |
| B_independent_prior | aggregate | 5 | 59.790 ± 3.207 | 41.502 ± 1.886 | 0.3118 ± 0.0729 |
| B_independent_prior | task | 5 | 55.610 ± 5.520 | 36.367 ± 4.654 | 0.4013 ± 0.1233 |
| C_shared | aggregate | 5 | 59.176 ± 2.696 | 40.754 ± 2.505 | 0.3263 ± 0.0618 |
| C_shared | task | 5 | 55.329 ± 4.228 | 34.687 ± 4.494 | 0.4093 ± 0.0930 |
| D_shared_prior | aggregate | 5 | 56.987 ± 5.176 | 39.480 ± 2.551 | 0.3721 ± 0.1107 |
| D_shared_prior | task | 5 | 55.294 ± 4.099 | 35.914 ± 4.326 | 0.4102 ± 0.0896 |
| D_shared_weight_0.1 | aggregate | 5 | 58.534 ± 1.531 | 40.449 ± 0.678 | 0.3415 ± 0.0347 |
| D_shared_weight_0.1 | task | 5 | 55.291 ± 4.343 | 35.229 ± 4.536 | 0.4099 ± 0.0958 |
| D_shared_weight_0.5 | aggregate | 5 | 60.645 ± 5.229 | 41.746 ± 3.071 | 0.2894 ± 0.1189 |
| D_shared_weight_0.5 | task | 5 | 56.757 ± 2.760 | 37.871 ± 2.245 | 0.3801 ± 0.0599 |
| D_shared_weight_0.75 | aggregate | 5 | 66.394 ± 2.166 | 44.302 ± 0.363 | 0.1526 ± 0.0559 |
| D_shared_weight_0.75 | task | 5 | 58.817 ± 2.501 | 40.807 ± 1.657 | 0.3346 ± 0.0553 |
| E_shared_prior_gate | aggregate | 5 | 63.223 ± 2.266 | 43.174 ± 1.667 | 0.2315 ± 0.0551 |
| E_shared_prior_gate | task | 5 | 55.388 ± 6.250 | 37.051 ± 4.488 | 0.4047 ± 0.1414 |
| F_independent_prior_gate | aggregate | 5 | 63.047 ± 1.312 | 42.885 ± 1.011 | 0.2363 ± 0.0318 |
| F_independent_prior_gate | task | 5 | 57.508 ± 6.068 | 38.177 ± 4.821 | 0.3591 ± 0.1331 |
| Pair_rock_settlement_C_shared | aggregate | 5 | 59.806 ± 2.640 | 40.560 ± 3.266 | 0.3119 ± 0.0598 |
| Pair_rock_settlement_C_shared | task | 5 | 54.964 ± 2.774 | 34.569 ± 1.959 | 0.4186 ± 0.0584 |
| Pair_rock_settlement_E_shared_prior_gate | aggregate | 5 | 60.343 ± 2.738 | 40.846 ± 1.507 | 0.2995 ± 0.0640 |
| Pair_rock_settlement_E_shared_prior_gate | task | 5 | 56.437 ± 6.567 | 38.057 ± 5.592 | 0.3816 ± 0.1428 |
| Pair_slope_rock_C_shared | aggregate | 5 | 58.283 ± 2.450 | 39.609 ± 2.104 | 0.3466 ± 0.0556 |
| Pair_slope_rock_C_shared | task | 5 | 54.419 ± 3.086 | 34.359 ± 2.995 | 0.4297 ± 0.0644 |
| Pair_slope_rock_E_shared_prior_gate | aggregate | 5 | 62.256 ± 2.473 | 42.729 ± 1.911 | 0.2546 ± 0.0596 |
| Pair_slope_rock_E_shared_prior_gate | task | 5 | 55.237 ± 6.118 | 37.250 ± 4.917 | 0.4082 ± 0.1378 |
| Prior_with_training_mean_fallback | train_only | 1 | 54.307 (n=1) | 38.744 (n=1) | 0.4335 (n=1) |
| Tuned_C_shared | aggregate | 5 | 59.176 ± 2.696 | 40.754 ± 2.505 | 0.3263 ± 0.0618 |
| Tuned_C_shared | task | 5 | 55.329 ± 4.228 | 34.687 ± 4.494 | 0.4093 ± 0.0930 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 61.860 ± 2.975 | 41.777 ± 2.519 | 0.2636 ± 0.0703 |
| Tuned_E_shared_prior_gate | task | 5 | 52.482 ± 4.896 | 34.524 ± 3.163 | 0.4673 ± 0.1041 |
| Tuned_MLP_rock | aggregate | 5 | 54.968 ± 0.448 | 33.869 ± 2.386 | 0.4196 ± 0.0094 |
| Tuned_MLP_rock | task | 5 | 54.968 ± 0.448 | 33.869 ± 2.386 | 0.4196 ± 0.0094 |
| dummy | validation | 1 | 72.232 (n=1) | 47.711 (n=1) | -0.0021 (n=1) |
| hist_gradient_boosting | validation | 1 | 55.843 (n=1) | 36.612 (n=1) | 0.4010 (n=1) |
| random_forest | validation | 1 | 63.067 (n=1) | 38.647 (n=1) | 0.2360 (n=1) |
| rbf_svr | validation | 1 | 68.922 (n=1) | 44.280 (n=1) | 0.0876 (n=1) |
| ridge | validation | 1 | 52.588 (n=1) | 34.852 (n=1) | 0.4688 (n=1) |

### Split seed 137

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 47.329 ± 2.742 | 36.656 ± 2.011 | -0.2436 ± 0.1462 |
| A_independent | task | 5 | 48.360 ± 5.073 | 37.734 ± 3.735 | -0.3063 ± 0.2739 |
| B_independent_prior | aggregate | 5 | 47.304 ± 0.767 | 36.069 ± 1.003 | -0.2392 ± 0.0403 |
| B_independent_prior | task | 5 | 45.969 ± 1.917 | 35.504 ± 1.381 | -0.1716 ± 0.0982 |
| C_shared | aggregate | 5 | 43.109 ± 2.888 | 33.694 ± 2.012 | -0.0326 ± 0.1383 |
| C_shared | task | 5 | 44.372 ± 3.527 | 34.836 ± 2.845 | -0.0956 ± 0.1729 |
| D_shared_prior | aggregate | 5 | 42.538 ± 3.106 | 32.834 ± 1.897 | -0.0061 ± 0.1481 |
| D_shared_prior | task | 5 | 45.411 ± 2.984 | 34.801 ± 2.120 | -0.1457 ± 0.1487 |
| E_shared_prior_gate | aggregate | 5 | 45.476 ± 3.976 | 34.669 ± 3.061 | -0.1520 ± 0.2035 |
| E_shared_prior_gate | task | 5 | 45.999 ± 3.104 | 35.381 ± 2.392 | -0.1757 ± 0.1572 |
| F_independent_prior_gate | aggregate | 5 | 47.372 ± 2.023 | 36.295 ± 1.873 | -0.2443 ± 0.1068 |
| F_independent_prior_gate | task | 5 | 44.202 ± 4.162 | 34.315 ± 3.303 | -0.0894 ± 0.2054 |
| Prior_with_training_mean_fallback | train_only | 1 | 43.259 (n=1) | 34.683 (n=1) | -0.0361 (n=1) |
| Tuned_C_shared | aggregate | 5 | 45.477 ± 1.683 | 35.850 ± 1.122 | -0.1463 ± 0.0843 |
| Tuned_C_shared | task | 5 | 44.367 ± 1.609 | 35.219 ± 1.346 | -0.0910 ± 0.0791 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 45.310 ± 0.808 | 34.696 ± 0.743 | -0.1370 ± 0.0401 |
| Tuned_E_shared_prior_gate | task | 5 | 43.788 ± 1.953 | 33.810 ± 1.285 | -0.0633 ± 0.0936 |
| Tuned_MLP_rock | aggregate | 5 | 45.992 ± 0.336 | 36.231 ± 0.368 | -0.1712 ± 0.0171 |
| Tuned_MLP_rock | task | 5 | 45.992 ± 0.336 | 36.231 ± 0.368 | -0.1712 ± 0.0171 |
| dummy | validation | 1 | 43.302 (n=1) | 35.615 (n=1) | -0.0382 (n=1) |
| hist_gradient_boosting | validation | 1 | 46.455 (n=1) | 35.301 (n=1) | -0.1948 (n=1) |
| random_forest | validation | 1 | 51.096 (n=1) | 36.802 (n=1) | -0.4455 (n=1) |
| rbf_svr | validation | 1 | 42.204 (n=1) | 33.139 (n=1) | 0.0138 (n=1) |
| ridge | validation | 1 | 36.575 (n=1) | 29.026 (n=1) | 0.2593 (n=1) |

### Split seed 271

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 46.083 ± 3.433 | 34.852 ± 2.934 | -0.0088 ± 0.1510 |
| A_independent | task | 5 | 43.355 ± 2.904 | 33.139 ± 2.158 | 0.1079 ± 0.1242 |
| B_independent_prior | aggregate | 5 | 44.808 ± 1.631 | 33.579 ± 1.604 | 0.0495 ± 0.0679 |
| B_independent_prior | task | 5 | 43.248 ± 4.336 | 32.573 ± 3.180 | 0.1083 ± 0.1823 |
| C_shared | aggregate | 5 | 45.420 ± 3.588 | 34.074 ± 2.563 | 0.0195 ± 0.1528 |
| C_shared | task | 5 | 41.548 ± 1.572 | 31.733 ± 1.346 | 0.1827 ± 0.0624 |
| D_shared_prior | aggregate | 5 | 43.406 ± 3.383 | 32.483 ± 2.398 | 0.1046 ± 0.1359 |
| D_shared_prior | task | 5 | 41.808 ± 2.243 | 31.422 ± 1.491 | 0.1715 ± 0.0869 |
| E_shared_prior_gate | aggregate | 5 | 42.327 ± 3.249 | 31.521 ± 2.399 | 0.1487 ± 0.1279 |
| E_shared_prior_gate | task | 5 | 39.506 ± 2.215 | 30.002 ± 0.886 | 0.2601 ± 0.0824 |
| F_independent_prior_gate | aggregate | 5 | 44.114 ± 2.694 | 32.893 ± 2.192 | 0.0770 ± 0.1126 |
| F_independent_prior_gate | task | 5 | 44.209 ± 4.029 | 33.134 ± 3.049 | 0.0696 ± 0.1683 |
| Prior_with_training_mean_fallback | train_only | 1 | 45.288 (n=1) | 33.759 (n=1) | 0.0300 (n=1) |
| Tuned_C_shared | aggregate | 5 | 43.823 ± 2.101 | 32.959 ± 1.954 | 0.0901 ± 0.0861 |
| Tuned_C_shared | task | 5 | 40.792 ± 3.385 | 31.059 ± 2.291 | 0.2087 ± 0.1367 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 43.348 ± 0.326 | 32.238 ± 0.406 | 0.1113 ± 0.0134 |
| Tuned_E_shared_prior_gate | task | 5 | 38.994 ± 2.471 | 29.687 ± 1.069 | 0.2786 ± 0.0931 |
| Tuned_MLP_rock | aggregate | 5 | 42.300 ± 4.122 | 32.488 ± 3.094 | 0.1474 ± 0.1677 |
| Tuned_MLP_rock | task | 5 | 42.300 ± 4.122 | 32.488 ± 3.094 | 0.1474 ± 0.1677 |
| dummy | validation | 1 | 47.267 (n=1) | 39.974 (n=1) | -0.0566 (n=1) |
| hist_gradient_boosting | validation | 1 | 41.300 (n=1) | 30.842 (n=1) | 0.1933 (n=1) |
| random_forest | validation | 1 | 37.665 (n=1) | 28.923 (n=1) | 0.3291 (n=1) |
| rbf_svr | validation | 1 | 41.148 (n=1) | 31.476 (n=1) | 0.1993 (n=1) |
| ridge | validation | 1 | 37.110 (n=1) | 28.773 (n=1) | 0.3487 (n=1) |

## Settlement

### Split seed 42

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 11.191 ± 1.139 | 8.403 ± 0.601 | 0.7011 ± 0.0612 |
| A_independent | task | 5 | 10.504 ± 1.394 | 7.976 ± 0.806 | 0.7351 ± 0.0723 |
| B_independent_prior | aggregate | 5 | 9.734 ± 0.607 | 7.224 ± 0.400 | 0.7750 ± 0.0282 |
| B_independent_prior | task | 5 | 9.691 ± 0.769 | 7.196 ± 0.454 | 0.7766 ± 0.0344 |
| C_shared | aggregate | 5 | 10.819 ± 1.753 | 8.156 ± 1.377 | 0.7171 ± 0.0888 |
| C_shared | task | 5 | 10.835 ± 2.052 | 8.216 ± 1.417 | 0.7141 ± 0.1069 |
| Calibrated_settlement_prior | train_only | 1 | 13.965 (n=1) | 10.098 (n=1) | 0.5383 (n=1) |
| D_shared_prior | aggregate | 5 | 9.684 ± 0.472 | 7.321 ± 0.373 | 0.7776 ± 0.0213 |
| D_shared_prior | task | 5 | 9.074 ± 0.399 | 7.153 ± 0.548 | 0.8048 ± 0.0173 |
| D_shared_weight_0.1 | aggregate | 5 | 9.846 ± 1.557 | 7.524 ± 1.132 | 0.7659 ± 0.0708 |
| D_shared_weight_0.1 | task | 5 | 10.076 ± 1.808 | 7.639 ± 1.171 | 0.7535 ± 0.0865 |
| D_shared_weight_0.5 | aggregate | 5 | 10.625 ± 1.455 | 7.743 ± 0.900 | 0.7287 ± 0.0720 |
| D_shared_weight_0.5 | task | 5 | 10.876 ± 0.644 | 7.973 ± 0.577 | 0.7192 ± 0.0333 |
| D_shared_weight_0.75 | aggregate | 5 | 13.763 ± 0.183 | 9.677 ± 0.337 | 0.5515 ± 0.0120 |
| D_shared_weight_0.75 | task | 5 | 13.543 ± 0.368 | 9.418 ± 0.473 | 0.5655 ± 0.0233 |
| E_shared_prior_gate | aggregate | 5 | 9.124 ± 0.389 | 6.992 ± 0.399 | 0.8026 ± 0.0163 |
| E_shared_prior_gate | task | 5 | 9.841 ± 1.701 | 7.649 ± 0.935 | 0.7652 ± 0.0851 |
| F_independent_prior_gate | aggregate | 5 | 9.001 ± 0.400 | 6.882 ± 0.170 | 0.8079 ± 0.0169 |
| F_independent_prior_gate | task | 5 | 9.555 ± 1.212 | 7.246 ± 0.689 | 0.7811 ± 0.0572 |
| Pair_rock_settlement_C_shared | aggregate | 5 | 10.954 ± 1.206 | 8.261 ± 0.836 | 0.7132 ± 0.0630 |
| Pair_rock_settlement_C_shared | task | 5 | 11.002 ± 1.201 | 8.268 ± 0.838 | 0.7107 ± 0.0629 |
| Pair_rock_settlement_E_shared_prior_gate | aggregate | 5 | 8.950 ± 0.361 | 7.031 ± 0.602 | 0.8101 ± 0.0156 |
| Pair_rock_settlement_E_shared_prior_gate | task | 5 | 8.959 ± 0.354 | 7.045 ± 0.581 | 0.8097 ± 0.0153 |
| Pair_slope_settlement_C_shared | aggregate | 5 | 10.630 ± 0.654 | 8.095 ± 0.620 | 0.7317 ± 0.0324 |
| Pair_slope_settlement_C_shared | task | 5 | 11.048 ± 0.909 | 8.083 ± 0.742 | 0.7095 ± 0.0476 |
| Pair_slope_settlement_E_shared_prior_gate | aggregate | 5 | 8.978 ± 0.400 | 6.770 ± 0.431 | 0.8089 ± 0.0172 |
| Pair_slope_settlement_E_shared_prior_gate | task | 5 | 8.607 ± 0.562 | 6.850 ± 0.492 | 0.8240 ± 0.0229 |
| Prior_with_training_mean_fallback | train_only | 1 | 19.022 (n=1) | 11.620 (n=1) | 0.1434 (n=1) |
| Tuned_C_shared | aggregate | 5 | 10.819 ± 1.753 | 8.156 ± 1.377 | 0.7171 ± 0.0888 |
| Tuned_C_shared | task | 5 | 10.835 ± 2.052 | 8.216 ± 1.417 | 0.7141 ± 0.1069 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 8.839 ± 0.418 | 6.741 ± 0.299 | 0.8147 ± 0.0173 |
| Tuned_E_shared_prior_gate | task | 5 | 8.418 ± 0.538 | 6.449 ± 0.664 | 0.8317 ± 0.0214 |
| Tuned_MLP_settlement | aggregate | 5 | 11.362 ± 1.460 | 8.215 ± 0.785 | 0.6903 ± 0.0801 |
| Tuned_MLP_settlement | task | 5 | 11.362 ± 1.460 | 8.215 ± 0.785 | 0.6903 ± 0.0801 |
| dummy | validation | 1 | 20.571 (n=1) | 14.510 (n=1) | -0.0018 (n=1) |
| hist_gradient_boosting | validation | 1 | 8.714 (n=1) | 6.700 (n=1) | 0.8202 (n=1) |
| random_forest | validation | 1 | 12.313 (n=1) | 8.536 (n=1) | 0.6411 (n=1) |
| rbf_svr | validation | 1 | 11.520 (n=1) | 9.113 (n=1) | 0.6858 (n=1) |
| ridge | validation | 1 | 16.180 (n=1) | 11.946 (n=1) | 0.3802 (n=1) |

### Split seed 137

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 16.005 ± 1.339 | 11.207 ± 0.870 | 0.7724 ± 0.0376 |
| A_independent | task | 5 | 19.382 ± 9.208 | 12.755 ± 3.751 | 0.6081 ± 0.4120 |
| B_independent_prior | aggregate | 5 | 12.595 ± 0.600 | 8.529 ± 0.436 | 0.8596 ± 0.0131 |
| B_independent_prior | task | 5 | 24.693 ± 6.379 | 14.842 ± 3.405 | 0.4325 ± 0.2331 |
| C_shared | aggregate | 5 | 18.740 ± 7.159 | 12.017 ± 3.234 | 0.6535 ± 0.2961 |
| C_shared | task | 5 | 27.377 ± 10.438 | 16.086 ± 4.234 | 0.2608 ± 0.4700 |
| Calibrated_settlement_prior | train_only | 1 | 21.223 (n=1) | 14.658 (n=1) | 0.6020 (n=1) |
| D_shared_prior | aggregate | 5 | 17.714 ± 6.576 | 11.479 ± 3.545 | 0.6922 ± 0.2193 |
| D_shared_prior | task | 5 | 24.794 ± 6.169 | 15.421 ± 2.773 | 0.4300 ± 0.2300 |
| E_shared_prior_gate | aggregate | 5 | 11.731 ± 0.803 | 8.601 ± 0.498 | 0.8780 ± 0.0162 |
| E_shared_prior_gate | task | 5 | 15.252 ± 6.840 | 10.262 ± 3.520 | 0.7614 ± 0.2376 |
| F_independent_prior_gate | aggregate | 5 | 11.056 ± 1.378 | 8.140 ± 0.627 | 0.8907 ± 0.0283 |
| F_independent_prior_gate | task | 5 | 20.699 ± 7.296 | 13.287 ± 3.429 | 0.5838 ± 0.2616 |
| Prior_with_training_mean_fallback | train_only | 1 | 23.062 (n=1) | 14.179 (n=1) | 0.5301 (n=1) |
| Tuned_C_shared | aggregate | 5 | 14.893 ± 1.140 | 10.138 ± 0.640 | 0.8031 ± 0.0298 |
| Tuned_C_shared | task | 5 | 14.446 ± 0.943 | 10.036 ± 0.470 | 0.8150 ± 0.0238 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 11.652 ± 1.388 | 8.316 ± 0.583 | 0.8787 ± 0.0291 |
| Tuned_E_shared_prior_gate | task | 5 | 14.391 ± 7.115 | 10.012 ± 3.724 | 0.7812 ± 0.2391 |
| Tuned_MLP_settlement | aggregate | 5 | 13.941 ± 0.946 | 9.556 ± 0.691 | 0.8276 ± 0.0232 |
| Tuned_MLP_settlement | task | 5 | 13.941 ± 0.946 | 9.556 ± 0.691 | 0.8276 ± 0.0232 |
| dummy | validation | 1 | 34.806 (n=1) | 20.793 (n=1) | -0.0704 (n=1) |
| hist_gradient_boosting | validation | 1 | 18.044 (n=1) | 13.303 (n=1) | 0.7123 (n=1) |
| random_forest | validation | 1 | 17.064 (n=1) | 11.905 (n=1) | 0.7427 (n=1) |
| rbf_svr | validation | 1 | 30.641 (n=1) | 16.279 (n=1) | 0.1704 (n=1) |
| ridge | validation | 1 | 26.579 (n=1) | 16.448 (n=1) | 0.3758 (n=1) |

### Split seed 271

| Model | Selection | Runs | rmse | mae | r2 |
| --- | --- | --- | --- | --- | --- |
| A_independent | aggregate | 5 | 12.365 ± 2.349 | 9.295 ± 1.809 | 0.8209 ± 0.0660 |
| A_independent | task | 5 | 15.313 ± 7.960 | 10.574 ± 3.985 | 0.6754 ± 0.3689 |
| B_independent_prior | aggregate | 5 | 13.010 ± 0.715 | 9.441 ± 0.761 | 0.8069 ± 0.0210 |
| B_independent_prior | task | 5 | 17.665 ± 5.411 | 11.158 ± 2.786 | 0.6181 ± 0.2053 |
| C_shared | aggregate | 5 | 12.728 ± 1.506 | 9.289 ± 1.230 | 0.8135 ± 0.0420 |
| C_shared | task | 5 | 14.829 ± 7.238 | 10.152 ± 3.274 | 0.7020 ± 0.3214 |
| Calibrated_settlement_prior | train_only | 1 | 15.057 (n=1) | 10.317 (n=1) | 0.7419 (n=1) |
| D_shared_prior | aggregate | 5 | 13.680 ± 1.230 | 9.499 ± 0.360 | 0.7856 ± 0.0379 |
| D_shared_prior | task | 5 | 15.868 ± 4.870 | 10.225 ± 1.766 | 0.6918 ± 0.1843 |
| E_shared_prior_gate | aggregate | 5 | 10.946 ± 0.936 | 8.088 ± 0.508 | 0.8628 ± 0.0233 |
| E_shared_prior_gate | task | 5 | 15.880 ± 4.375 | 9.971 ± 1.983 | 0.6955 ± 0.1567 |
| F_independent_prior_gate | aggregate | 5 | 11.439 ± 1.118 | 8.456 ± 0.540 | 0.8499 ± 0.0292 |
| F_independent_prior_gate | task | 5 | 14.037 ± 4.647 | 9.597 ± 2.278 | 0.7560 ± 0.1727 |
| Prior_with_training_mean_fallback | train_only | 1 | 17.330 (n=1) | 9.309 (n=1) | 0.6581 (n=1) |
| Tuned_C_shared | aggregate | 5 | 12.430 ± 1.435 | 9.322 ± 0.810 | 0.8223 ± 0.0411 |
| Tuned_C_shared | task | 5 | 10.833 ± 0.778 | 8.479 ± 1.015 | 0.8659 ± 0.0196 |
| Tuned_E_shared_prior_gate | aggregate | 5 | 11.979 ± 1.379 | 8.720 ± 0.672 | 0.8349 ± 0.0378 |
| Tuned_E_shared_prior_gate | task | 5 | 15.493 ± 4.261 | 10.090 ± 1.728 | 0.7102 ± 0.1563 |
| Tuned_MLP_settlement | aggregate | 5 | 18.022 ± 8.630 | 11.266 ± 3.670 | 0.5625 ± 0.3804 |
| Tuned_MLP_settlement | task | 5 | 18.022 ± 8.630 | 11.266 ± 3.670 | 0.5625 ± 0.3804 |
| dummy | validation | 1 | 29.694 (n=1) | 21.298 (n=1) | -0.0037 (n=1) |
| hist_gradient_boosting | validation | 1 | 15.153 (n=1) | 11.525 (n=1) | 0.7386 (n=1) |
| random_forest | validation | 1 | 13.880 (n=1) | 10.433 (n=1) | 0.7807 (n=1) |
| rbf_svr | validation | 1 | 24.231 (n=1) | 15.427 (n=1) | 0.3316 (n=1) |
| ridge | validation | 1 | 21.521 (n=1) | 14.557 (n=1) | 0.4728 (n=1) |

## Paired training-seed differences

Model differences are left model minus right model, paired only where split seed, task, selection strategy, and training seed match. Checkpoint contrasts are task-selected minus aggregate-selected results for the same model, task, split, and training seed. All values are descriptive means and sample SDs; no p-values or significance tests are used.

| Contrast | Split | Task | Selection | Metric | Pairs | Mean difference ± sample SD |
| --- | --- | --- | --- | --- | --- | --- |
| C_shared − A_independent | 42 | rock | aggregate | mae | 5 | -1.356 ± 3.150 |
| C_shared − A_independent | 42 | rock | aggregate | rmse | 5 | -1.788 ± 2.364 |
| C_shared − A_independent | 42 | rock | aggregate | r2 | 5 | 0.0406 ± 0.0544 |
| C_shared − A_independent | 42 | settlement | aggregate | mae | 5 | -0.247 ± 1.229 |
| C_shared − A_independent | 42 | settlement | aggregate | rmse | 5 | -0.372 ± 1.819 |
| C_shared − A_independent | 42 | settlement | aggregate | r2 | 5 | 0.0160 ± 0.0894 |
| C_shared − A_independent | 42 | slope | aggregate | balanced_accuracy | 5 | 0.0140 ± 0.0476 |
| C_shared − A_independent | 42 | slope | aggregate | roc_auc | 5 | 0.0477 ± 0.0735 |
| C_shared − A_independent | 137 | rock | aggregate | mae | 5 | -2.962 ± 2.140 |
| C_shared − A_independent | 137 | rock | aggregate | rmse | 5 | -4.220 ± 3.408 |
| C_shared − A_independent | 137 | rock | aggregate | r2 | 5 | 0.2110 ± 0.1733 |
| C_shared − A_independent | 137 | settlement | aggregate | mae | 5 | 0.810 ± 3.712 |
| C_shared − A_independent | 137 | settlement | aggregate | rmse | 5 | 2.735 ± 7.844 |
| C_shared − A_independent | 137 | settlement | aggregate | r2 | 5 | -0.1189 ± 0.3147 |
| C_shared − A_independent | 137 | slope | aggregate | balanced_accuracy | 5 | 0.0299 ± 0.0520 |
| C_shared − A_independent | 137 | slope | aggregate | roc_auc | 5 | 0.0126 ± 0.0523 |
| C_shared − A_independent | 271 | rock | aggregate | mae | 5 | -0.779 ± 2.181 |
| C_shared − A_independent | 271 | rock | aggregate | rmse | 5 | -0.662 ± 3.009 |
| C_shared − A_independent | 271 | rock | aggregate | r2 | 5 | 0.0283 ± 0.1251 |
| C_shared − A_independent | 271 | settlement | aggregate | mae | 5 | -0.006 ± 1.391 |
| C_shared − A_independent | 271 | settlement | aggregate | rmse | 5 | 0.363 ± 1.827 |
| C_shared − A_independent | 271 | settlement | aggregate | r2 | 5 | -0.0074 ± 0.0534 |
| C_shared − A_independent | 271 | slope | aggregate | balanced_accuracy | 5 | 0.0088 ± 0.0222 |
| C_shared − A_independent | 271 | slope | aggregate | roc_auc | 5 | 0.0254 ± 0.0402 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | aggregate | mae | 5 | 0.289 ± 1.494 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | aggregate | rmse | 5 | 0.176 ± 1.509 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | aggregate | r2 | 5 | -0.0048 ± 0.0363 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | task | mae | 5 | -1.126 ± 5.474 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | task | rmse | 5 | -2.120 ± 5.731 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | rock | task | r2 | 5 | 0.0456 ± 0.1237 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | aggregate | mae | 5 | 0.110 ± 0.327 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | aggregate | rmse | 5 | 0.123 ± 0.299 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | aggregate | r2 | 5 | -0.0053 ± 0.0126 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | task | mae | 5 | 0.403 ± 0.655 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | task | rmse | 5 | 0.286 ± 1.096 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | settlement | task | r2 | 5 | -0.0158 ± 0.0516 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | slope | aggregate | balanced_accuracy | 5 | 0.0248 ± 0.0487 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | slope | aggregate | roc_auc | 5 | 0.0424 ± 0.0605 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | slope | task | balanced_accuracy | 5 | 0.0314 ± 0.0533 |
| E_shared_prior_gate − F_independent_prior_gate | 42 | slope | task | roc_auc | 5 | 0.0517 ± 0.0623 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | aggregate | mae | 5 | -1.626 ± 2.992 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | aggregate | rmse | 5 | -1.896 ± 4.025 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | aggregate | r2 | 5 | 0.0923 ± 0.2071 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | task | mae | 5 | 1.066 ± 3.775 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | task | rmse | 5 | 1.797 ± 4.944 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | rock | task | r2 | 5 | -0.0863 ± 0.2393 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | aggregate | mae | 5 | 0.461 ± 0.885 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | aggregate | rmse | 5 | 0.674 ± 1.333 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | aggregate | r2 | 5 | -0.0127 ± 0.0269 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | task | mae | 5 | -3.025 ± 3.631 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | task | rmse | 5 | -5.447 ± 7.271 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | settlement | task | r2 | 5 | 0.1776 ± 0.2590 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | slope | aggregate | balanced_accuracy | 5 | 0.0130 ± 0.0343 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | slope | aggregate | roc_auc | 5 | 0.0195 ± 0.0575 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | slope | task | balanced_accuracy | 5 | 0.0002 ± 0.0393 |
| E_shared_prior_gate − F_independent_prior_gate | 137 | slope | task | roc_auc | 5 | 0.0212 ± 0.0508 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | aggregate | mae | 5 | -1.371 ± 4.177 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | aggregate | rmse | 5 | -1.787 ± 5.612 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | aggregate | r2 | 5 | 0.0718 ± 0.2271 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | task | mae | 5 | -3.132 ± 3.499 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | task | rmse | 5 | -4.704 ± 4.785 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | rock | task | r2 | 5 | 0.1905 ± 0.1957 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | aggregate | mae | 5 | -0.368 ± 0.786 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | aggregate | rmse | 5 | -0.493 ± 0.460 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | aggregate | r2 | 5 | 0.0129 ± 0.0119 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | task | mae | 5 | 0.374 ± 3.962 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | task | rmse | 5 | 1.843 ± 7.936 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | settlement | task | r2 | 5 | -0.0605 ± 0.2892 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | slope | aggregate | balanced_accuracy | 5 | 0.0228 ± 0.0886 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | slope | aggregate | roc_auc | 5 | 0.0541 ± 0.0672 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | slope | task | balanced_accuracy | 5 | 0.0201 ± 0.0911 |
| E_shared_prior_gate − F_independent_prior_gate | 271 | slope | task | roc_auc | 5 | 0.0502 ± 0.0675 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | aggregate | mae | 5 | 3.694 ± 1.988 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | aggregate | rmse | 5 | 6.235 ± 3.692 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | aggregate | r2 | 5 | -0.1406 ± 0.0742 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | task | mae | 5 | 1.137 ± 6.500 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | task | rmse | 5 | 0.094 ± 7.444 |
| E_shared_prior_gate − D_shared_prior | 42 | rock | task | r2 | 5 | -0.0054 ± 0.1678 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | aggregate | mae | 5 | -0.329 ± 0.349 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | aggregate | rmse | 5 | -0.560 ± 0.281 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | aggregate | r2 | 5 | 0.0251 ± 0.0131 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | task | mae | 5 | 0.496 ± 1.034 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | task | rmse | 5 | 0.767 ± 1.857 |
| E_shared_prior_gate − D_shared_prior | 42 | settlement | task | r2 | 5 | -0.0395 ± 0.0922 |
| E_shared_prior_gate − D_shared_prior | 42 | slope | aggregate | balanced_accuracy | 5 | 0.0083 ± 0.0313 |
| E_shared_prior_gate − D_shared_prior | 42 | slope | aggregate | roc_auc | 5 | -0.0801 ± 0.0458 |
| E_shared_prior_gate − D_shared_prior | 42 | slope | task | balanced_accuracy | 5 | 0.0176 ± 0.0395 |
| E_shared_prior_gate − D_shared_prior | 42 | slope | task | roc_auc | 5 | -0.0740 ± 0.0662 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | aggregate | mae | 5 | 1.835 ± 4.430 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | aggregate | rmse | 5 | 2.938 ± 6.078 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | aggregate | r2 | 5 | -0.1459 ± 0.3034 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | task | mae | 5 | 0.580 ± 1.606 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | task | rmse | 5 | 0.588 ± 2.493 |
| E_shared_prior_gate − D_shared_prior | 137 | rock | task | r2 | 5 | -0.0301 ± 0.1241 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | aggregate | mae | 5 | -2.879 ± 3.275 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | aggregate | rmse | 5 | -5.983 ± 6.939 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | aggregate | r2 | 5 | 0.1858 ± 0.2260 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | task | mae | 5 | -5.159 ± 3.740 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | task | rmse | 5 | -9.541 ± 7.307 |
| E_shared_prior_gate − D_shared_prior | 137 | settlement | task | r2 | 5 | 0.3314 ± 0.2637 |
| E_shared_prior_gate − D_shared_prior | 137 | slope | aggregate | balanced_accuracy | 5 | -0.0197 ± 0.0295 |
| E_shared_prior_gate − D_shared_prior | 137 | slope | aggregate | roc_auc | 5 | -0.0238 ± 0.0721 |
| E_shared_prior_gate − D_shared_prior | 137 | slope | task | balanced_accuracy | 5 | -0.0143 ± 0.0323 |
| E_shared_prior_gate − D_shared_prior | 137 | slope | task | roc_auc | 5 | -0.0492 ± 0.0268 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | aggregate | mae | 5 | -0.962 ± 0.572 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | aggregate | rmse | 5 | -1.080 ± 0.900 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | aggregate | r2 | 5 | 0.0441 ± 0.0372 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | task | mae | 5 | -1.420 ± 0.756 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | task | rmse | 5 | -2.303 ± 1.089 |
| E_shared_prior_gate − D_shared_prior | 271 | rock | task | r2 | 5 | 0.0886 ± 0.0404 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | aggregate | mae | 5 | -1.411 ± 0.544 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | aggregate | rmse | 5 | -2.734 ± 1.305 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | aggregate | r2 | 5 | 0.0772 ± 0.0376 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | task | mae | 5 | -0.255 ± 1.084 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | task | rmse | 5 | 0.012 ± 1.451 |
| E_shared_prior_gate − D_shared_prior | 271 | settlement | task | r2 | 5 | 0.0037 ± 0.0500 |
| E_shared_prior_gate − D_shared_prior | 271 | slope | aggregate | balanced_accuracy | 5 | -0.0093 ± 0.0295 |
| E_shared_prior_gate − D_shared_prior | 271 | slope | aggregate | roc_auc | 5 | -0.0290 ± 0.0196 |
| E_shared_prior_gate − D_shared_prior | 271 | slope | task | balanced_accuracy | 5 | -0.0128 ± 0.0290 |
| E_shared_prior_gate − D_shared_prior | 271 | slope | task | roc_auc | 5 | -0.0358 ± 0.0223 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | aggregate | mae | 5 | 1.383 ± 1.648 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | aggregate | rmse | 5 | 3.257 ± 2.514 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | aggregate | r2 | 5 | -0.0755 ± 0.0558 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | task | mae | 5 | 1.811 ± 3.071 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | task | rmse | 5 | 1.898 ± 3.354 |
| F_independent_prior_gate − B_independent_prior | 42 | rock | task | r2 | 5 | -0.0422 ± 0.0738 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | aggregate | mae | 5 | -0.342 ± 0.433 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | aggregate | rmse | 5 | -0.733 ± 0.465 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | aggregate | r2 | 5 | 0.0329 ± 0.0216 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | task | mae | 5 | 0.049 ± 0.807 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | task | rmse | 5 | -0.136 ± 0.881 |
| F_independent_prior_gate − B_independent_prior | 42 | settlement | task | r2 | 5 | 0.0045 ± 0.0430 |
| F_independent_prior_gate − B_independent_prior | 42 | slope | aggregate | balanced_accuracy | 5 | -0.0179 ± 0.0207 |
| F_independent_prior_gate − B_independent_prior | 42 | slope | aggregate | roc_auc | 5 | -0.1161 ± 0.0616 |
| F_independent_prior_gate − B_independent_prior | 42 | slope | task | balanced_accuracy | 5 | -0.0108 ± 0.0191 |
| F_independent_prior_gate − B_independent_prior | 42 | slope | task | roc_auc | 5 | -0.1055 ± 0.0690 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | aggregate | mae | 5 | 0.226 ± 1.311 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | aggregate | rmse | 5 | 0.068 ± 2.029 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | aggregate | r2 | 5 | -0.0051 ± 0.1069 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | task | mae | 5 | -1.190 ± 2.492 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | task | rmse | 5 | -1.767 ± 3.812 |
| F_independent_prior_gate − B_independent_prior | 137 | rock | task | r2 | 5 | 0.0822 ± 0.1893 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | aggregate | mae | 5 | -0.390 ± 0.701 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | aggregate | rmse | 5 | -1.539 ± 1.255 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | aggregate | r2 | 5 | 0.0311 ± 0.0261 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | task | mae | 5 | -1.554 ± 3.381 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | task | rmse | 5 | -3.994 ± 6.427 |
| F_independent_prior_gate − B_independent_prior | 137 | settlement | task | r2 | 5 | 0.1513 ± 0.2271 |
| F_independent_prior_gate − B_independent_prior | 137 | slope | aggregate | balanced_accuracy | 5 | -0.0266 ± 0.0599 |
| F_independent_prior_gate − B_independent_prior | 137 | slope | aggregate | roc_auc | 5 | -0.0478 ± 0.0383 |
| F_independent_prior_gate − B_independent_prior | 137 | slope | task | balanced_accuracy | 5 | 0.0086 ± 0.0484 |
| F_independent_prior_gate − B_independent_prior | 137 | slope | task | roc_auc | 5 | -0.0671 ± 0.0752 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | aggregate | mae | 5 | -0.687 ± 1.712 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | aggregate | rmse | 5 | -0.694 ± 2.112 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | aggregate | r2 | 5 | 0.0274 ± 0.0904 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | task | mae | 5 | 0.561 ± 2.749 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | task | rmse | 5 | 0.961 ± 3.610 |
| F_independent_prior_gate − B_independent_prior | 271 | rock | task | r2 | 5 | -0.0388 ± 0.1505 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | aggregate | mae | 5 | -0.985 ± 0.911 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | aggregate | rmse | 5 | -1.571 ± 1.571 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | aggregate | r2 | 5 | 0.0430 ± 0.0429 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | task | mae | 5 | -1.561 ± 2.177 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | task | rmse | 5 | -3.628 ± 4.472 |
| F_independent_prior_gate − B_independent_prior | 271 | settlement | task | r2 | 5 | 0.1379 ± 0.1735 |
| F_independent_prior_gate − B_independent_prior | 271 | slope | aggregate | balanced_accuracy | 5 | -0.0275 ± 0.0601 |
| F_independent_prior_gate − B_independent_prior | 271 | slope | aggregate | roc_auc | 5 | -0.0754 ± 0.0594 |
| F_independent_prior_gate − B_independent_prior | 271 | slope | task | balanced_accuracy | 5 | -0.0248 ± 0.0597 |
| F_independent_prior_gate − B_independent_prior | 271 | slope | task | roc_auc | 5 | -0.0764 ± 0.0576 |
| A_independent: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -7.024 ± 4.459 |
| A_independent: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -5.345 ± 3.487 |
| A_independent: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1174 ± 0.0777 |
| A_independent: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.426 ± 0.725 |
| A_independent: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.686 ± 0.995 |
| A_independent: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0340 ± 0.0496 |
| A_independent: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0078 ± 0.0208 |
| A_independent: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0392 ± 0.0448 |
| B_independent_prior: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -5.136 ± 5.510 |
| B_independent_prior: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -4.180 ± 5.360 |
| B_independent_prior: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0895 ± 0.1181 |
| B_independent_prior: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.028 ± 0.293 |
| B_independent_prior: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.043 ± 0.735 |
| B_independent_prior: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0015 ± 0.0331 |
| B_independent_prior: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | -0.0044 ± 0.0082 |
| B_independent_prior: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | -0.0064 ± 0.0190 |
| C_shared: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -6.068 ± 3.393 |
| C_shared: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.847 ± 3.234 |
| C_shared: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0830 ± 0.0706 |
| C_shared: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.060 ± 0.403 |
| C_shared: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.016 ± 0.648 |
| C_shared: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0030 ± 0.0353 |
| C_shared: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0108 ± 0.0066 |
| C_shared: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0078 ± 0.0063 |
| D_shared_prior: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -3.566 ± 4.480 |
| D_shared_prior: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -1.693 ± 5.241 |
| D_shared_prior: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0380 ± 0.1121 |
| D_shared_prior: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.169 ± 0.392 |
| D_shared_prior: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.610 ± 0.465 |
| D_shared_prior: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0272 ± 0.0207 |
| D_shared_prior: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0122 |
| D_shared_prior: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0074 ± 0.0075 |
| D_shared_weight_0.1: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -5.220 ± 3.909 |
| D_shared_weight_0.1: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.244 ± 3.096 |
| D_shared_weight_0.1: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0684 ± 0.0672 |
| D_shared_weight_0.1: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.114 ± 0.338 |
| D_shared_weight_0.1: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.230 ± 0.549 |
| D_shared_weight_0.1: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0125 ± 0.0286 |
| D_shared_weight_0.1: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0093 ± 0.0266 |
| D_shared_weight_0.1: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0254 ± 0.0446 |
| D_shared_weight_0.5: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -3.875 ± 2.875 |
| D_shared_weight_0.5: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.888 ± 4.858 |
| D_shared_weight_0.5: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0907 ± 0.1125 |
| D_shared_weight_0.5: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.230 ± 0.869 |
| D_shared_weight_0.5: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.250 ± 1.695 |
| D_shared_weight_0.5: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0095 ± 0.0838 |
| D_shared_weight_0.5: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | -0.0059 ± 0.0088 |
| D_shared_weight_0.5: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | -0.0026 ± 0.0171 |
| D_shared_weight_0.75: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -3.495 ± 1.707 |
| D_shared_weight_0.75: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -7.576 ± 3.081 |
| D_shared_weight_0.75: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1820 ± 0.0735 |
| D_shared_weight_0.75: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.259 ± 0.581 |
| D_shared_weight_0.75: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.220 ± 0.500 |
| D_shared_weight_0.75: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0140 ± 0.0319 |
| D_shared_weight_0.75: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | -0.0401 ± 0.0401 |
| D_shared_weight_0.75: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | -0.0028 ± 0.0259 |
| E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -6.123 ± 4.309 |
| E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -7.835 ± 5.005 |
| E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1733 ± 0.1109 |
| E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.657 ± 0.948 |
| E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.717 ± 1.547 |
| E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0374 ± 0.0787 |
| E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0093 ± 0.0145 |
| E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0135 ± 0.0310 |
| F_independent_prior_gate: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -4.708 ± 5.722 |
| F_independent_prior_gate: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -5.539 ± 5.991 |
| F_independent_prior_gate: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1229 ± 0.1309 |
| F_independent_prior_gate: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.363 ± 0.620 |
| F_independent_prior_gate: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.554 ± 0.936 |
| F_independent_prior_gate: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0268 ± 0.0459 |
| F_independent_prior_gate: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0027 ± 0.0060 |
| F_independent_prior_gate: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0042 ± 0.0095 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -5.990 ± 1.989 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -4.842 ± 2.151 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1066 ± 0.0459 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.007 ± 0.011 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.047 ± 0.072 |
| Pair_rock_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0024 ± 0.0035 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -2.789 ± 5.280 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.906 ± 7.974 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0821 ± 0.1759 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.014 ± 0.032 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.009 ± 0.020 |
| Pair_rock_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0004 ± 0.0008 |
| Pair_slope_rock_C_shared: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -5.250 ± 4.227 |
| Pair_slope_rock_C_shared: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.865 ± 3.377 |
| Pair_slope_rock_C_shared: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0831 ± 0.0715 |
| Pair_slope_rock_C_shared: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | -0.0086 ± 0.0124 |
| Pair_slope_rock_C_shared: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | -0.0112 ± 0.0217 |
| Pair_slope_rock_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -5.479 ± 3.299 |
| Pair_slope_rock_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -7.019 ± 4.421 |
| Pair_slope_rock_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.1536 ± 0.0966 |
| Pair_slope_rock_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| Pair_slope_rock_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | -0.0001 ± 0.0111 |
| Pair_slope_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.012 ± 0.671 |
| Pair_slope_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.418 ± 0.848 |
| Pair_slope_settlement_C_shared: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0222 ± 0.0451 |
| Pair_slope_settlement_C_shared: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0047 ± 0.0104 |
| Pair_slope_settlement_C_shared: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0020 ± 0.0024 |
| Pair_slope_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.080 ± 0.418 |
| Pair_slope_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.371 ± 0.540 |
| Pair_slope_settlement_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0152 ± 0.0228 |
| Pair_slope_settlement_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0174 ± 0.0259 |
| Pair_slope_settlement_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0161 ± 0.0142 |
| Tuned_C_shared: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -6.068 ± 3.393 |
| Tuned_C_shared: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -3.847 ± 3.234 |
| Tuned_C_shared: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0830 ± 0.0706 |
| Tuned_C_shared: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.060 ± 0.403 |
| Tuned_C_shared: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.016 ± 0.648 |
| Tuned_C_shared: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | -0.0030 ± 0.0353 |
| Tuned_C_shared: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0108 ± 0.0066 |
| Tuned_C_shared: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0078 ± 0.0063 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | mae | 5 | -7.253 ± 4.555 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | -9.377 ± 6.518 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.2036 ± 0.1446 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | -0.292 ± 0.626 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | -0.421 ± 0.513 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0170 ± 0.0202 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0015 ± 0.0120 |
| Tuned_E_shared_prior_gate: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0169 ± 0.0203 |
| Tuned_MLP_rock: task − aggregate | 42 | rock | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 42 | rock | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 42 | rock | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_settlement: task − aggregate | 42 | settlement | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 42 | settlement | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 42 | settlement | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 42 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 42 | slope | task − aggregate | roc_auc | 5 | 0.0000 ± 0.0000 |
| A_independent: task − aggregate | 137 | rock | task − aggregate | mae | 5 | 1.078 ± 4.369 |
| A_independent: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | 1.031 ± 5.585 |
| A_independent: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | -0.0627 ± 0.3046 |
| A_independent: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 1.548 ± 3.164 |
| A_independent: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 3.377 ± 8.718 |
| A_independent: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.1643 ± 0.3989 |
| A_independent: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | 0.0084 ± 0.0126 |
| A_independent: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | 0.0173 ± 0.0250 |
| B_independent_prior: task − aggregate | 137 | rock | task − aggregate | mae | 5 | -0.564 ± 0.852 |
| B_independent_prior: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | -1.335 ± 1.363 |
| B_independent_prior: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | 0.0676 ± 0.0692 |
| B_independent_prior: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 6.312 ± 3.444 |
| B_independent_prior: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 12.099 ± 6.692 |
| B_independent_prior: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.4271 ± 0.2396 |
| B_independent_prior: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0305 ± 0.0488 |
| B_independent_prior: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | -0.0063 ± 0.0216 |
| C_shared: task − aggregate | 137 | rock | task − aggregate | mae | 5 | 1.142 ± 1.987 |
| C_shared: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | 1.263 ± 2.295 |
| C_shared: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | -0.0630 ± 0.1128 |
| C_shared: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 4.069 ± 3.619 |
| C_shared: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 8.637 ± 9.395 |
| C_shared: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.3927 ± 0.4191 |
| C_shared: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0216 ± 0.0529 |
| C_shared: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | 0.0162 ± 0.0317 |
| D_shared_prior: task − aggregate | 137 | rock | task − aggregate | mae | 5 | 1.967 ± 3.234 |
| D_shared_prior: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | 2.873 ± 4.646 |
| D_shared_prior: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | -0.1395 ± 0.2272 |
| D_shared_prior: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 3.942 ± 3.386 |
| D_shared_prior: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 7.080 ± 6.132 |
| D_shared_prior: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.2622 ± 0.2142 |
| D_shared_prior: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0135 ± 0.0476 |
| D_shared_prior: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | 0.0015 ± 0.0384 |
| E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | mae | 5 | 0.712 ± 2.058 |
| E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | 0.523 ± 2.757 |
| E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | -0.0237 ± 0.1391 |
| E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 1.661 ± 3.035 |
| E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 3.522 ± 6.602 |
| E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.1166 ± 0.2316 |
| E_shared_prior_gate: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0081 ± 0.0578 |
| E_shared_prior_gate: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | -0.0238 ± 0.0414 |
| F_independent_prior_gate: task − aggregate | 137 | rock | task − aggregate | mae | 5 | -1.980 ± 2.707 |
| F_independent_prior_gate: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | -3.170 ± 4.241 |
| F_independent_prior_gate: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | 0.1549 ± 0.2078 |
| F_independent_prior_gate: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 5.148 ± 3.810 |
| F_independent_prior_gate: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 9.643 ± 7.936 |
| F_independent_prior_gate: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.3068 ± 0.2734 |
| F_independent_prior_gate: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | 0.0047 ± 0.0366 |
| F_independent_prior_gate: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | -0.0255 ± 0.0775 |
| Tuned_C_shared: task − aggregate | 137 | rock | task − aggregate | mae | 5 | -0.631 ± 1.243 |
| Tuned_C_shared: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | -1.110 ± 1.693 |
| Tuned_C_shared: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | 0.0553 ± 0.0825 |
| Tuned_C_shared: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | -0.101 ± 0.647 |
| Tuned_C_shared: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | -0.447 ± 0.970 |
| Tuned_C_shared: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | 0.0119 ± 0.0254 |
| Tuned_C_shared: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0049 ± 0.0135 |
| Tuned_C_shared: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | -0.0125 ± 0.0389 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | mae | 5 | -0.886 ± 1.702 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | -1.523 ± 2.402 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | 0.0737 ± 0.1160 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 1.696 ± 3.419 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 2.739 ± 6.026 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | -0.0974 ± 0.2162 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | -0.0032 ± 0.0093 |
| Tuned_E_shared_prior_gate: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | -0.0070 ± 0.0107 |
| Tuned_MLP_rock: task − aggregate | 137 | rock | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 137 | rock | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 137 | rock | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_settlement: task − aggregate | 137 | settlement | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 137 | settlement | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 137 | settlement | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 137 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 137 | slope | task − aggregate | roc_auc | 5 | 0.0000 ± 0.0000 |
| A_independent: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -1.714 ± 2.497 |
| A_independent: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -2.727 ± 3.662 |
| A_independent: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.1166 ± 0.1601 |
| A_independent: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 1.279 ± 3.849 |
| A_independent: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 2.948 ± 7.921 |
| A_independent: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.1456 ± 0.3707 |
| A_independent: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | 0.0167 ± 0.0176 |
| A_independent: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | 0.0057 ± 0.0234 |
| B_independent_prior: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -1.006 ± 2.726 |
| B_independent_prior: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -1.559 ± 4.016 |
| B_independent_prior: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.0588 ± 0.1695 |
| B_independent_prior: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 1.716 ± 2.420 |
| B_independent_prior: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 4.655 ± 5.408 |
| B_independent_prior: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.1887 ± 0.2047 |
| B_independent_prior: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | -0.0027 ± 0.0060 |
| B_independent_prior: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | 0.0005 ± 0.0015 |
| C_shared: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -2.340 ± 1.966 |
| C_shared: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -3.872 ± 3.158 |
| C_shared: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.1632 ± 0.1345 |
| C_shared: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 0.863 ± 3.038 |
| C_shared: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 2.101 ± 6.614 |
| C_shared: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.1115 ± 0.3014 |
| C_shared: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| C_shared: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | -0.0011 ± 0.0024 |
| D_shared_prior: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -1.061 ± 1.343 |
| D_shared_prior: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -1.598 ± 1.822 |
| D_shared_prior: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.0668 ± 0.0769 |
| D_shared_prior: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 0.726 ± 1.496 |
| D_shared_prior: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 2.188 ± 4.880 |
| D_shared_prior: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.0938 ± 0.1848 |
| D_shared_prior: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | 0.0007 ± 0.0017 |
| D_shared_prior: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | 0.0024 ± 0.0036 |
| E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -1.519 ± 1.848 |
| E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -2.821 ± 2.380 |
| E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.1113 ± 0.0946 |
| E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 1.883 ± 1.981 |
| E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 4.934 ± 4.749 |
| E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.1673 ± 0.1657 |
| E_shared_prior_gate: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | -0.0027 ± 0.0060 |
| E_shared_prior_gate: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | -0.0043 ± 0.0097 |
| F_independent_prior_gate: task − aggregate | 271 | rock | task − aggregate | mae | 5 | 0.241 ± 2.048 |
| F_independent_prior_gate: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | 0.096 ± 3.196 |
| F_independent_prior_gate: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | -0.0074 ± 0.1332 |
| F_independent_prior_gate: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 1.141 ± 1.766 |
| F_independent_prior_gate: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 2.598 ± 4.160 |
| F_independent_prior_gate: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.0939 ± 0.1610 |
| F_independent_prior_gate: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| F_independent_prior_gate: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | -0.0005 ± 0.0012 |
| Tuned_C_shared: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -1.900 ± 2.017 |
| Tuned_C_shared: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -3.030 ± 2.916 |
| Tuned_C_shared: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.1186 ± 0.1189 |
| Tuned_C_shared: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | -0.843 ± 1.416 |
| Tuned_C_shared: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | -1.597 ± 1.882 |
| Tuned_C_shared: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | 0.0436 ± 0.0524 |
| Tuned_C_shared: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | -0.0039 ± 0.0054 |
| Tuned_C_shared: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | 0.0075 ± 0.0169 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | mae | 5 | -2.551 ± 1.460 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | -4.354 ± 2.787 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.1673 ± 0.1059 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 1.370 ± 2.388 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 3.514 ± 5.462 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | -0.1247 ± 0.1890 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | -0.0027 ± 0.0060 |
| Tuned_E_shared_prior_gate: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | -0.0037 ± 0.0080 |
| Tuned_MLP_rock: task − aggregate | 271 | rock | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 271 | rock | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_rock: task − aggregate | 271 | rock | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_settlement: task − aggregate | 271 | settlement | task − aggregate | mae | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 271 | settlement | task − aggregate | rmse | 5 | 0.000 ± 0.000 |
| Tuned_MLP_settlement: task − aggregate | 271 | settlement | task − aggregate | r2 | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 271 | slope | task − aggregate | balanced_accuracy | 5 | 0.0000 ± 0.0000 |
| Tuned_MLP_slope: task − aggregate | 271 | slope | task − aggregate | roc_auc | 5 | 0.0000 ± 0.0000 |
