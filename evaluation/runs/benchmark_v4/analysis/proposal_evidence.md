# Evidence for the Unified House proposal

The completed experiments support a proposal about when parameter sharing and analytical guidance help heterogeneous geotechnical prediction. They do not establish that the complete Unified House model is consistently the strongest algorithm.

All model choices use training/validation data. Test results are exploratory because the underlying data were inspected previously. Reported neural SDs describe initialization variability, not uncertainty across independent projects.

## Predictive performance across partitions

Independent models use task-specific checkpoints; shared models use one aggregate checkpoint. Classical controls are single selected fits. The full report also contains the controlled aggregate-versus-task comparisons.

### Slope: balanced accuracy (higher is better)

| Model | Split 42 | Split 137 | Split 271 |
| --- | --- | --- | --- |
| Logistic regression | 0.675 | 0.648 | 0.725 |
| RBF support-vector model | 0.563 | 0.555 | 0.609 |
| Random forest | 0.671 | 0.692 | 0.688 |
| Histogram gradient boosting | 0.574 | 0.682 | 0.693 |
| Tuned single-task MLP | 0.636 ± 0.038 | 0.682 ± 0.014 | 0.700 ± 0.061 |
| C shared | 0.652 ± 0.062 | 0.706 ± 0.036 | 0.667 ± 0.027 |
| E shared with prior gate | 0.661 ± 0.056 | 0.709 ± 0.033 | 0.682 ± 0.054 |
| F independent with prior gate | 0.639 ± 0.029 | 0.701 ± 0.039 | 0.660 ± 0.041 |
| Tuned C shared | 0.652 ± 0.062 | 0.693 ± 0.006 | 0.678 ± 0.018 |
| Tuned E shared with prior gate | 0.653 ± 0.054 | 0.698 ± 0.048 | 0.679 ± 0.026 |

### Rock: RMSE in MPa (lower is better)

| Model | Split 42 | Split 137 | Split 271 |
| --- | --- | --- | --- |
| Ridge regression | 52.588 | 36.575 | 37.110 |
| RBF support-vector model | 68.922 | 42.204 | 41.148 |
| Random forest | 63.067 | 51.096 | 37.665 |
| Histogram gradient boosting | 55.843 | 46.455 | 41.300 |
| Tuned single-task MLP | 54.968 ± 0.448 | 45.992 ± 0.336 | 42.300 ± 4.122 |
| C shared | 59.176 ± 2.696 | 43.109 ± 2.888 | 45.420 ± 3.588 |
| E shared with prior gate | 63.223 ± 2.266 | 45.476 ± 3.976 | 42.327 ± 3.249 |
| F independent with prior gate | 57.508 ± 6.068 | 44.202 ± 4.162 | 44.209 ± 4.029 |
| Tuned C shared | 59.176 ± 2.696 | 45.477 ± 1.683 | 43.823 ± 2.101 |
| Tuned E shared with prior gate | 61.860 ± 2.975 | 45.310 ± 0.808 | 43.348 ± 0.326 |

### Settlement: RMSE in mm (lower is better)

| Model | Split 42 | Split 137 | Split 271 |
| --- | --- | --- | --- |
| Ridge regression | 16.180 | 26.579 | 21.521 |
| RBF support-vector model | 11.520 | 30.641 | 24.231 |
| Random forest | 12.313 | 17.064 | 13.880 |
| Histogram gradient boosting | 8.714 | 18.044 | 15.153 |
| Tuned single-task MLP | 11.362 ± 1.460 | 13.941 ± 0.946 | 18.022 ± 8.630 |
| C shared | 10.819 ± 1.753 | 18.740 ± 7.159 | 12.728 ± 1.506 |
| E shared with prior gate | 9.124 ± 0.389 | 11.731 ± 0.803 | 10.946 ± 0.936 |
| F independent with prior gate | 9.555 ± 1.212 | 20.699 ± 7.296 | 14.037 ± 4.647 |
| Tuned C shared | 10.819 ± 1.753 | 14.893 ± 1.140 | 12.430 ± 1.435 |
| Tuned E shared with prior gate | 8.839 ± 0.418 | 11.652 ± 1.388 | 11.979 ± 1.379 |
| Calibrated analytical prior | 13.965 | 21.223 | 15.057 |

## Isolating sharing and checkpoint choice

The following mean differences pair identical training seeds and compare aggregate checkpoints on the same split. Lower RMSE differences favor the model on the left; higher balanced-accuracy differences favor the model on the left. These descriptive differences are not significance tests.

| Split | Task | Contrast | Mean difference ± SD |
| --- | --- | --- | --- |
| 42 | slope | C − A | 0.014 ± 0.048 |
| 42 | slope | E − F | 0.025 ± 0.049 |
| 42 | rock | C − A | -1.788 ± 2.364 |
| 42 | rock | E − F | 0.176 ± 1.509 |
| 42 | settlement | C − A | -0.372 ± 1.819 |
| 42 | settlement | E − F | 0.123 ± 0.299 |
| 137 | slope | C − A | 0.030 ± 0.052 |
| 137 | slope | E − F | 0.013 ± 0.034 |
| 137 | rock | C − A | -4.220 ± 3.408 |
| 137 | rock | E − F | -1.896 ± 4.025 |
| 137 | settlement | C − A | 2.735 ± 7.844 |
| 137 | settlement | E − F | 0.674 ± 1.333 |
| 271 | slope | C − A | 0.009 ± 0.022 |
| 271 | slope | E − F | 0.023 ± 0.089 |
| 271 | rock | C − A | -0.662 ± 3.009 |
| 271 | rock | E − F | -1.787 ± 5.612 |
| 271 | settlement | C − A | 0.363 ± 1.827 |
| 271 | settlement | E − F | -0.493 ± 0.460 |

## Task-pair experiments

Split 42; shared aggregate checkpoints throughout. Metrics are slope balanced accuracy, rock RMSE (MPa), and settlement RMSE (mm). Missing cells mean that the task is absent from that pair.

| Model | Slope | Rock | Settlement |
| --- | --- | --- | --- |
| Pair_rock_settlement_C_shared | — | 59.806 ± 2.640 | 10.954 ± 1.206 |
| Pair_rock_settlement_E_shared_prior_gate | — | 60.343 ± 2.738 | 8.950 ± 0.361 |
| Pair_slope_rock_C_shared | 0.711 ± 0.070 | 58.283 ± 2.450 | — |
| Pair_slope_rock_E_shared_prior_gate | 0.714 ± 0.061 | 62.256 ± 2.473 | — |
| Pair_slope_settlement_C_shared | 0.653 ± 0.055 | — | 10.630 ± 0.654 |
| Pair_slope_settlement_E_shared_prior_gate | 0.636 ± 0.083 | — | 8.978 ± 0.400 |

## Fixed prior-weight sensitivity

Split 42; predeclared weights, not selected by test performance.

| Prior weight | Slope balanced accuracy | Rock RMSE (MPa) | Settlement RMSE (mm) |
| --- | --- | --- | --- |
| 0.10 | 0.643 ± 0.023 | 58.534 ± 1.531 | 9.846 ± 1.557 |
| 0.25 | 0.652 ± 0.040 | 56.987 ± 5.176 | 9.684 ± 0.472 |
| 0.50 | 0.652 ± 0.036 | 60.645 ± 5.229 | 10.625 ± 1.455 |
| 0.75 | 0.695 ± 0.033 | 66.394 ± 2.166 | 13.763 ± 0.183 |

## Settlement calibration

The affine formula below is fitted on valid training priors only. A close match to a complex model would limit the evidence that sharing is responsible for the settlement gain. It does not prove how the targets were generated.

| Split | Prior multiplier | Intercept (mm) | Test RMSE (mm) |
| --- | --- | --- | --- |
| 42 | 0.5988 | 5.7109 | 13.965 |
| 137 | 0.6880 | 5.4161 | 21.223 |
| 271 | 0.6647 | 5.7497 | 15.057 |

## Completion and remaining limitations

Completed 210 final neural fits, 180 neural tuning fits and 294 classical candidate fits. The complete run took 2.62 minutes on the local CPU. All 1077 saved prediction records passed independent metric recomputation.

The proposal can now describe a concrete benchmark and documented preliminary results. The main remaining research needs are:

- Trace the settlement records to their original source or acquire a documented measured dataset.
- Verify what the two slope grouping codes mean; repeated training partitions do not provide new independent slope test groups.
- Validate on independent projects before making engineering-generalization claims.
- Frame the contribution around identifying useful and harmful sharing, improving prior fusion and testing physical consistency. Broad algorithmic superiority is not established.

`subgroups.csv` provides source, missingness, prior-valid and extrapolation results. `directional_diagnostics.csv` provides case counts and violation rates for every evaluated model. `report.md` contains all checkpoint-specific metrics and paired comparisons.
