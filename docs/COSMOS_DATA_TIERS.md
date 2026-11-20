# COSMOS data tiers

Date: 2026-08-24

## Principle

The full COSMOS2020 catalogue is an external scientific source, not a project
dependency to copy into every experiment. The revisit uses the smallest tier
that answers each question and keeps source catalogues immutable.

## Available local tiers

| Tier | Location | Size / shape | Intended use |
| --- | --- | --- | --- |
| Public selection export | `acquired/selection-level-a-2026-08-22` | 1,721,541 rows, 5 columns | Rebuild crossmatch and selection rules |
| Historical COSMOS subset CSV | `cosmos2020/COSMOS2020.csv` | 191,847 rows, 295 columns, 487 MB | Historical candidate-pool context |
| Historical COSMOS subset pickle | `COSMOS2020.pkl` | 191,826 rows, 296 columns, 240 MB | Preserved downstream table |
| SC4K/COSMOS crossmatch | `SC4K_COSMOS2020.pkl` | 3,316 rows, 318 columns | Known LAE properties and regressions |
| Regression manifest | `data/REGRESSION/tables/PredictionDATAFRAME.csv` | 3,316 rows, 321 columns | Regression images and targets |

The row-count differences between historical CSV and pickle are preserved as
provenance; neither is overwritten or silently substituted.

## Full-catalogue policy

If the full multi-GB COSMOS release is needed later:

1. Store one immutable raw copy outside Git and OneDrive.
2. Record source URL, release, checksum and extraction date.
3. Extract only named columns and explicit filters into a new experiment
   directory.
4. Prefer columnar derived subsets for repeated analysis.
5. Never point a notebook directly at the raw catalogue for writes.

## Current decision

No full-catalogue download is required for classification reproduction or the
current regression artefact audit. A new download becomes justified only when
an extension needs a missing physical property, a new full-population
inference, or a direct release-to-release comparison.
