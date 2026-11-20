"""Render deterministic before/after examples for the border-subtraction run."""

from __future__ import annotations

import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from train_controlled_32x32_border_background_v1 import subtract_border_median


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "runs" / "controlled_32x32_split_v1" / "image_manifest.csv"
CONTRACT = ROOT / "runs" / "controlled_32x32_split_v1" / "split_contract.json"
OUTPUT = ROOT / "runs" / "controlled_32x32_border_background_v1" / "border_subtraction_examples.png"


def main() -> None:
    import json

    source_root = Path(json.loads(CONTRACT.read_text(encoding="utf-8"))["source_root"])
    rows = list(csv.DictReader(MANIFEST.open(encoding="utf-8", newline="")))
    selected = []
    for label in ("COSMOS", "SC4K"):
        selected.extend([row for row in rows if row["split"] == "test" and row["source_class"] == label][:2])
    figure, axes = plt.subplots(4, 2, figsize=(7, 13), constrained_layout=True)
    for index, row in enumerate(selected):
        raw = np.asarray(Image.open(source_root / row["relative_path"]).convert("RGB"), dtype=np.float32)
        corrected = subtract_border_median(raw)
        axes[index, 0].imshow(raw.astype(np.uint8))
        axes[index, 0].set_title(f"{row['source_class']} | original")
        axes[index, 1].imshow(corrected)
        axes[index, 1].set_title(f"{row['source_class']} | border-subtracted")
        for axis in axes[index]:
            axis.set_xticks([])
            axis.set_yticks([])
    figure.suptitle("Controlled Track B: 2-pixel border-median subtraction", fontsize=12)
    figure.savefig(OUTPUT, dpi=180)


if __name__ == "__main__":
    main()
