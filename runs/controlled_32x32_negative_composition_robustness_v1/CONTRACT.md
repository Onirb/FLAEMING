# Controlled robustness: negative-class composition v1

## Fact

The historical thesis perturbation kept LAEs fixed and varied nLAE sources.
Its exact training image trees are incomplete, so it cannot be replayed.
`docs/HISTORICAL_PERTURBATION_AUDIT.md` documents this boundary.

## Decision

Run seven **new**, non-historical controlled trainings. The fixed LAE split is
the frozen source-ID split: 2,388 train, 597 validation and 332 test LAEs.
Each run uses a distinct group of 331 COSMOS/nLAE test sources. These seven
negative test groups are disjoint. Its remaining nLAEs fill a balanced 2,388
train and 597 validation split; the one remaining nLAE is unused for that run.

Architecture, seed, optimizer, callbacks, maximum epochs and `x/255`
preprocessing match the frozen controlled baseline. There is no source-ID
overlap between negative train/validation and test within a run.

## Interpretation limit

This tests robustness to a controlled negative-class composition change. It is
not an exact historical reproduction and its metrics must not replace the
thesis results.
