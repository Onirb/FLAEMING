# Result: border-background SmoothGrad comparison v1

## Fact

The comparison used the same 664 test images, true-class score target and
SmoothGrad settings as the frozen baseline saliency reference. The only change
is the already-trained border-background model and its corresponding input
transform. It produced 502 correct test predictions versus 503 for the
baseline; 61 image labels change between the two models.

| True class | Model | Inner r<8 | Middle 8<=r<12 | Outer r>=12 | Inner/outer |
|---|---|---:|---:|---:|---:|
| COSMOS / nLAE | baseline | 0.3668 | 0.1144 | 0.0404 | 9.07 |
| COSMOS / nLAE | border | 0.3785 | 0.1183 | 0.0425 | 8.90 |
| SC4K / LAE | baseline | 0.3400 | 0.0836 | 0.0255 | 13.35 |
| SC4K / LAE | border | 0.3356 | 0.1084 | 0.0339 | 9.89 |

Sources: `outputs/radial_comparison.json`; `outputs/per_image.csv`;
`runs/controlled_32x32_saliency_smoothgrad_v1/outputs/per_image.csv`.

The inspected comparison plot preserves a central peak for both classes, but
the border-background SC4K stack has visibly broader middle/outer activation.
The delta panel represents mean changes after the historical per-map min-max
normalization, not an absolute physical intensity difference.

## Inference

Border subtraction weakens the distinctive relative central concentration of
the SC4K stack (inner/outer 13.35 to 9.89) more than it changes the COSMOS
stack (9.07 to 8.90). This is consistent with the small mixed classification
trade-off already observed: the transformation changes what the CNN attends
to, rather than simply removing irrelevant background.

This does not show that background pixels are scientifically irrelevant or
that the baseline learns a spurious signal. Saliency is a model diagnostic;
the maps are individually normalized, and the RGB inputs are not calibrated
photometric images.

## Decision

Keep the frozen baseline preprocessing. The saliency comparison supplies an
independent interpretability reason not to adopt border subtraction: it reduces
the SC4K-versus-COSMOS central-concentration contrast while delivering no clear
classification improvement.

## Outputs

- `outputs/class_stack_comparison.png`
- `outputs/radial_comparison.json`
- `outputs/smoothgrad_true_class_maps.npz`
- `outputs/per_image.csv`
