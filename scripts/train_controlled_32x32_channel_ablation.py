"""Controlled GRI channel-ablation family against the frozen 32x32 baseline."""

from __future__ import annotations

import csv
import json
import platform
import random
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

from train_controlled_32x32_baseline import CLASS_ORDER, SEED, build_model, metrics, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_channel_ablation_v1"
BASELINE_OUTPUT = PROJECT_ROOT / "runs" / "controlled_32x32_baseline_v1" / "outputs"
ABLATIONS = {"mask_g": 2, "mask_r": 1, "mask_i": 0}


def make_generator(rows: list[dict[str, str]], batch_size: int, shuffle: bool, seed: int | None, masked_channel: int):
    import pandas as pd

    frame = pd.DataFrame(rows)

    def mask_channel(image: np.ndarray) -> np.ndarray:
        scaled = image / 255.0
        scaled[..., masked_channel] = 0.0
        return scaled

    return tf.keras.preprocessing.image.ImageDataGenerator(preprocessing_function=mask_channel).flow_from_dataframe(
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


def prepare_seed() -> None:
    tf.keras.backend.clear_session()
    tf.keras.utils.set_random_seed(SEED)
    random.seed(SEED)
    np.random.seed(SEED)
    try:
        tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError):
        pass


def write_predictions(path: Path, test, labels: np.ndarray, probabilities: np.ndarray) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "predicted_label", "probability_lae"])
        writer.writeheader()
        for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
            writer.writerow(
                {
                    "absolute_path": filename,
                    "true_label": int(label),
                    "predicted_label": int(probs.argmax()),
                    "probability_lae": float(probs[1]),
                }
            )


def baseline_probabilities() -> dict[str, float]:
    with (BASELINE_OUTPUT / "test_predictions.csv").open(encoding="utf-8", newline="") as stream:
        return {row["absolute_path"]: float(row["probability_lae"]) for row in csv.DictReader(stream)}


def main() -> int:
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN_ROOT}")
    if not (BASELINE_OUTPUT / "test_predictions.csv").exists():
        raise FileNotFoundError("Frozen baseline predictions are required for the delta audit")

    rows = read_manifest()
    splits = {name: [row for row in rows if row["split"] == name] for name in ("train", "validation", "test")}
    baseline = baseline_probabilities()
    RUN_ROOT.mkdir(parents=True)
    summary: list[dict[str, float | int | str]] = []

    contract = {
        "kind": "controlled_gri_channel_ablation",
        "not_historical_reproduction": True,
        "baseline": "controlled_32x32_baseline_v1",
        "source_manifest": "controlled_32x32_split_v1",
        "seed": SEED,
        "preprocessing": "x/255 followed by zeroing exactly one RGB channel; no re-normalization",
        "channels": {"mask_g": "blue/g+ (RGB index 2)", "mask_r": "green/r+ (RGB index 1)", "mask_i": "red/i+ (RGB index 0)"},
        "fixed": "source IDs, labels, split, 32x32 input, architecture, optimizer, callbacks, epochs and metrics",
        "interpretation_limit": "ablation tests model dependence on rendered broad-band channels; it is not calibrated line photometry or causal physical attribution",
    }
    (RUN_ROOT / "CONTRACT.json").write_text(json.dumps(contract, indent=2) + "\n", encoding="utf-8")

    for name, channel in ABLATIONS.items():
        prepare_seed()
        output = RUN_ROOT / name / "outputs"
        output.mkdir(parents=True)
        train = make_generator(splits["train"], 32, True, SEED, channel)
        validation = make_generator(splits["validation"], 32, False, None, channel)
        test = make_generator(splits["test"], 1, False, None, channel)
        if train.class_indices != {"COSMOS": 0, "SC4K": 1}:
            raise ValueError(f"Unexpected class mapping: {train.class_indices}")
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
        result.update({"run": name, "masked_channel": channel, "keras_test_loss": float(test_loss), "keras_test_accuracy": float(test_accuracy), "epochs": len(history.history["loss"])})
        write_predictions(output / "test_predictions.csv", test, labels, probabilities)
        with (output / "prediction_delta_vs_baseline.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "baseline_probability_lae", "ablation_probability_lae", "delta_probability_lae"])
            writer.writeheader()
            for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
                previous = baseline[filename]
                writer.writerow({"absolute_path": filename, "true_label": int(label), "baseline_probability_lae": previous, "ablation_probability_lae": float(probs[1]), "delta_probability_lae": float(probs[1]) - previous})
        (output / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        (output / "training_history.json").write_text(json.dumps(history.history, indent=2) + "\n", encoding="utf-8")
        (output / "run_metadata.json").write_text(json.dumps({"completed_at_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version.split()[0], "tensorflow": tf.__version__, "platform": platform.platform(), **contract, "run": name}, indent=2) + "\n", encoding="utf-8")
        model.save(output / "model.keras")
        summary.append(result)
        print(f"completed {name}: accuracy={result['accuracy']:.4f}, f1={result['f1_lae']:.4f}")

    fields = list(summary[0])
    with (RUN_ROOT / "summary.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary)
    figure, axis = plt.subplots(figsize=(9, 5))
    names = [row["run"] for row in summary]
    axis.bar(np.arange(len(names)) - 0.2, [row["accuracy"] for row in summary], width=0.2, label="accuracy")
    axis.bar(np.arange(len(names)), [row["f1_lae"] for row in summary], width=0.2, label="LAE F1")
    axis.bar(np.arange(len(names)) + 0.2, [row["recall_lae"] for row in summary], width=0.2, label="LAE recall")
    axis.set(xticks=np.arange(len(names)), xticklabels=names, ylim=(0, 1), xlabel="masked channel", ylabel="test metric")
    axis.grid(axis="y", alpha=0.3)
    axis.legend()
    figure.tight_layout()
    figure.savefig(RUN_ROOT / "metrics_by_ablation.png", dpi=180)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
