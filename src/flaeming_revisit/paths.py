"""Local path configuration, deliberately separate from source data."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ClassificationPaths:
    prediction_table: Path
    test_images_root: Path
    model_candidates: tuple[Path, ...]


@dataclass(frozen=True)
class WorkspacePaths:
    research_root: Path
    classification: ClassificationPaths


def load_research_root(config_path: Path) -> Path:
    """Return the machine-local read-only source root from an ignored config."""

    payload = json.loads(config_path.read_text(encoding="utf-8"))
    try:
        return Path(payload["research_root"])
    except KeyError as error:
        raise ValueError(f"Missing research_root in {config_path}") from error


def load_workspace_paths(config_path: Path) -> WorkspacePaths:
    """Read local configuration without touching the research source tree."""
    payload = json.loads(config_path.read_text(encoding="utf-8"))
    root = load_research_root(config_path)
    classification = payload["classification"]
    return WorkspacePaths(
        research_root=root,
        classification=ClassificationPaths(
            prediction_table=root / classification["prediction_table"],
            test_images_root=root / classification["test_images_root"],
            model_candidates=tuple(root / item for item in classification["model_candidates"]),
        ),
    )
