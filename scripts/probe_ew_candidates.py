"""Compare preserved EW model candidates with the historical output table."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

from probe_regression_artifacts import PROJECT_ROOT, resolve_research_image


def rows(path: Path, limit: int) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return [row for _, row in zip(range(limit), csv.DictReader(stream))]


def batch(root: Path, manifest: list[dict[str, str]], width: int, height: int) -> np.ndarray:
    images: list[np.ndarray] = []
    for row in manifest:
        image_path = resolve_research_image(root, row["FILENAME"])
        with Image.open(image_path) as image:
            images.append(
                np.asarray(image.convert("RGB").resize((width, height)), dtype=np.float32)
                / 255.0
            )
    return np.stack(images)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if args.limit < 1:
        raise ValueError("--limit must be positive")

    config = json.loads(
        (PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8")
    )
    root = Path(config["research_root"])
    manifest = rows(root / config["regression"]["prediction_manifest"], args.limit)
    saved = np.asarray(
        [
            float(next(iter(row.values())))
            for row in rows(
                root / "data/REGRESSION/tables/PredictionEWlog.csv", args.limit
            )
        ]
    )
    all_saved = np.asarray(
        [
            float(next(iter(row.values())))
            for row in rows(
                root / "data/REGRESSION/tables/PredictionEWlog.csv", 1_000_000
            )
        ]
    )
    reports: list[dict[str, object]] = []
    for relative_path in (
        "data/models/REG_32X32-EWlog.h5",
        "data/models/REG_32X32-EWlog.keras",
    ):
        path = root / relative_path
        model = tf.keras.models.load_model(path, compile=False)
        _, height, width, channels = model.input_shape
        if channels != 3:
            raise ValueError(f"{path.name} does not expect RGB input")
        predicted = model(batch(root, manifest, width, height), training=False).numpy().reshape(-1)
        diff = np.abs(predicted - saved)
        nearest_in_table = np.min(
            np.abs(predicted[:, np.newaxis] - all_saved[np.newaxis, :]), axis=1
        )
        reports.append(
            {
                "model": relative_path,
                "model_input_shape": list(model.input_shape),
                "samples": len(manifest),
                "mean_absolute_difference": float(diff.mean()),
                "max_absolute_difference": float(diff.max()),
                "all_match_within_1e-5": bool(np.all(diff <= 1e-5)),
                "mean_nearest_value_difference_any_table_position": float(
                    nearest_in_table.mean()
                ),
                "exact_value_hits_any_table_position": int(
                    np.count_nonzero(nearest_in_table <= 1e-5)
                ),
            }
        )
    print(
        json.dumps(
            {
                "mode": "read_only_ew_candidate_comparison",
                "sample_ids": [row.get("IDCOSMOS") or row.get("ID") for row in manifest],
                "reports": reports,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
