"""Read-only availability and WCS-header audit for z+ cutouts in frozen GRI split."""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

try:
    from astropy.io import fits
except ModuleNotFoundError:
    fits = None

from train_controlled_32x32_baseline import read_manifest
from flaeming_revisit.paths import load_research_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(PROJECT_ROOT / "config" / "paths.local.json")
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_zp_feasibility_audit_v2"
ZP_DIRECTORIES = {
    "COSMOS": SOURCE_ROOT / "data" / "zp" / "CSNONLA" / "REDSHIFT 2 -6",
    "SC4K": SOURCE_ROOT / "data" / "zp" / "crossmatch",
}
INDEX = re.compile(r"^(?P<index>\d+)_")
WCS_KEYS = ("NAXIS1", "NAXIS2", "CRPIX1", "CRPIX2", "CRVAL1", "CRVAL2", "CTYPE1", "CTYPE2")


def source_index(row: dict[str, str]) -> str:
    match = INDEX.match(Path(row["relative_path"]).name)
    if not match:
        raise ValueError(f"Cannot extract historical cutout index: {row['relative_path']}")
    return match.group("index")


def index_files(directory: Path) -> dict[str, list[Path]]:
    result: dict[str, list[Path]] = defaultdict(list)
    for path in directory.glob("*.fits"):
        match = INDEX.match(path.name)
        if match:
            result[match.group("index")].append(path)
    return result


def header_status(path: Path) -> tuple[str, str, str]:
    if fits is None:
        return "dependency_unavailable", "", "astropy is not installed in the local project environment"
    try:
        header = fits.getheader(path, memmap=True)
    except Exception as error:  # audit records malformed/unreadable files rather than failing silently
        return "unreadable", "", f"{type(error).__name__}: {error}"
    missing = [key for key in WCS_KEYS if key not in header]
    shape = f"{header.get('NAXIS1', '')}x{header.get('NAXIS2', '')}"
    return ("wcs_complete" if not missing else "wcs_keys_missing", shape, ";".join(missing))


def main() -> int:
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing audit: {RUN_ROOT}")
    rows = read_manifest()
    lookup = {source_class: index_files(directory) for source_class, directory in ZP_DIRECTORIES.items()}
    report_rows: list[dict[str, str]] = []
    for row in rows:
        cutout_index = source_index(row)
        candidates = lookup[row["source_class"]].get(cutout_index, [])
        status = "missing" if not candidates else "multiple" if len(candidates) > 1 else "present"
        selected = candidates[0] if len(candidates) == 1 else None
        wcs_status, shape, detail = header_status(selected) if selected else ("not_checked", "", "")
        report_rows.append(
            {
                "split": row["split"],
                "source_class": row["source_class"],
                "source_id": row["source_id"],
                "rgb_relative_path": row["relative_path"],
                "historical_cutout_index": cutout_index,
                "zp_status": status,
                "zp_path": str(selected) if selected else "",
                "wcs_status": wcs_status,
                "shape": shape,
                "detail": detail,
            }
        )
    RUN_ROOT.mkdir(parents=True)
    fields = list(report_rows[0])
    with (RUN_ROOT / "per_source.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(report_rows)
    summary = {
        "kind": "read_only_zp_cutout_feasibility_audit",
        "source_manifest": "controlled_32x32_split_v1",
        "source_snapshot": str(SOURCE_ROOT),
        "zp_directories": {name: str(path) for name, path in ZP_DIRECTORIES.items()},
        "manifest_rows": len(report_rows),
        "by_class": {name: dict(Counter(row["zp_status"] for row in report_rows if row["source_class"] == name)) for name in ZP_DIRECTORIES},
        "by_wcs_status": dict(Counter(row["wcs_status"] for row in report_rows)),
        "by_shape": dict(Counter(row["shape"] for row in report_rows if row["shape"])),
        "missing_or_ambiguous": sum(row["zp_status"] != "present" for row in report_rows),
        "wcs_validation": "completed" if fits is not None else "pending: astropy unavailable",
        "read_only": True,
    }
    (RUN_ROOT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
