# Controlled baseline saliency: SmoothGrad v1

## Fact

The historical `Codes/Saliency.ipynb` produces per-test-image saliency maps
with `tf_keras_vis.saliency.Saliency`, sets the final softmax activation to
linear, targets the image's true class, and later uses `smooth_samples=20` and
`smooth_noise=0.20`. It min-max normalizes each map before stacking maps by
class. Historical source: `Codes/Saliency.ipynb`, cells 35-36 and 99.

The thesis interprets its class stacks as an interpretability diagnostic, not
as a calibrated physical measurement. Thesis: `docs/rag/thesis/chapter-05-discussion.md`,
section 5.3, PDF pp. 93-98 (thesis pp. 77-82).

## Decision

Apply that procedure to the frozen `controlled_32x32_baseline_v1` model and
its deterministic test manifest only. Create class and correctness stacks and
show the five highest-confidence errors in each direction. This analysis makes
no training, preprocessing or data changes.

## Limits

The baseline model is a current controlled replay, not the missing historical
checkpoint. Saliency is model-dependent and descriptive; it cannot by itself
measure galaxy size, Ly-alpha escape, or causal physical structure.
