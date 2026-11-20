"""Rebuild the public nLAE candidate pool after the validated cross-match."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from acquire_selection_level_a import acquisition_root, config_root


def main() -> int:
    root = acquisition_root()
    output = root / "generated" / "nonlae-candidate-pool"
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite existing output: {output}")
    output.mkdir(parents=True)

    cosmos = pd.read_csv(root / "COSMOS2020_CLASSIC_selection_columns.csv")
    matched = pd.read_csv(
        root / "generated" / "mutual-1arcsec" / "crossmatch_ip_selection.csv"
    )
    eligible = cosmos[
        cosmos["sc_ip_mag_aper3"].between(0, 40, inclusive="neither")
        & cosmos["lp_zbest"].between(2, 6, inclusive="neither")
        & ~cosmos["id"].isin(matched["id"])
    ].copy()
    pool_path = output / "COSMOS2020_nonlae_candidate_pool.csv"
    eligible.to_csv(pool_path, index=False)

    historical = pd.read_pickle(config_root() / "COSMOS2020.pkl")
    historical_ids = set(historical["ID"].astype(str))
    rebuilt_ids = set(eligible["id"].astype(str))
    report = {
        "mode": "derived_public_nonlae_candidate_pool",
        "rules": {
            "photoz": "2 < lp_zBEST < 6",
            "i_band": "0 < SC_ip_MAG_APER3 < 40",
            "exclude": "all public mutual SC4K/COSMOS matches with valid i-band",
        },
        "counts": {
            "public_candidate_pool": len(eligible),
            "historical_candidate_pool": len(historical),
            "shared_ids": len(rebuilt_ids & historical_ids),
            "public_only_ids": len(rebuilt_ids - historical_ids),
            "historical_only_ids": len(historical_ids - rebuilt_ids),
        },
        "output": str(pool_path),
        "warning": (
            "This derives from the current IRSA service subset. It is a public "
            "rebuild and is not a byte-identical replacement for COSMOS2020.pkl."
        ),
    }
    (output / "summary.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
