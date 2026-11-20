# Broadband SED products v1

## Fact

- This run reads the preserved `SC4K_COSMOS2020.pkl` LAE table and the
  preserved `sample.pkl` nLAE table.  It does not modify them.
- COSMOS2020 Classic `MAG_APER3` is a 3-arcsec-diameter AB magnitude.  The
  local snapshot lacks the companion `FLUX_APER3` columns, so the run converts
  it to microJy with `f_uJy = 10**((23.9 - ABmag)/2.5)`.
  **Source:** COSMOS2020 Classic column documentation,
  https://irsa.ipac.caltech.edu/data/COSMOS/gator_docs/cosmos2020c_colDescriptions.html .
- The three reported products are: (1) unnormalized median flux, (2) median
  flux divided by median J flux after stacking, and (3) median of each
  object's flux/J ratio.  Product 2 is the closest local equivalent of the
  descriptive Figure 1 method in Vale et al. (2025), while product 3 addresses
  the alternative shape-first normalization discussed in the literature.
  **Source:** `docs/literature/articles/2025-vale-gradient-boosting-broadband.md`,
  PDF p. 3; Vargas et al. (2014), https://arxiv.org/abs/1309.6341 .
- Eligible source counts (at least six valid broadband magnitudes) are 2708
  LAEs and 3239 historical nLAEs.  The narrowband LAE subsets have 78 (NB392),
  13 (NB501), 35 (NB711), and 74 (NB816) eligible sources.
- Across the full historical samples, LAEs have higher relative `u*` through
  `i` median fluxes than the preserved nLAE sample under both J-normalization
  definitions.  The result is tabulated in `sed_products.csv`; it is not a
  calibrated Ly-alpha measurement.

## Inference

The agreement of the two normalizations makes the broad shape contrast worth
following up, but it does not establish a Ly-alpha physical mechanism.  The
per-band valid populations differ, the J-normalized product conditions on J
detection, and the historical nLAE sample is a single preserved matched draw.
NB501 is especially unstable because it contains only 13 eligible sources.

## Decision

Use this run as the descriptive baseline for later controlled comparisons.
Do not fit physical parameters, report a line excess, or use the curves as
candidate confirmation without a separately authorized, calibration-complete
analysis.

## Outputs

- `sed_products.csv`: all three product definitions and uncertainties.
- `group_eligibility.csv`: source coverage per population.
- `broadband_sed_products.png`: visual summary.
- `report.json`: machine-readable provenance and limitations.
