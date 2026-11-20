"""Validate and visualize completed paired GRI/GRIz twin-path experiment."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "runs" / "controlled_32x32_gri_griz_twin_dataset_v1"
RUN = ROOT / "runs" / "controlled_32x32_gri_griz_twin_paths_v4"
RUNS = ("A0_raw_gri", "A1_raw_griz", "B0_lupton_gri", "B1_lupton_gri_plus_z")
METRICS = ("accuracy", "f1_lae", "recall_lae", "roc_auc_lae", "pr_auc_lae")


def metric_row(labels: np.ndarray, probability: np.ndarray) -> dict[str, float | int]:
    prediction = (probability >= 0.5).astype(int)
    tp = int(np.sum((prediction == 1) & (labels == 1)))
    fp = int(np.sum((prediction == 1) & (labels == 0)))
    fn = int(np.sum((prediction == 0) & (labels == 1)))
    tn = int(np.sum((prediction == 0) & (labels == 0)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    roc = tf.keras.metrics.AUC(curve="ROC")
    pr = tf.keras.metrics.AUC(curve="PR")
    roc.update_state(labels, probability)
    pr.update_state(labels, probability)
    return {
        "accuracy": float(np.mean(prediction == labels)),
        "precision_lae": precision,
        "recall_lae": recall,
        "f1_lae": f1,
        "roc_auc_lae": float(roc.result().numpy()),
        "pr_auc_lae": float(pr.result().numpy()),
        "true_negative": int(tn),
        "false_positive": int(fp),
        "false_negative": int(fn),
        "true_positive": int(tp),
    }


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def main() -> int:
    summary = {row["run"]: row for row in read_csv(RUN / "summary.csv")}
    manifest = [row for row in read_csv(DATA / "manifest.csv") if row["split"] == "test"]
    manifest_ids = [row["source_id"] for row in manifest]
    manifest_labels = np.asarray([int(row["label"]) for row in manifest])
    checks: dict[str, object] = {
        "run_directory": str(RUN),
        "expected_test_rows": len(manifest),
        "test_source_ids_match_paired_manifest": {},
        "labels_match_paired_manifest": {},
        "probabilities_finite_and_bounded": {},
        "saved_metrics_match_recomputed": {},
        "models_present": {},
    }
    recomputed: dict[str, dict[str, float | int]] = {}

    for name in RUNS:
        output = RUN / name / "outputs"
        rows = read_csv(output / "test_predictions.csv")
        ids = [row["source_id"] for row in rows]
        labels = np.asarray([int(row["true_label"]) for row in rows])
        probabilities = np.asarray([float(row["probability_lae"]) for row in rows])
        saved = json.loads((output / "test_metrics.json").read_text(encoding="utf-8"))
        actual = metric_row(labels, probabilities)
        checks["test_source_ids_match_paired_manifest"][name] = ids == manifest_ids
        checks["labels_match_paired_manifest"][name] = bool(np.array_equal(labels, manifest_labels))
        checks["probabilities_finite_and_bounded"][name] = bool(
            np.isfinite(probabilities).all() and ((probabilities >= 0.0) & (probabilities <= 1.0)).all()
        )
        checks["models_present"][name] = all((output / file).exists() for file in ("model.keras", "best_model.keras", "training_history.json"))
        checks["saved_metrics_match_recomputed"][name] = {
            metric: bool(np.isclose(float(saved[metric]), float(actual[metric]), rtol=0.0, atol=1e-12))
            for metric in actual
        }
        recomputed[name] = actual

    checks["all_checks_pass"] = bool(
        all(checks["test_source_ids_match_paired_manifest"].values())
        and all(checks["labels_match_paired_manifest"].values())
        and all(checks["probabilities_finite_and_bounded"].values())
        and all(checks["models_present"].values())
        and all(all(values.values()) for values in checks["saved_metrics_match_recomputed"].values())
    )
    checks["recomputed_metrics"] = recomputed
    checks["paired_deltas"] = {
        "A1_minus_A0": {metric: float(recomputed["A1_raw_griz"][metric] - recomputed["A0_raw_gri"][metric]) for metric in METRICS},
        "B1_minus_B0": {metric: float(recomputed["B1_lupton_gri_plus_z"][metric] - recomputed["B0_lupton_gri"][metric]) for metric in METRICS},
    }
    (RUN / "validation.json").write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")

    labels = ["Accuracy", "LAE F1", "LAE recall", "ROC AUC", "PR AUC"]
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8), sharey=True)
    pairs = (("A0_raw_gri", "A1_raw_griz", "Raw arrays"), ("B0_lupton_gri", "B1_lupton_gri_plus_z", "Lupton RGB"))
    for axis, (baseline, plus_z, title) in zip(axes, pairs, strict=True):
        x = np.arange(len(METRICS))
        width = 0.36
        axis.bar(x - width / 2, [recomputed[baseline][metric] for metric in METRICS], width, label="GRI", color="#2878b5")
        axis.bar(x + width / 2, [recomputed[plus_z][metric] for metric in METRICS], width, label="GRI + z+", color="#e39c37")
        axis.set_title(title)
        axis.set_xticks(x, labels, rotation=25, ha="right")
        axis.set_ylim(0.65, 0.91)
        axis.grid(axis="y", alpha=0.25)
    axes[0].set_ylabel("test metric (664 paired sources)")
    axes[1].legend(loc="lower right")
    fig.suptitle("Controlled paired GRI versus GRIz extension — v4", y=1.02)
    fig.tight_layout()
    fig.savefig(RUN / "twin_path_metrics.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(json.dumps({"all_checks_pass": checks["all_checks_pass"], "validation": str(RUN / "validation.json")}, indent=2))
    return 0 if checks["all_checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
