"""Prepare a paired GRI/GRIZ manifest and raw-array preflight; no training."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from astropy.io import fits

from train_controlled_32x32_baseline import read_manifest
from flaeming_revisit.paths import load_research_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(PROJECT_ROOT / "config" / "paths.local.json")
ARRAY_ROOT = SOURCE_ROOT / "data" / "Array_GIRZ"
ZP_AUDIT = PROJECT_ROOT / "runs" / "controlled_32x32_zp_feasibility_audit_v2" / "per_source.csv"
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_gri_griz_twin_preflight_v2"
INDEX = re.compile(r"^(?P<index>\d+)_")
CHANNELS_IN_HDU_ORDER = ["g", "i", "r", "z"]
TARGET_CHANNELS = ["g", "r", "i", "z"]
SAMPLE_PIXELS_PER_TRAIN_IMAGE = 64
RNG_SEED = 20260831


def index_files(directory: Path) -> dict[str, list[Path]]:
    output: dict[str, list[Path]] = defaultdict(list)
    for path in directory.glob("*.fits"):
        match = INDEX.match(path.name)
        if match:
            output[match.group("index")].append(path)
    return output


def historical_index(row: dict[str, str]) -> str:
    match = INDEX.match(Path(row["relative_path"]).name)
    if not match:
        raise ValueError(f"Cannot parse historical index: {row['relative_path']}")
    return match.group("index")


def main() -> int:
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing preflight: {RUN_ROOT}")
    rows = read_manifest()
    with ZP_AUDIT.open(encoding="utf-8", newline="") as stream:
        zp = {row["rgb_relative_path"]: row for row in csv.DictReader(stream)}
    present = [row for row in rows if zp[row["relative_path"]]["zp_status"] == "present"]
    if len(present) != 6632:
        raise ValueError(f"Expected 6632 z+-complete records, got {len(present)}")
    file_lookup = {
        "COSMOS": index_files(ARRAY_ROOT / "CSNONLA" / "REDSHIFT2-6"),
        "SC4K": index_files(ARRAY_ROOT / "crossmatch"),
    }
    rng = np.random.default_rng(RNG_SEED)
    sampled: dict[str, list[np.ndarray]] = {name: [] for name in TARGET_CHANNELS}
    nonfinite_sources: list[dict[str, str]] = []
    nonfinite_pixels: Counter[str] = Counter()
    preflight_rows: list[dict[str, str]] = []
    hdu_layouts: Counter[str] = Counter()
    for row in present:
        cutout_index = historical_index(row)
        matches = file_lookup[row["source_class"]].get(cutout_index, [])
        if len(matches) != 1:
            raise ValueError(f"Array_GIRZ match is not unique for {row['relative_path']}: {len(matches)}")
        path = matches[0]
        with fits.open(path, memmap=True) as hdul:
            image_hdus = [hdu for hdu in hdul if hdu.data is not None]
            layout = " | ".join(str(tuple(hdu.data.shape)) for hdu in image_hdus)
            hdu_layouts[layout] += 1
            if len(image_hdus) != 4 or any(hdu.data.shape != (32, 32) for hdu in image_hdus):
                raise ValueError(f"Unexpected GRIz layout in {path}: {layout}")
            planes = {name: np.asarray(hdu.data, dtype=np.float32) for name, hdu in zip(CHANNELS_IN_HDU_ORDER, image_hdus, strict=True)}
        nonfinite = {channel: int((~np.isfinite(plane)).sum()) for channel, plane in planes.items()}
        if any(nonfinite.values()):
            nonfinite_sources.append({"relative_path": row["relative_path"], "array_girz_path": str(path), **{f"nonfinite_{channel}": str(count) for channel, count in nonfinite.items()}})
            nonfinite_pixels.update(nonfinite)
        if row["split"] == "train":
            pixel_indices = rng.integers(0, 32 * 32, size=SAMPLE_PIXELS_PER_TRAIN_IMAGE)
            for channel in TARGET_CHANNELS:
                values = planes[channel].reshape(-1)[pixel_indices]
                values = values[np.isfinite(values)]
                if values.size:
                    sampled[channel].append(values)
        preflight_rows.append(
            {
                **row,
                "historical_cutout_index": cutout_index,
                "array_girz_path": str(path),
                "hdu_order": ",".join(CHANNELS_IN_HDU_ORDER),
                "rgb_input": "existing frozen JPEG referenced by absolute_path",
            }
        )
    RUN_ROOT.mkdir(parents=True)
    fields = list(preflight_rows[0])
    with (RUN_ROOT / "paired_manifest.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(preflight_rows)
    if nonfinite_sources:
        with (RUN_ROOT / "nonfinite_sources.csv").open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(nonfinite_sources[0]))
            writer.writeheader()
            writer.writerows(nonfinite_sources)
    statistics = {}
    for channel, blocks in sampled.items():
        values = np.concatenate(blocks)
        statistics[channel] = {
            "sampled_train_pixels": int(values.size),
            "min": float(values.min()),
            "max": float(values.max()),
            "mean": float(values.mean()),
            "std": float(values.std()),
            "quantiles": {str(q): float(np.quantile(values, q)) for q in (0.001, 0.005, 0.01, 0.5, 0.99, 0.995, 0.999)},
        }
    summary = {
        "kind": "paired_gri_griz_preflight",
        "not_historical_reproduction": True,
        "source_manifest": "controlled_32x32_split_v1",
        "zp_audit": str(ZP_AUDIT),
        "historical_array_source": str(ARRAY_ROOT),
        "historical_hdu_order": CHANNELS_IN_HDU_ORDER,
        "target_channel_order": TARGET_CHANNELS,
        "records_by_split_class": {f"{split}_{source_class}": sum(1 for row in preflight_rows if row["split"] == split and row["source_class"] == source_class) for split in ("train", "validation", "test") for source_class in ("COSMOS", "SC4K")},
        "hdu_layouts": dict(hdu_layouts),
        "nonfinite": {"affected_sources": len(nonfinite_sources), "pixels_by_band": dict(nonfinite_pixels)},
        "train_pixel_sample": {"seed": RNG_SEED, "pixels_per_image": SAMPLE_PIXELS_PER_TRAIN_IMAGE, "statistics": statistics},
        "pending_normalization_decision": "Use a single train-only, per-band transform identically in raw GRI and raw GRIZ; derive z transform for RGB+z from the same train-only contract.",
    }
    (RUN_ROOT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
