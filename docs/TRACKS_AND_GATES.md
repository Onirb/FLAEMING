# FLAEMING: two-track recovery plan

Date: 2026-08-22

## Purpose

The revisit has two complementary goals that must not share experiments,
metrics, artefacts, or conclusions:

1. **Track A — historical reproduction:** demonstrate what the thesis pipeline
   produced using the original rules, data lineage and model artefacts.
2. **Track B — controlled extension:** create a modern, versioned baseline and
   test one scientific or technical improvement at a time.

The output of Track A is evidence of reproducibility. The output of Track B is
new research. A better result in Track B never changes a historical result.

## Track A — historical reproduction

### Confirmed foundations

- The public COSMOS2020 selection-level reconstruction recovers the historical
  base nLAE pool exactly: 191,826 objects.
- The public SC4K/COSMOS reconstruction recovers 3,315 of 3,316 final selected
  LAEs. The one remaining source is a 0.002 arcsec boundary difference caused
  by coordinates in the currently available public catalogues.
- The stored 64x64 masked classification test image layer is complete:
  1,328 files, with 664 ground-truth LAE and 664 ground-truth nLAE examples.
  It is an internal experiment only, not the final thesis representation.
- The thesis-defined classification representation is GRI RGB at **32x32**.
  It explicitly records that 64x64 gave no performance improvement and added
  operational cost; the preserved `data/32x32` train, validation and test
  directories are therefore the primary classification artefacts to audit.
  The available folders have a different train/validation/test distribution
  from preserved notebook output, not merely a two-image test difference. This
  is logged as a split provenance gap; it does not block a documented
  reconstruction of the available data.
- Two regression artefacts already reproduce their saved prediction tables
  numerically within floating-point tolerance.

### Current blocking item

The exact checkpoint used for the thesis-defined 32x32 classifier
(`models/32x32MODEL.h5`) is absent from the recovered snapshot. The exact
checkpoint used for the saved internal 64x64
`TestPredictions64SAM.csv` probabilities is absent. The locally preserved
`best_model.h5` is useful for diagnostics but is not a substitute.

The 2026-08-22 archival audit searched the preserved FLAEMING snapshot and the
complete `origin/main` tree of `Onirb/FLAEMING` (commit
`dbe25a2b641837bfa9e4671d154809de67105745`, 2023-08-04). No checkpoint named
or patterned as the internal 64x64 masked hyperparameter model was found.
This establishes an evidence-backed absence for the internal 64x64 artefact in
the currently authorised
archives; it does not prove that no external backup exists.

### Next gates

1. If an external backup is later identified, search that approved location for
   `32x32MODEL.h5` and the internal 64x64 checkpoint.
2. If an original 3,316-per-class manifest and 32x32 checkpoint are found,
   recreate and replay the thesis-era split.
3. Until then, freeze the checkpoint absence in the provenance record and
   reproduce the documented 32x32 training protocol as a **separate
   reconstruction** (not an exact checkpoint replay).
4. Produce a compact reproducibility report: inputs, rules, versions, known
   boundary difference and numerical comparison.

## Track B — controlled extension

### Prerequisite

Track B starts from an explicit frozen baseline: the rebuilt selection rules,
image-generation contract and an independently trained classifier. It must
have its own experiment directory and model registry.

### Candidate sequence

1. Create a deterministic split by source identifier, with fixed seed and
   train/validation/test manifests.
2. Rebuild a baseline CNN with the thesis-defined 32x32 GRI RGB
   representation.
3. Record classification metrics beyond accuracy: precision, recall, F1,
   ROC-AUC, PR-AUC and confusion matrix.
4. Test exactly one change per run, for example image normalization, a modern
   architecture, class calibration or an uncertainty threshold.
5. Only after classification is stable, restart the regression experiments with
   provenance-linked targets and uncertainty/error analysis.

## Shared safeguards

- Original snapshot and externally acquired catalogues remain read-only.
- Every run records code revision, input manifests, parameters, metrics and
  output location.
- No notebook is run top-to-bottom against the original data directories.
- Large catalogue or mosaic downloads require an explicit approval before they
  begin.

## Decision points

No new decision is needed to audit the preserved 32x32 classification split.
The first Track B baseline is fixed: thesis-defined 32x32 GRI RGB. A 64x64
variant may later be retained only as a controlled ablation, not as the
reference baseline.
