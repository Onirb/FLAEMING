# Cross-match count reconciliation

## Fact

Using the preserved 3.7 GB historical `COSMOS2.csv`, official SC4K Table A1,
mutual nearest-neighbour matching on the unit sphere, and a maximum separation
of 1 arcsec produces exactly 3,346 matches. This equals the pre-policy count
reported by Vale et al. (2025).

Applying `0 < SC_ip_MAG_APER3 < 40` yields 3,331 sources and applying
`22 < SC_ip_MAG_APER3 < 40` yields 3,317. The preserved final thesis snapshot
has 3,316 IDs: all are contained in the rebuilt 3,317, with one additional
rebuilt ID (`SC4K-IA464-12217`, COSMOS ID `815563`) at a separation of
0.997816 arcsec.

**Sources:** `summary.json`; `comparison_to_historical_final.csv`;
`crossmatch_mutual_1arcsec.csv`; `Codes/SELECTION.ipynb`, cells 5, 8, 13 and
19.

## Inference

The 3,346-to-3,317 reduction is reproduced by the historical i-band
selection. The final 3,316-row snapshot additionally lacks one near-threshold
association. The evidence establishes the row accounting but does not identify
the later historical step that omitted it.

## Decision

Use the 3,346-row rebuild as the article-policy provenance reference and the
3,316-row snapshot as the thesis-policy baseline. Do not attribute the extra
IA464 omission to AGN selection without a primary historical record.
