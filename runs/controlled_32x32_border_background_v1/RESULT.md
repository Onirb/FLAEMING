# Result: controlled border-median subtraction v1

## Fact

The experiment completed with the frozen source-ID manifest (4,776 training,
1,194 validation and 664 test images), the original 32x32 CNN, the same seed
(`20260824`), optimizer, callbacks and maximum 40 epochs. Early stopping
restored the best validation-loss weights after 11 epochs.

Only the image preprocessing changed. For each RGB channel, the median of the
outer two-pixel border was subtracted from raw RGB values, negatives were
clipped to zero, and the result was divided by 255. The border audit had
already found a median potential clipping fraction around 0.41, so clipping is
a material and expected part of this transformation.

| Metric (test, n=664) | Frozen baseline | Border subtraction | Difference |
|---|---:|---:|---:|
| Accuracy | 0.7575 | 0.7560 | -0.0015 |
| LAE precision | 0.7436 | 0.7322 | -0.0113 |
| LAE recall | 0.7861 | 0.8072 | +0.0211 |
| LAE F1 | 0.7643 | 0.7679 | +0.0036 |
| ROC AUC | 0.8221 | 0.8178 | -0.0044 |
| PR AUC | 0.8123 | 0.8211 | +0.0087 |
| True positive / false negative | 261 / 71 | 268 / 64 | +7 / -7 |
| False positive / true negative | 90 / 242 | 98 / 234 | +8 / -8 |

Sources: `controlled_32x32_baseline_v1/outputs/test_metrics.json`;
`outputs/test_metrics.json`; `outputs/training_history.json`.

`border_subtraction_examples.png` was inspected. It shows visibly darker
backgrounds while preserving much of the central RGB structure in these
examples, but it also confirms that low-valued regions are clipped. Visual
inspection is diagnostic only and is not a photometric validation.

## Inference

At the fixed 0.5 argmax decision rule, the transformation trades eight extra
false positives for seven recovered SC4K/LAE images. This produces a small
increase in F1 and recall but one fewer correct classification overall and a
lower ROC AUC. With one split and one deterministic seed, these small and
opposing changes do not establish a robust improvement.

Because the input is display-stretched RGB rather than calibrated science
images, border medians may include source wings, neighbours, rendering
black-level choices and sky/noise. The experiment therefore cannot be read as
evidence for a physical sky-background correction.

## Decision

Do **not** replace the frozen `x/255` baseline preprocessing. Preserve this as
a controlled sensitivity result. A later adoption decision would require a
predeclared repeated-split or repeated-seed evaluation and, for a scientific
background claim, calibrated per-band image products with documented masking
and uncertainty treatment.

## Provenance and limits

- Entry point: `scripts/train_controlled_32x32_border_background_v1.py`
- Contract: `CONTRACT.md`
- Input manifest: `runs/controlled_32x32_split_v1/image_manifest.csv`
- No raw/source image was modified.
- The thesis cites black-level/background work as future work, not as a
  validated historical preprocessing step. Thesis:
  `docs/rag/thesis/chapter-06-conclusion.md`, future-work section, PDF p. 100
  (thesis p. 84).
