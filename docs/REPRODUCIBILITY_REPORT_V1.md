# FLAEMING reproducibility report v1

Date: 2026-08-24

## Purpose and boundary

This report consolidates what can be reproduced from the recovered FLAEMING
snapshot. It distinguishes two statements that must never be conflated:

1. **historical artefact replay**: a preserved model regenerates a preserved
   prediction table;
2. **documented reconstruction**: available inputs and a recorded protocol are
   used to train a new model.

The recovered snapshot remains read-only. All newly generated artefacts live
under this revisit project's `runs/` directory.

## Evidence ledger

| Area | Evidence | Current conclusion |
| --- | --- | --- |
| COSMOS selection | Public selection-level reconstruction | Historical base nLAE pool recovered: 191,826 objects. |
| SC4K/COSMOS selection | Rebuilt crossmatch | 3,315 of 3,316 final selected LAEs recovered; one boundary-level coordinate difference remains. |
| Thesis image contract | Thesis and preserved data | GRI RGB at 32x32 is the final classification representation; 64x64 is an internal experiment. |
| Available 32x32 data | Read-only split audit | 6,634 clean RGB images: 3,317 COSMOS and 3,317 SC4K. |
| Historical 32x32 classifier | Snapshot and authorised archive audit | Original `32x32MODEL.h5` is absent. Exact classifier replay is not possible from current materials. |
| 32x32 reconstruction | New documented run | Reproducible baseline completed on the available 662-image test subset. |
| Redshift regression | H5/table full replay | Exact numerical replay in an unresolved transformed scale. |
| Lyman-alpha luminosity regression | H5/table full replay plus notebook statistics | Exact transformed replay; training RobustScaler recovered for interpretation. |
| EW regression | Candidate-model probes | No exact model/table pairing recovered; excluded from claims. |

## Classification

The available thesis-format split is balanced and internally clean:

| Split | COSMOS / nLAE | SC4K / LAE | Total |
| --- | ---: | ---: | ---: |
| Train | 2,389 | 2,389 | 4,778 |
| Validation | 597 | 597 | 1,194 |
| Test | 331 | 331 | 662 |
| **Total** | **3,317** | **3,317** | **6,634** |

No exact-content duplicate, repeated filename or non-32x32 RGB image was
found. Stored notebook output instead refers to a 664-image test evaluation;
therefore the transfer has a two-image test-set provenance gap.

The documented reconstruction ran the preserved architecture family and data
contract. Its test results on the available subset were accuracy 0.7251,
LAE F1 0.7016, ROC-AUC 0.7616 and PR-AUC 0.7637. It is an executable baseline,
not a replacement for the missing thesis-era model or a claim about the
original reported metric.

## Regression

Full inference across 3,316 manifest rows validates two historical chains:

| Target | Maximum replay difference | Interpretation status |
| --- | ---: | --- |
| Redshift | 3.58e-7 | Exact saved-output replay; transformation not yet recovered. |
| Lyman-alpha luminosity | 1.07e-6 | Exact saved-output replay; RobustScaler statistics recovered from the training-table output. |

The current redshift checkpoint/table outputs span approximately -0.0088 to
1.1586 while the preserved source table's physical redshift is 2.2--5.7.
Neither a direct physical interpretation nor an inferred inverse transform is
permitted. The latest export therefore uses `redshift_transformed_*` columns.

## Known limitations

- original 32x32 classification checkpoint absent;
- two historical 32x32 test images absent from the transferred split;
- one SC4K/COSMOS reconstruction boundary mismatch;
- exact redshift preprocessing absent or disconnected from the preserved H5;
- exact EW checkpoint/table lineage absent;
- no large source catalogue or mosaic has been re-downloaded.

## Ready next step

Track A is documented to the limit of the currently available artefacts. Track
B may now use the documented 32x32 reconstruction as its frozen baseline:

1. freeze deterministic ID-based train/validation/test manifests;
2. train one controlled 32x32 classifier baseline under a new experiment ID;
3. compare only one pre-declared change at a time;
4. restart regression only after classification stability is assessed, saving
   every transformation object and physical target mapping.

The missing historical artefacts can still be incorporated later, but they do
not block this controlled extension.
