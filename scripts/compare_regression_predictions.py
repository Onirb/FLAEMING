"""Compare verified FLAEMING regression artifacts over a small read-only sample."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

from probe_regression_artifacts import PROJECT_ROOT, resolve_research_image


def read_rows(path: Path, limit: int) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        return [row for _, row in zip(range(limit), reader)]


def image_batch(research_root: Path, rows: list[dict[str, str]], width: int, height: int) -> np.ndarray:
    batches: list[np.ndarray] = []
    for row in rows:
        image_path = resolve_research_image(research_root, row["FILENAME"])
        with Image.open(image_path) as source:
            batches.append(
                np.asarray(source.convert("RGB").resize((width, height)), dtype=np.float32)
                / 255.0
            )
    return np.stack(batches)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if args.limit < 1:
        raise ValueError("--limit deve ser positivo")

    config = json.loads((PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    research_root = Path(config["research_root"])
    regression = config["regression"]
    manifest_rows = read_rows(research_root / regression["prediction_manifest"], args.limit)
    reports: list[dict[str, object]] = []

    for candidate in regression["candidate_pairs"]:
        if candidate.get("alignment") != "verified":
            continue
        model = tf.keras.models.load_model(research_root / candidate["model"], compile=False)
        _, height, width, channels = model.input_shape
        if channels != 3:
            raise ValueError(f"Modelo {candidate['model']} não espera RGB")
        expected_rows = read_rows(research_root / candidate["saved_output_table"], len(manifest_rows))
        expected = np.asarray([float(next(iter(row.values()))) for row in expected_rows])
        predicted = model(image_batch(research_root, manifest_rows, width, height), training=False).numpy().reshape(-1)
        differences = np.abs(predicted - expected)
        reports.append(
            {
                "target": candidate["target"],
                "model": candidate["model"],
                "saved_output_table": candidate["saved_output_table"],
                "samples": len(manifest_rows),
                "mean_absolute_difference": float(differences.mean()),
                "max_absolute_difference": float(differences.max()),
                "all_match_within_1e-5": bool(np.all(differences <= 1e-5)),
            }
        )

    print(
        json.dumps(
            {
                "mode": "read_only_regression_comparison",
                "manifest": str(research_root / regression["prediction_manifest"]),
                "sample_ids": [row.get("IDCOSMOS") or row.get("ID") for row in manifest_rows],
                "reports": reports,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
