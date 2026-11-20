# CNN and boosting candidate crosswalk v1

## Fact

- The join uses unique COSMOS2020 `ID` values between the preserved CNN table
  `COMPARISON/Predictions32.csv` and the official VizieR candidate table
  `J/A+A/701/A223/seldata`.
- The VizieR table has 7073 published boosting candidates; 6878 occur in the
  preserved CNN prediction table of 191826 rows.  The 195 unmatched VizieR IDs
  are retained as a prediction-universe/provenance difference, not discarded
  or inferred to be a model failure.
- Of the 6878 overlapping boosting candidates, 4470 have historical CNN
  `pr >= 0.5`.  820 satisfy CNN `pr >= 0.9` and boosting average probability
  `>= 0.9`.
- All 6878 VizieR rows that overlap locally have `TimesPred = 15`.  This is
  expected because the published VizieR table is the selected unanimous
  boosting-candidate catalogue; `TimesPred=15` must not be counted as an
  independent extra confidence criterion here.
- Conditional on VizieR listing, Pearson correlation between the stored CNN
  probability and boosting average probability is 0.220 and Spearman
  correlation is 0.244 (`n=6878`).

**Sources:** Vale et al. (2025), A&A 701 A223, DOI
https://doi.org/10.1051/0004-6361/202555170; official catalogue
https://vizier.cds.unistra.fr/viz-bin/VizieR-3?-source=J%2FA%2BA%2F701%2FA223 .

## Inference

The 4470 ID overlap is meaningful candidate agreement between a CNN trained on
spatial `g+`, `r+`, `i+` RGB cutouts and boosting models trained on tabular
multi-band photometry.  The modest score correlation is not a performance
comparison: the VizieR input is selected/truncated to unanimous boosting
candidates and does not publish the non-candidate score distribution.

## Decision

Treat `high_agreement_candidates.csv` as a prioritized cross-reference list,
not as a confirmed-LAE catalogue.  Future validation must keep separate tiers
for SC4K-known, CNN-only, boosting-only, model-agreement and spectroscopically
corroborated sources.

## Outputs

- `vizier_seldata.tsv`: retrieved official table snapshot.
- `boosting_listed_crosswalk.csv`: all matched selected boosting candidates.
- `high_agreement_candidates.csv`: CNN `pr >= 0.9` and boosting average
  probability `>= 0.9`.
- `candidate_crosswalk.png`: counts and conditional score scatter.
- `summary.json` and `report.json`: machine-readable provenance.
