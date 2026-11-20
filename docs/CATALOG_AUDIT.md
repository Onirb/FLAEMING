# Catalogue audit - recovered FLAEMING snapshot

Date: 2026-08-22

## What is present

| Artifact | Rows | Interpretation from structure |
| --- | ---: | --- |
| `cosmos2020/COSMOS2020.csv` | 191,847 | COSMOS-derived working catalogue, not the full public COSMOS2020 release. |
| `COSMOS2020.pkl` | 191,826 | Near-copy of that working catalogue. |
| `SC4K.csv` / `SC4K.pkl` | 3,345 | SC4K working catalogue. |
| `SC4K_COSMOS2020.pkl` | 3,316 | Cross-matched LAE set used by downstream work. |
| `sample.pkl` | 3,316 | nLAE sample. |
| Regression `PredictionDATAFRAME.csv` | 3,316 | Known cross-matched LAEs with RGB filename and physical targets. |

## Confirmed set relations

- All 3,316 nLAE sample IDs occur in the preserved COSMOS working catalogue.
- All 3,316 LAE cross-match IDs are absent from that COSMOS working catalogue
  and from `COSMOS2020.pkl`.
- The 191,826-row pickle is almost the same population as the 191,847-row CSV
  (21 IDs differ).
- The nLAE sample is still contained in the 191,826-row pickle.

## Interpretation and decision

The source files currently named COSMOS2020 are **not** the full raw
COSMOS2020 catalogue described in the thesis. They are a derived working
population that has already excluded the cross-matched LAE IDs. This is enough
to understand and validate the downstream classification/regression artifacts,
but it is not sufficient to rebuild the original cross-match from scratch.

The 3,316 versus 3,317 difference from the thesis must be treated as a
provenance discrepancy until an original selection manifest or raw catalogue is
recovered. No sample must be added or removed to force agreement.

## Safe next step

Audit the selection notebook inputs and its saved intermediate tables to find
the source of the 3,316-row cross-match and the exact selection seed/cuts. Only
if the original raw COSMOS catalogue is unavailable should a future rebuild
download it and run as a separate, versioned reproduction effort.
