"""Export full ID-linked replays for verified 32x32 regression artefacts.

Writes only a new run directory in this revisit project. The recovered FLAEMING
snapshot, saved models and historical CSVs are never modified.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

from compare_regression_predictions import image_batch, read_rows
from probe_regression_artifacts import PROJECT_ROOT


RUN_NAME = "verified_regression_replay_v3_transformed_redshift"
BATCH_SIZE = 32


def main() -> int:
    config = json.loads((PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    research_root = Path(config["research_root"])
    regression = config["regression"]
    run_root = PROJECT_ROOT / "runs" / RUN_NAME
    if run_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {run_root}")

    rows = read_rows(research_root / regression["prediction_manifest"], 10_000_000)
    records = [
        {
            "IDCOSMOS": row.get("IDCOSMOS", ""),
            "ID": row.get("ID", ""),
            "SC4K": row.get("SC4K", ""),
            "FILENAME": row["FILENAME"],
        }
        for row in rows
    ]
    report: dict[str, object] = {"run_name": RUN_NAME, "rows": len(rows), "targets": []}

    for candidate in regression["candidate_pairs"]:
        if candidate.get("alignment") != "verified":
            continue
        model = tf.keras.models.load_model(research_root / candidate["model"], compile=False)
        _, height, width, channels = model.input_shape
        if channels != 3:
            raise ValueError(f"{candidate['model']} does not accept RGB inputs")
        prediction_parts: list[np.ndarray] = []
        for start in range(0, len(rows), BATCH_SIZE):
            batch_rows = rows[start : start + BATCH_SIZE]
            prediction_parts.append(model(image_batch(research_root, batch_rows, width, height), training=False).numpy().reshape(-1))
        predictions = np.concatenate(prediction_parts)
        expected_rows = read_rows(research_root / candidate["saved_output_table"], len(rows))
        expected = np.asarray([float(next(iter(row.values()))) for row in expected_rows], dtype=np.float32)
        prefix = "redshift_transformed" if "redshift" in candidate["target"].lower() else "lymanlum_robust_scaled"
        for record, prediction, saved in zip(records, predictions, expected, strict=True):
            record[f"{prefix}_replay"] = float(prediction)
            record[f"{prefix}_saved"] = float(saved)
            record[f"{prefix}_absolute_difference"] = float(abs(prediction - saved))
        report["targets"].append(
            {
                "target": candidate["target"],
                "model": candidate["model"],
                "saved_output_table": candidate["saved_output_table"],
                "max_absolute_difference": float(np.max(np.abs(predictions - expected))),
                "mean_absolute_difference": float(np.mean(np.abs(predictions - expected))),
                "all_match_within_1e-5": bool(np.all(np.abs(predictions - expected) <= 1e-5)),
            }
        )

    run_root.mkdir(parents=True)
    output = run_root / "verified_predictions.csv"
    with output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    (run_root / "replay_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
