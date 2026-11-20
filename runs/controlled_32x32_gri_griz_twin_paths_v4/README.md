# Paired GRI/GRIz twin paths — v4

## Purpose

This is a new controlled Track B extension, not a reproduction of the thesis
classifier. It tests whether appending Subaru/Suprime-Cam `z+` helps on a
paired local cohort, while keeping the test sources, labels, architecture,
seed, optimizer, callbacks and metrics fixed within each representation.

## Inputs and provenance

- Paired dataset: `runs/controlled_32x32_gri_griz_twin_dataset_v1/`.
- Cohort: 6,632 sources; 4,774 train, 1,194 validation and 664 test sources.
  The two unavailable `z+` cutouts are both training entries, one per class;
  validation and test coverage is unchanged.
- Historical raw-array order: `g+, i+, r+, z+`, explicitly reordered to
  `[g,r,i,z]` for the new tensor. Source: `Codes/RGBGeneration.ipynb`, cells
  40–41; `runs/historical_girz_array_audit_v4/summary.json`.
- Path A uses train-only signed robust-asinh raw arrays. Path B uses the
  existing Lupton RGB JPEG values plus the same normalized `z+` plane.
  Full contract: `docs/GRI_GRIZ_TWIN_PATHS.md`.

## Entry points

- Training: `scripts/train_gri_griz_twin_paths.py`.
- Independent result validation and plot: `scripts/validate_gri_griz_twin_paths.py`.

## Models

| Run | Input | Controlled comparison |
| --- | --- | --- |
| A0 | raw `[g,r,i]` | A1 − A0 |
| A1 | raw `[g,r,i,z]` | A1 − A0 |
| B0 | existing Lupton RGB | B1 − B0 |
| B1 | Lupton RGB + normalized `z+` | B1 − B0 |

Do not rank Path A against Path B: their representations differ. Neither
path measures calibrated Ly-alpha flux, equivalent width, or a causal
contribution from one filter.

## Outputs

Each model directory contains a Keras checkpoint, final model, training
history, test predictions and test metrics. Top-level artifacts are:

- `summary.csv` — metrics emitted by training;
- `validation.json` — paired-manifest and independent metric checks;
- `twin_path_metrics.png` — inspected comparison figure;
- `RESULT.md` — interpretation and pause-point decision.

## Validation result

`validation.json` records that all four models have exactly the 664 paired test
IDs and matching labels; all saved probabilities are finite and in `[0,1]`; all
saved metrics recompute exactly with the metric implementation used in the
controlled baseline; and every expected model/history artifact exists.

## Known limitations

- This is one seed and one paired split, so metric differences are descriptive
  rather than a stability or significance claim.
- The result cannot replace the frozen historical-context GRI baseline because
  the training cohort and representation differ.
- `z+` is an additional image channel only; no photometric calibration or
  physical Ly-alpha inference is implied.
- Earlier v1–v3 run directories are preserved as failed/interrupted execution
  attempts and must not be used as results. v4 is the completed run.
