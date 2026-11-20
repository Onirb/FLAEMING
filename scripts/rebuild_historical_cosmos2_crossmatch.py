"""Rebuild the historical SC4K--COSMOS cross-match from preserved raw tables.

Inputs are read-only. This creates a versioned derivative to test whether the
locally preserved COSMOS2 catalogue can recover the historical pre-AGN sample.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

from flaeming_revisit.paths import load_research_root


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(REPO_ROOT / "config" / "paths.local.json")
COSMOS_PATH = SOURCE_ROOT / "cosmos2020" / "COSMOS2.csv"
SC4K_PATH = SOURCE_ROOT / "SC4K TABLES" / "tablea1.pkl"
HISTORICAL_FINAL_PATH = SOURCE_ROOT / "SC4K_COSMOS2020.pkl"
OUT_DIR = REPO_ROOT / "runs" / "historical_cosmos2_crossmatch_v1"
ARCSEC_PER_RADIAN = 206264.80624709636
MAX_SEPARATION_ARCSEC = 1.0
COSMOS_COLUMNS = ["ID", "ALPHA_J2000", "DELTA_J2000", "SC_ip_MAG_APER3", "lp_zBEST"]


def unit_vectors(ra_deg: np.ndarray, dec_deg: np.ndarray) -> np.ndarray:
    ra = np.deg2rad(ra_deg)
    dec = np.deg2rad(dec_deg)
    return np.column_stack((np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)))


def chord_to_arcsec(distance: np.ndarray) -> np.ndarray:
    return 2.0 * np.arcsin(np.clip(distance / 2.0, 0.0, 1.0)) * ARCSEC_PER_RADIAN


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    sc4k = pd.read_pickle(SC4K_PATH).copy()
    cosmos = pd.read_csv(COSMOS_PATH, usecols=COSMOS_COLUMNS)
    cosmos = cosmos.dropna(subset=["ALPHA_J2000", "DELTA_J2000"]).reset_index(drop=True)

    sc4k_vec = unit_vectors(sc4k["ALPHA_J2000"].to_numpy(), sc4k["DELTA_J2000"].to_numpy())
    cosmos_vec = unit_vectors(cosmos["ALPHA_J2000"].to_numpy(), cosmos["DELTA_J2000"].to_numpy())
    cosmos_tree = cKDTree(cosmos_vec)
    sc4k_tree = cKDTree(sc4k_vec)

    distance, cosmos_index = cosmos_tree.query(sc4k_vec, k=1)
    separation_arcsec = chord_to_arcsec(distance)
    nearest_sc4k_for_cosmos = sc4k_tree.query(cosmos_vec, k=1)[1]
    sc4k_index = np.arange(len(sc4k))
    mutual = (separation_arcsec <= MAX_SEPARATION_ARCSEC) & (nearest_sc4k_for_cosmos[cosmos_index] == sc4k_index)

    selected_sc4k = sc4k.loc[mutual, ["ID_SC4K", "ALPHA_J2000", "DELTA_J2000", "BAND"]].reset_index(drop=True)
    selected_cosmos = cosmos.iloc[cosmos_index[mutual]].reset_index(drop=True)
    matches = pd.concat([selected_sc4k, selected_cosmos], axis=1)
    matches["separation_arcsec"] = separation_arcsec[mutual]
    matches = matches.rename(columns={"ID": "COSMOS_ID", "ALPHA_J2000": "SC4K_RA", "DELTA_J2000": "SC4K_DEC"})

    ip_mag = pd.to_numeric(matches["SC_ip_MAG_APER3"], errors="coerce")
    matches["passes_ip_validity"] = ip_mag.gt(0) & ip_mag.lt(40)
    matches["passes_thesis_agn_cut"] = ip_mag.gt(22) & ip_mag.lt(40)
    matches.to_csv(OUT_DIR / "crossmatch_mutual_1arcsec.csv", index=False)
    matches.loc[matches["passes_thesis_agn_cut"]].to_csv(OUT_DIR / "crossmatch_ip_mag_gt_22.csv", index=False)

    historical_final = pd.read_pickle(HISTORICAL_FINAL_PATH)
    rebuilt_ids = set(matches.loc[matches["passes_thesis_agn_cut"], "COSMOS_ID"])
    final_ids = set(historical_final["ID"])
    comparison = pd.DataFrame(
        {
            "category": ["shared", "rebuild_only", "historical_final_only"],
            "count": [len(rebuilt_ids & final_ids), len(rebuilt_ids - final_ids), len(final_ids - rebuilt_ids)],
        }
    )
    comparison.to_csv(OUT_DIR / "comparison_to_historical_final.csv", index=False)

    per_band = (
        matches.assign(BAND=matches["BAND"].astype(str))
        .groupby("BAND", dropna=False)
        .agg(
            mutual_matches=("COSMOS_ID", "size"),
            ip_valid=("passes_ip_validity", "sum"),
            thesis_cut=("passes_thesis_agn_cut", "sum"),
        )
        .reset_index()
        .sort_values("BAND")
    )
    per_band.to_csv(OUT_DIR / "per_band_counts.csv", index=False)

    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "sources": {
            "cosmos2_csv": {"path": str(COSMOS_PATH), "bytes": COSMOS_PATH.stat().st_size},
            "sc4k_tablea1": {"path": str(SC4K_PATH), "bytes": SC4K_PATH.stat().st_size},
        },
        "method": "mutual nearest neighbour on unit sphere",
        "max_separation_arcsec": MAX_SEPARATION_ARCSEC,
        "sc4k_sources": int(len(sc4k)),
        "cosmos_sources_loaded": int(len(cosmos)),
        "mutual_matches": int(len(matches)),
        "ip_mag_gt_0_lt_40": int(matches["passes_ip_validity"].sum()),
        "ip_mag_gt_22_lt_40": int(matches["passes_thesis_agn_cut"].sum()),
        "historical_final_rows": int(len(historical_final)),
        "shared_final_ids": int(len(rebuilt_ids & final_ids)),
        "rebuild_only_final_ids": int(len(rebuilt_ids - final_ids)),
        "historical_final_only_ids": int(len(final_ids - rebuilt_ids)),
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    report = f"""# Historical COSMOS2 cross-match rebuild\n\n## Fact\n\nThis run reads the preserved raw SC4K Table A1 and historical `COSMOS2.csv`\nusing only ID, sky coordinates, `SC_ip_MAG_APER3`, and `lp_zBEST`. It applies a\nmutual nearest-neighbour sky match with a maximum separation of 1 arcsec, then\nrecords the historical i-band validity and AGN-exclusion cuts separately.\n\n**Sources:** `{SC4K_PATH}`; `{COSMOS_PATH}`; `Codes/SELECTION.ipynb`, cells\n5, 8, 13 and 19; thesis selection reconstruction.\n\n## Inference\n\nThe resulting counts are evidence about the preserved historical catalogue and\nmatching rule. They do not, by themselves, establish numerical identity with\nthe boosting article: its source-release state and its direct-flux eligibility\nrule must be compared separately.\n\n## Decision\n\nKeep this as a provenance-rebuild artifact only. Any SED comparison using this\npre-cut population must be created in a separate run and labelled with its\nAGN policy and flux-validity rule.\n"""
    (OUT_DIR / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
