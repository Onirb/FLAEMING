"""Prepare immutable manifests for a 32x32 thesis-protocol reconstruction.

This script reads the recovered snapshot and writes a new experiment directory
inside the revisit project. It never modifies the source images or models.
"""

from __future__ import annotations

import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from acquire_selection_level_a import config_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_NAME = "thesis_32x32_reconstruction_v1"
SPLITS = ("train", "validation", "test")
CLASSES = ("COSMOS", "SC4K")
EXPECTED_COUNTS = {
    "train": {"COSMOS": 2389, "SC4K": 2389},
    "validation": {"COSMOS": 597, "SC4K": 597},
    "test": {"COSMOS": 331, "SC4K": 331},
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    source_root = config_root() / "data" / "32x32"
    run_root = PROJECT_ROOT / "runs" / RUN_NAME
    if run_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {run_root}")

    records: list[dict[str, str | int]] = []
    observed_counts: dict[str, dict[str, int]] = {}
    for split in SPLITS:
        observed_counts[split] = {}
        for source_class in CLASSES:
            directory = source_root / split / source_class
            files = sorted(path for path in directory.iterdir() if path.is_file())
            observed_counts[split][source_class] = len(files)
            expected = EXPECTED_COUNTS[split][source_class]
            if len(files) != expected:
                raise ValueError(f"{directory}: expected {expected}, found {len(files)}")
            for path in files:
                records.append(
                    {
                        "split": split,
                        "source_class": source_class,
                        "label": 0 if source_class == "COSMOS" else 1,
                        "relative_path": str(path.relative_to(source_root)).replace("\\", "/"),
                        "sha256": sha256(path),
                    }
                )

    if len({record["sha256"] for record in records}) != len(records):
        raise ValueError("Source changed: exact duplicate content detected")

    run_root.mkdir(parents=True)
    manifest_path = run_root / "image_manifest.csv"
    with manifest_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)

    contract = {
        "schema_version": "1.0",
        "run_name": RUN_NAME,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "kind": "documented_reconstruction_not_exact_checkpoint_replay",
        "source_root": str(source_root),
        "source_is_read_only": True,
        "representation": {
            "bands": {"blue": "g+", "green": "r+", "red": "i+"},
            "image_shape": [32, 32, 3],
            "rescale": "1/255",
        },
        "classes": {"COSMOS": {"label": 0, "meaning": "nLAE"}, "SC4K": {"label": 1, "meaning": "LAE"}},
        "splits": observed_counts,
        "seed": 20260822,
        "architecture_contract": {
            "conv_blocks": [[32, [5, 5]], [64, [5, 5]]],
            "l2_regularization": 0.001,
            "dropout": 0.5,
            "dense_units": 128,
            "output": "two_class_softmax",
            "loss": "binary_crossentropy",
            "optimizer": "adam",
            "early_stopping": "validation_loss_restore_best_weights",
        },
        "outputs": {
            "manifest": manifest_path.name,
            "training_history": "reserved/training_history.json",
            "metrics": "reserved/test_metrics.json",
            "predictions": "reserved/test_predictions.csv",
            "model": "reserved/model.keras",
        },
        "limitations": [
            "The original models/32x32MODEL.h5 checkpoint is absent.",
            "This run must not be described as an exact replay of thesis-era weights.",
        ],
    }
    (run_root / "reconstruction_contract.json").write_text(
        json.dumps(contract, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"run_root": str(run_root), "records": len(records), "splits": observed_counts}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
