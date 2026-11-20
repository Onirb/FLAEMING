# Comparability audit against Vale et al. (2025) Figure 1

## Fact

The published methodology uses four SC4K narrowband groups, at least six
positive broadband fluxes per source, a per-band positive-flux median,
`MAD/sqrt(N)`, and a post-stack J normalization. It reports 100, 11, 42 and
108 valid sources for NB392, NB501, NB711 and NB816 respectively.

The recovered local snapshot and the run implement the same group names,
nine broadband families and stacking rule, but its preserved input and eligible
source counts are:

| Group | Published valid sources | Recovered group input | Local eligible sources | Difference from published |
| --- | ---: | ---: | ---: | ---: |
| NB392 | 100 | 85 | 78 | -22 |
| NB501 | 11 | 13 | 13 | +2 |
| NB711 | 42 | 48 | 35 | -7 |
| NB816 | 108 | 109 | 74 | -34 |

The local source snapshot retains `MAG_APER3` but not the article's direct
`FLUX_APER3` columns. Its AB magnitudes are converted to microJy and only
finite magnitudes in `[0, 40]` are considered usable. The full recovered LAE
table has 3316 rows; the paper's pre-filter LAE sample reports 3346 sources.
The 30-row difference is an intentional selection-policy difference: the
boosting study retained AGNs, whereas the thesis applies the bright-source
cut `SC_ip_MAG_APER3 > 22` to reduce high-luminosity AGN contamination. The
field and the purpose of the cut are documented in the thesis reconstruction;
the exact 30-object accounting is first-hand project provenance supplied by
the thesis author on 2026-08-25.

The locally preserved pre-cut artifact has 3,345 rows. Its 3,316 final rows
are exactly the rows satisfying the cut; its 29 exclusions are 14 finite
sources at or below 22 plus 15 with missing `SC_ip_MAG_APER3`. By SC4K band,
the local exclusions are concentrated in NB392 (7 bright and 9 missing), with
2 bright exclusions in NB501 and 1 missing value in NB816. The remaining
one-row gap to the article's reported 3,346 pre-policy sources is not present
in this local artifact and remains a provenance gap.

**Sources:** Vale et al. (2025), section 3.1 and Figure 1, PDF p. 3; local
`group_summary.csv`; `runs/agn_selection_policy_audit_v1/summary.json` and
`per_band_selection_audit.csv`; `docs/CATALOG_AUDIT.md`; COSMOS2020 Classic
column documentation.

## Inference

- The 30-object total difference is explained by the AGN policy, but the
  distribution of those AGNs among narrowband slices has not yet been
  reconstructed. It therefore cannot by itself explain each row of this table.
- NB392 cannot exactly reproduce the article's stack because the recovered
  group begins with only 85 sources, fewer than the paper's 100 valid sources.
- NB816 has nearly the same recovered raw group size (109 versus the paper's
  108 valid sources) but loses 35 sources under local broadband coverage. This
  shows an additional coverage/eligibility difference between the recovered
  magnitude snapshot and the direct-flux catalogue state used for the paper;
  it is not a physical result.
- NB501 reverses the direction of the discrepancy. Its 13 local magnitude
  rows all pass the local six-band proxy, whereas the paper reports 11 direct-
  flux eligible sources; this is consistent with differing missing/negative
  flux treatment and must not be silently harmonized.

## Decision

Call this artifact a **methodological local reproduction**. It is suitable for
checking the SED construction, shape normalization and filter-slice workflow.
It is not suitable for a numerical claim that its individual points reproduce
Figure 1 exactly. Exact numeric comparison requires the original 3346-row
cross-match before the thesis AGN cut, the documented AGN policy, and direct
`FLUX_APER3` inputs used by the article.
