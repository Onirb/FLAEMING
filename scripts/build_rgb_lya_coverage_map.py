"""Map the historical Suprime-Cam RGB channels against SC4K Ly-alpha slices.

This is a provenance and interpretation artifact, not a line-flux calculation.
The broad-band limits are approximate rectangular equivalents, derived from the
published COSMOS/Suprime-Cam central wavelengths and effective widths. Exact
per-object transmission requires the response curve of each original mosaic.
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "rgb_lya_coverage_map_v1"
LYA_REST_ANGSTROM = 1215.67

# COSMOS Subaru/Suprime-Cam published effective wavelengths and effective widths.
FILTERS = (
    ("g+", "blue", 4777.07, 1265.0),
    ("r+", "green", 6288.71, 1382.0),
    ("i+", "red", 7683.88, 1497.0),
)
SC4K_SLICES = (2.2, 2.5, 3.1, 3.9, 4.7, 4.8, 5.4, 5.7)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    RUN.mkdir(parents=True)

    filter_rows = []
    for name, channel, center, width in FILTERS:
        low, high = center - width / 2, center + width / 2
        filter_rows.append({"filter": name, "rgb_channel": channel,
                            "effective_wavelength_angstrom": round(center, 2),
                            "effective_width_angstrom": round(width, 2),
                            "approx_low_angstrom": round(low, 2),
                            "approx_high_angstrom": round(high, 2)})

    slice_rows = []
    for redshift in SC4K_SLICES:
        observed = LYA_REST_ANGSTROM * (1 + redshift)
        overlaps = [row["filter"] for row in filter_rows if row["approx_low_angstrom"] <= observed <= row["approx_high_angstrom"]]
        slice_rows.append({"sc4k_redshift_slice": redshift,
                           "lya_observed_angstrom": round(observed, 2),
                           "rgb_channel_coverage_approx": ", ".join(overlaps) if overlaps else "outside g+r+i"})

    for filename, rows in (("suprimecam_rgb_filters.csv", filter_rows), ("sc4k_lya_rgb_coverage.csv", slice_rows)):
        with (RUN / filename).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)

    fig, axis = plt.subplots(figsize=(11, 4.8))
    colors = {"blue": "#4080d0", "green": "#49a36d", "red": "#c95b57"}
    for index, row in enumerate(filter_rows):
        axis.barh(index, row["approx_high_angstrom"] - row["approx_low_angstrom"], left=row["approx_low_angstrom"], height=.55, color=colors[row["rgb_channel"]], alpha=.75)
        axis.text(row["effective_wavelength_angstrom"], index, row["filter"], ha="center", va="center", color="white", fontweight="bold")
    for row in slice_rows:
        axis.axvline(row["lya_observed_angstrom"], color="#222", linewidth=.8, alpha=.55)
        axis.text(row["lya_observed_angstrom"], 2.65, f'z={row["sc4k_redshift_slice"]:.1f}', rotation=90, va="bottom", ha="center", fontsize=8)
    axis.set(yticks=range(3), yticklabels=["g+ → blue", "r+ → green", "i+ → red"], xlabel="Comprimento de onda observado (Å)", title="Lyα observada nas slices SC4K vs. RGB Subaru/Suprime-Cam")
    axis.set_ylim(-.7, 3.2)
    axis.grid(axis="x", alpha=.22)
    fig.tight_layout()
    fig.savefig(RUN / "lya_vs_suprimecam_rgb.png", dpi=200)
    plt.close(fig)

    (RUN / "README.md").write_text("""# Cobertura Lyα e RGB histórico

Os mosaicos históricos são COSMOS Subaru/Suprime-Cam, não HSC: `gp`, `rp`, `ip`, compostos por `make_lupton_rgb(i, r, g)`. Assim, i+ é vermelho, r+ verde e g+ azul.

Os intervalos visualizados são aproximações simétricas construídas a partir do comprimento de onda e largura efetivos publicados. Eles somente indicam em qual canal RGB a Lyα de cada slice provavelmente cai. Não devem ser usados para fotometria, fluxo de linha, cor precisa ou EW.

Fonte de filtros: https://cosmos.astro.caltech.edu/page/filterset
""", encoding="utf-8")


if __name__ == "__main__":
    main()
