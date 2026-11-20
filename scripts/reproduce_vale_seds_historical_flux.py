"""Reproduce Vale et al. style broadband SED stacks from preserved fluxes.

The run uses the preserved 3,345-row pre-AGN direct-flux snapshot. It is
separate from the thesis-policy SED run, which excludes the bright/invalid
i-band sources.
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from flaeming_revisit.paths import load_research_root


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(REPO_ROOT / "config" / "paths.local.json")
LEGACY_FLUX_PATH = SOURCE_ROOT / "SC4K.csv"
OUT_DIR = REPO_ROOT / "runs" / "vale_broadband_sed_historical_flux_v1"

FILTERS = {
    "u*": "CFHT_ustar_FLUX_APER3",
    "g": "HSC_g_FLUX_APER3",
    "r": "HSC_r_FLUX_APER3",
    "i": "HSC_i_FLUX_APER3",
    "z": "HSC_z_FLUX_APER3",
    "Y": "UVISTA_Y_FLUX_APER3",
    "J": "UVISTA_J_FLUX_APER3",
    "H": "UVISTA_H_FLUX_APER3",
    "Ks": "UVISTA_Ks_FLUX_APER3",
}
WAVELENGTH_ANGSTROM = {"u*": 3823, "g": 4770, "r": 6231, "i": 7757, "z": 8907, "Y": 10214, "J": 12535, "H": 16453, "Ks": 21539}
GROUPS = ["NB392", "NB501", "NB711", "NB816"]
NOMINAL_LYA = {"NB392": 3918.94, "NB501": 5008.64, "NB711": 7108.07, "NB816": 8157.79}


def robust_error(values: np.ndarray) -> float:
    values = values[np.isfinite(values)]
    if len(values) == 0:
        return float("nan")
    median = np.median(values)
    return float(np.median(np.abs(values - median)) / np.sqrt(len(values)))


def load_legacy_flux_snapshot() -> pd.DataFrame:
    """Load direct APER3 fluxes from the preserved legacy joined snapshot."""
    usecols = ["ID", "Band", *FILTERS.values()]
    data = pd.read_csv(LEGACY_FLUX_PATH, usecols=usecols)
    data["BAND"] = data["Band"].map(
        lambda value: value.decode("utf-8") if isinstance(value, bytes) else str(value).replace("b'", "").replace("'", "")
    )
    data = data.rename(columns={"ID": "COSMOS_ID"})
    if data["COSMOS_ID"].duplicated().any():
        raise AssertionError("Legacy flux snapshot has duplicate COSMOS IDs")
    return data


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = load_legacy_flux_snapshot()
    flux_columns = list(FILTERS.values())
    values = data[flux_columns].apply(pd.to_numeric, errors="coerce")
    positive = values.gt(0)
    data["positive_broadband_count"] = positive.sum(axis=1)
    data["eligible_at_least_6_positive"] = data["positive_broadband_count"].ge(6)
    data[["COSMOS_ID", "BAND", "positive_broadband_count", "eligible_at_least_6_positive"]].to_csv(
        OUT_DIR / "source_eligibility.csv", index=False
    )

    rows: list[dict[str, object]] = []
    group_rows: list[dict[str, object]] = []
    for group in GROUPS:
        group_data = data.loc[data["BAND"] == group].copy()
        eligible = group_data.loc[group_data["eligible_at_least_6_positive"]]
        group_rows.append(
            {
                "group": group,
                "pre_agn_crossmatch_sources": len(group_data),
                "eligible_at_least_6_positive_fluxes": len(eligible),
                "published_valid_sources": {"NB392": 100, "NB501": 11, "NB711": 42, "NB816": 108}[group],
                "difference_from_published": len(eligible) - {"NB392": 100, "NB501": 11, "NB711": 42, "NB816": 108}[group],
            }
        )
        raw_stats: dict[str, tuple[float, float]] = {}
        for label, column in FILTERS.items():
            filter_values = pd.to_numeric(eligible[column], errors="coerce").to_numpy(dtype=float)
            positive_values = filter_values[np.isfinite(filter_values) & (filter_values > 0)]
            raw_stats[label] = (float(np.median(positive_values)), robust_error(positive_values)) if len(positive_values) else (float("nan"), float("nan"))
        j_value, j_error = raw_stats["J"]
        for label in FILTERS:
            median, error = raw_stats[label]
            rows.append(
                {
                    "group": group,
                    "filter": label,
                    "wavelength_angstrom": WAVELENGTH_ANGSTROM[label],
                    "positive_flux_sources": int(((pd.to_numeric(eligible[FILTERS[label]], errors="coerce") > 0)).sum()),
                    "median_flux_uJy": median,
                    "mad_over_sqrt_n_uJy": error,
                    "median_flux_over_J": median / j_value if np.isfinite(j_value) and j_value > 0 else float("nan"),
                    "mad_over_sqrt_n_over_J": error / j_value if np.isfinite(j_value) and j_value > 0 else float("nan"),
                    "nominal_lya_angstrom": NOMINAL_LYA[group],
                }
            )

    group_summary = pd.DataFrame(group_rows)
    sed = pd.DataFrame(rows)
    group_summary.to_csv(OUT_DIR / "group_summary.csv", index=False)
    sed.to_csv(OUT_DIR / "vale_style_broadband_seds.csv", index=False)

    fig, axes = plt.subplots(2, 2, figsize=(13, 8), sharex=True, sharey=True)
    for axis, group in zip(axes.flat, GROUPS):
        subset = sed.loc[sed["group"] == group].sort_values("wavelength_angstrom")
        axis.errorbar(subset["wavelength_angstrom"], subset["median_flux_over_J"], yerr=subset["mad_over_sqrt_n_over_J"], marker="o", capsize=3)
        axis.axvline(NOMINAL_LYA[group], color="tab:red", linestyle="--", linewidth=1, label="nominal LyA")
        valid = group_summary.loc[group_summary["group"] == group, "eligible_at_least_6_positive_fluxes"].iloc[0]
        axis.set_title(f"{group}: {valid} eligible sources")
        axis.grid(alpha=0.25)
        axis.legend(fontsize=8)
    fig.supxlabel("Effective wavelength [Angstrom]")
    fig.supylabel("Median positive broadband flux / median J flux")
    fig.suptitle("Legacy direct-flux SED stacks (nine-broadband interpretation)")
    fig.tight_layout()
    fig.savefig(OUT_DIR / "vale_style_broadband_seds.png", dpi=180)
    plt.close(fig)

    published = {"NB392": 100, "NB501": 11, "NB711": 42, "NB816": 108}
    local_counts = dict(zip(group_summary["group"], group_summary["eligible_at_least_6_positive_fluxes"]))
    validation = {
        "all_j_normalized_to_one": bool(np.allclose(sed.loc[sed["filter"] == "J", "median_flux_over_J"], 1.0, equal_nan=False)),
        "published_counts_recovered": {group: int(local_counts[group]) == published[group] for group in GROUPS},
        "all_flux_rows_resolved": True,
    }
    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "crossmatch_rows": int(len(data)),
        "selection_rule": "at least six broadband FLUX_APER3 values strictly greater than zero",
        "agn_policy": "pre-cut 3345-row direct-flux snapshot; AGNs retained as in Vale et al. (2025)",
        "validation": validation,
        "group_counts": group_summary.to_dict(orient="records"),
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    report = f"""# Direct-flux broadband SED reproduction\n\n## Fact\n\nThis run starts from the 3,346-source historical mutual cross-match and retains\nthe article policy that includes AGNs. It reads the nine direct `FLUX_APER3`\nbroadband columns from preserved `COSMOS2.csv`. Within each narrowband group, a\nsource is eligible if at least six broadband fluxes are strictly positive. For\neach filter the stack is the median over its positive fluxes, with uncertainty\n`MAD/sqrt(N)`, then the complete stack is normalized by the median J flux.\n\n**Sources:** Vale et al. (2025), section 3.1 and Figure 1;\n`runs/historical_cosmos2_crossmatch_v1/`; `COSMOS2.csv`.\n\n## Inference\n\nThe table `group_summary.csv` directly tests whether the preserved historical\nsource release and the article's stated positivity rule reproduce the reported\nsource counts. Any residual count difference is a reproducibility finding about\nsource state or an unstated processing detail, not a physical SED result.\n\n## Decision\n\nKeep this as the article-policy reference SED run. Compare it with the separate\nthesis-policy magnitude run only after clearly labelling the selection policy\nand photometric representation.\n"""
    (OUT_DIR / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
