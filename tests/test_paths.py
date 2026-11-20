import json
from pathlib import Path

import pytest

from flaeming_revisit.paths import load_research_root, load_workspace_paths


def write_config(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload), encoding="utf-8")


def test_loads_portable_research_root_and_classification_paths(tmp_path: Path) -> None:
    config = tmp_path / "paths.local.json"
    write_config(
        config,
        {
            "research_root": "D:/research/FLAEMING",
            "classification": {
                "prediction_table": "predictions.csv",
                "test_images_root": "images/test",
                "model_candidates": ["models/model.keras"],
            },
        },
    )

    root = load_research_root(config)
    workspace = load_workspace_paths(config)

    assert root == Path("D:/research/FLAEMING")
    assert workspace.classification.prediction_table == root / "predictions.csv"
    assert workspace.classification.model_candidates == (root / "models/model.keras",)


def test_missing_research_root_has_clear_error(tmp_path: Path) -> None:
    config = tmp_path / "paths.local.json"
    write_config(config, {"classification": {}})

    with pytest.raises(ValueError, match="Missing research_root"):
        load_research_root(config)
