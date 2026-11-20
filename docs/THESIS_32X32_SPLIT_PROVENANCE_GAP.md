# 32x32 split provenance gap

Date: 2026-08-22

## Evidence

The saved output of `Codes/CLASS.ipynb` reports the following directories when
the historical 32x32 run was executed:

| Split | Notebook count | Current copied count | Difference |
| --- | ---: | ---: | ---: |
| Train | 4,642 | 4,778 | +136 |
| Validation | 1,326 | 1,194 | -132 |
| Test | 664 | 662 | -2 |
| **Total** | **6,632** | **6,634** | **+2** |

The historical numbers are balanced by class (2,321 train, 663 validation and
332 test per class), totalling 3,316 images in each class. The current copied
folders are also balanced, but at 2,389 train, 597 validation and 331 test per
class, totalling 3,317 images in each class.

## Interpretation

This is not consistent with only two missing test images. The evidence is more
consistent with a later split regeneration, a selection/filtering revision, or
an incomplete transfer that mixed artefacts from different stages. A change in
the SC4K/COSMOS crossmatch or its downstream filters remains a plausible cause,
but has not been proven here.

## Working decision

The current `data/32x32` folders remain a valid, balanced **available-data
baseline**. Every model generated from them must be labelled as a documented
reconstruction of the copied subset, not as a direct numerical replay of the
thesis-era split.

The gap is logged for future resolution if the original workstation, backup or
original 3,316-per-class image manifest becomes available. It does not block
the controlled reconstruction and extension tracks.
