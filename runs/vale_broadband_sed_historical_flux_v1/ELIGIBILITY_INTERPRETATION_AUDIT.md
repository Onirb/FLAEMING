# SED eligibility interpretation audit

## Fact

Vale et al. (2025) reports 100, 11, 42 and 108 valid sources for NB392,
NB501, NB711 and NB816, respectively, after requiring at least six positive
photometric fluxes.

The preserved legacy `SC4K.csv` direct-flux snapshot has 101, 15, 48 and 110
sources in those four groups. Tested against that same snapshot:

| Group | Published | At least 6 positive among 33 `FLUX_APER3` columns | At least 6 positive among the 9 model broadbands |
| --- | ---: | ---: | ---: |
| NB392 | 100 | 101 | 92 |
| NB501 | 11 | 15 | 15 |
| NB711 | 42 | 48 | 35 |
| NB816 | 108 | 110 | 74 |

The public article repository exposes the model feature list but no notebook
cell that constructs the Figure 1 SED selection.

**Sources:** Vale et al. (2025), section 3.1 and Figure 1; public repository
`valeafonso/FLAEMING-Classification`, notebooks inspected on 2026-08-25;
`SC4K.csv`; `source_eligibility.csv`.

## Inference

Neither the nine-model-band interpretation nor the all-available-band
interpretation recovers the published counts. The missing criterion may be a
particular band set, a photometric-quality condition, or a source-snapshot
difference. The current evidence does not distinguish these possibilities.

## Decision

Label `vale_style_broadband_seds.*` as a **nine-broadband direct-flux
interpretation**, not an exact numerical reproduction of Figure 1. Preserve
the outputs because their construction is explicit, but require the original
SED-selection cell, an author-supplied band list, or a versioned source table
before making an exact Figure 1 claim.
