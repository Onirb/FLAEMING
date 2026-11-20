"""Cross-reference historical CNN candidates with the official Vale et al. catalogue.

The VizieR table is a *selected-candidate* catalogue, not the full prediction
universe.  Its absence for an ID is therefore recorded as ``not_listed`` and
never interpreted as a zero boosting probability.
"""

from __future__ import annotations

import io
import json
from datetime import UTC, datetime
from pathlib import Path
from urllib.request import Request, urlopen

import matplotlib.pyplot as plt
import pandas as pd


PROJECT = Path(__file__).resolve().parents[1]
RUN = PROJECT / "runs" / "cnn_boosting_candidate_crosswalk_v1"
VIZIER_URL = (
    "https://vizier.cds.unistra.fr/viz-bin/asu-tsv?"
    "-source=J/A%2BA/701/A223/seldata&-out.max=unlimited"
)


def fetch_vizier() -> tuple[pd.DataFrame, str]:
    request = Request(VIZIER_URL, headers={"User-Agent": "FLAEMING-revisit/1.0 research reproducibility"})
    with urlopen(request, timeout=90) as response:
        raw = response.read().decode("utf-8")
    lines = raw.splitlines()
    start = next(index for index, line in enumerate(lines) if line.startswith("ID\t"))
    # TSV header is followed by a units row and a dashed separator.
    table = pd.read_csv(io.StringIO("\n".join(lines[start:])), sep="\t", skiprows=[1, 2])
    table.columns = [column.strip() for column in table.columns]
    for column in ("ID", "RAJ2000", "DEJ2000", "zph", "TimesPred", "AvgPredProba"):
        table[column] = pd.to_numeric(table[column], errors="coerce")
    table = table.dropna(subset=["ID"]).copy()
    table["ID"] = table["ID"].astype("int64")
    return table, raw


def main() -> None:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    config = json.loads((PROJECT / "config" / "paths.local.json").read_text(encoding="utf-8"))
    root = Path(config["research_root"])
    cnn = pd.read_csv(root / "COMPARISON" / "Predictions32.csv", usecols=["ID", "pr", "class", "Type", "file"])
    cnn["ID"] = pd.to_numeric(cnn["ID"], errors="raise").astype("int64")
    if cnn.ID.duplicated().any():
        raise ValueError("Historical CNN prediction IDs are not unique.")
    boost, raw = fetch_vizier()
    if boost.ID.duplicated().any():
        raise ValueError("VizieR candidate IDs are not unique.")
    RUN.mkdir(parents=True)
    (RUN / "vizier_seldata.tsv").write_text(raw, encoding="utf-8")

    joined = cnn.merge(boost, on="ID", how="left", validate="one_to_one", indicator=True)
    joined["cnn_candidate_p_ge_0_5"] = joined.pr >= 0.5
    joined["cnn_candidate_p_ge_0_9"] = joined.pr >= 0.9
    joined["boosting_listed_candidate"] = joined._merge.eq("both")
    joined["boosting_unanimous_15"] = joined.TimesPred.eq(15)
    joined["boosting_avg_p_ge_0_9"] = joined.AvgPredProba.ge(0.9)
    joined["agreement_0_5_and_listed"] = joined.cnn_candidate_p_ge_0_5 & joined.boosting_listed_candidate
    joined["agreement_high"] = joined.cnn_candidate_p_ge_0_9 & joined.boosting_unanimous_15 & joined.boosting_avg_p_ge_0_9
    export_columns = [
        "ID", "file", "pr", "class", "Type", "RAJ2000", "DEJ2000", "zph", "TimesPred", "AvgPredProba",
        "cnn_candidate_p_ge_0_5", "cnn_candidate_p_ge_0_9", "boosting_listed_candidate", "boosting_unanimous_15",
        "boosting_avg_p_ge_0_9", "agreement_0_5_and_listed", "agreement_high",
    ]
    joined.loc[joined.boosting_listed_candidate, export_columns].to_csv(RUN / "boosting_listed_crosswalk.csv", index=False)
    joined.loc[joined.agreement_high, export_columns].to_csv(RUN / "high_agreement_candidates.csv", index=False)

    overlap = joined.boosting_listed_candidate
    summary = {
        "cnn_prediction_rows": int(len(cnn)),
        "official_boosting_catalogue_rows": int(len(boost)),
        "boosting_rows_matched_to_cnn_prediction_table": int(overlap.sum()),
        "cnn_candidates_p_ge_0_5": int(joined.cnn_candidate_p_ge_0_5.sum()),
        "cnn_candidates_p_ge_0_9": int(joined.cnn_candidate_p_ge_0_9.sum()),
        "boosting_listed_candidates": int(overlap.sum()),
        "cnn_and_boosting_listed": int(joined.agreement_0_5_and_listed.sum()),
        "cnn_high_and_boosting_unanimous_avg_p_ge_0_9": int(joined.agreement_high.sum()),
        "boosting_score_summary_on_overlap": {
            "median": float(joined.loc[overlap, "AvgPredProba"].median()),
            "minimum": float(joined.loc[overlap, "AvgPredProba"].min()),
            "maximum": float(joined.loc[overlap, "AvgPredProba"].max()),
        },
    }
    (RUN / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    figure, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    categories = [
        "CNN ≥ 0.5", "Boost listed", "Both",
        "CNN ≥ 0.9 + boost unanimous ≥ 0.9",
    ]
    counts = [
        summary["cnn_candidates_p_ge_0_5"], summary["boosting_listed_candidates"], summary["cnn_and_boosting_listed"],
        summary["cnn_high_and_boosting_unanimous_avg_p_ge_0_9"],
    ]
    axes[0].bar(range(len(counts)), counts, color=["#4c78a8", "#f58518", "#54a24b", "#e45756"])
    axes[0].set_xticks(range(len(counts)), categories, rotation=20, ha="right")
    axes[0].set_ylabel("Number of IDs")
    axes[0].set_title("Candidate overlap (different prediction universes)")
    axes[0].grid(axis="y", alpha=0.25)
    shown = joined.loc[overlap]
    axes[1].scatter(shown.pr, shown.AvgPredProba, s=7, alpha=0.35, color="#6f4e9b")
    axes[1].axvline(0.5, color="grey", linestyle="--", linewidth=1)
    axes[1].axhline(0.5, color="grey", linestyle="--", linewidth=1)
    axes[1].set(xlabel="Historical CNN probability", ylabel="Boosting average probability", title="Scores where VizieR lists a boosting candidate")
    axes[1].grid(alpha=0.25)
    figure.suptitle("FLAEMING CNN vs. Vale et al. (2025) candidate catalogue")
    figure.tight_layout()
    figure.savefig(RUN / "candidate_crosswalk.png", dpi=200)
    plt.close(figure)
    report = {
        "generated_at_utc": datetime.now(UTC).isoformat(),
        "inputs": {
            "cnn": str(root / "COMPARISON" / "Predictions32.csv"),
            "boosting_catalogue": "VizieR J/A+A/701/A223/seldata",
            "boosting_catalogue_url": VIZIER_URL,
        },
        "join_key": "COSMOS2020 ID; one-to-one verified in both loaded tables.",
        "interpretation": {
            "listed": "ID occurs in the published boosting selected-candidate catalogue.",
            "not_listed": "No candidate row is present in the selected-candidate catalogue; it is not evidence of score zero or boosting non-LAE classification.",
            "high_agreement": "CNN probability >=0.9 and listed boosting candidate with 15/15 predictions and average probability >=0.9.",
        },
        "limitations": [
            "The two methods used different feature representations, training subsets and candidate universes.",
            "This is a candidate cross-reference, not an external validation or a model-performance comparison.",
            "Neither model agreement nor the VizieR candidate status is spectroscopic confirmation.",
        ],
    }
    (RUN / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"run": str(RUN), **summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
