# Border-background versus baseline SmoothGrad comparison v1

## Fact

The baseline and border-background models share the same 664-image test
manifest and CNN contract. The border run changes only its input transform:
per-channel median subtraction from the outer two-pixel border, clipping and
division by 255. Its SmoothGrad comparison uses the historical parameters
(`smooth_samples=20`, `smooth_noise=0.20`) and the true class target, exactly
as in the frozen baseline saliency reference.

## Decision

Compute class-targeted maps for the border-background model and compare their
class stacks and fixed radial summaries with the baseline map arrays. No model,
source image or historical artifact is changed.

## Limit

The comparison is about model attention under a controlled preprocessing
change. It cannot establish calibrated background removal or a physical change
in source morphology.
