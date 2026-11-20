# Result — controlled paired GRI/GRIz twin paths v4

## Validation status

**Passed.** The independent validator confirms that all four outputs use the
same ordered 664-source paired test manifest and corresponding labels; all
probabilities are finite and bounded in `[0,1]`; saved metrics match
recomputation; and all expected models and histories exist.

**Artifacts:** `validation.json`, `summary.csv`, `twin_path_metrics.png`.

## Test metrics

| Pair | Accuracy | LAE F1 | LAE recall | ROC AUC | PR AUC |
| --- | ---: | ---: | ---: | ---: | ---: |
| A0 raw GRI | 0.8042 | 0.7962 | 0.7651 | 0.8804 | 0.8740 |
| A1 raw GRIz | 0.7952 | 0.7785 | 0.7199 | 0.8767 | 0.8771 |
| B0 Lupton GRI | 0.7696 | 0.7613 | 0.7349 | 0.8330 | 0.8183 |
| B1 Lupton GRI + z+ | 0.7500 | 0.7601 | 0.7922 | 0.8365 | 0.8458 |

## Paired changes after adding z+

| Comparison | Δ accuracy | Δ LAE F1 | Δ recall | Δ ROC AUC | Δ PR AUC |
| --- | ---: | ---: | ---: | ---: | ---: |
| A1 − A0, raw arrays | -0.0090 | -0.0177 | -0.0452 | -0.0037 | +0.0031 |
| B1 − B0, Lupton RGB | -0.0196 | -0.0012 | +0.0572 | +0.0034 | +0.0275 |

## Fact

- The paired contract keeps 664 test sources fixed in all four models; the
  validation file verifies ID and label equality for every run.
- In Path A, appending `z+` lowers accuracy, LAE F1 and LAE recall, while PR
  AUC changes only +0.0031.
- In Path B, appending `z+` raises LAE recall by 0.0572 and PR AUC by 0.0275,
  but lowers accuracy by 0.0196, driven by 32 additional false positives
  (97 vs 65); LAE F1 is effectively unchanged (-0.0012).
- The plotted comparison was visually inspected. Source and preprocessing
  contract: `docs/GRI_GRIZ_TWIN_PATHS.md`; execution values: `summary.csv`.

## Inference

This single controlled run provides no evidence of a clear, across-metric gain
from adding the local `z+` channel. The raw-array path deteriorates on the
selected primary classification measures. The Lupton path exhibits a
recall/false-positive trade-off that could be useful only if a future use case
predeclares recall as the primary objective and evaluates false-positive cost.

The result does **not** imply that `z+` lacks astrophysical information. It
only says that, under this cohort, preprocessing, architecture, threshold,
one seed and one split, it did not yield a robust classification improvement.
It is not calibrated photometry, a Ly-alpha measurement, or a thesis result.

## Decision and pause point

Retain the completed v4 as a documented neutral/negative controlled extension.
Keep the frozen GRI baseline and its established preprocessing as the current
reference. Do not adopt `z+` as a default fourth channel at this point.

If this line is resumed, choose deliberately between:

1. a predeclared repeated-seed robustness evaluation of **only** the paired
   A0/A1 raw-array comparison; or
2. a scientifically motivated new architecture/photometry question, documented
   as a separate extension rather than tuning this result.

No further experiment is required to preserve this pause point.
