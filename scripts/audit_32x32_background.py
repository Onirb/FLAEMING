"""Read-only background-level audit for the frozen controlled 32x32 manifest."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

from flaeming_revisit.paths import load_research_root


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(REPO_ROOT / "config" / "paths.local.json")
IMAGE_ROOT = SOURCE_ROOT / "data" / "32x32"
MANIFEST_PATH = REPO_ROOT / "runs" / "controlled_32x32_split_v1" / "image_manifest.csv"
OUT_DIR = REPO_ROOT / "runs" / "controlled_32x32_background_audit_v1"


def border_pixels(image: np.ndarray, width: int = 2) -> np.ndarray:
    mask = np.zeros(image.shape[:2], dtype=bool)
    mask[:width, :] = True
    mask[-width:, :] = True
    mask[:, :width] = True
    mask[:, -width:] = True
    return image[mask]


def image_metrics(path: Path) -> dict[str, float]:
    with Image.open(path) as source:
        image = np.asarray(source.convert("RGB"), dtype=np.float32)
    if image.shape != (32, 32, 3):
        raise ValueError(f"Unexpected image shape {image.shape} for {path}")
    border = border_pixels(image)
    center = image[12:20, 12:20, :].reshape(-1, 3)
    row: dict[str, float] = {}
    for index, channel in enumerate(("r", "g", "b")):
        border_median = float(np.median(border[:, index]))
        row[f"border_median_{channel}"] = border_median
        row[f"image_median_{channel}"] = float(np.median(image[:, :, index]))
        row[f"center_median_{channel}"] = float(np.median(center[:, index]))
        corrected = np.clip(image[:, :, index] - border_median, 0, 255)
        row[f"would_clip_zero_{channel}"] = float(np.mean(corrected == 0))
    row["border_median_rgb_mean"] = float(np.mean([row[f"border_median_{c}"] for c in ("r", "g", "b")]))
    row["center_minus_border_rgb_mean"] = float(
        np.mean([row[f"center_median_{c}"] - row[f"border_median_{c}"] for c in ("r", "g", "b")])
    )
    row["would_clip_zero_rgb_mean"] = float(np.mean([row[f"would_clip_zero_{c}"] for c in ("r", "g", "b")]))
    return row


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    manifest = pd.read_csv(MANIFEST_PATH)
    rows: list[dict[str, object]] = []
    for record in manifest.itertuples(index=False):
        path = IMAGE_ROOT / record.relative_path
        if not path.is_file():
            raise FileNotFoundError(path)
        row = {
            "split": record.split,
            "source_class": record.source_class,
            "label": int(record.label),
            "source_id": int(record.source_id),
            "relative_path": record.relative_path,
        }
        row.update(image_metrics(path))
        rows.append(row)
    metrics = pd.DataFrame(rows)
    metrics.to_csv(OUT_DIR / "per_image_background_metrics.csv", index=False)

    summary = (
        metrics.groupby(["split", "source_class"], dropna=False)
        .agg(
            images=("source_id", "size"),
            border_median_rgb_mean_median=("border_median_rgb_mean", "median"),
            border_median_rgb_mean_q25=("border_median_rgb_mean", lambda value: value.quantile(0.25)),
            border_median_rgb_mean_q75=("border_median_rgb_mean", lambda value: value.quantile(0.75)),
            center_minus_border_median=("center_minus_border_rgb_mean", "median"),
            would_clip_zero_rgb_mean_median=("would_clip_zero_rgb_mean", "median"),
        )
        .reset_index()
    )
    summary.to_csv(OUT_DIR / "background_summary_by_split_and_class.csv", index=False)

    figure, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    labels = ["COSMOS", "SC4K"]
    values = [metrics.loc[metrics["source_class"] == label, "border_median_rgb_mean"] for label in labels]
    axes[0].boxplot(values, tick_labels=labels, showfliers=False)
    axes[0].set_title("2-pixel border median, RGB mean")
    axes[0].set_ylabel("8-bit intensity")
    contrast = [metrics.loc[metrics["source_class"] == label, "center_minus_border_rgb_mean"] for label in labels]
    axes[1].boxplot(contrast, tick_labels=labels, showfliers=False)
    axes[1].axhline(0, color="black", linewidth=0.8)
    axes[1].set_title("Center minus border median")
    axes[1].set_ylabel("8-bit intensity")
    figure.suptitle("Frozen 32x32 manifest: background diagnostic only")
    figure.tight_layout()
    figure.savefig(OUT_DIR / "background_diagnostic.png", dpi=180)
    plt.close(figure)

    validation = {
        "manifest_images": int(len(manifest)),
        "metrics_rows": int(len(metrics)),
        "all_images_32x32_rgb": True,
        "source_data_modified": False,
    }
    payload = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "inputs": {"manifest": str(MANIFEST_PATH), "image_root": str(IMAGE_ROOT)},
        "method": "per-image 2-pixel border median by RGB channel; diagnostic only",
        "validation": validation,
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    report = """# Controlled 32x32 background audit\n\n## Fact\n\nThis read-only audit uses the frozen controlled image manifest. For every RGB\n32x32 image it records per-channel median intensity in a two-pixel border, the\ncenter-minus-border contrast, and the fraction of pixels that would clip to\nzero after subtracting that border median.\n\n**Sources:** `controlled_32x32_split_v1/image_manifest.csv`; thesis Chapter 6\nfuture-work statement on background calibration; read-only 32x32 images.\n\n## Inference\n\nBorder statistics quantify whether a simple black-level subtraction would be a\nlarge distributional change and whether it differs by class. A border is only a\nbackground proxy: it can contain source flux, neighbours or artefacts.\n\n## Decision\n\nDo not transform or train on any background-corrected image in this audit. Use\nits outputs to decide whether a separately versioned, one-factor controlled\nbackground-subtraction experiment is scientifically justified.\n"""
    (OUT_DIR / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
