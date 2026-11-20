# 32x32 reconstruction protocol

This run is a documented reconstruction of the thesis protocol. It is not an
exact replay, because the original `models/32x32MODEL.h5` checkpoint is absent.

## Frozen inputs

- `data/32x32/train`, `validation` and `test` only;
- GRI RGB at 32x32 pixels;
- COSMOS = nLAE (label 0), SC4K = LAE (label 1);
- source data remains read-only;
- one manifest records every relative path and SHA-256 before training.

## Frozen training contract

- seed: `20260822`;
- 32 and 64 convolution filters with 5x5 kernels and L2=0.001;
- max pooling after each convolution;
- flatten, dropout 0.5, dense 128, dropout 0.5, two-class softmax;
- binary cross-entropy and Adam;
- early stopping on validation loss, restoring the best weights.

The original notebook used `flow_from_directory`, which gives alphabetical
class indices: `COSMOS=0` and `SC4K=1`. The reconstruction validates these
indices at runtime and never derives ground truth from row position.

## Required outputs when training is explicitly started

- TensorFlow and Python versions;
- training/validation history;
- test loss, accuracy, precision, recall, F1, ROC-AUC and PR-AUC;
- confusion matrix and per-image test predictions;
- saved model under this run directory only.

## Safe preparation command

~~~powershell
.\.venv\Scripts\python.exe scripts\prepare_32x32_reconstruction.py
~~~

## Dry-run validation

~~~powershell
.\.venv\Scripts\python.exe scripts\train_32x32_reconstruction.py --dry-run
~~~
