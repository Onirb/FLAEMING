# Historical 32x32 perturbation audit

## Fact

The perturbation in the thesis is **not** geometric data augmentation. In
`Codes/CLASS.ipynb`, cell 11, rotation, shifts, flip and zoom are commented
out; only `rescale=1/255` is active for the 32x32 RGB generator.

The thesis says that seven models retain the LAE set and vary the nLAE set.
Thesis: `docs/rag/thesis/chapter-05-discussion.md`, section 5.2, PDF pp. 88-92
(thesis pp. 72-76), and section 5.3, PDF pp. 93-98 (thesis pp. 77-82).

The preserved test prediction tables confirm this precisely:

- `TestPred32.csv` and `TestPred32_sample1.csv` through `sample6` each have
  662 rows: 331 LAEs and 331 nLAEs.
- The 331 LAE IDs are identical across all seven test tables.
- The nLAE ID overlap is zero for every pair of the seven tables; each test
  set uses a distinct 331-object negative sample.

The read-only snapshot retains `data/32x32/pertubation/sample2` with `train`
and `validation` image trees, but does not retain the corresponding image
trees for sample0, sample1 or samples3--6. It does preserve the seven test
prediction CSVs and the later `Pred32_sample0`--`sample6` output tables.

## Inference

The historical analysis establishes robustness to changes in negative-class
composition, not invariance to rotations, flips or other synthetic image
transformations. Its seven test sets are deliberately disjoint in nLAEs, so
their per-set metrics cannot be treated as repeated measurements on the same
negative test objects.

The exact seven-run historical training replay is not currently possible:
six training/validation image compositions are missing. The retained test
tables are sufficient for provenance and descriptive cross-run analysis, but
not for retraining the missing models.

## Decision boundary

Do not synthesize replacements for the missing historical samples. A future
controlled robustness experiment must be declared separately, with an explicit
design: e.g. repeated source-ID splits of the available manifest, keeping the
LAEs fixed while drawing disjoint nLAE test groups, or a different balanced
resampling design. Such a run would test the same *question* but would not be
an exact historical reproduction.

## Validation

The ID comparison was performed on the seven preserved `TestPred32*.csv`
files. Source-image inventory was performed on the read-only perturbation
directory without changing it.
