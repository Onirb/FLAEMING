# FLAEMING reproducibility report v2 — Track A closure

**Date:** 2026-08-25
**Scope:** consolidate the recovered historical evidence and freeze the
controlled 32x32 baseline. This report does not claim an exact replay of the
missing thesis classifier checkpoint.

## Fact

### Historical evidence

- The thesis representation is 32x32 GRI RGB: `g+` blue, `r+` green and `i+`
  red. It states that the 64x64 trial did not improve performance.
  **Thesis:** `docs/rag/thesis/chapter-02-data.md`, section 2.3, PDF p. 38
  (thesis p. 22).
- The preserved historical split has 6,634 valid RGB images: 2,389/597/331 per
  class in train/validation/test, respectively. It has no exact duplicate,
  repeated filename, or non-32x32 RGB image. **Source:**
  `scripts/audit_32x32_classification_split.py`, read-only audit rerun on
  2026-08-25.
- The historical 32x32 checkpoint `models/32x32MODEL.h5` is absent from the
  recovered snapshot and authorised archive audit. Its metrics cannot be
  replayed exactly.
- A documented reconstruction using the preserved split reports:

| Run | Test images | Accuracy | LAE precision | LAE recall | LAE F1 | ROC-AUC | PR-AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `thesis_32x32_reconstruction_v1` | 662 | 0.7251 | 0.7670 | 0.6465 | 0.7016 | 0.7616 | 0.7637 |

**Source:** `runs/thesis_32x32_reconstruction_v1/reserved/test_metrics.json`.

### Controlled extension baseline

- `controlled_32x32_split_v1` derives source-identifier manifests using a
  SHA-256 ordering and fixed seed `20260824`; it contains 2,388/597/332 per
  class in train/validation/test. **Source:**
  `runs/controlled_32x32_split_v1/split_contract.json`.
- `controlled_32x32_baseline_v1` uses the same thesis-format 32x32 GRI RGB
  representation and a predeclared CNN contract (32/64 5x5 blocks, L2 0.001,
  dropout 0.5, dense 128, Adam, early stopping). It reports:

| Run | Test images | Accuracy | LAE precision | LAE recall | LAE F1 | ROC-AUC | PR-AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `controlled_32x32_baseline_v1` | 664 | 0.7575 | 0.7436 | 0.7861 | 0.7643 | 0.8221 | 0.8123 |

**Source:** `runs/controlled_32x32_baseline_v1/outputs/test_metrics.json` and
`runs/controlled_32x32_baseline_v1/outputs/run_metadata.json`.

## Inference

The controlled baseline is the strongest currently reproducible comparison
point because its source-identifier split and training contract are explicit.
It is not evidence that it reproduces the thesis-era checkpoint, because its
manifest (664 test images), seed and training execution differ from the
preserved historical split (662 test images).

The documented reconstruction is retained as Track A evidence of what can be
rebuilt from the recovered split; it is not a benchmark to optimise against.

## Decision

Track A is closed **to the limit of currently available artefacts**:

1. preserve the missing-checkpoint and two-image test provenance gaps;
2. do not replace thesis results with either new run;
3. use `controlled_32x32_baseline_v1` as the frozen Track B reference;
4. compare each future Track B run only with this baseline and change exactly
   one declared factor at a time.

## Remaining evidence gaps

- original `32x32MODEL.h5` checkpoint;
- original thesis-era manifest corresponding to a 664-image evaluation;
- full historical redshift transform lineage;
- exact EW checkpoint/table lineage;
- direct NB392/NB501 photometry for calibrated narrow-band work.

## Next controlled extension decision

The first Track B extension should test **input normalization only**, keeping
the source-ID manifest, architecture, seed, optimiser, early stopping, epochs,
and evaluation protocol fixed. It is the least confounded next test because it
changes the numerical input scale without changing morphology, labels or
network capacity.

Before training, create an extension contract that declares the normalization
formula, expected benefit, no-change controls, output directory, and comparison
metrics. Do not start the run until that contract is accepted.
