# Controlled Track B: border-median subtraction v1

## Fact

The frozen baseline uses the deterministic `controlled_32x32_split_v1`
manifest, 32x32 RGB images, the fixed CNN and seed `20260824`, and scales the
raw image values by `1/255`. Its test set has 664 images.

The separate diagnostic audit found a median potential zero-clipping fraction
of approximately 0.41 after a border subtraction. Its border statistic is a
pixel-domain diagnostic only; it does not identify physical sky background.
Sources: `runs/controlled_32x32_baseline_v1/outputs/run_metadata.json`;
`runs/controlled_32x32_background_audit_v1/background_summary_by_split_and_class.csv`.

The thesis lists improved background calibration, including black-level
subtraction, only as future work. Thesis: `docs/rag/thesis/chapter-06-conclusion.md`,
future-work section, PDF p. 100 (thesis p. 84).

## Inference

Subtracting the border median is a substantial image transformation and may
alter both source contrast and nonlinear clipping. It is therefore tested as
a controlled robustness experiment, not interpreted as calibrated sky
subtraction.

## Decision

For every 32x32 RGB image `I`, compute a per-channel background proxy from
the outer two-pixel border and apply exactly:

`b_c = median(I[p, c] for p in border_width_2)`

`I'_c = clip(I_c - b_c, 0, 255) / 255`

The manifest, split, model, optimizer, seed, batch size, maximum epochs and
callbacks are otherwise identical to `controlled_32x32_baseline_v1`.

## Inputs and outputs

- Entry point: `scripts/train_controlled_32x32_border_background_v1.py`
- Input manifest: `runs/controlled_32x32_split_v1/image_manifest.csv`
- Outputs: `outputs/test_metrics.json`, `outputs/training_history.json`,
  predictions, model and run metadata.

## Limitation

This test neither estimates nor subtracts a calibrated astronomical sky level.
No adoption into the reproduction baseline follows from the run alone.
