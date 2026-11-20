# Track B extension contract — channel standardization v1

## Question

Does train-only per-channel standardization improve the frozen 32x32 GRI CNN
baseline without changing the images, labels, split, architecture, optimiser,
or evaluation protocol?

## Single declared change

Replace baseline `x / 255` input scaling with:

```text
x_normalized[channel] = (x / 255 - train_mean[channel]) / train_std[channel]
```

`train_mean` and `train_std` are computed from training images only. They are
stored with the run and are never estimated from validation or test data.

## Frozen controls

- Manifest: `controlled_32x32_split_v1`.
- Representation: RGB GRI, 32x32.
- Seed: 20260824.
- CNN, optimiser, callbacks, batch sizes, epochs maximum and metrics: identical
  to `controlled_32x32_baseline_v1`.
- Source snapshot: read-only.

## Expected interpretation

This is a numerical-preprocessing test, not a morphology, calibration or
physical-data change. Any observed difference is conditional on this split and
seed and must be compared with all frozen-baseline metrics.

## Acceptance and stop rules

- Save channel statistics, metrics, predictions, history and model under this
  run directory.
- Stop on missing images, non-finite statistics, a class-mapping difference or
  output-path collision.
- Do not make a scientific claim from a metric difference alone.
