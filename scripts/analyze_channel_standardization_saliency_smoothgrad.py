"""Apply the frozen SmoothGrad protocol to the channel-standardized model."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image
from tf_keras_vis.saliency import Saliency
from tf_keras_vis.utils.scores import CategoricalScore

from analyze_border_background_saliency_smoothgrad import plot_comparison, radial_means
from analyze_controlled_32x32_saliency_smoothgrad import SMOOTH_NOISE, SMOOTH_SAMPLES, minmax
from train_controlled_32x32_baseline import CLASS_ORDER, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MODEL_RUN = PROJECT_ROOT / "runs" / "controlled_32x32_channel_standardization_v1"
BASELINE_SALIENCY = PROJECT_ROOT / "runs" / "controlled_32x32_saliency_smoothgrad_v1" / "outputs"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_channel_standardization_saliency_v1"


def main() -> int:
    output = RUN_ROOT / "outputs"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.mkdir(parents=True)
    stats = json.loads((MODEL_RUN / "outputs" / "channel_statistics.json").read_text(encoding="utf-8"))
    mean = np.asarray(stats["mean_rgb"], dtype=np.float32)
    std = np.asarray(stats["std_rgb"], dtype=np.float32)
    rows = [row for row in read_manifest() if row["split"] == "test"]
    labels = np.asarray([CLASS_ORDER.index(row["source_class"]) for row in rows], dtype=int)
    inputs = np.asarray([
        (np.asarray(Image.open(row["absolute_path"]).convert("RGB"), dtype=np.float32) / 255.0 - mean) / std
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
    radial = {"channel_standardization": radial_means(maps_array, labels), "baseline": radial_means(baseline_maps, labels)}
    (output / "radial_comparison.json").write_text(json.dumps(radial, indent=2) + "\n", encoding="utf-8")
    plot_comparison(baseline_maps, maps_array, labels, output / "class_stack_comparison.png", "channel standardization")
    metadata = {"kind": "controlled_channel_standardization_smoothgrad_comparison", "test_images": len(rows), "model": str(MODEL_RUN / "outputs" / "model.keras"), "preprocessing": "train-only channel standardization with saved mean/std", "target": "true class", "smooth_samples": SMOOTH_SAMPLES, "smooth_noise": SMOOTH_NOISE, "channel_statistics": stats}
    (output / "run_metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(radial, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
