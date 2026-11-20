"""Reproduce the historical SmoothGrad saliency protocol on the frozen baseline."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf
from PIL import Image
from tf_keras_vis.saliency import Saliency
from tf_keras_vis.utils.scores import CategoricalScore

from train_controlled_32x32_baseline import CLASS_ORDER, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
BASELINE = PROJECT_ROOT / "runs" / "controlled_32x32_baseline_v1"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_saliency_smoothgrad_v1"
SMOOTH_SAMPLES = 20
SMOOTH_NOISE = 0.20


def minmax(values: np.ndarray) -> np.ndarray:
    low, high = float(values.min()), float(values.max())
    if high <= low:
        return np.zeros_like(values, dtype=np.float32)
    return ((values - low) / (high - low)).astype(np.float32)


def load_test_rows() -> list[dict[str, str]]:
    return [row for row in read_manifest() if row["split"] == "test"]


def plot_stacks(stacks: dict[str, np.ndarray], destination: Path) -> None:
    figure, axes = plt.subplots(1, len(stacks), figsize=(5 * len(stacks), 4), constrained_layout=True)
    if len(stacks) == 1:
        axes = [axes]
    for axis, (label, values) in zip(axes, stacks.items(), strict=True):
        image = axis.imshow(minmax(values), cmap="viridis", vmin=0, vmax=1)
        axis.set_title(label)
        axis.set_xticks([])
        axis.set_yticks([])
    figure.colorbar(image, ax=axes, shrink=0.8, label="stack min-max normalized saliency")
    figure.savefig(destination, dpi=180)
    plt.close(figure)


def plot_errors(records: list[dict[str, object]], destination: Path) -> None:
    selected = []
    for actual in (0, 1):
        errors = [row for row in records if row["true_label"] == actual and row["predicted_label"] != actual]
        selected.extend(sorted(errors, key=lambda row: float(row["confidence"]), reverse=True)[:5])
    figure, axes = plt.subplots(len(selected), 2, figsize=(7, 2.7 * len(selected)), constrained_layout=True)
    if len(selected) == 1:
        axes = np.asarray([axes])
    for axis_row, record in zip(axes, selected, strict=True):
        axis_row[0].imshow(record["image"])
        axis_row[0].set_title(
            f"true={CLASS_ORDER[int(record['true_label'])]}, predicted={CLASS_ORDER[int(record['predicted_label'])]}\n"
            f"confidence={float(record['confidence']):.3f}"
        )
        axis_row[1].imshow(record["saliency"], cmap="viridis", vmin=0, vmax=1)
        axis_row[1].set_title("SmoothGrad target = true class")
        for axis in axis_row:
            axis.set_xticks([])
            axis.set_yticks([])
    figure.savefig(destination, dpi=180)
    plt.close(figure)


def main() -> int:
    output = RUN_ROOT / "outputs"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.mkdir(parents=True)
    rows = load_test_rows()
    model = tf.keras.models.load_model(BASELINE / "outputs" / "model.keras")
    probabilities = model.predict(
        np.asarray([np.asarray(Image.open(row["absolute_path"]).convert("RGB"), dtype=np.float32) / 255.0 for row in rows]),
        verbose=0,
    )
    model.layers[-1].activation = tf.keras.activations.linear
    saliency = Saliency(model, model_modifier=None, clone=False)

    arrays: list[np.ndarray] = []
    records: list[dict[str, object]] = []
    for index, row in enumerate(rows):
        image = np.asarray(Image.open(row["absolute_path"]).convert("RGB"), dtype=np.float32) / 255.0
        true_label = CLASS_ORDER.index(row["source_class"])
        values = saliency(
            CategoricalScore([true_label]),
            image[np.newaxis, ...],
            smooth_samples=SMOOTH_SAMPLES,
            smooth_noise=SMOOTH_NOISE,
        )
        values = minmax(np.squeeze(values))
        predicted_label = int(probabilities[index].argmax())
        arrays.append(values)
        records.append(
            {
                "index": index,
                "relative_path": row["relative_path"],
                "true_label": true_label,
                "predicted_label": predicted_label,
                "probability_cosmos": float(probabilities[index, 0]),
                "probability_sc4k": float(probabilities[index, 1]),
                "confidence": float(probabilities[index, predicted_label]),
                "image": image,
                "saliency": values,
            }
        )
        if (index + 1) % 50 == 0 or index + 1 == len(rows):
            print(f"processed {index + 1}/{len(rows)}")

    maps = np.stack(arrays)
    np.savez_compressed(output / "smoothgrad_true_class_maps.npz", maps=maps)
    with (output / "per_image.csv").open("w", newline="", encoding="utf-8") as stream:
        fields = ["index", "relative_path", "true_label", "predicted_label", "probability_cosmos", "probability_sc4k", "confidence"]
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows([{field: record[field] for field in fields} for record in records])

    class_stacks = {CLASS_ORDER[label]: maps[[record["true_label"] == label for record in records]].mean(axis=0) for label in (0, 1)}
    correctness_stacks = {
        "correct": maps[[record["true_label"] == record["predicted_label"] for record in records]].mean(axis=0),
        "incorrect": maps[[record["true_label"] != record["predicted_label"] for record in records]].mean(axis=0),
    }
    plot_stacks(class_stacks, output / "stacked_true_class.png")
    plot_stacks(correctness_stacks, output / "stacked_correctness.png")
    plot_errors(records, output / "top_confident_errors.png")
    radial = {}
    radius = np.sqrt((np.indices((32, 32))[0] - 15.5) ** 2 + (np.indices((32, 32))[1] - 15.5) ** 2)
    regions = {"inner_r_lt_8": radius < 8, "middle_8_to_12": (radius >= 8) & (radius < 12), "outer_r_ge_12": radius >= 12}
    for label, values in class_stacks.items():
        radial[label] = {name: float(values[mask].mean()) for name, mask in regions.items()}
    (output / "radial_mean_saliency.json").write_text(json.dumps(radial, indent=2) + "\n", encoding="utf-8")
    metadata = {
        "kind": "controlled_baseline_smoothgrad_saliency",
        "model": str(BASELINE / "outputs" / "model.keras"),
        "test_images": len(rows),
        "target": "true class for each test image",
        "smooth_samples": SMOOTH_SAMPLES,
        "smooth_noise": SMOOTH_NOISE,
        "normalization": "per-map min-max before class stacking; stack min-max only for display",
        "historical_source": "Codes/Saliency.ipynb, cells 35-36 and 99",
    }
    (output / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"test_images": len(rows), "radial_mean_saliency": radial}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
