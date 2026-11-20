"""Probe preserved FLAEMING regression artifacts without writing to research data.

This is deliberately an *artifact probe*. Two candidate model/table pairs have
been validated against the first row of ``PredictionDATAFRAME.csv``; the EW
pair remains a historical candidate whose provenance is not yet established.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def resolve_research_image(research_root: Path, historical_path: str) -> Path:
    """Convert a historical Linux path to the immutable local data path."""

    parts = Path(historical_path.replace("\\", "/")).parts
    try:
        data_index = parts.index("data")
    except ValueError as exc:
        raise ValueError(f"Caminho histórico sem segmento data/: {historical_path}") from exc
    return research_root.joinpath(*parts[data_index:])


def first_data_row(path: Path) -> dict[str, str]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return next(csv.DictReader(stream))


def main() -> int:
    config_path = PROJECT_ROOT / "config" / "paths.local.json"
    config = json.loads(config_path.read_text(encoding="utf-8"))
    research_root = Path(config["research_root"])
    regression = config["regression"]

    prediction_row = first_data_row(research_root / regression["prediction_manifest"])
    image_path = resolve_research_image(research_root, prediction_row["FILENAME"])
    if not image_path.is_file():
        raise FileNotFoundError(f"Imagem de teste não encontrada: {image_path}")

    probes: list[dict[str, object]] = []
    for candidate in regression["candidate_pairs"]:
        model_path = research_root / candidate["model"]
        table_path = research_root / candidate["saved_output_table"]
        model = tf.keras.models.load_model(model_path, compile=False)
        _, height, width, channels = model.input_shape
        if channels != 3:
            raise ValueError(f"Modelo {model_path.name} não espera RGB.")
        with Image.open(image_path) as source:
            batch = np.asarray(
                source.convert("RGB").resize((width, height)), dtype=np.float32
            )[None, ...] / 255.0
        predicted = float(model(batch, training=False).numpy().reshape(-1)[0])
        saved_row = first_data_row(table_path)
        saved_value = float(next(iter(saved_row.values())))
        probes.append(
            {
                "target": candidate["target"],
                "model": str(model_path),
                "model_input_shape": list(model.input_shape),
                "prediction_for_first_manifest_image": predicted,
                "first_value_in_saved_output_table": saved_value,
                "absolute_difference": abs(predicted - saved_value),
                "alignment": candidate.get("alignment", "unverified"),
            }
        )

    report = {
        "mode": "read_only_regression_artifact_probe",
        "warning": (
            "Each output table lacks its own ID column. Only pairs marked verified "
            "have a numerically confirmed alignment with the manifest."
        ),
        "prediction_manifest": str(research_root / regression["prediction_manifest"]),
        "sample_id": prediction_row.get("IDCOSMOS") or prediction_row.get("ID"),
        "image": str(image_path),
        "probes": probes,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
