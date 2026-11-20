"""Rebuild the FLAEMING SC4K/COSMOS positional match from Level A inputs.

This produces new derived files below the acquisition directory and never
changes the historical snapshot. It implements nearest, mutual (best symmetric)
matching on the unit sphere with a one-arcsecond upper bound, followed by the
two i-band cuts recorded in SELECTION.ipynb.
"""

from __future__ import annotations

import json
import math

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

from acquire_selection_level_a import acquisition_root, config_root

ARCSECOND_TO_CHORD = 2.0 * math.sin(math.radians(1.0 / 3600.0) / 2.0)
SC4K_COLUMNS = [
    "ID_SC4K", "ra", "dec", "MB_mag", "MB_mag_err", "BB_mag", "BB_mag_err",
    "Flux", "Flux_err_up", "Flux_err_down", "EW_0", "EW_0_err_up",
    "EW_0_err_down", "Lya_Lum", "Lya_lum_err_up", "Lya_lum_err_down",
    "LAE_Redshift", "C_COSMOS_LEGACY_COVERAGE", "XRAY_DETECTED",
    "RADIO_DETECTED",
]


def unit_vectors(ra_deg: np.ndarray, dec_deg: np.ndarray) -> np.ndarray:
    ra = np.deg2rad(ra_deg)
    dec = np.deg2rad(dec_deg)
    return np.column_stack(
        (np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec))
    )


def chord_to_arcsec(chord: np.ndarray) -> np.ndarray:
    return np.rad2deg(2.0 * np.arcsin(np.minimum(chord, 2.0) / 2.0)) * 3600.0


def main() -> int:
    root = acquisition_root()
    output = root / "generated" / "mutual-1arcsec"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.mkdir(parents=True)

    sc4k = pd.read_csv(
        root / "SC4K_LAEs_catalogue_v1.0_Table_A1.dat",
        sep=r"\s+",
        skiprows=10,
        names=SC4K_COLUMNS,
        usecols=range(len(SC4K_COLUMNS)),
    )
    cosmos = pd.read_csv(root / "COSMOS2020_CLASSIC_selection_columns.csv")
    sc4k_vectors = unit_vectors(sc4k["ra"].to_numpy(), sc4k["dec"].to_numpy())
    cosmos_vectors = unit_vectors(cosmos["ra"].to_numpy(), cosmos["dec"].to_numpy())
    cosmos_tree = cKDTree(cosmos_vectors)
    sc4k_tree = cKDTree(sc4k_vectors)
    distances, cosmos_index = cosmos_tree.query(
        sc4k_vectors, distance_upper_bound=ARCSECOND_TO_CHORD
    )
    valid = np.isfinite(distances) & (cosmos_index < len(cosmos))
    reverse_index = np.full(len(sc4k), -1, dtype=int)
    reverse_index[valid] = sc4k_tree.query(
        cosmos_vectors[cosmos_index[valid]], distance_upper_bound=ARCSECOND_TO_CHORD
    )[1]
    mutual = valid & (reverse_index == np.arange(len(sc4k)))
    matches = sc4k.loc[
        mutual, ["ID_SC4K", "ra", "dec", "LAE_Redshift"]
    ].reset_index(drop=True)
    matched_cosmos = cosmos.iloc[cosmos_index[mutual]].reset_index(drop=True)
    matches = pd.concat([matches, matched_cosmos], axis=1)
    matches["separation_arcsec"] = chord_to_arcsec(distances[mutual])
    match_path = output / "crossmatch_mutual_1arcsec.csv"
    matches.to_csv(match_path, index=False)

    ip_selection = matches[
        matches["sc_ip_mag_aper3"].between(0, 40, inclusive="neither")
    ]
    final_cut = ip_selection[
        ip_selection["sc_ip_mag_aper3"].between(22, 40, inclusive="neither")
    ]
    ip_selection.to_csv(output / "crossmatch_ip_selection.csv", index=False)
    final_cut.to_csv(output / "crossmatch_ip_mag_gt_22.csv", index=False)

    preserved = pd.read_pickle(config_root() / "SC4K_COSMOS2020.pkl")
    preserved_ids = set(preserved["ID"].astype(str))
    final_ids = set(final_cut["id"].astype(str))
    report = {
        "mode": "derived_rebuild_from_public_level_a",
        "matching": {
            "method": "mutual nearest neighbour on unit sphere",
            "maximum_separation_arcsec": 1.0,
            "sc4k_sources": len(sc4k),
            "current_cosmos_sources": len(cosmos),
            "nearest_matches_within_1arcsec": int(valid.sum()),
            "mutual_matches_within_1arcsec": int(mutual.sum()),
        },
        "cuts": {
            "ip_mag_gt_0_lt_40": len(ip_selection),
            "ip_mag_gt_22_lt_40": len(final_cut),
        },
        "comparison_to_preserved_final_set": {
            "preserved_rows": len(preserved),
            "shared_ids": len(final_ids & preserved_ids),
            "new_rebuild_only_ids": len(final_ids - preserved_ids),
            "preserved_only_ids": len(preserved_ids - final_ids),
        },
        "outputs": {
            "all_mutual_matches": str(match_path),
            "ip_selection": str(output / "crossmatch_ip_selection.csv"),
            "final_cut": str(output / "crossmatch_ip_mag_gt_22.csv"),
        },
        "warning": (
            "The current IRSA service export has 1,721,541 rows, while the "
            "historical release documentation reports 1,720,700. This is a "
            "current-source rebuild, not yet an exact archival replay."
        ),
    }
    (output / "summary.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
