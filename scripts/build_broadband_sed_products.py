"""Build provenance-explicit broadband SED stacks from the recovered FLAEMING data.

The script never modifies source data.  It implements three complementary
population summaries from COSMOS2020 Classic 3-arcsec AB aperture photometry:

1. the Vale et al. (2025) style median-flux stack, normalized only after
   stacking by the median J-band flux;
2. the unnormalized median-flux stack; and
3. an object-normalized J-band median stack.

The output is deliberately descriptive.  It is neither an SED fit nor a
calibrated Ly-alpha flux/EW measurement.
"""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "broadband_sed_products_v1"
BANDS = (
    ("u*", "CFHT_ustar_MAG_APER3", 3858),
    ("g", "HSC_g_MAG_APER3", 4847),
    ("r", "HSC_r_MAG_APER3", 6219),
    ("i", "HSC_i_MAG_APER3", 7699),
    ("z", "HSC_z_MAG_APER3", 8894),
    ("Y", "UVISTA_Y_MAG_APER3", 10216),
    ("J", "UVISTA_J_MAG_APER3", 12525),
    ("H", "UVISTA_H_MAG_APER3", 16466),
    ("Ks", "UVISTA_Ks_MAG_APER3", 21557),
)
NB_BANDS = ("NB392", "NB501", "NB711", "NB816")


def abmag_to_ujy(values: pd.Series) -> pd.Series:
    """Convert valid AB magnitudes to microJy using COSMOS2020's convention."""
    values = pd.to_numeric(values, errors="coerce")
    valid = values.between(0.0, 40.0)
    return pd.Series(np.where(valid, 10.0 ** ((23.9 - values) / 2.5), np.nan), index=values.index)


def mad_standard_error(values: pd.Series) -> float:
    values = values.dropna()
    if values.empty:
        return float("nan")
    median = values.median()
    return float((values - median).abs().median() / np.sqrt(len(values)))


def bootstrap_median(values: pd.Series, generator: np.random.Generator, repetitions: int = 1000) -> float:
    """Object-resampling uncertainty for a median; NaNs are excluded per band."""
    array = values.dropna().to_numpy(dtype=float)
    if len(array) < 2:
        return float("nan")
    draws = generator.integers(0, len(array), size=(repetitions, len(array)))
    medians = np.median(array[draws], axis=1)
    return float(np.std(medians, ddof=1))


def flux_frame(frame: pd.DataFrame) -> pd.DataFrame:
    result = pd.DataFrame(index=frame.index)
    for label, column, _ in BANDS:
        result[label] = abmag_to_ujy(frame[column])
    return result


def product_rows(group: str, fluxes: pd.DataFrame, generator: np.random.Generator) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    median_j = fluxes["J"].median(skipna=True)
    complete_for_j = fluxes.dropna(subset=["J"])
    normalized = complete_for_j.div(complete_for_j["J"], axis=0)
    for label, _, wavelength in BANDS:
        values = fluxes[label].dropna()
        shape_values = normalized[label].dropna()
        median_flux = float(values.median()) if not values.empty else float("nan")
        rows.append(
            {
                "group": group,
                "band": label,
                "wavelength_angstrom": wavelength,
                "n_flux_valid": int(len(values)),
                "median_flux_ujy": median_flux,
                "median_flux_mad_se_ujy": mad_standard_error(values),
                "median_flux_bootstrap_se_ujy": bootstrap_median(values, generator),
                "poststack_j_normalized_flux": median_flux / median_j if median_j > 0 else float("nan"),
                "n_object_j_normalized_valid": int(len(shape_values)),
                "object_j_normalized_median": float(shape_values.median()) if not shape_values.empty else float("nan"),
                "object_j_normalized_bootstrap_se": bootstrap_median(shape_values, generator),
            }
        )
    return rows


def write_figure(table: pd.DataFrame) -> None:
    groups = list(table.group.drop_duplicates())
    figure, axes = plt.subplots(1, 3, figsize=(16, 4.6), sharex=True)
    definitions = (
        ("median_flux_ujy", "median_flux_bootstrap_se_ujy", "Median flux density [µJy]", "Unnormalized median flux"),
        ("poststack_j_normalized_flux", None, "Median flux / median J flux", "Vale et al.-style post-stack J normalization"),
        ("object_j_normalized_median", "object_j_normalized_bootstrap_se", "Median individual flux/J", "Object-normalized J stack"),
    )
    for axis, (value, error, ylabel, title) in zip(axes, definitions, strict=True):
        for group in groups:
            subset = table[table.group == group]
            kwargs = {"marker": "o", "linewidth": 1.7, "label": group}
            if error:
                axis.errorbar(subset.wavelength_angstrom, subset[value], yerr=subset[error], capsize=2, **kwargs)
            else:
                axis.plot(subset.wavelength_angstrom, subset[value], **kwargs)
        axis.set_xscale("log")
        axis.set_xlabel("Observed wavelength [Å]")
        axis.set_ylabel(ylabel)
        axis.set_title(title, fontsize=10)
        axis.grid(alpha=0.25)
    axes[0].legend(fontsize=8)
    figure.suptitle("FLAEMING broadband population SED products (descriptive; not line measurements)")
    figure.tight_layout()
    figure.savefig(RUN / "broadband_sed_products.png", dpi=200)
    plt.close(figure)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    config = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    source_root = Path(config["research_root"])
    lae = pd.read_pickle(source_root / "SC4K_COSMOS2020.pkl")
    nonlae = pd.read_pickle(source_root / "sample.pkl")
    required = [column for _, column, _ in BANDS]
    for name, frame in (("LAE", lae), ("nLAE", nonlae)):
        missing = sorted(set(required) - set(frame.columns))
        if missing:
            raise KeyError(f"{name} misses required columns: {missing}")
    RUN.mkdir(parents=True)
    generator = np.random.default_rng(20260825)
    groups: list[tuple[str, pd.DataFrame]] = [
        ("LAE_all", lae),
        ("nLAE_historical_sample", nonlae),
    ]
    for band in NB_BANDS:
        groups.append((f"LAE_{band}", lae.loc[lae["Band"] == band]))
    records: list[dict[str, object]] = []
    group_summary: list[dict[str, object]] = []
    for name, frame in groups:
        fluxes = flux_frame(frame)
        # This matches the article's eligibility criterion at the source level.
        eligible = fluxes.notna().sum(axis=1) >= 6
        fluxes = fluxes.loc[eligible]
        records.extend(product_rows(name, fluxes, generator))
        group_summary.append(
            {
                "group": name,
                "input_rows": int(len(frame)),
                "rows_with_at_least_six_valid_bands": int(eligible.sum()),
                "rows_with_valid_j_after_eligibility": int(fluxes["J"].notna().sum()),
            }
        )
    table = pd.DataFrame(records)
    table.to_csv(RUN / "sed_products.csv", index=False)
    pd.DataFrame(group_summary).to_csv(RUN / "group_eligibility.csv", index=False)
    write_figure(table)
    report = {
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "inputs": {
            "lae": str(source_root / "SC4K_COSMOS2020.pkl"),
            "historical_nonlae": str(source_root / "sample.pkl"),
        },
        "photometry": {
            "catalogue": "COSMOS2020 Classic",
            "aperture": "APER3 (3 arcsec diameter)",
            "unit_after_conversion": "microJy",
            "ab_conversion": "f_uJy = 10**((23.9 - ABmag)/2.5)",
            "valid_magnitude_rule": "0 <= MAG_APER3 <= 40; other values become missing",
        },
        "products": {
            "unnormalized": "Median flux per band; preserves population brightness scale.",
            "poststack_j": "Median flux per band divided by the group's median J flux; closest to Vale et al. Figure 1.",
            "object_j": "Each object's flux divided by its own J flux before band median; describes relative shape conditional on J detection.",
        },
        "uncertainty": "MAD/sqrt(N) and deterministic 1000-resample bootstrap standard errors are reported.",
        "limitations": [
            "This is a descriptive broadband stack, not an SED fit or a calibrated Ly-alpha flux/EW measurement.",
            "The recovered local snapshot has MAG_APER3 columns but not the catalogue FLUX_APER3 columns; AB magnitudes are converted using the documented COSMOS2020 relation.",
            "Per-band valid-source counts can differ because missing photometry is excluded per band.",
            "Object-normalized products condition on J detection and can have a coverage-selection bias.",
            "The historical nLAE sample is one preserved matched draw; it is not a new matched control for each narrowband slice.",
        ],
    }
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run": str(RUN), "groups": group_summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
