# Reproducibility status

Date: 2026-08-22

## Scope

This first pass concerns only a preserved **internal 64x64 RGB MASK2**
classification workflow. It is not the final thesis baseline. The thesis-defined
representation is 32x32 GRI RGB; its preserved train, validation and test
directories require their own audit. This pass does not retrain models,
regenerate images, alter catalogs, or write into the original research directory.

## Confirmed inputs

- Historical prediction table: `COMPARISON/TestPredictions64SAM.csv`.
- Test images: `data/RGB MASK2/Test`.
- Compatible available checkpoint: `Codes/best_model.h5`.
- Model format: Keras H5, sequential CNN, input `(64, 64, 3)`, two outputs.
- Historical preprocessing recovered from `Codes/CLASS.ipynb`: RGB, 64x64,
  values rescaled by `1/255`.

## First replay result

The first ten historical test records were replayed using `Codes/best_model.h5`.

| Measure | Result |
|---|---:|
| Type matches | 9 / 10 |
| Mean absolute probability difference | 0.1552 |
| Maximum absolute probability difference | 0.2865 |
| Exact historical artifact | No |

The checkpoint is compatible with the workflow but should not be described as the
exact model that produced the historical table.

## Missing artifact

`Codes/CLASS.ipynb` refers to `models/64x64 MASK_Hyperparams.h5` when generating
`TestPredictions64SAM.csv`. That model is absent from the available FLAEMING copy.

## Consequence

The current project can safely inspect and run exploratory inference with the
available checkpoint. Exact numerical reproduction of this internal experiment
requires recovering the missing `64x64 MASK_Hyperparams.h5` artifact, or
reconstructing it from a documented training run in a later, explicitly approved
experiment. It is not a prerequisite for reproducing the thesis-defined 32x32
classification workflow.

## Source snapshot status

The read-only directory configured as `research_root`
is a recovered working snapshot. Its copy was known to be incomplete, so the
absence of a model, dataset, or intermediate artifact must be treated as a
transfer gap until checked against the original sources. It is not evidence
that the artifact was absent from the defended thesis workflow.

The project therefore distinguishes:

- **available snapshot**: material currently present and safe to inspect;
- **authoritative source**: the original repository, backup, or research storage
  that can later be consulted to recover missing artifacts;
- **new work**: any future reconstruction, which must be labeled separately from
  the thesis-era results.
