# Result: controlled baseline SmoothGrad saliency v1

## Fact

The frozen controlled baseline model was evaluated on all 664 deterministic
test images. Saliency was computed with `tf-keras-vis` SmoothGrad,
`smooth_samples=20`, `smooth_noise=0.20`, and the true class as the score
target. Each map was min-max normalized before its class stack, matching the
historical notebook's practical stacking procedure.

The test prediction file contains 503 correct and 161 incorrect predictions,
consistent with the frozen baseline confusion matrix. Mean per-pixel saliency
in fixed radial regions was:

| True class | Inner r<8 | Middle 8<=r<12 | Outer r>=12 | Inner/outer |
|---|---:|---:|---:|---:|
| COSMOS / nLAE | 0.3668 | 0.1144 | 0.0404 | 9.07 |
| SC4K / LAE | 0.3400 | 0.0836 | 0.0255 | 13.35 |

Thus, both stacks peak near the image centre, while the SC4K stack falls more
steeply from inner to outer pixels under this normalized-map diagnostic.

Sources: `outputs/run_metadata.json`; `outputs/radial_mean_saliency.json`;
`outputs/per_image.csv`; `outputs/stacked_true_class.png`.

The historical notebook used the same SmoothGrad parameters and class-targeted
per-image maps. Historical source: `Codes/Saliency.ipynb`, cells 35-36 and 99.
The related thesis discussion reports central activation for LAEs and more
peripheral activation in nLAEs. Thesis: `docs/rag/thesis/chapter-05-discussion.md`,
section 5.3, PDF pp. 93-98 (thesis pp. 77-82).

## Inference

This controlled replay is qualitatively compatible with the thesis narrative:
the SC4K/LAE stack is more centrally concentrated relative to its own outer
activation than the COSMOS/nLAE stack. The highest-confidence mistakes also
often show compact central or nearby competing structures, illustrating that
central brightness alone is not sufficient for classification.

This is not a direct measurement of source size or Ly-alpha escape physics.
SmoothGrad depends on the current replay model, its RGB rendering, the chosen
score target and per-map normalization. Moreover, the current model is not the
missing thesis-era checkpoint.

## Decision

Retain this run as a reproducible interpretability baseline for the frozen
controlled CNN. It supports a future *comparative* saliency analysis only if
the exact target, smoothing, map normalization, stack grouping and model run
are held explicit. Do not promote its radial values into astrophysical size
measurements.

## Outputs

- `outputs/smoothgrad_true_class_maps.npz`: 664 normalized 32x32 maps.
- `outputs/per_image.csv`: paths, labels and frozen-model probabilities.
- `outputs/stacked_true_class.png`: true-class stacks.
- `outputs/stacked_correctness.png`: correct/error stacks.
- `outputs/top_confident_errors.png`: five highest-confidence errors in each
  direction, with true-class-targeted maps.
