# Candidate evidence tiers

## Fact

This run joins the preserved CNN prediction universe, the published boosting
candidate crosswalk, and the known SC4K IDs. It reuses the existing high
thresholds of 0.9 for both scores and checks known SC4K sources separately.
The 191826-row CNN prediction universe contains no known-SC4K IDs, so its tiers
apply exclusively to sources outside the labeled LAE sample.

## Inference

Agreement between models is a prioritization signal based on two broadband
representations. It is not independent physical confirmation, especially for
known SC4K sources that overlap a labeled population.

## Decision

Use `high_agreement_candidate` as a review queue, `cnn_high_only` and
`boosting_listed_below_cnn_high` as explicitly distinct follow-up tiers, and
`sc4k_known_label` only as provenance. Do not merge tiers into a confirmed-LAE
catalogue.

**Sources:** `Predictions32.csv`; `SC4K_COSMOS2020.pkl`;
`cnn_boosting_candidate_crosswalk_v1`; Vale et al. (2025).
