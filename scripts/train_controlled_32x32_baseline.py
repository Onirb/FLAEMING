"""Train the frozen Track B baseline from the deterministic image manifest."""

from __future__ import annotations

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
SPLIT_RUN = PROJECT_ROOT / "runs" / "controlled_32x32_split_v1"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_baseline_v1"
SEED = 20260824
CLASS_ORDER = ["COSMOS", "SC4K"]


def read_manifest() -> list[dict[str, str]]:
    contract = json.loads((SPLIT_RUN / "split_contract.json").read_text(encoding="utf-8"))
    source_root = Path(contract["source_root"])
    with (SPLIT_RUN / "image_manifest.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        row["absolute_path"] = str(source_root / row["relative_path"])
    return rows


def make_generator(rows: list[dict[str, str]], batch_size: int, shuffle: bool, seed: int | None):
    import pandas as pd

    frame = pd.DataFrame(rows)
    return tf.keras.preprocessing.image.ImageDataGenerator(rescale=1.0 / 255.0).flow_from_dataframe(
        frame,
        x_col="absolute_path",
        y_col="source_class",
        classes=CLASS_ORDER,
        target_size=(32, 32),
        color_mode="rgb",
        class_mode="categorical",
        batch_size=batch_size,
        shuffle=shuffle,
        seed=seed,
        validate_filenames=True,
    )


def build_model() -> tf.keras.Model:
    model = tf.keras.Sequential(
        [
            tf.keras.layers.Input(shape=(32, 32, 3)),
            tf.keras.layers.Conv2D(32, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
            tf.keras.layers.MaxPooling2D(2, 2),
            tf.keras.layers.Conv2D(64, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
            tf.keras.layers.MaxPooling2D(2, 2),
            tf.keras.layers.Flatten(),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(128, activation="relu"),
            tf.keras.layers.Dropout(0.5),
            tf.keras.layers.Dense(2, activation="softmax"),
        ]
    )
    model.compile(loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"])
    return model


def metrics(labels: np.ndarray, probabilities: np.ndarray) -> dict[str, float | int]:
    predictions = probabilities.argmax(axis=1)
    tp = int(np.sum((predictions == 1) & (labels == 1)))
    fp = int(np.sum((predictions == 1) & (labels == 0)))
    fn = int(np.sum((predictions == 0) & (labels == 1)))
    tn = int(np.sum((predictions == 0) & (labels == 0)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    roc = tf.keras.metrics.AUC(curve="ROC")
    pr = tf.keras.metrics.AUC(curve="PR")
    roc.update_state(labels, probabilities[:, 1])
    pr.update_state(labels, probabilities[:, 1])
    return {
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
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN_ROOT}")
    tf.keras.utils.set_random_seed(SEED)
    random.seed(SEED)
    np.random.seed(SEED)
    try:
        tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError):
        pass

    rows = read_manifest()
    split_rows = {split: [row for row in rows if row["split"] == split] for split in ("train", "validation", "test")}
    train = make_generator(split_rows["train"], 32, True, SEED)
    validation = make_generator(split_rows["validation"], 32, False, None)
    test = make_generator(split_rows["test"], 1, False, None)
    if train.class_indices != {"COSMOS": 0, "SC4K": 1}:
        raise ValueError(f"Unexpected class index mapping: {train.class_indices}")

    RUN_ROOT.mkdir(parents=True)
    output = RUN_ROOT / "outputs"
    output.mkdir()
    model = build_model()
    history = model.fit(
        train,
        validation_data=validation,
        epochs=40,
        verbose=2,
        callbacks=[
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.2, patience=8, min_lr=0.0001),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True, verbose=1),
            tf.keras.callbacks.ModelCheckpoint(output / "best_model.keras", monitor="val_loss", save_best_only=True, verbose=0),
        ],
    )
    test_loss, test_accuracy = model.evaluate(test, verbose=0)
    test.reset()
    probabilities = model.predict(test, verbose=0)
    labels = np.asarray(test.classes, dtype=int)
    result = metrics(labels, probabilities)
    result["keras_test_loss"] = float(test_loss)
    result["keras_test_accuracy"] = float(test_accuracy)
    with (output / "test_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "predicted_label", "probability_lae"])
        writer.writeheader()
        for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
            writer.writerow({"absolute_path": filename, "true_label": int(label), "predicted_label": int(probs.argmax()), "probability_lae": float(probs[1])})
    (output / "training_history.json").write_text(json.dumps(history.history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "test_metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    metadata = {
        "kind": "controlled_track_b_baseline",
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version.split()[0],
        "tensorflow": tf.__version__,
        "platform": platform.platform(),
        "seed": SEED,
        "input_split": str(SPLIT_RUN),
        "counts": {name: len(items) for name, items in split_rows.items()},
        "contract": "32x32 GRI RGB; 32/64 5x5 CNN; L2=0.001; dropout=0.5; dense=128; Adam; early stopping.",
    }
    (output / "run_metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    model.save(output / "model.keras")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
