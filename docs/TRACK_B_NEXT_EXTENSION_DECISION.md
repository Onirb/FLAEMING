# Track B — decision packet for the next controlled extension

**Date:** 2026-08-26
**Status:** audit complete; no new model run started.

## Purpose

Track A has reached the limit of the recovered historical artefacts. Track B
now has a frozen 32x32 GRI reference, two preprocessing sensitivity tests, a
controlled SmoothGrad reference and a seven-realisation robustness envelope for
negative-class composition. This document narrows the next experiment to an
extension that adds scientific information rather than repeats an already
tested numerical variation.

## Facts

1. The frozen controlled reference is `controlled_32x32_baseline_v1`: 32x32
   JPEG RGB rendered with `make_lupton_rgb(i+, r+, g+)`, so `i+` is red,
   `r+` green and `g+` blue. Its source-ID split, architecture, preprocessing,
   seed and evaluation protocol are the Track B comparison contract.
   **Sources:** `docs/REPRODUCIBILITY_REPORT_V2.md`; `docs/SUBARU_RGB_FILTER_PROVENANCE.md`.
2. The negative-composition experiment completed seven non-historical,
   leakage-free realisations. LAE F1 is 0.7787 +/- 0.0124 and accuracy is
   0.7798 +/- 0.0110 across the seven compositions. This supports bounded
   robustness to that factor, but does not select any individual run.
   **Source:** `runs/controlled_32x32_negative_composition_robustness_v1/RESULT.md`.
3. Neither initial preprocessing alternative replaced `x/255`: train-only
   channel standardisation is neutral/slightly worse on the primary metrics,
   and border-median subtraction creates a recall/false-positive trade-off
   without a clear overall gain.
   **Sources:** decisions D007, D010 and D013 in `docs/DECISOES.md`.
4. The thesis reports that 64x64 did not improve the historical experiment and
   increased the operational cost. It selected 32x32 because it preserves the
   relevant morphology while limiting added background.
   **Source:** `docs/rag/thesis/chapter-02-data.md`, section 2.3, PDF p. 38
   (thesis p. 22).
5. The thesis explicitly identifies added photometric bands or a composite
   representation that preserves RGB format as the first future direction.
   It separately lists background calibration, resolution and alternative
   saliency methods.
   **Source:** `docs/rag/thesis/chapter-06-conclusion.md`, future-work section,
   PDF p. 100 (thesis p. 84).
6. `z+` was extracted in exploratory notebook cells but is not part of the
   final GRI JPEG dataset. A valid z+-based experiment therefore requires a
   versioned reconstruction from source FITS cutouts and a predeclared mapping
   or four-channel network input; it cannot be inferred from existing JPEGs.
   **Source:** `docs/SUBARU_RGB_FILTER_PROVENANCE.md`.
7. The existing coverage/transmission maps show that the observed Ly-alpha
   wavelength moves through the fixed broadbands with SC4K redshift. Those
   maps are interpretive only: they are not calibrated line photometry or an
   equivalent-width measurement.
   **Sources:** `runs/rgb_lya_coverage_map_v1/README.md`;
   `runs/rgb_lya_transmission_map_v1/README.md`.

## Inference

- Repeating 64x64 next would spend more computation on a factor with a
  thesis-era negative result, while remaining an image-resolution experiment;
  it is not the highest-information next test.
- Repeating preprocessing variants is unlikely to answer the remaining
  scientific question, because the initial scaling and background sensitivity
  block is already closed.
- The most direct next scientific question is whether information absent from
  the GRI representation improves broad-band LAE preselection. A z+-based
  representation tests that question, but must not be confused with a simple
  RGB recolouring: it changes the input information and must be built from
  traceable, per-source FITS cutouts.
- A channel-ablation family is useful *before* adding z+: it uses only the
  frozen GRI images and quantifies how dependent the current classifier is on
  each of the three available broadbands. It cannot demonstrate that a fourth
  band helps, but it makes any later z+ result much easier to interpret.

## Recommended sequence

### Gate B1 — GRI channel-ablation family (recommended next run)

Run three separately named, controlled evaluations from the frozen manifest:

| Run | Only declared change | Question answered |
| --- | --- | --- |
| `mask_g` | set blue/g+ to zero after the existing `x/255` scaling | Does g+ carry information the CNN needs? |
| `mask_r` | set green/r+ to zero after the existing `x/255` scaling | Does r+ carry information the CNN needs? |
| `mask_i` | set red/i+ to zero after the existing `x/255` scaling | Does i+ carry information the CNN needs? |

All other parts remain fixed: source-ID manifest, labels, image size,
architecture, optimizer, early stopping, seed and metrics. The family will
report accuracy, LAE precision/recall/F1, ROC-AUC, PR-AUC, confusion matrices,
per-source prediction deltas and one identical SmoothGrad comparison only if a
primary metric changes materially. A masked channel is deliberately *zeroed*,
not re-normalised, so the data intervention is explicit and reproducible.

This is an ablation/attribution experiment. It does not establish physical
line flux, Ly-alpha transmission, or a causal property of an individual band.

### Gate B2 — z+ representation feasibility audit

After B1, audit the local availability and integrity of the z+ source mosaics,
WCS coverage and cutout mapping for every frozen-manifest ID. The audit must
report missing IDs before any model can be trained. If the inputs are complete,
choose one predeclared representation:

1. **four-channel `g,r,i,z` CNN:** preserves each band numerically; it changes
   the network input shape and first convolution only;
2. **three-channel composite using z+:** preserves an RGB interface but loses
   one original band and makes the physical interpretation dependent on the
   chosen mapping.

The first is more scientifically transparent; the second is closer to the
historical rendering workflow. Neither should begin until the FITS audit and
representation choice are accepted.

### Deferred items

- **64x64:** retain as a later, explicitly motivated resolution ablation only.
- **alternative saliency methods:** useful for interpretation robustness but
  cannot answer whether more photometric information improves selection.
- **calibrated narrow/intermediate-band or luminosity analysis:** remains gated
  by proper photometry, uncertainties and filter-specific measurements.

## Decision requested

Proceed with **Gate B1**, the three-run GRI channel-ablation family, as the
next local controlled experiment. It requires no new dataset, no raw-data
modification, no external service and no change to the frozen baseline.

If accepted, the next implementation step is to create the experiment
contract and training script under a new `runs/controlled_32x32_channel_ablation_v1/`
directory, then run and compare the three masks with the frozen baseline.
