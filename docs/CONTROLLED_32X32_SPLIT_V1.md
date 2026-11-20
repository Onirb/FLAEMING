# Controlled 32x32 split v1

This manifest is the input boundary for Track B. It does not replace the
historical folder split and does not make a historical-performance claim.

- input: every available 32x32 GRI RGB image from the read-only snapshot;
- identity: class plus the source identifier encoded in the filename;
- ordering: SHA-256 over fixed seed `20260824`, class and identifier;
- allocation: stratified 72% train, 18% validation and 10% test;
- output: `runs/controlled_32x32_split_v1/image_manifest.csv` and its contract.

The manifest preserves the original folder split as `source_split` for audit,
but the controlled split is determined only by identity and seed. Future Track
B training must consume this manifest directly and store its own model,
metrics and predictions in a separate run directory.
