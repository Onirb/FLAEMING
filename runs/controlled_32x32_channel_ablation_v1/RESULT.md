# Result — controlled GRI channel ablation v1

## Fact

The three controlled runs completed with the frozen 664-image test manifest.
Only one rendered RGB channel was zeroed after `x/255`; all source IDs,
labels, split, architecture, optimiser, callbacks and seed were retained.

| Input | Accuracy | LAE F1 | LAE recall | ROC-AUC | PR-AUC |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frozen GRI baseline | 0.7575 | 0.7643 | 0.7861 | 0.8221 | 0.8123 |
| g+ masked (blue) | 0.6310 | 0.6305 | 0.6295 | 0.6816 | 0.6704 |
| r+ masked (green) | 0.7214 | 0.7105 | 0.6837 | 0.7740 | 0.7911 |
| i+ masked (red) | 0.7154 | 0.7216 | 0.7380 | 0.7872 | 0.7845 |

Removing g+ changes the 0.5-threshold class decision for 202/664 test sources
and produces a mean absolute LAE-probability change of 0.2644. The equivalent
counts/changes are 68/664 and 0.1054 for r+, and 70/664 and 0.1069 for i+.

The figure `metrics_by_ablation.png` was visually inspected. Metrics,
per-source deltas and training histories are retained in the corresponding
`mask_*/outputs/` directories.

**Sources:** `CONTRACT.json`; `summary.csv`; frozen reference
`runs/controlled_32x32_baseline_v1/outputs/test_metrics.json`; per-run
`prediction_delta_vs_baseline.csv`.

## Inference

The learned classifier is much more sensitive to removing the rendered g+
(blue) information than to removing either r+ or i+. All three bands carry
useful information under this representation: no single masked model exceeds
the frozen GRI reference.

This does **not** show that g+ alone measures Ly-alpha, nor that the model has
isolated a physical line signal. The channels are Lupton-rendered composites,
Ly-alpha moves through broadbands with redshift, and morphology, colour and
rendering remain entangled. The result is therefore model sensitivity evidence
for the current broadband representation only.

**Context:** the thesis selected GRI because of signal-to-noise and rest-frame
UV/optical coverage for LAE morphology, while noting that fixed broadbands do
not provide a narrowband Ly-alpha image. Thesis:
`docs/rag/thesis/chapter-02-data.md`, section 2.3, PDF p. 38 (thesis p. 22).
Filter/redshift interpretation limits: `docs/SUBARU_RGB_FILTER_PROVENANCE.md`;
`runs/rgb_lya_transmission_map_v1/README.md`.

## Decision

Keep the frozen three-band GRI baseline as the reference representation.
Treat the ablation as evidence that a later additional-band experiment should
preserve g+ and add information rather than replace it. The next local step is
the **z+ feasibility audit** defined in
`docs/TRACK_B_NEXT_EXTENSION_DECISION.md`: verify source-FITS availability,
WCS coverage and per-source cutout completeness before selecting either a
four-channel GRIz model or a new three-channel composite.

No calibrated photometric or physical claim is made from this ablation.
