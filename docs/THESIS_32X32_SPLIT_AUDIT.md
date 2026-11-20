# Thesis 32x32 classification split audit

Date: 2026-08-22

## Scope

Read-only audit of the thesis-defined image representation only:
`data/32x32/{train,validation,test}/{COSMOS,SC4K}`. The separate
`pertubation` directory was deliberately excluded.

## Result

| Split | COSMOS / nLAE | SC4K / LAE | Total |
| --- | ---: | ---: | ---: |
| Train | 2,389 | 2,389 | 4,778 |
| Validation | 597 | 597 | 1,194 |
| Test | 331 | 331 | 662 |
| **Total** | **3,317** | **3,317** | **6,634** |

All 6,634 images are RGB at exactly 32x32. The audit found no image with a
nonstandard shape, no exact content duplicate (SHA-256) and no repeated
filename across the six split/class directories.

## Interpretation

The preserved data layer is balanced and internally clean, but a later audit
of stored notebook outputs found that the original 32x32 test evaluation used
664 images (332 per class). The transferred test folder has 662 images (331
per class), so one image per class is absent from the current copy.

This result verifies the integrity of the **available subset**. It does not
establish a complete historical split, verify a particular checkpoint, or
reproduce a published metric.

## Next gate

Identify the two missing test images or recover the original 664-image test
manifest before attempting a closest-possible historical replay.

## Safe command

~~~powershell
.\.venv\Scripts\python.exe scripts\audit_32x32_classification_split.py
~~~
