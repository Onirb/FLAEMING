"""Train the isolated, documented reconstruction of the thesis 32x32 CNN.

Run with --dry-run first. Without it, all outputs are written only below the
prepared run directory; the recovered FLAEMING snapshot remains read-only.
"""

from __future__ import annotations

import argparse
import csv
import json
import platform
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import tensorflow as tf


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RUN = PROJECT_ROOT / "runs" / "thesis_32x32_reconstruction_v1"
SEED = 20260822


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", type=Path, default=DEFAULT_RUN)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def make_generator(directory: Path, batch_size: int, shuffle: bool, seed: int | None):
    datagen = tf.keras.preprocessing.image.ImageDataGenerator(rescale=1.0 / 255.0)
    return datagen.flow_from_directory(
        directory,
        target_size=(32, 32),
        color_mode="rgb",
        class_mode="categorical",
        batch_size=batch_size,
        shuffle=shuffle,
        seed=seed,
    )


def build_model() -> tf.keras.Model:
    model = tf.keras.Sequential(
        [
            tf.keras.layers.Input(shape=(32, 32, 3)),
            tf.keras.layers.Conv2D(
                32, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001), name="Conv1"
            ),
            tf.keras.layers.MaxPooling2D(2, 2),
            tf.keras.layers.Conv2D(
                64, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001), name="Conv2"
            ),
            tf.keras.layers.MaxPooling2D(2, 2),
            tf.keras.layers.Flatten(),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(128, activation="relu", name="dense1"),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(2, activation="softmax", name="dense2"),
            tf.keras.layers.Activation("softmax"),
        ]
    )
    model.compile(loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"])
    return model


def metric_values(labels: np.ndarray, probabilities: np.ndarray, predictions: np.ndarray) -> dict[str, float | int]:
    positive = 1
    tp = int(np.sum((predictions == positive) & (labels == positive)))
    fp = int(np.sum((predictions == positive) & (labels != positive)))
    fn = int(np.sum((predictions != positive) & (labels == positive)))
    tn = int(np.sum((predictions != positive) & (labels != positive)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    roc = tf.keras.metrics.AUC(curve="ROC")
    pr = tf.keras.metrics.AUC(curve="PR")
    roc.update_state(labels, probabilities)
    pr.update_state(labels, probabilities)
    return {
        "loss_note": "Keras evaluate result is recorded separately.",
        "accuracy": float(np.mean(predictions == labels)),
        "precision_lae": precision,
        "recall_lae": recall,
        "f1_lae": f1,
        "roc_auc_lae": float(roc.result().numpy()),
        "pr_auc_lae": float(pr.result().numpy()),
        "true_negative": tn,
        "false_positive": fp,
        "false_negative": fn,
        "true_positive": tp,
    }


def main() -> int:
    args = parse_args()
    run_dir = args.run_dir.resolve()
    contract = json.loads((run_dir / "reconstruction_contract.json").read_text(encoding="utf-8"))
    source_root = Path(contract["source_root"])
    tf.keras.utils.set_random_seed(SEED)
    try:
        tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError):
        pass
    random.seed(SEED)
    np.random.seed(SEED)

    train = make_generator(source_root / "train", 32, True, SEED)
    validation = make_generator(source_root / "validation", 32, False, None)
    test = make_generator(source_root / "test", 1, False, None)
    expected_indices = {"COSMOS": 0, "SC4K": 1}
    if train.class_indices != expected_indices or validation.class_indices != expected_indices or test.class_indices != expected_indices:
        raise ValueError(f"Unexpected class ordering: {train.class_indices}, {validation.class_indices}, {test.class_indices}")

    summary = {
        "run_dir": str(run_dir),
        "mode": "dry_run" if args.dry_run else "train",
        "tensorflow": tf.__version__,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "seed": SEED,
        "class_indices": train.class_indices,
        "counts": {"train": train.samples, "validation": validation.samples, "test": test.samples},
        "training": {
            "epochs_max": 40,
            "batch_size": 32,
            "rescale": "1/255",
            "reduce_lr": {"monitor": "val_loss", "factor": 0.2, "patience": 8, "min_lr": 0.0001},
            "early_stopping": {"monitor": "val_loss", "patience": 6, "restore_best_weights": True},
        },
    }
    if args.dry_run:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    output_dir = run_dir / "reserved"
    if output_dir.exists():
        raise FileExistsError(f"Refusing to overwrite existing training outputs: {output_dir}")
    output_dir.mkdir()
    model = build_model()
    history = model.fit(
        train,
        epochs=40,
        validation_data=validation,
        verbose=2,
        callbacks=[
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.2, patience=8, min_lr=0.0001),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True, verbose=1),
        ],
    )
    test.reset()
    test_loss, test_accuracy = model.evaluate(test, verbose=0)
    test.reset()
    outputs = model.predict(test, verbose=0)
    labels = test.classes.astype(int)
    predictions = outputs.argmax(axis=1)
    metrics = metric_values(labels, outputs[:, 1], predictions)
    metrics["keras_test_loss"] = float(test_loss)
    metrics["keras_test_accuracy"] = float(test_accuracy)
    with (output_dir / "test_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["file", "true_label", "predicted_label", "probability_lae"])
        writer.writeheader()
        for filename, label, prediction, probability in zip(test.filenames, labels, predictions, outputs[:, 1], strict=True):
            writer.writerow({"file": filename, "true_label": int(label), "predicted_label": int(prediction), "probability_lae": float(probability)})
    (output_dir / "training_history.json").write_text(json.dumps(history.history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "test_metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output_dir / "runtime_metadata.json").write_text(json.dumps(summary | {"completed_at_utc": datetime.now(timezone.utc).isoformat()}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    model.save(output_dir / "model.keras")
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
