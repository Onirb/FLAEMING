"""Use archived official Suprime-Cam response curves to locate Ly-alpha.

Outputs per-slice band transmissions only.  It neither estimates a line flux
nor turns a COSMOS photo-z into a confirmed SC4K narrow-band association.
"""
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

PROJECT = Path(__file__).resolve().parents[1]
SOURCE = PROJECT / "data" / "external" / "cosmos_suprimecam_filters_v1"
RUN = PROJECT / "runs" / "rgb_lya_transmission_map_v1"
LYA_REST_ANGSTROM = 1215.67
SC4K_SLICES = (2.2, 2.5, 3.1, 3.9, 4.7, 4.8, 5.4, 5.7)
FILTERS = (("g+", "SUBARU_filter_g.txt", "#4080d0"), ("r+", "SUBARU_filter_r.txt", "#49a36d"), ("i+", "SUBARU_filter_i.txt", "#c95b57"))


def read_curve(path: Path) -> tuple[np.ndarray, np.ndarray]:
    pairs: list[tuple[float, float]] = []
    for token_line in path.read_text(encoding="utf-8").splitlines():
        bits = token_line.split()
        if len(bits) != 2:
            continue
        try:
            pairs.append((float(bits[0]), float(bits[1])))
        except ValueError:
            continue
    wave, transmission = zip(*pairs, strict=True)
    return np.asarray(wave), np.asarray(transmission)


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    curves = {name: read_curve(SOURCE / filename) for name, filename, _ in FILTERS}
    RUN.mkdir(parents=True)

    rows = []
    for redshift in SC4K_SLICES:
        observed = LYA_REST_ANGSTROM * (1 + redshift)
        values = {name: float(np.interp(observed, curves[name][0], curves[name][1], left=0, right=0)) for name, _, _ in FILTERS}
        strongest = max(values, key=values.get)
        rows.append({"sc4k_redshift_slice": redshift, "lya_observed_angstrom": round(observed, 2),
                     "g_transmission": round(values["g+"], 5), "r_transmission": round(values["r+"], 5),
                     "i_transmission": round(values["i+"], 5), "highest_transmission_channel": strongest,
                     "highest_transmission": round(values[strongest], 5)})
    with (RUN / "sc4k_lya_rgb_transmission.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)

    source_rows = []
    for name, filename, _ in FILTERS:
        path = SOURCE / filename
        wave, transmission = curves[name]
        source_rows.append({"filter": name, "file": filename, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                            "min_angstrom": float(wave.min()), "max_angstrom": float(wave.max()), "max_transmission": float(transmission.max())})
    with (RUN / "source_manifest.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=source_rows[0].keys())
        writer.writeheader(); writer.writerows(source_rows)

    fig, axis = plt.subplots(figsize=(11, 5.2))
    for name, _, color in FILTERS:
        wave, transmission = curves[name]
        axis.plot(wave, transmission, label=name, color=color, linewidth=2)
    for row in rows:
        wave = row["lya_observed_angstrom"]
        axis.axvline(wave, color="#333", alpha=.35, linewidth=.8)
        axis.text(wave, 1.02, f'z={row["sc4k_redshift_slice"]:.1f}', rotation=90, ha="center", va="bottom", fontsize=8)
    axis.set(xlabel="Comprimento de onda observado (Å)", ylabel="Transmissão total", ylim=(0, 1.14), title="Lyα nas slices SC4K sobre curvas Subaru/Suprime-Cam históricas")
    axis.legend(title="Canal RGB")
    axis.grid(alpha=.2)
    fig.tight_layout()
    fig.savefig(RUN / "lya_vs_suprimecam_transmission.png", dpi=200)
    plt.close(fig)

    (RUN / "README.md").write_text("""# Lyα nas curvas de transmissão RGB

As curvas são cópias locais das respostas oficiais COSMOS Subaru/Suprime-Cam para g+, r+ e i+. Cada valor da tabela é a transmissão interpolada no comprimento de onda `1215.67 * (1 + z_SC4K)`.

Ela informa a contribuição relativa potencial de Lyα em cada canal RGB por slice. Não calcula fluxo de linha, EW, luminosidade, nem confirma o redshift de um candidato: para estes casos são necessários fotometria calibrada, incertezas e o filtro narrow/intermediate apropriado.

Fonte: https://irsa.ipac.caltech.edu/data/COSMOS/images/subaru/
""", encoding="utf-8")


if __name__ == "__main__":
    main()
