"""Cross-check historical SC4K labels against the already acquired public table.

`LAE_Redshift` in SC4K Table A1 is a nominal filter-selection redshift. This
audit keeps it distinct from an individual spectroscopic redshift measurement.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from flaeming_revisit.paths import load_research_root

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "sc4k_public_redshift_audit_v1"
RESEARCH_ROOT = load_research_root(PROJECT / "config" / "paths.local.json")
PUBLIC = RESEARCH_ROOT / "acquired" / "selection-level-a-2026-08-22" / "SC4K_LAEs_catalogue_v1.0_Table_A1.dat"


def public_table(path: Path) -> pd.DataFrame:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("SC4K-"):
            continue
        parts = line.split()
        source_id = parts[0]
        prefix, band, source_number = source_id.rsplit("-", 2)
        numeric_suffix = "".join(character for character in source_number if character.isdigit())
        rows.append({"Band": band, "SC4K": int(numeric_suffix), "ID_SC4K": source_id, "LAE_Redshift": float(parts[16])})
    return pd.DataFrame(rows)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    cfg = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    historical = pd.read_pickle(Path(cfg["research_root"]) / "SC4K_COSMOS2020.pkl")
    historical = historical[["SC4K", "Band", "redshift"]].copy()
    historical["SC4K"] = pd.to_numeric(historical["SC4K"], errors="raise").astype(int)
    public = public_table(PUBLIC)
    merged = historical.merge(public, on=["Band", "SC4K"], how="left", validate="one_to_one")
    merged["label_minus_public_nominal"] = merged["redshift"] - merged["LAE_Redshift"]
    RUN.mkdir(parents=True)
    merged.to_csv(RUN / "historical_to_public_sc4k_redshift.csv", index=False)
    summary = (merged.groupby("Band", dropna=False)
               .agg(historical_rows=("SC4K", "size"), public_matches=("LAE_Redshift", "count"),
                    historical_label=("redshift", "first"), public_nominal_z=("LAE_Redshift", "first"),
                    label_minus_public_nominal=("label_minus_public_nominal", "first"))
               .reset_index())
    summary.to_csv(RUN / "by_band_summary.csv", index=False)
    report = {"historical_rows": int(len(historical)), "public_rows": int(len(public)), "matched_rows": int(merged.LAE_Redshift.notna().sum()), "unmatched_rows": int(merged.LAE_Redshift.isna().sum()), "interpretation": "LAE_Redshift is the nominal redshift recorded in the public SC4K catalogue for the selection filter. It improves the historical grouped label for filter-level analysis, but is not an individual spectroscopic redshift measurement."}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
