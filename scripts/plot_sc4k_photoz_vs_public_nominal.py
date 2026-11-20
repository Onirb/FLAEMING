"""Compare COSMOS photo-z with public SC4K nominal filter redshifts.

The public value is nominal for the selection filter, not a source-specific
spectroscopic measurement. This is a v2 descriptive diagnostic only.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from flaeming_revisit.paths import load_research_root

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "sc4k_photoz_vs_public_nominal_v1"
RESEARCH_ROOT = load_research_root(PROJECT / "config" / "paths.local.json")
PUBLIC = RESEARCH_ROOT / "acquired" / "selection-level-a-2026-08-22" / "SC4K_LAEs_catalogue_v1.0_Table_A1.dat"


def public_table() -> pd.DataFrame:
    rows = []
    for line in PUBLIC.read_text(encoding="utf-8").splitlines():
        if not line.lstrip().startswith("SC4K-"):
            continue
        parts = line.split()
        _, band, ending = parts[0].rsplit("-", 2)
        rows.append({"Band": band, "SC4K": int("".join(char for char in ending if char.isdigit())), "public_nominal_z": float(parts[16])})
    return pd.DataFrame(rows)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    cfg = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    historical = pd.read_pickle(Path(cfg["research_root"]) / "SC4K_COSMOS2020.pkl")
    historical = historical[["SC4K", "Band", "lp_zBEST"]].copy()
    historical["SC4K"] = pd.to_numeric(historical["SC4K"], errors="raise").astype(int)
    frame = historical.merge(public_table(), on=["Band", "SC4K"], how="inner", validate="one_to_one").dropna(subset=["lp_zBEST"])
    frame["photoz_minus_public_nominal"] = frame.lp_zBEST - frame.public_nominal_z
    RUN.mkdir(parents=True)
    frame.to_csv(RUN / "sc4k_photoz_public_nominal_rows.csv", index=False)
    by_band = frame.groupby("Band").agg(rows=("SC4K", "size"), public_nominal_z=("public_nominal_z", "first"), photoz_median=("lp_zBEST", "median"), delta_median=("photoz_minus_public_nominal", "median")).reset_index()
    by_band.to_csv(RUN / "by_band_summary.csv", index=False)

    fig, (left, right) = plt.subplots(ncols=2, figsize=(12, 5.2), gridspec_kw={"width_ratios": [1.4, 1]})
    scatter = left.scatter(frame.lp_zBEST, frame.public_nominal_z, c=frame.public_nominal_z, s=9, alpha=.52, cmap="viridis")
    left.plot([2, 6], [2, 6], "--", color="#333", linewidth=1, label="identidade")
    left.set(xlim=(2, 6), ylim=(2, 6), xlabel="lp_zBEST (COSMOS)", ylabel="redshift nominal do filtro SC4K", title="SC4K: photo-z COSMOS versus filtro de seleção")
    left.grid(alpha=.22); left.legend(loc="upper left")
    right.hist(frame.photoz_minus_public_nominal, bins=45, color="#4c78a8", edgecolor="white")
    right.axvline(0, color="#222", linestyle="--", linewidth=1)
    right.set(xlabel="lp_zBEST − z nominal", ylabel="Número de LAEs", title="Diferença descritiva")
    right.grid(alpha=.22)
    fig.colorbar(scatter, ax=left, label="z nominal")
    fig.tight_layout()
    fig.savefig(RUN / "photoz_vs_public_nominal.png", dpi=200)
    plt.close(fig)
    report = {"public_matches": int(len(frame)), "photoz_missing_excluded": int(len(historical) - len(frame)), "median_delta": float(frame.photoz_minus_public_nominal.median()), "median_absolute_delta": float(frame.photoz_minus_public_nominal.abs().median()), "interpretation": "The vertical reference is SC4K Table A1 LAE_Redshift, the nominal value associated with the selection filter. It is not an individual spectroscopic redshift, so this figure diagnoses photo-z compatibility rather than photo-z accuracy."}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
