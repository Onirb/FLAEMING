# Controlled GRI channel ablation v1

## Inputs and code

- Frozen source-ID manifest: `runs/controlled_32x32_split_v1/`
- Reference model result: `runs/controlled_32x32_baseline_v1/outputs/`
- Entry point: `scripts/train_controlled_32x32_channel_ablation.py`
- Environment: local project `.venv`, TensorFlow recorded per run in
  `mask_*/outputs/run_metadata.json`

## Intervention

Each run preserves the 32x32 source IDs, labels, split, CNN architecture,
optimizer, callbacks and seed. After the reference `x/255` scaling, exactly
one RGB channel is set to zero with no re-normalisation:

- `mask_g`: blue / Subaru g+;
- `mask_r`: green / Subaru r+;
- `mask_i`: red / Subaru i+.

## Outputs

- `summary.csv`: test metrics for the three runs;
- `metrics_by_ablation.png`: inspected metric comparison;
- `mask_*/outputs/`: model, training history, metrics, predictions and
  source-level deltas relative to the frozen baseline;
- `RESULT.md`: result, limitations and decision.

## Scope limitation

This is an attribution/sensitivity test on the rendered GRI representation.
It does not measure Lyman-alpha line flux or transmission, and does not by
itself establish a causal physical role for a filter.
