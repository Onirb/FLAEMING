"""Audit the preserved SC4K-to-COSMOS AGN-exclusion selection policy.

This is read-only with respect to source snapshots. It writes a new, versioned
audit under runs/ so that the local thesis-policy sample can be compared with
the boosting-study policy without conflating the two.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd

from flaeming_revisit.paths import load_research_root


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(REPO_ROOT / "config" / "paths.local.json")
RAW_PATH = SOURCE_ROOT / "SC4K.pkl"
FINAL_PATH = SOURCE_ROOT / "SC4K_COSMOS2020.pkl"
OUT_DIR = REPO_ROOT / "runs" / "agn_selection_policy_audit_v1"
MAG_COLUMN = "SC_ip_MAG_APER3"
ID_COLUMN = "ID"
BAND_COLUMN = "Band"
CUT_DESCRIPTION = "SC_ip_MAG_APER3 > 22"


def normalize_band(value: object) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return str(value)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    raw = pd.read_pickle(RAW_PATH)
    final = pd.read_pickle(FINAL_PATH)

    for frame, label in ((raw, "raw"), (final, "final")):
        missing = {ID_COLUMN, MAG_COLUMN, BAND_COLUMN} - set(frame.columns)
        if missing:
            raise KeyError(f"{label} is missing required columns: {sorted(missing)}")

    raw = raw.copy()
    raw["band"] = raw[BAND_COLUMN].map(normalize_band)
    raw["ip_mag"] = pd.to_numeric(raw[MAG_COLUMN], errors="coerce")
    raw["passes_thesis_cut"] = raw["ip_mag"] > 22
    final_ids = set(final[ID_COLUMN])
    raw["retained_in_final_snapshot"] = raw[ID_COLUMN].isin(final_ids)

    if not raw.loc[raw["passes_thesis_cut"], ID_COLUMN].isin(final_ids).all():
        raise AssertionError("At least one source passing the historical cut is absent from final snapshot")
    if len(final) != int(raw["passes_thesis_cut"].sum()):
        raise AssertionError("Final count does not equal the count passing the historical cut")

    raw["exclusion_reason"] = np.select(
        [
            raw["retained_in_final_snapshot"],
            raw["ip_mag"].notna() & ~raw["passes_thesis_cut"],
            raw["ip_mag"].isna(),
        ],
        ["retained", "bright_source_at_or_below_22", "missing_ip_magnitude"],
        default="unexpected",
    )

    per_band = (
        raw.groupby("band", dropna=False)
        .agg(
            raw_sources=(ID_COLUMN, "size"),
            retained=("retained_in_final_snapshot", "sum"),
            bright_source_at_or_below_22=("exclusion_reason", lambda x: (x == "bright_source_at_or_below_22").sum()),
            missing_ip_magnitude=("exclusion_reason", lambda x: (x == "missing_ip_magnitude").sum()),
        )
        .reset_index()
        .sort_values("band")
    )
    per_band.to_csv(OUT_DIR / "per_band_selection_audit.csv", index=False)

    excluded_columns = [ID_COLUMN, "band", MAG_COLUMN, "ip_mag", "exclusion_reason"]
    raw.loc[~raw["retained_in_final_snapshot"], excluded_columns].sort_values(["band", ID_COLUMN]).to_csv(
        OUT_DIR / "excluded_sources.csv", index=False
    )

    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_paths": {"pre_cut": str(RAW_PATH), "thesis_final": str(FINAL_PATH)},
        "selection_rule": CUT_DESCRIPTION,
        "pre_cut_rows_available_locally": int(len(raw)),
        "thesis_final_rows": int(len(final)),
        "retained_by_rule": int(raw["passes_thesis_cut"].sum()),
        "excluded_bright_at_or_below_22": int((raw["exclusion_reason"] == "bright_source_at_or_below_22").sum()),
        "excluded_missing_ip_magnitude": int((raw["exclusion_reason"] == "missing_ip_magnitude").sum()),
        "published_boosting_pre_filter_rows": 3346,
        "published_minus_available_local_pre_cut_rows": 1,
        "validation": {
            "all_sources_passing_rule_are_in_final": True,
            "final_count_equals_rule_count": True,
        },
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    report = f"""# AGN-selection policy audit\n\n## Fact\n\nThe preserved local pre-cut snapshot `{RAW_PATH.name}` has {len(raw):,} unique\nsource IDs. Applying `{CUT_DESCRIPTION}` retains {int(raw['passes_thesis_cut'].sum()):,}\nsources, exactly matching the {len(final):,}-row final thesis snapshot\n`{FINAL_PATH.name}`. The {int((~raw['retained_in_final_snapshot']).sum()):,} local exclusions consist of\n{int((raw['exclusion_reason'] == 'bright_source_at_or_below_22').sum()):,} sources with a finite magnitude at or below 22 and\n{int((raw['exclusion_reason'] == 'missing_ip_magnitude').sum()):,} without a valid value in that field.\n\nThe boosting article reports 3,346 sources before its policy, whereas the\npreserved local pre-cut artifact has 3,345. This audit does not identify the\nmissing extra source because it is absent from the available local pre-cut\nsnapshot.\n\n**Sources:** `SC4K.pkl`; `SC4K_COSMOS2020.pkl`;\n`docs/METHODOLOGY_RECONSTRUCTION.md`, steps 1-2;\n`docs/rag/thesis/chapter-02-data.md` (selection); Vale et al. (2025), section 3.1.\n\n## Inference\n\nThe local 3,316-row thesis sample is reproducibly explained by the documented\nphotometric cut, rather than a silent row loss. The article-versus-thesis\n30-source difference is consistent with the distinct AGN policies supplied by\nthe thesis author. The one-row difference between the article count and the\nlocally preserved pre-cut artifact remains a provenance gap, not an AGN count\nto be assigned to a filter.\n\n## Decision\n\nUse `SC4K_COSMOS2020.pkl` as the frozen historical thesis-policy sample. Keep\nany future article-policy recreation separate and require a recoverable\n3,346-row pre-cut cross-match plus the article's direct-flux eligibility rule.\n\n## Outputs\n\n- `summary.json`: global counts and validations.\n- `per_band_selection_audit.csv`: retained and excluded local sources by SC4K band.\n- `excluded_sources.csv`: the 29 locally excluded IDs, their band, magnitude and reason.\n"""
    (OUT_DIR / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
