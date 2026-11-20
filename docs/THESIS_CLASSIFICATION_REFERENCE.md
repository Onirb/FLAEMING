# Thesis classification reference

Source: `Cópia de thesisBC2025_comments_RCP.pdf`, Chapter 2, Section 2.3,
printed page 22 (PDF page 38).

## Thesis-defined representation

The classification input is built from Subaru broadband GRI images using the
standard mapping g+ to blue, r+ to green and i+ to red. FITS cutouts are
combined with `make_lupton` into RGB JPG images with final size **32x32**.

The thesis states that 32x32 was selected after empirical tests: increasing the
representation to 64x64 did not improve performance, while the smaller image
reduces background noise and operational cost while retaining the relevant
morphological information.

## Consequence for the revisit

- `data/32x32/{train,validation,test}` is the primary historical
  classification material.
- The 64x64 MASK2 artefacts remain useful provenance for an internal test, but
  must not define either the thesis reproduction target or the modern baseline.
- The next read-only task is an inventory of the 32x32 split: class counts,
  image dimensions, provenance and linkage to the saved classification outputs.
