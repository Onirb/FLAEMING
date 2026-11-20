"""Closest local reproduction of Vale et al. (2025) Figure 1 broadband SEDs.

This reproduces the paper's numerical stack for four narrowband-selected LAE
groups. It cannot reproduce full filter-profile shading because NB392/NB501
transmission curves are absent from the preserved snapshot.
"""
from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "vale_broadband_sed_reproduction_v1"
BANDS = (
    ("u*", "CFHT_ustar_MAG_APER3", 3858), ("g", "HSC_g_MAG_APER3", 4847),
    ("r", "HSC_r_MAG_APER3", 6219), ("i", "HSC_i_MAG_APER3", 7699),
    ("z", "HSC_z_MAG_APER3", 8894), ("Y", "UVISTA_Y_MAG_APER3", 10216),
    ("J", "UVISTA_J_MAG_APER3", 12525), ("H", "UVISTA_H_MAG_APER3", 16466),
    ("Ks", "UVISTA_Ks_MAG_APER3", 21557),
)
FILTER_Z = {"NB392": 2.223684210526316, "NB501": 3.120065789473684, "NB711": 4.847039473684211, "NB816": 5.7105263157894735}
LYA_REST_ANGSTROM = 1215.67


def abmag_to_ujy(series: pd.Series) -> pd.Series:
    magnitudes = pd.to_numeric(series, errors="coerce")
    valid = magnitudes.between(0.0, 40.0)
    return pd.Series(np.where(valid, 10.0 ** ((23.9 - magnitudes) / 2.5), np.nan), index=series.index)


def mad_se(series: pd.Series) -> float:
    series = series.dropna()
    return float((series - series.median()).abs().median() / np.sqrt(len(series))) if len(series) else float("nan")


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    config = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    source = Path(config["research_root"]) / "SC4K_COSMOS2020.pkl"
    laes = pd.read_pickle(source)
    RUN.mkdir(parents=True)
    results, groups = [], []
    for selection_band, nominal_z in FILTER_Z.items():
        subset = laes.loc[laes.Band.eq(selection_band)].copy()
        fluxes = pd.DataFrame({label: abmag_to_ujy(subset[column]) for label, column, _ in BANDS})
        # Local equivalent of the paper's >=6 positive direct-flux bands.
        fluxes = fluxes.loc[fluxes.notna().sum(axis=1) >= 6]
        median_j = fluxes.J.median()
        if not np.isfinite(median_j) or median_j <= 0:
            raise ValueError(f"{selection_band} has no valid positive median J flux")
        summary = {"selection_band": selection_band, "input_sources": int(len(subset)), "eligible_sources_at_least_six_valid_bands": int(len(fluxes)), "valid_j_sources": int(fluxes.J.notna().sum()), "median_j_flux_ujy": float(median_j), "public_nominal_filter_redshift": nominal_z, "expected_lya_observed_angstrom": LYA_REST_ANGSTROM * (1 + nominal_z)}
        groups.append(summary)
        for label, _, wavelength in BANDS:
            values = fluxes[label].dropna()
            median = float(values.median()) if len(values) else float("nan")
            results.append({"selection_band": selection_band, "public_nominal_filter_redshift": nominal_z, "expected_lya_observed_angstrom": summary["expected_lya_observed_angstrom"], "broadband": label, "central_wavelength_angstrom": wavelength, "n_positive_flux_equivalent": int(len(values)), "median_flux_ujy": median, "median_flux_mad_se_ujy": mad_se(values), "median_flux_normalized_by_median_j": median / median_j, "mad_se_normalized_by_median_j": mad_se(values) / median_j})
    table = pd.DataFrame(results)
    table.to_csv(RUN / "vale_style_broadband_seds.csv", index=False)
    pd.DataFrame(groups).to_csv(RUN / "group_summary.csv", index=False)
    figure, axes = plt.subplots(2, 2, figsize=(12.5, 8.5), sharex=True, sharey=True)
    for axis, summary in zip(axes.flat, groups, strict=True):
        data = table.loc[table.selection_band.eq(summary["selection_band"])]
        axis.errorbar(data.central_wavelength_angstrom, data.median_flux_normalized_by_median_j, yerr=data.mad_se_normalized_by_median_j, marker="o", capsize=3, color="#1f77b4", linewidth=1.6)
        axis.axvline(summary["expected_lya_observed_angstrom"], color="#ba2d2d", linestyle="--", linewidth=1.3, label=f"Lyα @ nominal z={summary['public_nominal_filter_redshift']:.3f}")
        axis.axhline(1.0, color="grey", alpha=.35, linewidth=1)
        axis.set_title(f"{summary['selection_band']}: n={summary['eligible_sources_at_least_six_valid_bands']}; J={summary['valid_j_sources']}")
        axis.set_xscale("log"); axis.grid(alpha=.25); axis.legend(fontsize=8, loc="best")
    for axis in axes[-1]: axis.set_xlabel("Observed wavelength [Å]")
    for axis in axes[:, 0]: axis.set_ylabel("Median flux / median J flux")
    figure.suptitle("Broadband median SEDs following Vale et al. (2025) numerical stack")
    figure.tight_layout(); figure.savefig(RUN / "vale_style_broadband_seds.png", dpi=220); plt.close(figure)
    report = {"generated_at_utc": datetime.now(UTC).isoformat(), "source": str(source), "paper_contract": "Four NB groups; sources with at least six positive bands; per-band median positive flux; MAD/sqrt(N); normalize by median J after stacking.", "local_equivalence": "Positive direct flux is represented by finite AB MAG_APER3 in [0,40], converted to microJy via the documented COSMOS2020 relation.", "exactly_reproduced": ["four NB-selected LAE groups", "nine broadbands", "six-band eligibility", "per-band median", "MAD/sqrt(N)", "post-stack J normalization"], "not_reproduced": ["original FLUX_APER3 input columns", "full transmission-profile shading", "original catalogue version/source counts"], "limitations": ["Descriptive broadband photometry, not a calibrated Ly-alpha line measurement.", "NB392/NB501 direct narrowband columns and transmission curves are not preserved locally.", "Nominal selection redshifts are not individual physical redshifts."]}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run": str(RUN), "groups": groups}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
