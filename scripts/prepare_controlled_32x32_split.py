"""Create a deterministic ID-based 32x32 split for Track B.

This only reads the recovered image tree and writes manifests under a new run
directory. It does not copy, move, rename or alter research-snapshot files.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from acquire_selection_level_a import config_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_NAME = "controlled_32x32_split_v1"
SEED = "20260824"
SOURCE_SPLITS = ("train", "validation", "test")
CLASSES = ("COSMOS", "SC4K")
RATIOS = {"train": 0.72, "validation": 0.18, "test": 0.10}
FILENAME_ID = re.compile(r"^\d+_(\d+)_")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def stable_order(source_class: str, source_id: str) -> str:
    return hashlib.sha256(f"{SEED}:{source_class}:{source_id}".encode("utf-8")).hexdigest()


def split_records(records: list[dict[str, str | int]]) -> None:
    records.sort(key=lambda record: str(record["stable_key"]))
    count = len(records)
    train_count = round(count * RATIOS["train"])
    validation_count = round(count * RATIOS["validation"])
    for index, record in enumerate(records):
        if index < train_count:
            record["split"] = "train"
        elif index < train_count + validation_count:
            record["split"] = "validation"
        else:
            record["split"] = "test"


def main() -> int:
    source_root = config_root() / "data" / "32x32"
    run_root = PROJECT_ROOT / "runs" / RUN_NAME
    if run_root.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {run_root}")

    by_class: dict[str, list[dict[str, str | int]]] = {source_class: [] for source_class in CLASSES}
    seen_ids: set[tuple[str, str]] = set()
    for source_split in SOURCE_SPLITS:
        for source_class in CLASSES:
            directory = source_root / source_split / source_class
            for path in sorted(directory.glob("*.jpg")):
                match = FILENAME_ID.match(path.name)
                if not match:
                    raise ValueError(f"Cannot recover source ID from filename: {path.name}")
                source_id = match.group(1)
                identity = (source_class, source_id)
                if identity in seen_ids:
                    raise ValueError(f"Duplicate source identifier across image tree: {identity}")
                seen_ids.add(identity)
                by_class[source_class].append(
                    {
                        "source_class": source_class,
                        "label": 0 if source_class == "COSMOS" else 1,
                        "source_id": source_id,
                        "source_split": source_split,
                        "relative_path": str(path.relative_to(source_root)).replace("\\", "/"),
                        "sha256": sha256(path),
                        "stable_key": stable_order(source_class, source_id),
                    }
                )

    for records in by_class.values():
        split_records(records)
    records = sorted((record for items in by_class.values() for record in items), key=lambda record: (str(record["split"]), int(record["label"]), str(record["stable_key"])))
    summary = {
        split: {source_class: sum(record["split"] == split for record in by_class[source_class]) for source_class in CLASSES}
        for split in RATIOS
    }
    run_root.mkdir(parents=True)
    with (run_root / "image_manifest.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["split", "source_class", "label", "source_id", "source_split", "relative_path", "sha256", "stable_key"])
        writer.writeheader()
        writer.writerows(records)
    contract = {
        "schema_version": "1.0",
        "kind": "controlled_extension_input_split",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "seed": SEED,
        "source_root": str(source_root),
        "source_is_read_only": True,
        "identity": "source_class + source_id parsed from image filename",
        "ordering": "SHA-256(seed:source_class:source_id)",
        "target_ratios": RATIOS,
        "observed_counts": summary,
        "representation": "thesis-format GRI RGB 32x32",
        "next_step": "Train a new model from this manifest only; do not reuse thesis-era metrics as baseline claims.",
    }
    (run_root / "split_contract.json").write_text(json.dumps(contract, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run_root": str(run_root), "records": len(records), "counts": summary}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
