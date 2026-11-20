"""Apply the frozen SmoothGrad protocol to the border-subtraction model."""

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

from analyze_controlled_32x32_saliency_smoothgrad import SMOOTH_NOISE, SMOOTH_SAMPLES, minmax
from train_controlled_32x32_baseline import CLASS_ORDER, read_manifest
from train_controlled_32x32_border_background_v1 import subtract_border_median


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_RUN = PROJECT_ROOT / "runs" / "controlled_32x32_border_background_v1"
BASELINE_SALIENCY = PROJECT_ROOT / "runs" / "controlled_32x32_saliency_smoothgrad_v1" / "outputs"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_border_background_saliency_v1"


def radial_means(maps: np.ndarray, labels: np.ndarray) -> dict[str, dict[str, float]]:
    radius = np.sqrt((np.indices((32, 32))[0] - 15.5) ** 2 + (np.indices((32, 32))[1] - 15.5) ** 2)
    regions = {"inner_r_lt_8": radius < 8, "middle_8_to_12": (radius >= 8) & (radius < 12), "outer_r_ge_12": radius >= 12}
    return {CLASS_ORDER[label]: {name: float(maps[labels == label][:, mask].mean()) for name, mask in regions.items()} for label in (0, 1)}


def plot_comparison(base: np.ndarray, changed: np.ndarray, labels: np.ndarray, destination: Path, comparison_title: str = "border subtraction") -> None:
    figure, axes = plt.subplots(2, 3, figsize=(12, 7), constrained_layout=True)
    for row, label in enumerate((0, 1)):
        base_stack = base[labels == label].mean(axis=0)
        changed_stack = changed[labels == label].mean(axis=0)
        delta = changed_stack - base_stack
        for column, (title, values, cmap, limits) in enumerate((
            ("baseline", minmax(base_stack), "viridis", (0, 1)),
            (comparison_title, minmax(changed_stack), "viridis", (0, 1)),
            ("mean normalized-map delta", delta, "coolwarm", (-np.max(np.abs(delta)), np.max(np.abs(delta)))),
        )):
            image = axes[row, column].imshow(values, cmap=cmap, vmin=limits[0], vmax=limits[1])
            axes[row, column].set_title(f"{CLASS_ORDER[label]} | {title}")
            axes[row, column].set_xticks([])
            axes[row, column].set_yticks([])
            figure.colorbar(image, ax=axes[row, column], shrink=0.75)
    figure.savefig(destination, dpi=180)
    plt.close(figure)


def main() -> int:
    output = RUN_ROOT / "outputs"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.mkdir(parents=True)
    rows = [row for row in read_manifest() if row["split"] == "test"]
    labels = np.asarray([CLASS_ORDER.index(row["source_class"]) for row in rows], dtype=int)
    inputs = np.asarray([
        subtract_border_median(np.asarray(Image.open(row["absolute_path"]).convert("RGB"), dtype=np.float32))
        for row in rows
    ])
    model = tf.keras.models.load_model(MODEL_RUN / "outputs" / "model.keras")
    probabilities = model.predict(inputs, verbose=0)
    model.layers[-1].activation = tf.keras.activations.linear
    saliency = Saliency(model, model_modifier=None, clone=False)
    maps = []
    for index, (image, label) in enumerate(zip(inputs, labels, strict=True)):
        values = saliency(CategoricalScore([int(label)]), image[np.newaxis, ...], smooth_samples=SMOOTH_SAMPLES, smooth_noise=SMOOTH_NOISE)
        maps.append(minmax(np.squeeze(values)))
        if (index + 1) % 50 == 0 or index + 1 == len(rows):
            print(f"processed {index + 1}/{len(rows)}")
    maps_array = np.stack(maps)
    np.savez_compressed(output / "smoothgrad_true_class_maps.npz", maps=maps_array)
    with (output / "per_image.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["relative_path", "true_label", "predicted_label", "probability_sc4k"])
        writer.writeheader()
        for row, label, probs in zip(rows, labels, probabilities, strict=True):
            writer.writerow({"relative_path": row["relative_path"], "true_label": int(label), "predicted_label": int(probs.argmax()), "probability_sc4k": float(probs[1])})
    baseline_maps = np.load(BASELINE_SALIENCY / "smoothgrad_true_class_maps.npz")["maps"]
    if baseline_maps.shape != maps_array.shape:
        raise ValueError(f"Baseline map shape mismatch: {baseline_maps.shape} vs {maps_array.shape}")
    radial = {"border_background": radial_means(maps_array, labels), "baseline": radial_means(baseline_maps, labels)}
    (output / "radial_comparison.json").write_text(json.dumps(radial, indent=2) + "\n", encoding="utf-8")
    plot_comparison(baseline_maps, maps_array, labels, output / "class_stack_comparison.png", "border subtraction")
    metadata = {"kind": "controlled_border_background_smoothgrad_comparison", "test_images": len(rows), "model": str(MODEL_RUN / "outputs" / "model.keras"), "preprocessing": "2-pixel border median subtraction, clipping, /255", "target": "true class", "smooth_samples": SMOOTH_SAMPLES, "smooth_noise": SMOOTH_NOISE, "baseline_saliency": str(BASELINE_SALIENCY)}
    (output / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(radial, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
