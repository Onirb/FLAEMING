"""Audit historical Array_GIRZ artefacts and notebook provenance, read-only."""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from astropy.io import fits

from flaeming_revisit.paths import load_research_root


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = load_research_root(PROJECT_ROOT / "config" / "paths.local.json")
ARRAY_ROOT = SOURCE_ROOT / "data" / "Array_GIRZ"
NOTEBOOK_ROOT = SOURCE_ROOT / "Codes"
RUN_ROOT = PROJECT_ROOT / "runs" / "historical_girz_array_audit_v4"
TERMS = ("array_girz", "girz", "array_gri", "make_lupton")


def main() -> int:
    if RUN_ROOT.exists():
        raise FileExistsError(f"Refusing to overwrite existing audit: {RUN_ROOT}")
    RUN_ROOT.mkdir(parents=True)
    files = list(ARRAY_ROOT.rglob("*.fits"))
    shapes: Counter[str] = Counter()
    dtypes: Counter[str] = Counter()
    header_naxis: Counter[str] = Counter()
    hdu_layouts: Counter[str] = Counter()
    errors: list[dict[str, str]] = []
    # A representative header/data check establishes the stored artefact type.
    # Full source-by-source completeness is audited separately by the new GRIz
    # feasibility audit, avoiding needless bulk reads of legacy files here.
    for path in files[:12]:
        try:
            with fits.open(path, memmap=True) as hdul:
                image_hdus = [hdu for hdu in hdul if hdu.data is not None]
                if not image_hdus:
                    raise ValueError("FITS has no image extension")
                for hdu in image_hdus:
                    shapes[str(tuple(hdu.data.shape))] += 1
                    dtypes[str(hdu.data.dtype)] += 1
                    header_naxis[str(hdu.header.get("NAXIS"))] += 1
                hdu_layouts[" | ".join(f"{index}:{None if hdu.data is None else tuple(hdu.data.shape)}" for index, hdu in enumerate(hdul))] += 1
        except Exception as error:
            errors.append({"path": str(path), "error": f"{type(error).__name__}: {error}"})
    cells: list[dict[str, object]] = []
    for notebook in NOTEBOOK_ROOT.glob("RGBGeneration*.ipynb"):
        document = json.loads(notebook.read_text(encoding="utf-8"))
        for index, cell in enumerate(document.get("cells", [])):
            if cell.get("cell_type") != "code":
                continue
            source = "".join(cell.get("source", []))
            if any(term in source.lower() for term in TERMS):
                cells.append({"notebook": notebook.name, "cell": index, "source": source})
    notebook_report = []
    for cell in cells:
        notebook_report.extend([f"## {cell['notebook']} — cell {cell['cell']}", "```python", str(cell["source"]).rstrip(), "```", ""])
    (RUN_ROOT / "notebook_cells.md").write_text("\n".join(notebook_report), encoding="utf-8")
    summary = {
        "kind": "historical_array_girz_read_only_audit",
        "array_root": str(ARRAY_ROOT),
        "fits_files": len(files),
        "data_shapes": dict(shapes),
        "data_dtypes": dict(dtypes),
        "header_naxis": dict(header_naxis),
        "hdu_layouts": dict(hdu_layouts),
        "unreadable_files": errors,
        "matching_notebook_cells": [{"notebook": cell["notebook"], "cell": cell["cell"]} for cell in cells],
    }
    (RUN_ROOT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
