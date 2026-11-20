"""Compare a saved checkpoint with a small historical prediction sample.

This script is intentionally read-only. It establishes whether an available model is
the exact artifact behind a historical CSV, or only a compatible checkpoint.
"""

from __future__ import annotations

import argparse
import csv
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


def model_path(candidates: tuple[Path, ...]) -> Path:
    return next(path for path in candidates if path.is_file() and path.suffix.lower() in {".h5", ".keras"})


def resolve_image(test_root: Path, stored_name: str) -> Path | None:
    relative = Path(stored_name.replace("\\", "/").lstrip("/"))
    direct = test_root / relative
    if direct.is_file():
        return direct
    matches = list(test_root.rglob(relative.name))
    return matches[0] if len(matches) == 1 else None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    if args.limit < 1:
        raise ValueError("--limit deve ser positivo")

    paths = load_workspace_paths(PROJECT_ROOT / "config" / "paths.local.json")
    selected_model = model_path(paths.classification.model_candidates)
    model = tf.keras.models.load_model(selected_model, compile=False)
    _, height, width, channels = model.input_shape
    if channels != 3:
        raise ValueError("O modelo disponível não usa três canais RGB.")

    rows: list[dict[str, object]] = []
    with paths.classification.prediction_table.open("r", encoding="utf-8-sig", newline="") as stream:
        for source in csv.DictReader(stream):
            image_path = resolve_image(paths.classification.test_images_root, source["file"])
            if image_path is None:
                continue
            with Image.open(image_path) as raw:
                image = raw.convert("RGB").resize((width, height))
                batch = np.asarray(image, dtype=np.float32)[None, ...] / 255.0
            score = float(model.predict(batch, verbose=0)[0][0])
            historical = float(source["pr"])
            rows.append(
                {
                    "file": source["file"],
                    "historical_probability_nonla": historical,
                    "replayed_probability_nonla": score,
                    "absolute_difference": abs(score - historical),
                    "historical_type": source.get("Type"),
                    "replayed_type": "NONLA" if score >= 0.5 else "LA",
                }
            )
            if len(rows) >= args.limit:
                break

    if not rows:
        raise FileNotFoundError("Nenhuma imagem da tabela foi localizada.")
    differences = [row["absolute_difference"] for row in rows]
    type_matches = sum(row["historical_type"] == row["replayed_type"] for row in rows)
    report = {
        "mode": "read_only_checkpoint_comparison",
        "model": str(selected_model),
        "table": str(paths.classification.prediction_table),
        "samples_compared": len(rows),
        "mean_absolute_probability_difference": float(np.mean(differences)),
        "max_absolute_probability_difference": float(np.max(differences)),
        "type_matches": type_matches,
        "exact_historical_artifact": bool(max(differences) < 1e-6),
        "samples": rows,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
