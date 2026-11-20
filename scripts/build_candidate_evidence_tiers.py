"""Build provenance-aware evidence tiers for CNN and boosting candidates."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from flaeming_revisit.paths import load_research_root


REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(REPO_ROOT / "config" / "paths.local.json")
CNN_PATH = SOURCE_ROOT / "COMPARISON" / "Predictions32.csv"
SC4K_PATH = SOURCE_ROOT / "SC4K_COSMOS2020.pkl"
CROSSWALK_PATH = REPO_ROOT / "runs" / "cnn_boosting_candidate_crosswalk_v1" / "boosting_listed_crosswalk.csv"
OUT_DIR = REPO_ROOT / "runs" / "candidate_evidence_tiers_v1"


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cnn = pd.read_csv(CNN_PATH)
    cnn["ID"] = pd.to_numeric(cnn["ID"], errors="raise").astype(int)
    known_ids = set(pd.read_pickle(SC4K_PATH)["ID"].astype(int))
    boosting = pd.read_csv(CROSSWALK_PATH, usecols=["ID", "AvgPredProba", "TimesPred"])
    boosting["ID"] = pd.to_numeric(boosting["ID"], errors="raise").astype(int)
    if boosting["ID"].duplicated().any():
        raise AssertionError("Boosting crosswalk must have unique IDs")

    table = cnn.merge(boosting, on="ID", how="left", validate="one_to_one")
    table["known_sc4k"] = table["ID"].isin(known_ids)
    table["cnn_high_p_ge_0_9"] = table["pr"] >= 0.9
    table["boosting_listed"] = table["AvgPredProba"].notna()
    table["boosting_high_p_ge_0_9"] = table["AvgPredProba"] >= 0.9
    table["high_agreement"] = table["cnn_high_p_ge_0_9"] & table["boosting_high_p_ge_0_9"]

    def tier(row: pd.Series) -> str:
        if row["known_sc4k"]:
            return "sc4k_known_label"
        if row["high_agreement"]:
            return "high_agreement_candidate"
        if row["cnn_high_p_ge_0_9"] and not row["boosting_listed"]:
            return "cnn_high_only"
        if row["boosting_listed"]:
            return "boosting_listed_below_cnn_high"
        return "not_prioritized"

    table["evidence_tier"] = table.apply(tier, axis=1)
    columns = [
        "ID", "pr", "class", "Type", "AvgPredProba", "TimesPred", "known_sc4k",
        "cnn_high_p_ge_0_9", "boosting_listed", "boosting_high_p_ge_0_9",
        "high_agreement", "evidence_tier",
    ]
    table[columns].to_csv(OUT_DIR / "candidate_evidence_tiers.csv", index=False)
    prioritized = table.loc[table["evidence_tier"].isin([
        "high_agreement_candidate", "cnn_high_only", "boosting_listed_below_cnn_high"
    ]), columns].sort_values(["evidence_tier", "pr"], ascending=[True, False])
    prioritized.to_csv(OUT_DIR / "prioritized_unlabeled_candidates.csv", index=False)

    counts = table["evidence_tier"].value_counts().rename_axis("evidence_tier").reset_index(name="count")
    counts.to_csv(OUT_DIR / "tier_counts.csv", index=False)
    ordered = ["high_agreement_candidate", "cnn_high_only", "boosting_listed_below_cnn_high", "sc4k_known_label"]
    plot_counts = counts.set_index("evidence_tier").reindex(ordered, fill_value=0)
    figure, axis = plt.subplots(figsize=(10, 5))
    bars = axis.bar(plot_counts.index, plot_counts["count"], color=["#5ec8ff", "#8d7dff", "#ffbe5c", "#7fbf7f"])
    axis.bar_label(bars, padding=3)
    axis.set_ylabel("Sources")
    axis.set_title("CNN and boosting evidence tiers (not physical confirmation)")
    axis.tick_params(axis="x", rotation=18)
    figure.tight_layout()
    figure.savefig(OUT_DIR / "candidate_evidence_tiers.png", dpi=180)
    plt.close(figure)

    summary = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "inputs": {"cnn_predictions": str(CNN_PATH), "known_sc4k": str(SC4K_PATH), "boosting_crosswalk": str(CROSSWALK_PATH)},
        "thresholds": {"cnn_probability": 0.9, "boosting_average_probability": 0.9},
        "known_sc4k_total": int(len(known_ids)),
        "known_sc4k_in_cnn_prediction_universe": int(table["known_sc4k"].sum()),
        "tier_counts": counts.to_dict(orient="records"),
        "guardrail": "Tiers are prioritization/provenance labels; none is physical confirmation except an external documented spectroscopy tier.",
    }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    report = """# Candidate evidence tiers\n\n## Fact\n\nThis run joins the preserved CNN prediction universe, the published boosting\ncandidate crosswalk, and the known SC4K IDs. It reuses the existing high\nthresholds of 0.9 for both scores and labels known SC4K sources separately.\n\n## Inference\n\nAgreement between models is a prioritization signal based on two broadband\nrepresentations. It is not independent physical confirmation, especially for\nknown SC4K sources that overlap a labeled population.\n\n## Decision\n\nUse `high_agreement_candidate` as a review queue, `cnn_high_only` and\n`boosting_listed_below_cnn_high` as explicitly distinct follow-up tiers, and\n`sc4k_known_label` only as provenance. Do not merge tiers into a confirmed-LAE\ncatalogue.\n\n**Sources:** `Predictions32.csv`; `SC4K_COSMOS2020.pkl`;\n`cnn_boosting_candidate_crosswalk_v1`; Vale et al. (2025).\n"""
    (OUT_DIR / "REPORT.md").write_text(report, encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
