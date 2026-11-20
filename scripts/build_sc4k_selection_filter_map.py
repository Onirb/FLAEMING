"""Rebuild the thesis LAE-selection filter map from preserved response curves.

The historical simplified Gaussian plot remains preserved. This script uses the
actual stored Suprime-Cam curves and intentionally omits unpreserved NB392 and
NB501 instead of modelling them.
"""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from flaeming_revisit.paths import load_research_root

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = load_research_root(PROJECT / "config" / "paths.local.json") / "Graphs" / "filtros"
RUN = PROJECT / "runs" / "sc4k_selection_filter_map_v1"
LYA_REST_ANGSTROM = 1215.67
FILES = ("IB427", "IB464", "IB484", "IB505", "IB527", "IB574", "IB624", "IB679", "IB709", "IB738", "IB767", "IB827", "NB711", "NB816")
MISSING = ("NB392", "NB501")


def read_curve(path: Path) -> tuple[np.ndarray, np.ndarray]:
    values = np.loadtxt(path)
    return values[:, 0], values[:, 1]


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    RUN.mkdir(parents=True)
    rows = []
    fig, axis = plt.subplots(figsize=(13, 6.4))
    for label in FILES:
        wave, transmission = read_curve(SOURCE / f"Subaru_Suprime.{label}.dat")
        normalized = transmission / transmission.max()
        display = label.replace("IB", "IA")
        axis.plot(wave, normalized, linewidth=1.45, label=display)
        center = float(np.average(wave, weights=transmission))
        rows.append({"sc4k_band": display, "source_file": f"Subaru_Suprime.{label}.dat", "effective_wavelength_angstrom": round(center, 2), "min_angstrom": round(float(wave.min()), 2), "max_angstrom": round(float(wave.max()), 2)})
    axis.set(xlim=(3700, 8500), ylim=(0, 1.13), xlabel="Comprimento de onda observado (Å)", ylabel="Transmissão normalizada por filtro", title="Filtros SC4K de seleção LAE: curvas preservadas Subaru/Suprime-Cam")
    axis.grid(alpha=.25)
    axis.legend(loc="upper right", fontsize=8, ncol=2)
    secondary = axis.secondary_xaxis("top", functions=(lambda wave: wave / LYA_REST_ANGSTROM - 1, lambda z: (z + 1) * LYA_REST_ANGSTROM))
    secondary.set_xlabel("Redshift correspondente a Lyα")
    secondary.set_xticks(np.arange(2, 7.1, 1))
    axis.text(.01, .02, "NB392 e NB501: curvas não preservadas neste snapshot; não representadas.", transform=axis.transAxes, fontsize=9, va="bottom", bbox={"facecolor": "white", "alpha": .85, "edgecolor": "#888"})
    fig.tight_layout()
    fig.savefig(RUN / "sc4k_selection_filters_real_transmission.png", dpi=220)
    plt.close(fig)
    with (RUN / "filter_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)
    (RUN / "README.md").write_text("""# Curvas reais dos filtros de seleção SC4K

Este gráfico é a versão com curvas de transmissão preservadas do gráfico simplificado `Graphs/adapted_filter_profiles.png` da tese. Ele contém as 12 bandas intermediárias e NB711/NB816 encontradas em `Graphs/filtros`.

NB392 e NB501 estavam representados como gaussianas simplificadas no gráfico histórico, mas suas curvas de transmissão não estão preservadas neste snapshot; por isso foram explicitamente omitidos. O gráfico não deve ser tratado como uma recuperação completa do filtro de seleção nessas duas slices.
""", encoding="utf-8")


if __name__ == "__main__":
    main()
