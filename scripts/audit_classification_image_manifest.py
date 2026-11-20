"""Read-only audit of the preserved classification test image manifest."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import pandas as pd
from PIL import Image

from acquire_selection_level_a import config_root


def main() -> int:
    root = config_root()
    manifest_path = root / "COMPARISON" / "TestPredictions64SAM.csv"
    image_root = root / "data" / "RGB MASK2" / "Test"
    manifest = pd.read_csv(manifest_path)
    paths = [image_root / relative for relative in manifest["file"]]
    existing = [path for path in paths if path.is_file()]
    dimensions = Counter()
    nonstandard: list[dict[str, object]] = []
    for path in existing:
        with Image.open(path) as image:
            shape = f"{image.width}x{image.height}x{len(image.getbands())}"
            dimensions[shape] += 1
            if shape != "64x64x3":
                nonstandard.append({"file": str(path.relative_to(image_root)), "shape": shape})

    lae_ids = set(pd.read_pickle(root / "SC4K_COSMOS2020.pkl")["ID"].astype(str))
    nonlae_ids = set(pd.read_pickle(root / "sample.pkl")["ID"].astype(str))
    id_text = manifest["ID"].astype(str)
    relative_files = manifest["file"].astype(str).str.replace("\\\\", "/", regex=False)
    is_sc4k_source = relative_files.str.startswith("SC4K/")
    is_cosmos_source = relative_files.str.startswith("COSMOS/")
    true_label = pd.to_numeric(manifest["True label"], errors="coerce")
    predicted_type = manifest["Type"].astype(str)
    report = {
        "mode": "read_only_classification_image_manifest_audit",
        "manifest": str(manifest_path),
        "image_root": str(image_root),
        "rows": len(manifest),
        "predicted_types": predicted_type.value_counts().to_dict(),
        "ground_truth": {
            "true_label_counts": true_label.value_counts(dropna=False).to_dict(),
            "sc4k_source_images": int(is_sc4k_source.sum()),
            "cosmos_source_images": int(is_cosmos_source.sum()),
            "sc4k_with_true_label_0": int((is_sc4k_source & true_label.eq(0)).sum()),
            "cosmos_with_true_label_1": int((is_cosmos_source & true_label.eq(1)).sum()),
            "unclassified_source_paths": int((~is_sc4k_source & ~is_cosmos_source).sum()),
        },
        "existing_images": len(existing),
        "missing_images": len(manifest) - len(existing),
        "image_dimensions": dict(dimensions),
        "nonstandard_image_shapes": nonstandard,
        "labels": {
            "sc4k_source_rows_in_preserved_lae_set": int(id_text[is_sc4k_source].isin(lae_ids).sum()),
            "sc4k_source_rows": int(is_sc4k_source.sum()),
            "cosmos_source_rows_in_base_sample": int(id_text[is_cosmos_source].isin(nonlae_ids).sum()),
            "cosmos_source_rows": int(is_cosmos_source.sum()),
        },
        "note": (
            "Type is the model prediction (derived from class), while True label "
            "and the SC4K/COSMOS path indicate the historical test-set label. "
            "This does not claim the available checkpoint is the exact model that "
            "produced the historical probability table."
        ),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
