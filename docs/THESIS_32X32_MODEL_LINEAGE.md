# Thesis 32x32 model lineage

Date: 2026-08-22

## Notebook evidence

`Codes/CLASS.ipynb` defines the primary 32x32 RGB CNN over the audited split:

- input: `(32, 32, 3)` GRI RGB;
- Conv2D 32 filters, 5x5 kernel, L2 regularization, max pooling;
- Conv2D 64 filters, 5x5 kernel, L2 regularization, max pooling;
- flatten, dropout 0.5, dense 128, dropout 0.5, two-class softmax output;
- loss: binary cross-entropy; optimizer: Adam;
- early stopping on validation loss with restored best weights.

The notebook saves this run as `models/32x32MODEL.h5` and plots the learning
curves to `COMPARISON/32x32.png`.

## Available and missing artefacts

| Artefact | Status | Meaning |
| --- | --- | --- |
| `data/32x32` split | Available and audited | Thesis classification input layer |
| `COMPARISON/32x32.png` | Available | Historical curve visualisation |
| `COMPARISON/32x32AUG.png` | Available | Augmentation comparison visualisation |
| `COMPARISON/32x32NOAUG.png` | Available | No-augmentation comparison visualisation |
| `models/32x32MODEL.h5` | Missing | Exact 32x32 checkpoint cannot be replayed |
| `data/32x32/predictions` | Missing | No preserved row-level 32x32 prediction table |

The notebook preserves numeric output for the 32x32 run: Keras evaluation
reported loss 0.6306 and accuracy 0.7590 over 664 test images. A subsequent
classification-report cell reports 0.80 accuracy over the same nominal 664
images. The discrepancy, together with later notebook cells reusing mutable
generator/model variables, means these outputs are historical evidence rather
than a single unambiguous evaluation record. They must not be presented as a
newly reproduced result.

## Interpretation

The thesis-defined 32x32 training contract is present. The exact saved
classifier and row-level 32x32 prediction output are absent from this recovered
copy. Moreover, notebook output reports 664 test images while the available
folder has 662, indicating two missing transferred images. This makes the
correct Track A outcome a **documented reconstruction of the available subset**
unless a backup supplies `32x32MODEL.h5` and the original test manifest.

## Next gate

Create an isolated, deterministic reconstruction of this 32x32 architecture.
It must use new output directories and record seed, TensorFlow version,
manifests, training history and test metrics. It can compare to the preserved
plots, but must never be labelled an exact checkpoint replay.
