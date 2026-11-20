"""Track B v1: test train-only RGB channel standardization, and nothing else."""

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
from PIL import Image

from train_controlled_32x32_baseline import CLASS_ORDER, SEED, build_model, metrics, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_channel_standardization_v1"


def channel_statistics(rows: list[dict[str, str]]) -> tuple[np.ndarray, np.ndarray]:
    total = np.zeros(3, dtype=np.float64)
    squared_total = np.zeros(3, dtype=np.float64)
    pixels = 0
    for row in rows:
        with Image.open(row["absolute_path"]) as image:
            array = np.asarray(image.convert("RGB"), dtype=np.float64) / 255.0
        total += array.sum(axis=(0, 1))
        squared_total += np.square(array).sum(axis=(0, 1))
        pixels += array.shape[0] * array.shape[1]
    mean = total / pixels
    variance = squared_total / pixels - np.square(mean)
    std = np.sqrt(np.maximum(variance, 0.0))
    if not np.all(np.isfinite(mean)) or not np.all(np.isfinite(std)) or np.any(std == 0):
        raise ValueError("Non-finite or zero channel statistics")
    return mean.astype(np.float32), std.astype(np.float32)


def make_generator(rows: list[dict[str, str]], batch_size: int, shuffle: bool, seed: int | None, mean: np.ndarray, std: np.ndarray):
    import pandas as pd

    frame = pd.DataFrame(rows)

    def standardize(image: np.ndarray) -> np.ndarray:
        return (image / 255.0 - mean) / std

    return tf.keras.preprocessing.image.ImageDataGenerator(preprocessing_function=standardize).flow_from_dataframe(
        frame, x_col="absolute_path", y_col="source_class", classes=CLASS_ORDER,
        target_size=(32, 32), color_mode="rgb", class_mode="categorical",
        batch_size=batch_size, shuffle=shuffle, seed=seed, validate_filenames=True,
    )


def main() -> int:
    output = RUN_ROOT / "outputs"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    tf.keras.utils.set_random_seed(SEED)
    random.seed(SEED)
    np.random.seed(SEED)
    try:
        tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError):
        pass

    rows = read_manifest()
    splits = {name: [row for row in rows if row["split"] == name] for name in ("train", "validation", "test")}
    mean, std = channel_statistics(splits["train"])
    train = make_generator(splits["train"], 32, True, SEED, mean, std)
    validation = make_generator(splits["validation"], 32, False, None, mean, std)
    test = make_generator(splits["test"], 1, False, None, mean, std)
    if train.class_indices != {"COSMOS": 0, "SC4K": 1}:
        raise ValueError(f"Unexpected class mapping: {train.class_indices}")

    output.mkdir(parents=True)
    model = build_model()
    history = model.fit(
        train, validation_data=validation, epochs=40, verbose=2,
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
    result.update({"keras_test_loss": float(test_loss), "keras_test_accuracy": float(test_accuracy)})
    with (output / "test_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "predicted_label", "probability_lae"])
        writer.writeheader()
        for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
            writer.writerow({"absolute_path": filename, "true_label": int(label), "predicted_label": int(probs.argmax()), "probability_lae": float(probs[1])})
    (output / "channel_statistics.json").write_text(json.dumps({"scale": "raw_rgb/255", "mean_rgb": mean.tolist(), "std_rgb": std.tolist(), "training_images": len(splits["train"])}, indent=2) + "\n", encoding="utf-8")
    (output / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (output / "training_history.json").write_text(json.dumps(history.history, indent=2) + "\n", encoding="utf-8")
    (output / "run_metadata.json").write_text(json.dumps({"kind": "controlled_track_b_channel_standardization", "completed_at_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version.split()[0], "tensorflow": tf.__version__, "platform": platform.platform(), "seed": SEED, "input_split": "controlled_32x32_split_v1", "baseline": "controlled_32x32_baseline_v1", "single_change": "train-only per-channel RGB standardization"}, indent=2) + "\n", encoding="utf-8")
    model.save(output / "model.keras")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
