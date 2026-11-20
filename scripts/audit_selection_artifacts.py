"""Read-only audit of the saved FLAEMING selection intermediates."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def frame_summary(path: Path) -> tuple[dict[str, object], pd.DataFrame]:
    frame = pd.read_pickle(path)
    if not isinstance(frame, pd.DataFrame):
        raise TypeError(f"{path.name} does not contain a pandas DataFrame")
    return {
        "rows": len(frame),
        "columns": len(frame.columns),
        "id_column": "ID" if "ID" in frame.columns else None,
    }, frame


def ids(frame: pd.DataFrame) -> set[str]:
    if "ID" not in frame.columns:
        return set()
    return set(frame["ID"].dropna().astype(str))


def main() -> int:
    config = json.loads(
        (PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8")
    )
    root = Path(config["research_root"])
    artifacts = {
        "cosmos_after_initial_photoz_filter": root / "COSMOS_IP_REDSHIFT.pkl",
        "final_lae_crossmatch": root / "SC4K_COSMOS2020.pkl",
        "balanced_nonlae_sample": root / "sample.pkl",
        **{
            f"nonlae_perturbation_{number}": root / f"sample_{number}.pkl"
            for number in range(2, 7)
        },
    }
    frames: dict[str, pd.DataFrame] = {}
    summaries: dict[str, object] = {}
    for name, path in artifacts.items():
        if not path.is_file():
            summaries[name] = {"exists": False}
            continue
        summary, frame = frame_summary(path)
        frames[name] = frame
        summaries[name] = {"exists": True, "path": str(path), **summary}

    crossmatch_paths = {
        "crossmatch_csv_root": root / "Crossmatch.csv",
        "crossmatch_csv_sc4k_tables": root / "SC4K TABLES" / "Crossmatch.csv",
    }
    crossmatch_frames: dict[str, pd.DataFrame] = {}
    for name, path in crossmatch_paths.items():
        if not path.is_file():
            summaries[name] = {"exists": False}
            continue
        frame = pd.read_csv(path, low_memory=False)
        crossmatch_frames[name] = frame
        summaries[name] = {
            "exists": True,
            "path": str(path),
            "rows": len(frame),
            "columns": len(frame.columns),
            "id_column": "ID" if "ID" in frame.columns else None,
        }

    final_ids = ids(frames.get("final_lae_crossmatch", pd.DataFrame()))
    relationships: dict[str, object] = {
        "expected_raw_inputs": {
            "cosmos_fits": (root / "cosmos2020" / "COSMOS2020_CLASSIC_R1_v2.1_p3.fits").is_file(),
            "crossmatch_fits": (root / "cosmos2020" / "CROSSMATCH2020").is_file(),
        }
    }
    for name, frame in crossmatch_frames.items():
        crossmatch_ids = ids(frame)
        relationships[f"{name}_matches_final_lae_id_set"] = crossmatch_ids == final_ids
        relationships[f"{name}_id_count"] = len(crossmatch_ids)
        relationships[f"{name}_contains_all_final_lae_ids"] = final_ids <= crossmatch_ids
        relationships[f"{name}_ids_removed_before_final_selection"] = len(
            crossmatch_ids - final_ids
        )
        relationships[f"{name}_final_ids_not_present"] = len(final_ids - crossmatch_ids)

    sample_names = [
        "balanced_nonlae_sample",
        *[f"nonlae_perturbation_{number}" for number in range(2, 7)],
    ]
    sample_overlap: dict[str, int] = {}
    for index, left_name in enumerate(sample_names):
        left = ids(frames.get(left_name, pd.DataFrame()))
        for right_name in sample_names[index + 1:]:
            right = ids(frames.get(right_name, pd.DataFrame()))
            sample_overlap[f"{left_name}__{right_name}"] = len(left & right)
    relationships["nonlae_sample_pairwise_id_overlap"] = sample_overlap

    print(
        json.dumps(
            {
                "mode": "read_only_selection_audit",
                "artifacts": summaries,
                "relationships": relationships,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
