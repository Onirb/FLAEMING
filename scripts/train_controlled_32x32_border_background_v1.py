"""Track B v1: test 2-pixel border-median subtraction, and nothing else.

The transformation operates on raw RGB image values before the frozen
baseline's x/255 scaling.  It is deliberately an image-domain robustness
experiment, not a calibrated astronomical sky-background subtraction.
"""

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

from train_controlled_32x32_baseline import CLASS_ORDER, SEED, build_model, metrics, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_border_background_v1"
BORDER_WIDTH = 2


def subtract_border_median(image: np.ndarray) -> np.ndarray:
    """Subtract per-channel median of the outer two pixels, clip, then scale."""
    raw = np.asarray(image, dtype=np.float32)
    height, width, channels = raw.shape
    if (height, width, channels) != (32, 32, 3):
        raise ValueError(f"Expected 32x32 RGB image; received {raw.shape}")
    mask = np.zeros((height, width), dtype=bool)
    mask[:BORDER_WIDTH, :] = True
    mask[-BORDER_WIDTH:, :] = True
    mask[:, :BORDER_WIDTH] = True
    mask[:, -BORDER_WIDTH:] = True
    background = np.median(raw[mask], axis=0)
    return np.clip(raw - background, 0.0, 255.0) / 255.0


def make_generator(rows: list[dict[str, str]], batch_size: int, shuffle: bool, seed: int | None):
    import pandas as pd

    frame = pd.DataFrame(rows)
    return tf.keras.preprocessing.image.ImageDataGenerator(
        preprocessing_function=subtract_border_median
    ).flow_from_dataframe(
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
    train = make_generator(splits["train"], 32, True, SEED)
    validation = make_generator(splits["validation"], 32, False, None)
    test = make_generator(splits["test"], 1, False, None)
    if train.class_indices != {"COSMOS": 0, "SC4K": 1}:
        raise ValueError(f"Unexpected class mapping: {train.class_indices}")

    output.mkdir(parents=True)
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
    result.update({"keras_test_loss": float(test_loss), "keras_test_accuracy": float(test_accuracy)})
    with (output / "test_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "predicted_label", "probability_lae"])
        writer.writeheader()
        for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
            writer.writerow({"absolute_path": filename, "true_label": int(label), "predicted_label": int(probs.argmax()), "probability_lae": float(probs[1])})
    (output / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (output / "training_history.json").write_text(json.dumps(history.history, indent=2) + "\n", encoding="utf-8")
    metadata = {
        "kind": "controlled_track_b_border_background",
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version.split()[0],
        "tensorflow": tf.__version__,
        "platform": platform.platform(),
        "seed": SEED,
        "input_split": "controlled_32x32_split_v1",
        "baseline": "controlled_32x32_baseline_v1",
        "single_change": "per-channel median of outer 2-pixel border subtracted on raw RGB; clipped to [0,255]; then /255",
        "border_width_pixels": BORDER_WIDTH,
        "counts": {name: len(items) for name, items in splits.items()},
    }
    (output / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    model.save(output / "model.keras")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
