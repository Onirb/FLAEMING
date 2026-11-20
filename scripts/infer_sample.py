"""Replay one historical FLAEMING classification prediction in read-only mode."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import tensorflow as tf
from PIL import Image

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from flaeming_revisit.paths import load_workspace_paths
from flaeming_revisit.sample import resolve_first_sample


def find_saved_model(candidates: tuple[Path, ...]) -> Path:
    for candidate in candidates:
        if candidate.is_file() and candidate.suffix.lower() in {".h5", ".keras"}:
            return candidate
    raise FileNotFoundError("Nenhum modelo completo (.h5 ou .keras) foi encontrado.")


def main() -> int:
    paths = load_workspace_paths(PROJECT_ROOT / "config" / "paths.local.json")
    sample = resolve_first_sample(
        paths.classification.prediction_table,
        paths.classification.test_images_root,
    )
    if not sample.exists or not sample.image_path:
        raise FileNotFoundError(f"Imagem da amostra não encontrada: {sample.source_file}")

    model_path = find_saved_model(paths.classification.model_candidates)
    model = tf.keras.models.load_model(model_path, compile=False)
    _, height, width, channels = model.input_shape
    if channels != 3:
        raise ValueError(f"Modelo espera {channels} canais; este script trata somente RGB.")

    with Image.open(sample.image_path) as source:
        image = source.convert("RGB").resize((width, height))
        batch = np.asarray(image, dtype=np.float32)[None, ...] / 255.0

    scores = model.predict(batch, verbose=0)[0].tolist()
    probability_nonla = float(scores[0])
    predicted_type = "NONLA" if probability_nonla >= 0.5 else "LA"
    historical_probability = float(sample.metadata["pr"])
    report = {
        "mode": "read_only_single_inference",
        "model": str(model_path),
        "model_input_shape": list(model.input_shape),
        "image": sample.image_path,
        "historical": {
            "probability_nonla": historical_probability,
            "type": sample.metadata.get("Type"),
            "true_label": sample.metadata.get("True label"),
        },
        "replayed": {
            "raw_scores": scores,
            "probability_nonla": probability_nonla,
            "type": predicted_type,
            "absolute_difference": abs(probability_nonla - historical_probability),
        },
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
