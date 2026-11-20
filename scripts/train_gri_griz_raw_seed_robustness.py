"""Repeated-seed robustness test for the paired raw-array A0/A1 GRI/GRIz comparison."""
from __future__ import annotations

import csv
import json
import random
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tensorflow as tf

from train_controlled_32x32_baseline import metrics

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "runs" / "controlled_32x32_gri_griz_twin_dataset_v1"
RUN = ROOT / "runs" / "controlled_32x32_gri_griz_raw_seed_robustness_v1"
SEEDS = tuple(range(20260902, 20260909))
METRIC_KEYS = ("accuracy", "precision_lae", "recall_lae", "f1_lae", "roc_auc_lae", "pr_auc_lae")


def build_model(channels: int) -> tf.keras.Model:
    net = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(32, 32, channels)),
        tf.keras.layers.Conv2D(32, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        tf.keras.layers.MaxPooling2D(2, 2),
        tf.keras.layers.Conv2D(64, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        tf.keras.layers.MaxPooling2D(2, 2),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(128, activation="relu"),
        tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(2, activation="softmax"),
    ])
    net.compile(loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"])
    return net


def reset_seed(seed: int) -> None:
    tf.keras.backend.clear_session()
    tf.keras.utils.set_random_seed(seed)
    random.seed(seed)
    np.random.seed(seed)
    try:
        tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError):
        pass


def read_manifest() -> tuple[dict[str, list[dict[str, str]]], dict[str, np.ndarray]]:
    with (DATA / "manifest.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    by_split = {name: [row for row in rows if row["split"] == name] for name in ("train", "validation", "test")}
    indices = {name: np.asarray([int(row["tensor_index"]) for row in subset]) for name, subset in by_split.items()}
    return by_split, indices


def write_predictions(path: Path, rows: list[dict[str, str]], labels: np.ndarray, probability: np.ndarray) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=("source_id", "relative_path", "true_label", "predicted_label", "probability_lae"))
        writer.writeheader()
        for row, label, item in zip(rows, labels, probability, strict=True):
            writer.writerow({"source_id": row["source_id"], "relative_path": row["relative_path"], "true_label": int(label), "predicted_label": int(item.argmax()), "probability_lae": float(item[1])})


def run_one(seed: int, name: str, values: np.ndarray, indices: dict[str, np.ndarray], labels: dict[str, np.ndarray], rows: dict[str, list[dict[str, str]]]) -> dict[str, object]:
    reset_seed(seed)
    output = RUN / f"seed_{seed}" / name / "outputs"
    output.mkdir(parents=True, exist_ok=False)
    one_hot = {split: tf.keras.utils.to_categorical(labels[split], num_classes=2) for split in labels}
    model = build_model(values.shape[-1])
    history = model.fit(
        values[indices["train"]], one_hot["train"],
        validation_data=(values[indices["validation"]], one_hot["validation"]),
        epochs=40,
        batch_size=32,
        verbose=2,
        callbacks=[
            tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.2, patience=8, min_lr=0.0001),
            tf.keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True, verbose=1),
            tf.keras.callbacks.ModelCheckpoint(output / "best_model.keras", monitor="val_loss", save_best_only=True),
        ],
    )
    loss, accuracy = model.evaluate(values[indices["test"]], one_hot["test"], verbose=0)
    probability = model.predict(values[indices["test"]], verbose=0)
    result = metrics(labels["test"], probability)
    result.update({"seed": seed, "run": name, "channels": int(values.shape[-1]), "epochs": len(history.history["loss"]), "keras_test_loss": float(loss), "keras_test_accuracy": float(accuracy)})
    (output / "test_metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    (output / "training_history.json").write_text(json.dumps(history.history, indent=2) + "\n", encoding="utf-8")
    write_predictions(output / "test_predictions.csv", rows["test"], labels["test"], probability)
    model.save(output / "model.keras")
    print(f"completed seed={seed} {name}: accuracy={result['accuracy']:.4f} f1={result['f1_lae']:.4f}", flush=True)
    return result


def write_aggregate(records: list[dict[str, object]]) -> None:
    pairs = {seed: {row["run"]: row for row in records if row["seed"] == seed} for seed in SEEDS}
    deltas: list[dict[str, float | int]] = []
    for seed, pair in pairs.items():
        row: dict[str, float | int] = {"seed": seed}
        for metric in METRIC_KEYS:
            row[f"delta_{metric}"] = float(pair["A1_raw_griz"][metric]) - float(pair["A0_raw_gri"][metric])
        deltas.append(row)
    with (RUN / "per_seed_metrics.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader(); writer.writerows(records)
    with (RUN / "paired_seed_deltas.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(deltas[0]))
        writer.writeheader(); writer.writerows(deltas)
    aggregate = {
        "seeds": list(SEEDS),
        "n_seeds": len(SEEDS),
        "per_model": {},
        "paired_deltas_a1_minus_a0": {},
        "predeclared_primary_metric": "f1_lae",
        "interpretation_rule": "Report mean, sample standard deviation and direction count; do not call this a significance test.",
    }
    for name in ("A0_raw_gri", "A1_raw_griz"):
        subset = [row for row in records if row["run"] == name]
        aggregate["per_model"][name] = {metric: {"mean": float(np.mean([float(row[metric]) for row in subset])), "sample_sd": float(np.std([float(row[metric]) for row in subset], ddof=1))} for metric in METRIC_KEYS}
    for metric in METRIC_KEYS:
        values = np.asarray([float(row[f"delta_{metric}"]) for row in deltas])
        aggregate["paired_deltas_a1_minus_a0"][metric] = {"mean": float(values.mean()), "sample_sd": float(values.std(ddof=1)), "negative_count": int((values < 0).sum()), "positive_count": int((values > 0).sum()), "zero_count": int((values == 0).sum())}
    (RUN / "aggregate_metrics.json").write_text(json.dumps(aggregate, indent=2) + "\n", encoding="utf-8")

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
    for label, color, marker in (("A0_raw_gri", "#2878b5", "o"), ("A1_raw_griz", "#e39c37", "s")):
        subset = {int(row["seed"]): row for row in records if row["run"] == label}
        axes[0].plot(SEEDS, [float(subset[seed]["f1_lae"]) for seed in SEEDS], marker=marker, color=color, label=label)
        axes[1].plot(SEEDS, [float(subset[seed]["recall_lae"]) for seed in SEEDS], marker=marker, color=color, label=label)
    axes[0].set_title("LAE F1 by seed")
    axes[1].set_title("LAE recall by seed")
    for axis in axes:
        axis.set_xlabel("seed")
        axis.set_ylim(0.60, 0.90)
        axis.grid(alpha=0.25)
        axis.tick_params(axis="x", rotation=30)
    axes[0].set_ylabel("test metric (664 paired sources)")
    axes[1].legend(loc="best")
    fig.suptitle("Raw-array robustness: A0 GRI versus A1 GRIz")
    fig.tight_layout()
    fig.savefig(RUN / "robustness_metrics.png", dpi=180, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    if RUN.exists():
        raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    rows, indices = read_manifest()
    labels = {split: np.asarray([int(row["label"]) for row in rows[split]]) for split in rows}
    tensor = np.load(DATA / "griz_signed_asinh.npy", mmap_mode="r")
    RUN.mkdir(parents=True)
    contract = {
        "kind": "paired_raw_gri_griz_repeated_seed_robustness",
        "source_experiment": "controlled_32x32_gri_griz_twin_paths_v4",
        "dataset": str(DATA),
        "seeds": list(SEEDS),
        "models": {"A0_raw_gri": "raw [g,r,i]", "A1_raw_griz": "raw [g,r,i,z]"},
        "fixed": "paired manifest, split, architecture, optimizer, callbacks, training limit, batch size, threshold and metrics",
        "primary_comparison": "A1_raw_griz minus A0_raw_gri within each seed",
        "primary_metric": "f1_lae",
        "test_sources": len(rows["test"]),
    }
    (RUN / "CONTRACT.json").write_text(json.dumps(contract, indent=2) + "\n", encoding="utf-8")
    records: list[dict[str, object]] = []
    for seed in SEEDS:
        records.append(run_one(seed, "A0_raw_gri", tensor[..., :3], indices, labels, rows))
        records.append(run_one(seed, "A1_raw_griz", tensor, indices, labels, rows))
    write_aggregate(records)
    print((RUN / "aggregate_metrics.json").read_text(encoding="utf-8"), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
