# Vale et al. broadband SED reproduction v1

## Fact

This run reproduces the numerical stack stated for Figure 1 of Vale et al.
(2025): four narrowband-selected LAE groups; at least six usable broadband
measurements per source; median flux in each broadband; `MAD/sqrt(N)` error;
and post-stack normalization by the median J flux.

The four local input groups contain 85/13/48/109 sources before eligibility
for NB392/NB501/NB711/NB816 and 78/13/35/74 after it.  J contributes to the
normalization for 75/13/33/64 sources respectively.  `J=1` in the output
table for every group, validating the normalization invariant.

The recovered source snapshot contains COSMOS2020 Classic `MAG_APER3`, not
the paper's direct `FLUX_APER3` columns.  It uses the documented AB-to-microJy
conversion.  This is algebraically appropriate for the relative SED but is
not byte-identical input provenance.

**Sources:** Vale et al. (2025), A&A 701 A223, section 3.1 / Figure 1,
https://doi.org/10.1051/0004-6361/202555170; COSMOS2020 Classic column
documentation, https://irsa.ipac.caltech.edu/data/COSMOS/gator_docs/cosmos2020c_colDescriptions.html .

## Inference

The output is the closest feasible local reproduction of the article's SED
diagnostic.  It supports visual comparison of broadband shapes across the
four selection slices.  It does not measure the Ly-alpha line: the dashed
marker is the expected observed Ly-alpha position from the public nominal
selection redshift, not an individual source redshift or a fitted feature.

## Decision

Use `vale_style_broadband_seds.csv` and `vale_style_broadband_seds.png` as
the historical comparison arm.  Do not add filter-transmission shading,
calibrated narrowband excess, EW or line-flux claims until their required
input curves/measurements are available and their calibration gates are met.

## Outputs

- `vale_style_broadband_seds.csv`: one record per selection slice/broadband.
- `group_summary.csv`: eligibility, J coverage and nominal-redshift metadata.
- `vale_style_broadband_seds.png`: four-panel diagnostic.
- `report.json`: machine-readable provenance and limitations.
