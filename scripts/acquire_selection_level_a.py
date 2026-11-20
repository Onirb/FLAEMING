"""Acquire the minimal public inputs needed to reproduce FLAEMING selection.

The script never writes into the recovered research snapshot and refuses to
overwrite an earlier acquisition. It downloads the SC4K catalogue and starts,
polls or retrieves a five-column COSMOS2020 Classic TAP export.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SC4K_URL = (
    "https://irsa.ipac.caltech.edu/data/COSMOS/tables/sc4k/"
    "SC4K_LAEs_catalogue_v1.0_Table_A1.dat"
)
TAP_ASYNC_URL = "https://irsa.ipac.caltech.edu/TAP/async"
QUERY = (
    "SELECT id,ra,dec,sc_ip_mag_aper3,lp_zbest "
    "FROM cosmos2020c"
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def config_root() -> Path:
    config = json.loads(
        (PROJECT_ROOT / "config" / "paths.local.json").read_text(encoding="utf-8")
    )
    return Path(config["research_root"])


def acquisition_root() -> Path:
    return config_root() / "acquired" / "selection-level-a-2026-08-22"


def download(url: str, destination: Path) -> None:
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite {destination}")
    temporary = destination.with_suffix(destination.suffix + ".part")
    try:
        with urllib.request.urlopen(url, timeout=120) as source, temporary.open("wb") as target:
            shutil.copyfileobj(source, target)
        temporary.replace(destination)
    finally:
        if temporary.exists():
            temporary.unlink()


def write_manifest(root: Path, payload: dict[str, object]) -> None:
    (root / "manifest.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def start(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=False)
    sc4k_path = root / "SC4K_LAEs_catalogue_v1.0_Table_A1.dat"
    download(SC4K_URL, sc4k_path)
    request_data = urllib.parse.urlencode(
        {
            "REQUEST": "doQuery",
            "LANG": "ADQL",
            "FORMAT": "csv",
            "QUERY": QUERY,
        }
    ).encode("utf-8")
    request = urllib.request.Request(TAP_ASYNC_URL, data=request_data, method="POST")
    with urllib.request.urlopen(request, timeout=120) as response:
        job_url = response.geturl().rstrip("/")
    manifest: dict[str, object] = {
        "acquired_at_utc": datetime.now(timezone.utc).isoformat(),
        "mode": "selection_level_a",
        "do_not_overwrite": True,
        "sources": {
            "sc4k": {
                "url": SC4K_URL,
                "file": sc4k_path.name,
                "bytes": sc4k_path.stat().st_size,
                "sha256": sha256(sc4k_path),
            },
            "cosmos2020_classic": {
                "service": "IRSA TAP",
                "table": "cosmos2020c",
                "query": QUERY,
                "historical_to_current_columns": {
                    "ID": "id",
                    "ALPHA_J2000": "ra",
                    "DELTA_J2000": "dec",
                    "SC_ip_MAG_APER3": "sc_ip_mag_aper3",
                    "lp_zBEST": "lp_zbest",
                },
                "job_url": job_url,
                "result_url": f"{job_url}/results/result",
                "file": "COSMOS2020_CLASSIC_selection_columns.csv",
            },
        },
    }
    write_manifest(root, manifest)
    print(json.dumps({"status": "started", "root": str(root), "job_url": job_url}, indent=2))


def load_manifest(root: Path) -> dict[str, object]:
    return json.loads((root / "manifest.json").read_text(encoding="utf-8"))


def status(root: Path) -> None:
    manifest = load_manifest(root)
    cosmos = manifest["sources"]["cosmos2020_classic"]
    with urllib.request.urlopen(f"{cosmos['job_url']}/phase", timeout=60) as response:
        phase = response.read().decode("utf-8").strip()
    print(json.dumps({"status": phase, "root": str(root), "job_url": cosmos["job_url"]}, indent=2))


def retrieve(root: Path) -> None:
    manifest = load_manifest(root)
    cosmos = manifest["sources"]["cosmos2020_classic"]
    destination = root / cosmos["file"]
    download(str(cosmos["result_url"]), destination)
    cosmos["bytes"] = destination.stat().st_size
    cosmos["sha256"] = sha256(destination)
    cosmos["retrieved_at_utc"] = datetime.now(timezone.utc).isoformat()
    write_manifest(root, manifest)
    print(json.dumps({"status": "retrieved", "file": str(destination), "bytes": cosmos["bytes"]}, indent=2))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("start", "status", "retrieve"))
    args = parser.parse_args()
    root = acquisition_root()
    if args.action == "start":
        start(root)
    elif args.action == "status":
        status(root)
    else:
        retrieve(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
