"""Read-only audit of the inputs needed for the first classification replay."""

from __future__ import annotations

import json
import sys
from hashlib import sha256
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from flaeming_revisit.paths import load_workspace_paths


def digest(path: Path) -> str:
    hasher = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def main() -> int:
    paths = load_workspace_paths(PROJECT_ROOT / "config" / "paths.local.json")
    models = []
    for candidate in paths.classification.model_candidates:
        if candidate.is_file():
            models.append(
                {
                    "path": str(candidate),
                    "size_mb": round(candidate.stat().st_size / 1024 / 1024, 2),
                    "sha256": digest(candidate),
                }
            )

    report = {
        "mode": "read_only",
        "research_root_exists": paths.research_root.is_dir(),
        "prediction_table": {
            "path": str(paths.classification.prediction_table),
            "exists": paths.classification.prediction_table.is_file(),
        },
        "test_images_root": {
            "path": str(paths.classification.test_images_root),
            "exists": paths.classification.test_images_root.is_dir(),
        },
        "saved_models_found": models,
        "next_step": "Choose one compatible saved model, then install a dedicated inference environment.",
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["research_root_exists"] and report["prediction_table"]["exists"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
