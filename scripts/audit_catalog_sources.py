"""Audit FLAEMING source and derived catalogues without modifying them."""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
ID_CANDIDATES = ("IDCOSMOS", "ID", "ID_COSMOS", "COSMOS_ID")


def find_id_column(columns: list[str]) -> str | None:
    return next((name for name in ID_CANDIDATES if name in columns), None)


def csv_summary(path: Path) -> dict[str, object]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        sample = stream.read(16_384)
    header_line = sample.splitlines()[0]
    delimiter = max((",", ";", "\t"), key=header_line.count)
    columns = next(csv.reader([header_line], delimiter=delimiter))
    count = 0
    for chunk in pd.read_csv(
        path,
        sep=delimiter,
        usecols=[0],
        chunksize=100_000,
        low_memory=False,
    ):
        count += len(chunk)
    return {
        "kind": "csv",
        "delimiter": delimiter,
        "rows": count,
        "columns": len(columns),
        "id_column": find_id_column(columns),
        "key_columns": [name for name in columns if name in {"ID", "IDCOSMOS", "SC4K", "RAdeg", "DEdeg", "ALPHA_J2000", "DELTA_J2000", "redshift", "EW0", "EWlog", "LyaLum", "FILENAME"}],
    }


def pickle_summary(path: Path) -> tuple[dict[str, object], pd.DataFrame]:
    frame = pd.read_pickle(path)
    if not isinstance(frame, pd.DataFrame):
        raise TypeError(f"{path.name} não contém um DataFrame pandas")
    columns = [str(name) for name in frame.columns]
    return (
        {
            "kind": "pickle_dataframe",
            "rows": len(frame),
            "columns": len(columns),
            "id_column": find_id_column(columns),
            "key_columns": [name for name in columns if name in {"ID", "IDCOSMOS", "SC4K", "RAdeg", "DEdeg", "ALPHA_J2000", "DELTA_J2000", "redshift", "EW0", "EWlog", "LyaLum", "FILENAME"}],
        },
        frame,
    )


def csv_id_set(path: Path, column: str) -> set[str]:
    values: set[str] = set()
    for chunk in pd.read_csv(path, usecols=[column], chunksize=100_000, low_memory=False):
        values.update(chunk[column].dropna().astype(str))
    return values


def main() -> int:
    config = json.loads((PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    root = Path(config["research_root"])
    sources = {
        "cosmos_csv": root / "cosmos2020" / "COSMOS2020.csv",
        "sc4k_csv": root / "SC4K.csv",
        "cosmos_pickle": root / "COSMOS2020.pkl",
        "sc4k_pickle": root / "SC4K.pkl",
        "nonlae_sample": root / "sample.pkl",
        "sc4k_cosmos_crossmatch": root / "SC4K_COSMOS2020.pkl",
        "regression_manifest": root / "data" / "REGRESSION" / "tables" / "PredictionDATAFRAME.csv",
    }
    summaries: dict[str, dict[str, object]] = {}
    frames: dict[str, pd.DataFrame] = {}
    for name, path in sources.items():
        if not path.is_file():
            summaries[name] = {"exists": False}
            continue
        if path.suffix.lower() == ".pkl":
            summary, frame = pickle_summary(path)
            frames[name] = frame
        else:
            summary = csv_summary(path)
        summaries[name] = {"exists": True, "path": str(path), **summary}

    relationships: dict[str, object] = {}
    cosmos_csv = sources["cosmos_csv"]
    cosmos_pickle = frames.get("cosmos_pickle")
    sample = frames.get("nonlae_sample")
    crossmatch = frames.get("sc4k_cosmos_crossmatch")
    if cosmos_pickle is not None and sample is not None and crossmatch is not None:
        csv_ids = csv_id_set(cosmos_csv, "ID")
        prediction_ids = set(cosmos_pickle["ID"].dropna().astype(str))
        sample_ids = set(sample["ID"].dropna().astype(str))
        crossmatch_ids = set(crossmatch["ID"].dropna().astype(str))
        relationships = {
            "crossmatch_lae_ids_in_cosmos_csv": len(crossmatch_ids & csv_ids),
            "nonlae_sample_ids_in_cosmos_csv": len(sample_ids & csv_ids),
            "prediction_pickle_ids_in_cosmos_csv": len(prediction_ids & csv_ids),
            "crossmatch_lae_ids_in_prediction_pickle": len(crossmatch_ids & prediction_ids),
            "nonlae_sample_ids_in_prediction_pickle": len(sample_ids & prediction_ids),
            "cosmos_csv_rows_not_in_prediction_pickle": len(csv_ids - prediction_ids),
        }

    print(
        json.dumps(
            {
                "mode": "read_only_catalog_audit",
                "catalogues": summaries,
                "relationships": relationships,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
