"""Build a provenance-explicit SC4K reference table for new analyses.

This never changes historical training inputs. It keeps the historical grouped
selection stratum alongside the public nominal filter redshift and public
physical quantities from SC4K Table A1.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from flaeming_revisit.paths import load_research_root

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "sc4k_canonical_reference_metadata_v1"
RESEARCH_ROOT = load_research_root(PROJECT / "config" / "paths.local.json")
PUBLIC = RESEARCH_ROOT / "acquired" / "selection-level-a-2026-08-22" / "SC4K_LAEs_catalogue_v1.0_Table_A1.dat"


def public_table() -> pd.DataFrame:
    rows = []
    for line in PUBLIC.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("SC4K-"):
            continue
        values = line.split()
        _, band, ending = values[0].rsplit("-", 2)
        rows.append({
            "Band": band, "SC4K": int("".join(char for char in ending if char.isdigit())),
            "sc4k_public_id": values[0], "sc4k_ra": float(values[1]), "sc4k_dec": float(values[2]),
            "sc4k_selection_mb_mag": float(values[3]), "sc4k_selection_mb_mag_err": float(values[4]),
            "sc4k_selection_bb_mag": float(values[5]), "sc4k_selection_bb_mag_err": float(values[6]),
            "sc4k_lya_flux": float(values[7]), "sc4k_lya_flux_err_up": float(values[8]), "sc4k_lya_flux_err_down": float(values[9]),
            "sc4k_ew0": float(values[10]), "sc4k_ew0_err_up": float(values[11]), "sc4k_ew0_err_down": float(values[12]),
            "sc4k_lya_lum": float(values[13]), "sc4k_lya_lum_err_up": float(values[14]), "sc4k_lya_lum_err_down": float(values[15]),
            "sc4k_public_nominal_filter_redshift": float(values[16]), "sc4k_xray_detected": values[18], "sc4k_radio_detected": values[19],
        })
    return pd.DataFrame(rows)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    cfg = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    historical = pd.read_pickle(Path(cfg["research_root"]) / "SC4K_COSMOS2020.pkl")
    local_columns = [column for column in ("SC4K", "Band", "redshift", "ID", "lp_zBEST", "lp_zPDF_l68", "lp_zPDF_u68", "SC_ip_MAG_APER3") if column in historical.columns]
    historical = historical[local_columns].copy().rename(columns={"redshift": "historical_selection_stratum", "ID": "cosmos_id", "lp_zBEST": "cosmos_photoz_best", "lp_zPDF_l68": "cosmos_photoz_l68", "lp_zPDF_u68": "cosmos_photoz_u68", "SC_ip_MAG_APER3": "cosmos_i_mag_aper3"})
    historical["SC4K"] = pd.to_numeric(historical["SC4K"], errors="raise").astype(int)
    combined = historical.merge(public_table(), on=["Band", "SC4K"], how="left", validate="one_to_one")
    combined["historical_minus_public_nominal_z"] = combined.historical_selection_stratum - combined.sc4k_public_nominal_filter_redshift
    RUN.mkdir(parents=True)
    combined.to_csv(RUN / "sc4k_reference_metadata.csv", index=False)
    summary = combined.groupby("Band").agg(rows=("SC4K", "size"), historical_selection_stratum=("historical_selection_stratum", "first"), public_nominal_filter_redshift=("sc4k_public_nominal_filter_redshift", "first")).reset_index()
    summary.to_csv(RUN / "filter_reference_summary.csv", index=False)
    report = {"rows": int(len(combined)), "public_matches": int(combined.sc4k_public_id.notna().sum()), "historical_training_inputs_modified": False, "field_meaning": {"historical_selection_stratum": "Manually assigned grouped redshift label used by the historical selection/training workflow.", "sc4k_public_nominal_filter_redshift": "Nominal redshift associated with the SC4K selection filter in public Table A1; filter-level, not individual spectroscopic redshift."}}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
