# Regression scale provenance

Date: 2026-08-24

## Recovered behaviour

`Codes/REG.ipynb` explicitly applies `RobustScaler` to `LyaLum`. However, the
notebook contains separate `fit_transform` calls for `TrainDATAFRAME`,
`TestDATAFRAME` and `merged_df`. The scaler object is not serialised alongside
the saved checkpoint.

The stored outputs also preserve the training summary statistics: median
42.859950, Q1 42.736800 and Q3 43.037125. Those values recover the training
RobustScaler exactly enough to invert the verified luminosity replay. The
derived export retains the project’s stored logarithmic `LyaLum` scale.

For redshift, the final notebook block uses `y_col=['redshift']` from tables
whose values are physical (2.2--5.7), but the available H5/table replay has a
range of -0.0088 to 1.1586. The checkpoint is therefore treated as transformed
until its missing preprocessing step or original training provenance is found.

## Historical versus clean protocol

| Aspect | Historical artefact replay | Next controlled regression baseline |
| --- | --- | --- |
| Goal | Preserve existing output | Produce interpretable physical estimates |
| Redshift | Exact replay in unresolved transformed scale | Raw target with an explicit name and saved transform |
| Luminosity scaler | Recovered from notebook statistics | Fit on training set only and serialise |
| Test transform | Ambiguous historical variants | Transform using training scaler only |
| Predictions | Tables lack complete provenance | IDs, filenames, model and transform retained |
| Claim | Numerical replay in internal scale | New, versioned scientific experiment |

## Decision

The verified replay export remains valuable for provenance and future
comparison. Redshift must not be inverse-transformed by guessing a scaler.
Any new regression training will fit transformations only on its training
partition, save their parameters, and report errors both in transformed and
physical units where relevant.
