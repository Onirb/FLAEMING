# Verified regression replay v1

Date: 2026-08-24

## Scope

Full local inference replay over the 3,316 entries in
`PredictionDATAFRAME.csv`. It uses only the two checkpoint/table pairs already
verified in smaller samples and writes a new ID-linked export under `runs/`.

| Target | Model | Maximum absolute difference | Status |
| --- | --- | ---: | --- |
| Redshift (transformed; exact transform pending) | `REG_32X32-redshiftScaled.h5` | 3.58e-7 | Exact to floating-point tolerance |
| Lyman-alpha luminosity (RobustScaler) | `REG_32X32-LymanLumRobustScaled.h5` | 1.07e-6 | Exact to floating-point tolerance |

Both pairs matched their full saved tables within `1e-5` for every row.

## New provenance-linked export

`runs/verified_regression_replay_v1/verified_predictions.csv` contains, for
each known SC4K/COSMOS LAE:

- COSMOS and SC4K identifiers;
- source filename;
- regenerated prediction and preserved table value for each verified target;
- absolute difference for each pair.

This solves a limitation of the historical prediction CSVs by retaining row
identity and model provenance together.

## Important limitation

The preserved H5/table pair is an exact replay, but its redshift scale remains
unresolved: the checkpoint outputs -0.0088 to 1.1586 while the copied tables
hold physical redshift 2.2--5.7. For luminosity, the training RobustScaler
statistics were recovered from
notebook outputs and a separate derived export restores the project’s stored
logarithmic `LyaLum` values.

EW remains excluded because no available EW checkpoint reproduces the saved
EW table exactly.
