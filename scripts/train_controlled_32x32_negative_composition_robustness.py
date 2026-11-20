"""Seven controlled robustness runs with fixed LAE and disjoint nLAE tests."""

from __future__ import annotations

import csv
import hashlib
import json
import random
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

from train_controlled_32x32_baseline import CLASS_ORDER, SEED, build_model, make_generator, metrics, read_manifest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_ROOT = PROJECT_ROOT / "runs" / "controlled_32x32_negative_composition_robustness_v1"
N_RUNS = 7
NEGATIVE_TEST_SIZE = 331


def ordered(rows: list[dict[str, str]], salt: str) -> list[dict[str, str]]:
    return sorted(rows, key=lambda row: hashlib.sha256(f"{SEED}:{salt}:{row['source_id']}".encode()).hexdigest())


def write_manifest(path: Path, rows: list[dict[str, str]]) -> None:
    fields = ["split", "source_class", "label", "source_id", "source_split", "relative_path", "sha256", "stable_key", "absolute_path"]
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def build_run_rows(all_rows: list[dict[str, str]], run_index: int) -> dict[str, list[dict[str, str]]]:
    lae = {name: [row for row in all_rows if row["source_class"] == "SC4K" and row["split"] == name] for name in ("train", "validation", "test")}
    cosmos = [row for row in all_rows if row["source_class"] == "COSMOS"]
    pool = ordered(cosmos, "negative-test-groups")
    negative_test = pool[run_index * NEGATIVE_TEST_SIZE : (run_index + 1) * NEGATIVE_TEST_SIZE]
    remaining = [row for row in cosmos if row not in negative_test]
    remaining = ordered(remaining, f"negative-train-validation-{run_index}")
    result = {
        "train": lae["train"] + remaining[: len(lae["train"])],
        "validation": lae["validation"] + remaining[len(lae["train"]) : len(lae["train"]) + len(lae["validation"])],
        "test": lae["test"] + negative_test,
    }
    for rows in result.values():
        rows.sort(key=lambda row: (row["source_class"], row["stable_key"]))
    if len({row["source_id"] for row in result["test"] if row["source_class"] == "COSMOS"}) != NEGATIVE_TEST_SIZE:
        raise ValueError("Negative test set is not unique")
    train_val_ids = {row["source_id"] for split in ("train", "validation") for row in result[split] if row["source_class"] == "COSMOS"}
    test_ids = {row["source_id"] for row in result["test"] if row["source_class"] == "COSMOS"}
    if train_val_ids & test_ids:
        raise ValueError("Negative source leakage from train/validation into test")
    return result


def main() -> int:
    if (RUN_ROOT / "summary.csv").exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN_ROOT}")
    all_rows = read_manifest()
    all_test_negative_ids: list[set[str]] = []
    summary = []
    for run_index in range(N_RUNS):
        tf.keras.backend.clear_session()
        tf.keras.utils.set_random_seed(SEED)
        random.seed(SEED)
        np.random.seed(SEED)
        try:
            tf.config.experimental.enable_op_determinism()
        except (AttributeError, tf.errors.UnimplementedError):
            pass
        splits = build_run_rows(all_rows, run_index)
        all_test_negative_ids.append({row["source_id"] for row in splits["test"] if row["source_class"] == "COSMOS"})
        run_dir = RUN_ROOT / f"run_{run_index + 1:02d}"
        output = run_dir / "outputs"
        output.mkdir(parents=True)
        write_manifest(run_dir / "manifest.csv", [row for name in ("train", "validation", "test") for row in splits[name]])
        train = make_generator(splits["train"], 32, True, SEED)
        validation = make_generator(splits["validation"], 32, False, None)
        test = make_generator(splits["test"], 1, False, None)
        model = build_model()
        history = model.fit(train, validation_data=validation, epochs=40, verbose=2, callbacks=[
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.2, patience=8, min_lr=0.0001),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True, verbose=1),
        ])
        test_loss, test_accuracy = model.evaluate(test, verbose=0)
        test.reset()
        probabilities = model.predict(test, verbose=0)
        labels = np.asarray(test.classes, dtype=int)
        result = metrics(labels, probabilities)
        result.update({"run": run_index + 1, "keras_test_loss": float(test_loss), "keras_test_accuracy": float(test_accuracy), "epochs": len(history.history["loss"])})
        (output / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        (output / "training_history.json").write_text(json.dumps(history.history, indent=2) + "\n", encoding="utf-8")
        with (output / "test_predictions.csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=["absolute_path", "true_label", "predicted_label", "probability_lae"])
            writer.writeheader()
            for filename, label, probs in zip(test.filenames, labels, probabilities, strict=True):
                writer.writerow({"absolute_path": filename, "true_label": int(label), "predicted_label": int(probs.argmax()), "probability_lae": float(probs[1])})
        summary.append(result)
        print(f"completed run {run_index + 1}/{N_RUNS}: accuracy={result['accuracy']:.4f}, f1={result['f1_lae']:.4f}")
    if any(all_test_negative_ids[i] & all_test_negative_ids[j] for i in range(N_RUNS) for j in range(i + 1, N_RUNS)):
        raise ValueError("Disjoint negative-test contract violated")
    fields = list(summary[0])
    with (RUN_ROOT / "summary.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(summary)
    scalar = ["accuracy", "precision_lae", "recall_lae", "f1_lae", "roc_auc_lae", "pr_auc_lae"]
    aggregate = {name: {"mean": float(np.mean([row[name] for row in summary])), "std": float(np.std([row[name] for row in summary], ddof=1)), "min": float(np.min([row[name] for row in summary])), "max": float(np.max([row[name] for row in summary]))} for name in scalar}
    (RUN_ROOT / "aggregate_metrics.json").write_text(json.dumps(aggregate, indent=2) + "\n", encoding="utf-8")
    figure, axis = plt.subplots(figsize=(9, 5))
    axis.plot([row["run"] for row in summary], [row["accuracy"] for row in summary], marker="o", label="accuracy")
    axis.plot([row["run"] for row in summary], [row["f1_lae"] for row in summary], marker="o", label="LAE F1")
    axis.set(xlabel="controlled negative-composition run", ylabel="test metric", xticks=range(1, N_RUNS + 1), ylim=(0, 1))
    axis.grid(alpha=0.3)
    axis.legend()
    figure.tight_layout()
    figure.savefig(RUN_ROOT / "metrics_by_run.png", dpi=180)
    contract = {"kind": "controlled_negative_composition_robustness", "not_historical_reproduction": True, "n_runs": N_RUNS, "fixed_lae_splits": {name: len([row for row in all_rows if row["source_class"] == "SC4K" and row["split"] == name]) for name in ("train", "validation", "test")}, "negative_test_size": NEGATIVE_TEST_SIZE, "negative_test_groups_disjoint": True, "model": "controlled_32x32_baseline_v1 architecture and x/255 preprocessing", "seed": SEED}
    (RUN_ROOT / "CONTRACT.json").write_text(json.dumps(contract, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(aggregate, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
