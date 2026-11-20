"""Read-only inventory of the thesis-defined 32x32 classification split."""

from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from PIL import Image

from acquire_selection_level_a import config_root


SPLITS = ("train", "validation", "test")
CLASSES = ("COSMOS", "SC4K")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def relative_key(path: Path, root: Path) -> tuple[str, str, str]:
    relative = path.relative_to(root)
    return relative.parts[0], relative.parts[1], str(relative)


def main() -> int:
    research_root = config_root()
    image_root = research_root / "data" / "32x32"
    files: list[Path] = []
    counts: dict[str, dict[str, int]] = {}
    dimensions: Counter[str] = Counter()
    nonstandard: list[dict[str, str]] = []
    hashes: defaultdict[str, list[str]] = defaultdict(list)
    names: defaultdict[str, list[str]] = defaultdict(list)

    for split in SPLITS:
        counts[split] = {}
        for source_class in CLASSES:
            directory = image_root / split / source_class
            class_files = sorted(path for path in directory.iterdir() if path.is_file())
            counts[split][source_class] = len(class_files)
            files.extend(class_files)

    for path in files:
        split, source_class, relative = relative_key(path, image_root)
        with Image.open(path) as image:
            shape = f"{image.width}x{image.height}x{len(image.getbands())}"
        dimensions[shape] += 1
        if shape != "32x32x3":
            nonstandard.append({"file": relative, "shape": shape})
        hashes[sha256(path)].append(relative)
        names[path.name].append(relative)

    exact_duplicates = [paths for paths in hashes.values() if len(paths) > 1]
    repeated_names = [paths for paths in names.values() if len(paths) > 1]
    report = {
        "mode": "read_only_thesis_32x32_split_audit",
        "image_root": str(image_root),
        "expected_structure": {split: list(CLASSES) for split in SPLITS},
        "counts": counts,
        "total_images": len(files),
        "image_dimensions": dict(dimensions),
        "nonstandard_image_shapes": nonstandard,
        "exact_content_duplicate_groups": len(exact_duplicates),
        "exact_content_duplicate_files": sum(len(group) for group in exact_duplicates),
        "exact_content_duplicate_examples": exact_duplicates[:10],
        "repeated_filename_groups": len(repeated_names),
        "repeated_filename_examples": repeated_names[:10],
        "note": (
            "Only data/32x32/{train,validation,test}/{COSMOS,SC4K} is audited. "
            "Perturbation folders are intentionally excluded. COSMOS is the nLAE "
            "class and SC4K is the LAE class in this historical representation."
        ),
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
