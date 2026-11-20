# Luminosity scale recovery

Date: 2026-08-24

## Recovered training RobustScaler

The preserved output of `REG.ipynb` records the training partition statistics
used by the luminosity scaling step:

| Statistic | Value |
| --- | ---: |
| Training rows | 2,652 |
| Median | 42.859950 |
| Q1 | 42.736800 |
| Q3 | 43.037125 |
| IQR | 0.300325 |

For scikit-learn's default `RobustScaler`, the inverse is:

`LyaLum_recovered = scaled_prediction * 0.300325 + 42.859950`

## Validation against the preserved manifest

Applying this inverse to the verified full replay (3,316 rows) and comparing
with `PredictionDATAFRAME.csv` yields:

| Metric in stored LyaLum scale | Value |
| --- | ---: |
| MAE | 0.14623 |
| RMSE | 0.19621 |
| Mean residual | 0.00920 |

The recovered values remain in the historical `LyaLum` stored scale, which is
the logarithmic luminosity representation used in the project tables. The
export is a provenance-linked interpretation of the verified model replay, not
a new training result.
