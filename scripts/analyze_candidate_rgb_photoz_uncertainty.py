"""Describe RGB filter-response uncertainty for high-confidence CNN candidates.

This maps COSMOS photo-z intervals to transmissions of the historical GRI
channels. It is deliberately not a Ly-alpha confirmation or flux estimator.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "candidate_rgb_photoz_uncertainty_v1"
CURVE_DIR = PROJECT / "data" / "external" / "cosmos_suprimecam_filters_v1"
LYA_REST_ANGSTROM = 1215.67
FILTERS = (("g+", "SUBARU_filter_g.txt", "#4080d0"), ("r+", "SUBARU_filter_r.txt", "#49a36d"), ("i+", "SUBARU_filter_i.txt", "#c95b57"))


def curve(path: Path) -> tuple[np.ndarray, np.ndarray]:
    pairs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        parts = line.split()
        if len(parts) != 2:
            continue
        try:
            pairs.append((float(parts[0]), float(parts[1])))
        except ValueError:
            continue
    wave, transmission = zip(*pairs, strict=True)
    return np.asarray(wave), np.asarray(transmission)


def responses(redshifts: np.ndarray, curves: dict[str, tuple[np.ndarray, np.ndarray]]) -> dict[str, np.ndarray]:
    wavelengths = LYA_REST_ANGSTROM * (1 + redshifts)
    return {name: np.interp(wavelengths, wave, trans, left=0, right=0) for name, (wave, trans) in curves.items()}


def dominant(response: dict[str, np.ndarray]) -> np.ndarray:
    names = np.asarray(list(response))
    values = np.column_stack([response[name] for name in names])
    return names[np.argmax(values, axis=1)]


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    cfg = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    root = Path(cfg["research_root"])
    pred = pd.read_csv(root / "COMPARISON" / "Predictions32.csv", usecols=["ID", "pr"])
    cosmos = pd.read_csv(root / "cosmos2020" / "COSMOS2020.csv", usecols=["ID", "lp_zBEST", "lp_zPDF_l68", "lp_zPDF_u68"])
    frame = pred.merge(cosmos, on="ID", how="inner", validate="one_to_one")
    frame = frame.loc[(frame.pr >= .9) & frame.lp_zBEST.notna() & frame.lp_zPDF_l68.notna() & frame.lp_zPDF_u68.notna()].copy()
    frame = frame.loc[(frame.lp_zPDF_l68 <= frame.lp_zBEST) & (frame.lp_zBEST <= frame.lp_zPDF_u68)].copy()
    curves = {name: curve(CURVE_DIR / filename) for name, filename, _ in FILTERS}
    response_sets = {"l68": responses(frame.lp_zPDF_l68.to_numpy(), curves), "best": responses(frame.lp_zBEST.to_numpy(), curves), "u68": responses(frame.lp_zPDF_u68.to_numpy(), curves)}

    for point, response in response_sets.items():
        for name, _, _ in FILTERS:
            frame[f"{name}_transmission_{point}"] = response[name]
        frame[f"dominant_{point}"] = dominant(response)
    frame["lyman_wavelength_best_angstrom"] = LYA_REST_ANGSTROM * (1 + frame.lp_zBEST)
    frame["dominant_stable_l68_to_u68"] = (frame.dominant_l68 == frame.dominant_best) & (frame.dominant_best == frame.dominant_u68)
    frame["dominant_channel_best"] = frame.dominant_best
    frame["dominant_transmission_best"] = np.max(np.column_stack([frame[f"{name}_transmission_best"] for name, _, _ in FILTERS]), axis=1)
    frame["response_context"] = np.where(frame.dominant_stable_l68_to_u68, "stable_channel_within_68pct_interval", "channel_changes_within_68pct_interval")
    RUN.mkdir(parents=True)
    columns = ["ID", "pr", "lp_zBEST", "lp_zPDF_l68", "lp_zPDF_u68", "lyman_wavelength_best_angstrom", "dominant_channel_best", "dominant_transmission_best", "dominant_stable_l68_to_u68", "response_context"] + [column for column in frame if "_transmission_" in column or column.startswith("dominant_")]
    frame[columns].to_csv(RUN / "p_ge_0_9_rgb_photoz_response.csv", index=False)

    summary = (frame.groupby(["dominant_channel_best", "response_context"], dropna=False).size().rename("count").reset_index())
    summary["fraction"] = summary["count"] / len(frame)
    summary.to_csv(RUN / "summary_by_channel_and_stability.csv", index=False)

    fig, axis = plt.subplots(figsize=(10, 5.4))
    for name, _, color in FILTERS:
        axis.hist(frame.loc[frame.dominant_channel_best == name, "lp_zBEST"], bins=np.linspace(1.5, 6.5, 41), histtype="step", linewidth=2, color=color, label=f"dominant {name}")
    axis.set(xlabel="lp_zBEST", ylabel="Número de candidatos", title="Canal RGB de maior transmissão em Lyα (candidatos p ≥ 0,9)")
    axis.legend(); axis.grid(alpha=.2); fig.tight_layout()
    fig.savefig(RUN / "candidate_dominant_rgb_channel_by_photoz.png", dpi=200)
    plt.close(fig)

    report = {"input": "CNN candidates with p >= 0.9 joined one-to-one to COSMOS2020", "rows_with_ordered_68pct_interval": int(len(frame)), "stable_dominant_channel": int(frame.dominant_stable_l68_to_u68.sum()), "changing_dominant_channel": int((~frame.dominant_stable_l68_to_u68).sum()), "limitations": ["lp_zPDF_l68/u68 are used as stored interval endpoints; no PDF integration was performed.", "A dominant broad-band transmission is not a narrow-band line detection or a physical redshift confirmation.", "No line flux, equivalent width, luminosity, extinction, photometric uncertainty or selection-function prior is inferred."]}
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
