# Result: controlled negative-composition robustness v1

## Fact

Seven local models completed under the declared non-historical contract. Each
uses the same fixed LAE source-ID split, with 332 fixed LAEs in test, and a
different disjoint group of 331 COSMOS/nLAE test sources. Within each run,
negative train/validation IDs do not overlap its negative test IDs.

| Metric | Mean | Sample SD | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Accuracy | 0.7798 | 0.0110 | 0.7677 | 0.7949 |
| LAE precision | 0.7841 | 0.0172 | 0.7656 | 0.8089 |
| LAE recall | 0.7741 | 0.0265 | 0.7470 | 0.8133 |
| LAE F1 | 0.7787 | 0.0124 | 0.7652 | 0.7988 |
| ROC AUC | 0.8473 | 0.0080 | 0.8341 | 0.8551 |
| PR AUC | 0.8480 | 0.0147 | 0.8240 | 0.8659 |

The run-to-run figure was inspected. Accuracy and F1 remain in a narrow band
across the seven negative compositions; run 5 is the highest F1 but is not
selected as a preferred model.

Sources: `CONTRACT.json`; `summary.csv`; `aggregate_metrics.json`;
`metrics_by_run.png`.

## Inference

Under this controlled design, changing the held-out nLAE composition does not
produce a collapse or a large dispersion in aggregate classification metrics.
The fixed-LAE recall varies more than accuracy/F1, so individual LAE outcomes
remain sensitive to which negatives define the training distribution.

This is evidence of *controlled robustness to negative-class composition*, not
an exact confirmation of the seven historical thesis models. The historical
training image trees and its exact selection mechanism remain incomplete.
Metrics cannot be numerically compared as a claim of improvement over either
the thesis or the frozen baseline because their negative test sets differ.

## Decision

Retain the frozen baseline as the single Track B reference and retain these
seven runs as a robustness envelope. Use their mean and dispersion when
describing sensitivity to nLAE composition; do not cherry-pick run 5 or any
other individual realization.

## Outputs

- `CONTRACT.md` and `CONTRACT.json`
- `summary.csv` and `aggregate_metrics.json`
- `metrics_by_run.png`
- `run_01` through `run_07`: manifest, metrics, predictions and training
  histories.
