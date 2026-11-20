"""Build normalized paired GRIz tensor for Track B twin-path experiments."""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
from astropy.io import fits


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PREFLIGHT = PROJECT_ROOT / "runs" / "controlled_32x32_gri_griz_twin_preflight_v2"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_gri_griz_twin_dataset_v1"
CHANNELS = ["g", "r", "i", "z"]
HDU_REORDER = [0, 2, 1, 3]  # historical extensions are g, i, r, z
QUANTILES = (0.005, 0.5, 0.995)


def load_raw(path: str) -> np.ndarray:
    with fits.open(path, memmap=True) as hdul:
        planes = [np.asarray(hdu.data, dtype=np.float32) for hdu in hdul[1:5]]
    return np.stack([planes[index] for index in HDU_REORDER], axis=-1)


def main() -> int:
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing dataset: {RUN_ROOT}")
    with (PREFLIGHT / "paired_manifest.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    train_rows = [row for row in rows if row["split"] == "train"]
    values = np.empty((len(train_rows) * 32 * 32, 4), dtype=np.float32)
    for index, row in enumerate(train_rows):
        values[index * 1024 : (index + 1) * 1024] = load_raw(row["array_girz_path"]).reshape(-1, 4)
    q = np.empty((3, 4), dtype=np.float64)
    for channel in range(4):
        q[:, channel] = np.quantile(values[np.isfinite(values[:, channel]), channel], QUANTILES)
    median = q[1].astype(np.float32)
    scale = np.maximum(q[2] - q[1], q[1] - q[0]).astype(np.float32)
    if np.any(scale <= 0) or not np.all(np.isfinite(scale)):
        raise ValueError("Invalid train-only robust normalization scale")
    RUN_ROOT.mkdir(parents=True)
    tensor = np.lib.format.open_memmap(RUN_ROOT / "griz_signed_asinh.npy", mode="w+", dtype=np.float32, shape=(len(rows), 32, 32, 4))
    nonfinite_replaced = np.zeros(4, dtype=np.int64)
    for index, row in enumerate(rows):
        raw = load_raw(row["array_girz_path"])
        nonfinite = ~np.isfinite(raw)
        nonfinite_replaced += nonfinite.sum(axis=(0, 1))
        raw = np.where(nonfinite, median.reshape(1, 1, 4), raw)
        tensor[index] = np.arcsinh((raw - median.reshape(1, 1, 4)) / scale.reshape(1, 1, 4))
    del tensor
    fields = list(rows[0]) + ["tensor_index"]
    with (RUN_ROOT / "manifest.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        for index, row in enumerate(rows):
            writer.writerow({**row, "tensor_index": index})
    metadata = {
        "kind": "paired_gri_griz_signed_asinh_tensor",
        "source_preflight": str(PREFLIGHT),
        "shape": [len(rows), 32, 32, 4],
        "channel_order": CHANNELS,
        "historical_hdu_order": ["g", "i", "r", "z"],
        "normalization": {
            "fit_split": "train only",
            "finite_pixel_quantiles": {channel: {str(level): float(q[row, column]) for row, level in enumerate(QUANTILES)} for column, channel in enumerate(CHANNELS)},
            "formula": "asinh((x - train_median) / max(q995-median, median-q005))",
            "nonfinite_policy": "replace with train median before transform; resulting normalized value is 0",
            "replaced_pixels_by_channel": dict(zip(CHANNELS, map(int, nonfinite_replaced), strict=True)),
        },
        "split_counts": {split: sum(row["split"] == split for row in rows) for split in ("train", "validation", "test")},
        "class_split_counts": {f"{split}_{source_class}": sum(row["split"] == split and row["source_class"] == source_class for row in rows) for split in ("train", "validation", "test") for source_class in ("COSMOS", "SC4K")},
    }
    (RUN_ROOT / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(metadata, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
