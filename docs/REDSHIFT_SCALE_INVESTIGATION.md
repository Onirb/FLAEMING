# Redshift scale investigation

Date: 2026-08-24

## Direct evidence

The preserved `Codes/REG.ipynb` final `Redshift` section uses
`y_col=['redshift']`. The three current source tables (`TrainList.csv`,
`TestList.csv`, and `PredictionDATAFRAME.csv`) contain that column in the
physical range 2.2--5.7. The section records 1,989 training, 663 validation,
664 test and 3,316 prediction images, then saves a file named
`REG_32X32-redshiftScaled.h5`.

## Contradiction that prevents a physical claim

The preserved H5 checkpoint exactly replays
`PredictionRedshiftScaled.csv`, but those predictions range from -0.0088 to
1.1586. This is incompatible with a direct raw-redshift output. The notebook
also has a later plot against `merged_df['redshift_scaled']` using bins 0--1.

The defensible conclusion is that the available checkpoint/table pair uses a
**transformed redshift scale**, while the exact preprocessing step is absent
from the copied material or the H5 was overwritten by another run. Its values
must not be inverse-transformed or labelled physical until that step is
recovered.

An exhaustive source search found `StandardScaler` only in the KNN routine
used to build the non-LAE comparison sample (`Codes/functions.py`); it jointly
normalizes redshift and magnitude for neighbour search and is unrelated to the
regression target.

## Correction log

`verified_regression_replay_v2_raw_redshift` was created before its numerical
range was inspected. It is retained unchanged for audit but has an incorrect
column label. The next replay uses `redshift_transformed_*`.
