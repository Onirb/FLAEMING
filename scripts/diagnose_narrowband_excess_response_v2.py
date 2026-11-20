"""Curve-aware narrow/intermediate-band context for known LAEs and candidates.

This is a diagnostic. It preserves the distinction between filter-response
compatibility, a magnitude excess proxy, and a physically calibrated line flux.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from flaeming_revisit.paths import load_research_root

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "narrowband_excess_response_v2"
CURVES = load_research_root(PROJECT / "config" / "paths.local.json") / "Graphs" / "filtros"
LYA = 1215.67
FILTERS = (
    ("IA427", "IB427", "SC_IB427_MAG_APER3"), ("IA464", "IB464", "SC_IB464_MAG_APER3"),
    ("IA484", "IB484", "SC_IA484_MAG_APER3"), ("IA505", "IB505", "SC_IB505_MAG_APER3"),
    ("IA527", "IB527", "SC_IA527_MAG_APER3"), ("IA574", "IB574", "SC_IB574_MAG_APER3"),
    ("IA624", "IB624", "SC_IA624_MAG_APER3"), ("IA679", "IB679", "SC_IA679_MAG_APER3"),
    ("IA709", "IB709", "SC_IB709_MAG_APER3"), ("NB711", "NB711", "SC_NB711_MAG_APER3"),
    ("IA738", "IB738", "SC_IA738_MAG_APER3"), ("IA767", "IB767", "SC_IA767_MAG_APER3"),
    ("NB816", "NB816", "SC_NB816_MAG_APER3"), ("IA827", "IB827", "SC_IB827_MAG_APER3"),
)


def load_curve(code: str) -> tuple[np.ndarray, np.ndarray]:
    values = np.loadtxt(CURVES / f"Subaru_Suprime.{code}.dat")
    return values[:, 0], values[:, 1]


def valid(series: pd.Series) -> pd.Series:
    return series.notna() & series.between(0, 40)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    cfg = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    root = Path(cfg["research_root"])
    metadata = pd.read_csv(PROJECT / "runs" / "sc4k_canonical_reference_metadata_v1" / "sc4k_reference_metadata.csv")
    curve_data = {name: load_curve(code) for name, code, _ in FILTERS}
    centers = {name: float(np.average(curve_data[name][0], weights=curve_data[name][1])) for name, _, _ in FILTERS}
    ordered = sorted(centers, key=centers.get)
    catalog_cols = ["ID", "lp_zBEST", "lp_zPDF_l68", "lp_zPDF_u68"] + [column for _, _, column in FILTERS]
    cosmos = pd.read_csv(root / "cosmos2020" / "COSMOS2020.csv", usecols=catalog_cols)
    pred = pd.read_csv(root / "COMPARISON" / "Predictions32.csv", usecols=["ID", "pr"])
    candidate = pred.merge(cosmos, on="ID", how="inner", validate="one_to_one")
    candidate = candidate.loc[(candidate.pr >= .9) & candidate.lp_zBEST.notna() & candidate.lp_zPDF_l68.notna() & candidate.lp_zPDF_u68.notna()].copy()
    candidate = candidate.loc[(candidate.lp_zPDF_l68 <= candidate.lp_zBEST) & (candidate.lp_zBEST <= candidate.lp_zPDF_u68)].copy()

    def choose_filters(redshift: pd.Series) -> tuple[np.ndarray, np.ndarray]:
        wavelength = LYA * (1 + redshift.to_numpy())
        response = np.column_stack([np.interp(wavelength, curve_data[name][0], curve_data[name][1], left=0, right=0) for name, _, _ in FILTERS])
        names = np.asarray([name for name, _, _ in FILTERS])
        indices = response.argmax(axis=1)
        return names[indices], response.max(axis=1)

    candidate["selection_filter_best"], candidate["selection_filter_transmission_best"] = choose_filters(candidate.lp_zBEST)
    candidate["selection_filter_l68"], _ = choose_filters(candidate.lp_zPDF_l68)
    candidate["selection_filter_u68"], _ = choose_filters(candidate.lp_zPDF_u68)
    candidate["selection_filter_stable_l68_to_u68"] = (candidate.selection_filter_best == candidate.selection_filter_l68) & (candidate.selection_filter_best == candidate.selection_filter_u68)
    candidate["excess_proxy_mag"] = np.nan
    for index, name in enumerate(ordered):
        if index == 0 or index == len(ordered) - 1:
            continue
        left, right = ordered[index - 1], ordered[index + 1]
        target_col = next(column for filter_name, _, column in FILTERS if filter_name == name)
        left_col = next(column for filter_name, _, column in FILTERS if filter_name == left)
        right_col = next(column for filter_name, _, column in FILTERS if filter_name == right)
        mask = candidate.selection_filter_best == name
        usable = mask & valid(candidate[target_col]) & valid(candidate[left_col]) & valid(candidate[right_col])
        continuum = candidate[left_col] + (candidate[right_col] - candidate[left_col]) * (centers[name] - centers[left]) / (centers[right] - centers[left])
        candidate.loc[usable, "excess_proxy_mag"] = (continuum - candidate[target_col])[usable]

    known = metadata[["Band", "SC4K", "sc4k_public_nominal_filter_redshift"]].copy()
    known["curve_best_filter"], known["curve_best_transmission"] = choose_filters(known.sc4k_public_nominal_filter_redshift)
    known["curve_filter_matches_sc4k_band"] = known.Band == known.curve_best_filter
    RUN.mkdir(parents=True)
    candidate[["ID", "pr", "lp_zBEST", "lp_zPDF_l68", "lp_zPDF_u68", "selection_filter_best", "selection_filter_transmission_best", "selection_filter_l68", "selection_filter_u68", "selection_filter_stable_l68_to_u68", "excess_proxy_mag"]].to_csv(RUN / "p_ge_0_9_candidates.csv", index=False)
    known.to_csv(RUN / "sc4k_curve_response_validation.csv", index=False)
    summary = candidate.groupby(["selection_filter_best", "selection_filter_stable_l68_to_u68"]).size().rename("count").reset_index()
    summary.to_csv(RUN / "candidate_summary.csv", index=False)
    fig, axis = plt.subplots(figsize=(9, 5))
    axis.hist(candidate.excess_proxy_mag.dropna(), bins=np.linspace(-3, 3, 61), color="#c55a45", alpha=.8)
    axis.axvline(0, color="#222", linewidth=1)
    axis.set(xlabel="continuum interpolado − magnitude do filtro selecionado", ylabel="Candidatos", title="Proxy exploratório de excesso: candidatos CNN p ≥ 0,9")
    axis.grid(alpha=.2); fig.tight_layout(); fig.savefig(RUN / "candidate_excess_proxy_histogram.png", dpi=200); plt.close(fig)
    report = {"candidate_rows": int(len(candidate)), "candidate_usable_excess_proxy": int(candidate.excess_proxy_mag.notna().sum()), "stable_filter_within_photoz_68pct_interval": int(candidate.selection_filter_stable_l68_to_u68.sum()), "known_sc4k_rows_with_preserved_curves": int(len(known)), "known_sc4k_curve_band_match": int(known.curve_filter_matches_sc4k_band.sum()), "excluded_filters": ["NB392", "NB501"], "limitations": ["The source snapshot does not preserve NB392/NB501 transmission curves or equivalent COSMOS magnitude columns.", "The candidate filter is selected from lp_zBEST and response curves; it is not a confirmed LAE line association.", "The excess is a magnitude interpolation proxy, not calibrated flux, EW or luminosity."]}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
