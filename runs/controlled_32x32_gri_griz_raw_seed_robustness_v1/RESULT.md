# Raw-array GRI versus GRIz: paired seed robustness

## Question

Does appending the local z+ array provide a repeatable improvement over the
controlled raw GRI input when initialization changes but the 664-source test
split and training contract remain fixed?

## Fact

Seven paired seeds (`20260902` through `20260908`) were evaluated. The
aggregate values below are means with sample standard deviations in
parentheses.

| Metric | A0 raw GRI | A1 raw GRIz | Mean A1 - A0 |
|---|---:|---:|---:|
| Accuracy | 0.8057 (0.0033) | 0.8031 (0.0063) | -0.0026 |
| LAE precision | 0.7988 (0.0120) | 0.8061 (0.0100) | +0.0073 |
| LAE recall | 0.8180 (0.0201) | 0.7986 (0.0127) | -0.0194 |
| LAE F1 | 0.8080 (0.0050) | 0.8022 (0.0066) | -0.0058 |
| ROC AUC | 0.8806 (0.0027) | 0.8782 (0.0028) | -0.0024 |
| PR AUC | 0.8762 (0.0044) | 0.8749 (0.0049) | -0.0013 |

The predeclared primary metric is LAE F1. Its paired delta is negative in six
seeds and positive in one. The GRIz precision delta is positive in six seeds,
while its recall delta is negative in five and positive in two.

Inputs and machine-readable evidence are retained locally in `CONTRACT.json`,
`aggregate_metrics.json`, `per_seed_metrics.csv` and
`paired_seed_deltas.csv`. The public figure is `robustness_metrics.png`.

## Inference

Under this fixed split, architecture and preprocessing contract, adding z+
produces a small precision/recall trade-off rather than a consistent overall
improvement. Initialization variability does not reverse the primary F1
conclusion often enough to justify adopting A1.

This is not a formal significance test. It does not establish that z+ lacks
astrophysical information, nor does it evaluate calibrated z+ photometry,
alternative fusion strategies, architectures or independent data splits.

## Decision

Retain A0 raw GRI as the controlled reference. Preserve A1 raw GRIz as a
neutral/negative extension and do not select the strongest seed. Further z+
work requires a separately stated scientific or representation hypothesis.

## Validation

- Seven paired seeds are present in the local aggregate.
- All reported means, sample standard deviations and direction counts are
  copied from the versioned aggregate output.
- `robustness_metrics.png` was visually inspected before publication.
- No claim of calibrated Lyman-alpha photometry or physical causality is made.
