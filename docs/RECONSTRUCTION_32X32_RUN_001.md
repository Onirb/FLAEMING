# 32x32 documented reconstruction - run 001

Date: 2026-08-22

## Identity

- Run directory: `runs/thesis_32x32_reconstruction_v1`;
- kind: documented reconstruction, not an exact checkpoint replay;
- source split: audited available `data/32x32` subset (662 test images);
- seed: `20260822`;
- runtime: Python 3.12.10, TensorFlow 2.21.0 on native Windows CPU.

## Training outcome

The historical architecture and data-loader contract were used: RGB 32x32,
batch size 32, rescale 1/255, two convolution blocks (32 and 64 filters, 5x5),
dropout 0.5, Adam, binary cross-entropy and validation-loss early stopping.

Training stopped after epoch 18 and restored weights from epoch 12.

| Test measure | Result |
| --- | ---: |
| Loss | 0.6439 |
| Accuracy | 0.7251 |
| LAE precision | 0.7670 |
| LAE recall | 0.6465 |
| LAE F1 | 0.7016 |
| ROC-AUC | 0.7616 |
| PR-AUC | 0.7637 |

Confusion matrix, with SC4K / LAE as positive class:

| | Predicted nLAE | Predicted LAE |
| --- | ---: | ---: |
| True nLAE | 266 | 65 |
| True LAE | 117 | 214 |

## Interpretation

Stored notebook output reports a 664-image 32x32 evaluation of 0.7590, while a
separate classification-report cell reports 0.80. The current transferred test
folder contains only 662 images, and the original checkpoint is absent. This
run is therefore not numerical evidence of the thesis-era result. It validates
that the available subset, documented architecture and current runtime form an
executable baseline, while making the transfer gap, missing checkpoint and
runtime/version effects explicit.

## Preserved outputs

- `reserved/model.keras`;
- `reserved/training_history.json`;
- `reserved/test_metrics.json`;
- `reserved/test_predictions.csv` with 662 rows;
- `reserved/runtime_metadata.json`.

No source image, catalogue, notebook or original model was changed.
