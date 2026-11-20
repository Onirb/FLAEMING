# AGN-selection policy audit

## Fact

The preserved local pre-cut snapshot `SC4K.pkl` has 3,345 unique
source IDs. Applying `SC_ip_MAG_APER3 > 22` retains 3,316
sources, exactly matching the 3,316-row final thesis snapshot
`SC4K_COSMOS2020.pkl`. The 29 local exclusions consist of
14 sources with a finite magnitude at or below 22 and
15 without a valid value in that field.

The boosting article reports 3,346 sources before its policy, whereas the
preserved local pre-cut artifact has 3,345. This audit does not identify the
missing extra source because it is absent from the available local pre-cut
snapshot.

**Sources:** `SC4K.pkl`; `SC4K_COSMOS2020.pkl`;
`docs/METHODOLOGY_RECONSTRUCTION.md`, steps 1-2;
`docs/rag/thesis/chapter-02-data.md` (selection); Vale et al. (2025), section 3.1.

## Inference

The local 3,316-row thesis sample is reproducibly explained by the documented
photometric cut, rather than a silent row loss. The article-versus-thesis
30-source difference is consistent with the distinct AGN policies supplied by
the thesis author. The one-row difference between the article count and the
locally preserved pre-cut artifact remains a provenance gap, not an AGN count
to be assigned to a filter.

## Decision

Use `SC4K_COSMOS2020.pkl` as the frozen historical thesis-policy sample. Keep
any future article-policy recreation separate and require a recoverable
3,346-row pre-cut cross-match plus the article's direct-flux eligibility rule.

## Outputs

- `summary.json`: global counts and validations.
- `per_band_selection_audit.csv`: retained and excluded local sources by SC4K band.
- `excluded_sources.csv`: the 29 locally excluded IDs, their band, magnitude and reason.
