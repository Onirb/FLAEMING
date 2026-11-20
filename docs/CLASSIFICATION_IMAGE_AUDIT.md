# Classification image-layer audit

Date: 2026-08-22

## Preserved internal 64x64 masked test manifest

The internal table TestPredictions64SAM.csv is tied by CLASS.ipynb to the
64x64 masked hyperparameter-search checkpoint. The notebook records 664 images
per class for this test experiment. It is not the 32x32 representation defined
as final in the thesis.

| Check | Result |
| --- | ---: |
| Manifest rows | 1,328 |
| Ground-truth SC4K / LAE images | 664 |
| Ground-truth COSMOS / nLAE images | 664 |
| Model predictions: LA | 616 |
| Model predictions: NONLA | 712 |
| Referenced files present | 1,328 / 1,328 |
| Standard RGB images at 64x64 | 1,324 |
| Images with a nonstandard stored shape | 4 |

The four nonstandard images are present and must be resized by the data loader,
as the historical Keras generator already did:

- COSMOS/1349_221492_COSMOS_SUB_027.jpg: 64x51
- SC4K/3009_1444072_CROSSMATCH_SUB_RGB_101.jpg: 64x59
- SC4K/330_221674_CROSSMATCH_SUB_RGB_026.jpg: 64x57
- SC4K/394_249101_CROSSMATCH_SUB_RGB_026.jpg: 54x64

## Interpretation

The image layer needed to replay the saved test predictions is complete. In the
table, `Type` is the **prediction** derived from `class`; it is not the
ground-truth test label. The true labels are balanced (664 SC4K / LAE images
and 664 COSMOS / nLAE images), confirmed both by `True label` and by the
relative image path.

The manifest is a historical 64x64 masked experiment, not a clean direct split
of only the final LAE and base nLAE tables: it includes variants from earlier
experiments. It must therefore retain its own provenance and not be silently
relabelled as the final thesis test split.

The missing historical hyperparameter checkpoint remains the reason that this
classification probability table cannot yet be replayed exactly. Image
availability is no longer the limiting factor.

## Safe command

~~~powershell
.\.venv\Scripts\python.exe scripts\audit_classification_image_manifest.py
~~~
