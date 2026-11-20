# GRIz twin paths — controlled extension contract

**Status:** completed controlled v4; see
`runs/controlled_32x32_gri_griz_twin_paths_v4/RESULT.md`.

## Shared cohort

Both paths use the intersection of the frozen GRI manifest with local z+
availability: 6,632 sources. The two unavailable z+ cutouts are one COSMOS and
one SC4K training source, so both are excluded from every twin-path model.

| Split | COSMOS | SC4K | Total |
| --- | ---: | ---: | ---: |
| train | 2,387 | 2,387 | 4,774 |
| validation | 597 | 597 | 1,194 |
| test | 332 | 332 | 664 |

This preserves the frozen controlled test population. The paired cohort, not
the thesis-era image split, is the comparison contract for the two paths.

**Sources:** `runs/controlled_32x32_gri_griz_twin_preflight_v2/summary.json`;
`runs/controlled_32x32_zp_feasibility_audit_v2/RESULT.md`.

## Historical input provenance

`data/Array_GIRZ` contains 6,632 FITS files with four 32x32 image extensions.
The historical generator constructs them in the order `g+, i+, r+, z+`, not
RGB order. The new loader must reorder them explicitly to `g,r,i,z`.

**Source:** `Codes/RGBGeneration.ipynb`, cells 40-41; audit
`runs/historical_girz_array_audit_v4/summary.json`.

## Path A — raw-array scientific comparison

| Model | Input tensor | Question |
| --- | --- | --- |
| A0: raw-GRI | `(32, 32, 3)` = `[g,r,i]` | What can the raw three bands support? |
| A1: raw-GRIZ | `(32, 32, 4)` = `[g,r,i,z]` | Does z+ add information beyond the same raw GRI input? |

For each band, use one train-only signed robust-asinh transform, fitted on all
finite training pixels. Nonfinite pixels are replaced with the corresponding
training-band median *before* that transform, therefore becoming zero in the
normalized tensor. There is no per-source normalization, so relative source
brightness is not erased.

The A1-versus-A0 comparison is the primary z+-information test. It changes
only the fourth channel.

## Path B — continuation of the historical Lupton representation

| Model | Input tensor | Question |
| --- | --- | --- |
| B0: paired-Lupton-GRI | existing JPEG RGB `(32, 32, 3)` / 255 | What is the reference after the two symmetric train exclusions? |
| B1: Lupton-GRI+z | `[R_lupton,G_lupton,B_lupton,z_normalized]`, `(32, 32, 4)` | Does z+ help when added to the established visual representation? |

The first three B1 channels are the existing frozen GRI JPEG values, not a new
Lupton rerender. The fourth channel is z+ transformed with the same
train-only, signed robust-asinh contract as Path A. B1 therefore preserves the
historical RGB pathway and appends a traceable numerical feature plane.

## Controls and interpretation

- A0/A1 and B0/B1 retain their own paired manifests, seed, labels, optimizer,
  architecture depth, callbacks and metrics.
- Each four-channel model alters only the first convolution input dimension.
- Compare A1 to A0, and B1 to B0. Do not compare Path A with Path B as a
  ranking; they differ in representation and preprocessing.
- The frozen GRI JPEG baseline remains historical-context evidence, not a
  direct z+ effect comparison.
- No path measures calibrated Ly-alpha flux, equivalent width or a causal
  contribution from a single filter.

## Data-quality note

Five sources have 235 nonfinite pixels in the raw historical arrays: 192 in
g+ for one SC4K test source, and 43 in i+ across four training sources. The
test source is retained; all replacements are train-derived and recorded in
the generated dataset provenance.

**Sources:** `runs/controlled_32x32_gri_griz_twin_preflight_v2/summary.json`;
`nonfinite_sources.csv`.

## Completed v4 result

The completed paired v4 run validates equal ordered test IDs and labels for all
four models and recomputes all stored metrics. The primary raw-array comparison
does not improve after adding `z+` (LAE F1: 0.7962 to 0.7785). In the Lupton
continuity comparison, recall rises (0.7349 to 0.7922) but with 32 more false
positives and essentially unchanged LAE F1 (0.7613 to 0.7601). These are
single-seed/split observations, not a significance claim.

**Sources:** `runs/controlled_32x32_gri_griz_twin_paths_v4/summary.csv`;
`validation.json`; `RESULT.md`.
