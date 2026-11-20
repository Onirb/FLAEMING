"""Recover LyaLum values from the verified RobustScaler replay.

The scaler statistics are recovered from preserved REG.ipynb output for the
training partition. This produces a derived export only; it does not modify
the historical model, tables or research snapshot.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

from probe_regression_artifacts import PROJECT_ROOT


RUN_ROOT = PROJECT_ROOT / "runs" / "verified_regression_replay_v1"
OUTPUT_ROOT = PROJECT_ROOT / "runs" / "interpreted_luminosity_v1"
TRAIN_MEDIAN = 42.859950
TRAIN_Q1 = 42.736800
TRAIN_Q3 = 43.037125


def main() -> int:
    config = json.loads((PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    manifest_path = Path(config["research_root"]) / config["regression"]["prediction_manifest"]
    if OUTPUT_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {OUTPUT_ROOT}")
    with (RUN_ROOT / "verified_predictions.csv").open(encoding="utf-8", newline="") as stream:
        replay = list(csv.DictReader(stream))
    with manifest_path.open(encoding="utf-8-sig", newline="") as stream:
        source = list(csv.DictReader(stream))
    if len(replay) != len(source):
        raise ValueError(f"Row mismatch: {len(replay)} replay vs {len(source)} source")

    iqr = TRAIN_Q3 - TRAIN_Q1
    records: list[dict[str, float | str]] = []
    residuals: list[float] = []
    for replay_row, source_row in zip(replay, source, strict=True):
        scaled = float(replay_row["lymanlum_robust_scaled_replay"])
        predicted = scaled * iqr + TRAIN_MEDIAN
        true = float(source_row["LyaLum"])
        residual = predicted - true
        residuals.append(residual)
        records.append(
            {
                "IDCOSMOS": replay_row["IDCOSMOS"],
                "ID": replay_row["ID"],
                "SC4K": replay_row["SC4K"],
                "FILENAME": replay_row["FILENAME"],
                "lymanlum_scaled_prediction": scaled,
                "lymanlum_recovered_prediction": predicted,
                "lymanlum_true": true,
                "residual_prediction_minus_true": residual,
            }
        )
    mae = sum(abs(value) for value in residuals) / len(residuals)
    rmse = (sum(value * value for value in residuals) / len(residuals)) ** 0.5
    OUTPUT_ROOT.mkdir(parents=True)
    with (OUTPUT_ROOT / "luminosity_predictions.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    report = {
        "rows": len(records),
        "scaler": {"type": "RobustScaler", "median": TRAIN_MEDIAN, "q1": TRAIN_Q1, "q3": TRAIN_Q3, "iqr": iqr},
        "formula": "recovered = scaled_prediction * iqr + median",
        "metrics_in_lyalum_stored_scale": {"mae": mae, "rmse": rmse, "mean_residual": sum(residuals) / len(residuals)},
        "note": "LyaLum is retained in the same stored logarithmic luminosity scale used by the historical manifest.",
    }
    (OUTPUT_ROOT / "interpretation_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
