"""Resolve an already-recorded classification sample without running a model."""

from __future__ import annotations

import csv
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class SampleResolution:
    table: str
    row_number: int
    source_file: str
    image_path: str | None
    exists: bool
    metadata: dict[str, str]


def resolve_first_sample(table_path: Path, test_images_root: Path) -> SampleResolution:
    """Find the first CSV sample in its expected class subfolder.

    The original CSV stores paths relative to a class folder (for example,
    ``COSMOS/<filename>.jpg``). This function never modifies the table or image.
    """
    with table_path.open("r", encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        row = next(rows, None)
    if row is None:
        raise ValueError(f"Tabela sem linhas: {table_path}")

    raw = (row.get("file") or "").strip().replace("\\", "/").lstrip("/")
    expected = test_images_root / Path(raw)
    if expected.exists():
        resolved = expected
    else:
        name = Path(raw).name
        matches = list(test_images_root.rglob(name)) if name else []
        resolved = matches[0] if len(matches) == 1 else None

    metadata = {key: value for key, value in row.items() if key != "file" and value is not None}
    return SampleResolution(
        table=str(table_path),
        row_number=1,
        source_file=raw,
        image_path=str(resolved) if resolved else None,
        exists=bool(resolved and resolved.exists()),
        metadata=metadata,
    )


def sample_to_dict(sample: SampleResolution) -> dict[str, object]:
    return asdict(sample)
