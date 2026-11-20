# Result — Track B channel standardization v1

## Fact

The experiment used the frozen `controlled_32x32_split_v1` manifest (4,776
train / 1,194 validation / 664 test images) and retained the baseline CNN,
seed, callbacks, optimiser and metrics. The only declared change was train-only
per-channel RGB standardization; its statistics are in
`outputs/channel_statistics.json`.

| Metric | Frozen baseline | Channel standardization | Difference |
| --- | ---: | ---: | ---: |
| Accuracy | 0.7575 | 0.7560 | -0.0015 |
| LAE precision | 0.7436 | 0.7545 | +0.0109 |
| LAE recall | 0.7861 | 0.7590 | -0.0271 |
| LAE F1 | 0.7643 | 0.7568 | -0.0075 |
| ROC-AUC | 0.8221 | 0.8245 | +0.0023 |
| PR-AUC | 0.8123 | 0.8151 | +0.0028 |

Sources: `controlled_32x32_baseline_v1/outputs/test_metrics.json` and
`outputs/test_metrics.json`.

## Inference

On this fixed split and seed, channel standardization traded recall and F1 for
slightly higher precision and ranking AUCs. It is not an overall improvement
under the predeclared primary classification metrics (accuracy and LAE F1).
One run is insufficient to claim a general effect beyond this controlled
comparison.

## Decision

Do not replace the frozen baseline preprocessing (`x / 255`) with channel
standardization. Preserve this run as a negative/neutral controlled result.
The next extension must keep the baseline preprocessing and test one different
factor only.

## Reproducibility

- Contract: `CONTRACT.md`
- Script: `scripts/train_controlled_32x32_channel_standardization.py`
- Metrics: `outputs/test_metrics.json`
- Predictions: `outputs/test_predictions.csv`
- Model: `outputs/model.keras`
- Runtime note: native Windows TensorFlow used CPU; no GPU result is claimed.
