"""Verify the downloaded public selection inputs without modifying them."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from acquire_selection_level_a import acquisition_root


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def csv_summary(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        header = next(reader)
        rows = sum(1 for _ in reader)
    return {"rows": rows, "columns": header, "sha256": sha256(path)}


def sc4k_summary(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8") as stream:
        lines = list(stream)
    header_line = next(line for line in lines if line.startswith("| ID_SC4K"))
    columns = [item.strip() for item in header_line.strip().strip("|").split("|")]
    rows = sum(line.lstrip().startswith("SC4K-") for line in lines)
    return {"rows": rows, "columns": columns, "sha256": sha256(path)}


def main() -> int:
    root = acquisition_root()
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    sc4k = root / manifest["sources"]["sc4k"]["file"]
    cosmos = root / manifest["sources"]["cosmos2020_classic"]["file"]
    report = {
        "mode": "read_only_acquisition_audit",
        "root": str(root),
        "sc4k": sc4k_summary(sc4k),
        "cosmos2020_selection_columns": csv_summary(cosmos),
        "expected_cosmos_columns": [
            "id",
            "ra",
            "dec",
            "sc_ip_mag_aper3",
            "lp_zbest",
        ],
    }
    report["cosmos2020_selection_columns"]["header_matches_expected"] = (
        report["cosmos2020_selection_columns"]["columns"]
        == report["expected_cosmos_columns"]
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
