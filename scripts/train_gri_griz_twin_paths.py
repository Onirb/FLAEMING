"""Train paired raw-array and Lupton-plus-z GRIz experiments."""
from __future__ import annotations
import csv, json, random
from pathlib import Path
import numpy as np
import tensorflow as tf
from PIL import Image
from train_controlled_32x32_baseline import SEED, metrics

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "runs" / "controlled_32x32_gri_griz_twin_dataset_v1"
RUN = ROOT / "runs" / "controlled_32x32_gri_griz_twin_paths_v4"

def model(channels: int) -> tf.keras.Model:
    net = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(32, 32, channels)),
        tf.keras.layers.Conv2D(32, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        tf.keras.layers.MaxPooling2D(2, 2),
        tf.keras.layers.Conv2D(64, (5, 5), activation="relu", kernel_regularizer=tf.keras.regularizers.l2(0.001)),
        tf.keras.layers.MaxPooling2D(2, 2), tf.keras.layers.Flatten(), tf.keras.layers.Dropout(0.5),
        tf.keras.layers.Dense(128, activation="relu"), tf.keras.layers.Dropout(0.5), tf.keras.layers.Dense(2, activation="softmax")])
    net.compile(loss="binary_crossentropy", optimizer="adam", metrics=["accuracy"])
    return net

def reset_seed() -> None:
    tf.keras.backend.clear_session(); tf.keras.utils.set_random_seed(SEED); random.seed(SEED); np.random.seed(SEED)
    try: tf.config.experimental.enable_op_determinism()
    except (AttributeError, tf.errors.UnimplementedError): pass

def write_predictions(path: Path, rows, labels, probabilities) -> None:
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["source_id", "relative_path", "true_label", "predicted_label", "probability_lae"]); writer.writeheader()
        for row, label, prob in zip(rows, labels, probabilities, strict=True): writer.writerow({"source_id":row["source_id"],"relative_path":row["relative_path"],"true_label":int(label),"predicted_label":int(prob.argmax()),"probability_lae":float(prob[1])})

def main() -> int:
    if RUN.exists(): raise FileExistsError(f"Refusing to overwrite existing run: {RUN}")
    with (DATA / "manifest.csv").open(encoding="utf-8", newline="") as stream: rows = list(csv.DictReader(stream))
    by_split = {name:[row for row in rows if row["split"] == name] for name in ("train","validation","test")}
    indices = {name:np.asarray([int(row["tensor_index"]) for row in subset]) for name,subset in by_split.items()}
    labels = {name:np.asarray([int(row["label"]) for row in subset]) for name,subset in by_split.items()}
    tensor = np.load(DATA / "griz_signed_asinh.npy", mmap_mode="r")
    rgb = np.empty((len(rows),32,32,3), dtype=np.float32)
    for row in rows:
        with Image.open(row["absolute_path"]) as image: rgb[int(row["tensor_index"])] = np.asarray(image.convert("RGB"), dtype=np.float32) / 255.0
    inputs = {
        "A0_raw_gri": tensor[..., :3], "A1_raw_griz": tensor,
        "B0_lupton_gri": rgb, "B1_lupton_gri_plus_z": None,
    }
    inputs["B1_lupton_gri_plus_z"] = np.concatenate([rgb, np.asarray(tensor[..., 3:4])], axis=-1)
    RUN.mkdir(parents=True); summary=[]
    for name, values in inputs.items():
        reset_seed(); output=RUN/name/"outputs"; output.mkdir(parents=True)
        train, validation, test = values[indices["train"]], values[indices["validation"]], values[indices["test"]]
        one_hot = {split: tf.keras.utils.to_categorical(labels[split], num_classes=2) for split in labels}
        net=model(values.shape[-1]); history=net.fit(train, one_hot["train"], validation_data=(validation,one_hot["validation"]), epochs=40, batch_size=32, verbose=2, callbacks=[tf.keras.callbacks.ReduceLROnPlateau(monitor="val_loss",factor=.2,patience=8,min_lr=.0001),tf.keras.callbacks.EarlyStopping(monitor="val_loss",patience=6,restore_best_weights=True,verbose=1),tf.keras.callbacks.ModelCheckpoint(output/"best_model.keras",monitor="val_loss",save_best_only=True)])
        loss, accuracy=net.evaluate(test,one_hot["test"],verbose=0); prob=net.predict(test,verbose=0); result=metrics(labels["test"],prob); result.update({"run":name,"channels":values.shape[-1],"epochs":len(history.history["loss"]),"keras_test_loss":float(loss),"keras_test_accuracy":float(accuracy)})
        (output/"test_metrics.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8"); (output/"training_history.json").write_text(json.dumps(history.history,indent=2)+"\n",encoding="utf-8"); write_predictions(output/"test_predictions.csv",by_split["test"],labels["test"],prob); net.save(output/"model.keras"); summary.append(result); print(f"completed {name}: accuracy={result['accuracy']:.4f} f1={result['f1_lae']:.4f}")
    with (RUN/"summary.csv").open("w",newline="",encoding="utf-8") as stream: writer=csv.DictWriter(stream,fieldnames=list(summary[0])); writer.writeheader(); writer.writerows(summary)
    contract={"kind":"paired_gri_griz_twin_paths","dataset":str(DATA),"models":{"A0":"raw g,r,i","A1":"raw g,r,i,z","B0":"existing Lupton RGB JPEG","B1":"existing Lupton RGB JPEG plus signed-asinh z"},"fixed":"paired manifest, seed, architecture, optimizer, callbacks and metrics","comparisons":{"raw":"A1-A0","lupton":"B1-B0"}}
    (RUN/"CONTRACT.json").write_text(json.dumps(contract,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2)); return 0
if __name__ == "__main__": raise SystemExit(main())
