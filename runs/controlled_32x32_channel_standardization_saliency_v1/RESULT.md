# Result: channel-standardization SmoothGrad comparison v1

## Fact

With the same 664 images and historical SmoothGrad protocol, the
channel-standardized model produces these radial means:

| True class | Model | Inner r<8 | Middle 8<=r<12 | Outer r>=12 | Inner/outer |
|---|---|---:|---:|---:|---:|
| COSMOS / nLAE | baseline | 0.3668 | 0.1144 | 0.0404 | 9.07 |
| COSMOS / nLAE | standardized | 0.4169 | 0.1668 | 0.0367 | 11.35 |
| SC4K / LAE | baseline | 0.3400 | 0.0836 | 0.0255 | 13.35 |
| SC4K / LAE | standardized | 0.3799 | 0.1222 | 0.0285 | 13.34 |

The controlled classification run had accuracy 0.7560 and LAE F1 0.7568,
versus 0.7575 and 0.7643 for the baseline.

Sources: `outputs/radial_comparison.json`;
`runs/controlled_32x32_channel_standardization_v1/outputs/test_metrics.json`;
`runs/controlled_32x32_baseline_v1/outputs/test_metrics.json`.

## Inference

Standardization preserves the SC4K relative central concentration but also
raises the COSMOS inner/outer ratio. Thus it reduces the contrast between the
class-stack concentration summaries without an overall predictive improvement.
This is a model-attention diagnostic, not a physical morphological measure.

## Decision

Keep the frozen `x/255` baseline. Together with the border experiment, this
closes the currently planned input-preprocessing sensitivity block: neither
tested alternative provides a clear metric or interpretability advantage.

## Outputs

- `outputs/class_stack_comparison.png`
- `outputs/radial_comparison.json`
- `outputs/smoothgrad_true_class_maps.npz`
