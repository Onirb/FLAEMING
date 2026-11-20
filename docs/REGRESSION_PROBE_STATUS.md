# Regression artifact probe

## Current result

The first `PredictionDATAFRAME.csv` source resolves to an existing RGB image.
This manifest contains 3,316 known SC4K/COSMOS cross-matched LAEs, not the
large unlabeled COSMOS prediction population. Three
available 32x32 single-target models load successfully in the current local
TensorFlow environment.

For its first image, two verified pairs reproduce their saved value to floating
point precision: `REG_32X32-redshiftScaled.h5` with
`PredictionRedshiftScaled.csv`, and `REG_32X32-LymanLumRobustScaled.h5` with
`PredictionLymanLumRobustScaled.csv`. The `EWlog` model does not reproduce the
first value in `PredictionEWlog.csv`, so that pair remains unverified.

A ten-image comparison also passed for both verified pairs. The maximum
absolute difference was `2.38e-7` for transformed redshift and `1.71e-7` for
RobustScaler luminosity, both within `1e-5`. This is an exact inference replay
to normal floating-point precision for those two historical chains.

## EW follow-up

The EW H5 checkpoint differs from its saved table by a mean absolute value of
0.063 over ten images. The later EW Keras checkpoint is closer (0.011) but
still not an exact replay. A nearest-value check across the full table found
only one exact value among those ten predictions, so the discrepancy cannot be
explained as a simple ordering issue.

## Consequence

The regression path is technically runnable. Redshift and luminosity already
passed the multi-row check. The next requirement is a provenance join for EW:
identify the exact checkpoint and source manifest that generated the table, or
recover an export that includes IDs.
Future exported prediction tables should always retain `ID`, `FILENAME`, model
artifact and prediction value.

## Safe command

```powershell
.\.venv\Scripts\python.exe scripts\probe_regression_artifacts.py
.\.venv\Scripts\python.exe scripts\compare_regression_predictions.py --limit 10
.\.venv\Scripts\python.exe scripts\probe_ew_candidates.py --limit 10
```

The command performs inference on one local image and prints a report. It does
not train, copy, alter or create files in the research snapshot.
