"""Resolve one historical test sample, without loading TensorFlow or any model."""

from __future__ import annotations

import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from flaeming_revisit.paths import load_workspace_paths
from flaeming_revisit.sample import resolve_first_sample, sample_to_dict


def main() -> int:
    paths = load_workspace_paths(PROJECT_ROOT / "config" / "paths.local.json")
    sample = resolve_first_sample(
        paths.classification.prediction_table,
        paths.classification.test_images_root,
    )
    print(json.dumps(sample_to_dict(sample), indent=2, ensure_ascii=False))
    return 0 if sample.exists else 1


if __name__ == "__main__":
    raise SystemExit(main())
