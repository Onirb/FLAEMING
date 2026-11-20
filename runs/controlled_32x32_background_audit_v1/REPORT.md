# Controlled 32x32 background audit

## Fact

This read-only audit uses the frozen controlled image manifest. For every RGB
32x32 image it records per-channel median intensity in a two-pixel border, the
center-minus-border contrast, and the fraction of pixels that would clip to
zero after subtracting that border median.

**Sources:** `controlled_32x32_split_v1/image_manifest.csv`; thesis Chapter 6
future-work statement on background calibration; read-only 32x32 images.

## Inference

Border statistics quantify whether a simple black-level subtraction would be a
large distributional change and whether it differs by class. A border is only a
background proxy: it can contain source flux, neighbours or artefacts.

## Decision

Do not transform or train on any background-corrected image in this audit. Use
its outputs to decide whether a separately versioned, one-factor controlled
background-subtraction experiment is scientifically justified.
