# FLAEMING - methodological reconstruction

Date: 2026-08-22

## Scope and evidence

This document reconstructs the research pipeline before any new training or bulk
data processing. It combines:

- the MSc thesis *Unveiling the physical conditions for Lyman-alpha photons
  escape using Neural Network Activations* (2025), read in four blocks: data
  and image construction; classification; regression; results, limitations and
  future directions;
- the recovered local notebooks in `RESEARCH/FLAEMING/Codes/`;
- the historical repository `Onirb/FLAEMING` (`origin/main`, last update 2023);
- the public `Onirb/Tese` repository, which publishes result tables referenced
  by the thesis and was last updated in 2025.

The recovered local research directory remains immutable. The purpose here is
to make a reviewed, reproducible map of the work, not to rewrite its history.

## The scientific question

Can broadband imaging alone identify Lyman-alpha emitters (LAEs) and recover
useful information about redshift, Lyman-alpha luminosity and equivalent width?
The thesis additionally tests whether the visual features used by the models are
physically interpretable.

## Source catalogue availability

The recovered snapshot contains plausible source-level catalogue artifacts:

- `cosmos2020/COSMOS2020.csv` (about 487 MB) and `COSMOS2020.pkl` (about
  240 MB);
- `SC4K.csv` (about 26 MB) and `SC4K.pkl` (about 12 MB);
- derived products `sample.pkl` and `SC4K_COSMOS2020.pkl`.

The saved derived catalogues make it possible to validate the downstream
selection and model stages. They do not replace the raw FITS catalogues needed
to rerun the original positional cross-match from scratch. See
`SELECTION_PROVENANCE.md` for the confirmed boundary.

## Reconstructed pipeline

```text
SC4K LAE catalogue + COSMOS2020 Classic catalogue
  -> positional cross-match and quality cuts
  -> balanced LAE/nLAE samples and prediction catalogue
  -> Subaru/HSC g+, r+, i+ FITS cutouts
  -> Lupton RGB composite (i=red, r=green, g=blue)
  -> train/test/validation image manifests
  -> classification / regression / robustness / interpretability
  -> predictions and scientific comparison
```

### 1. Sample construction - `Codes/SELECTION.ipynb`

1. Start from the SC4K LAE catalogue and cross-match it to COSMOS2020 Classic
   using RA/Dec, best symmetric match and a 1 arcsecond maximum separation.
2. Apply the `SC_ip_MAG_APER3 > 22` cut to reduce AGN contamination. The thesis
   reports 3,317 final LAEs.
3. Exclude those LAEs from COSMOS2020, select the remaining sources with
   `2 < zphot < 6` and valid `SC_ip_MAG_APER3` values, and draw nLAEs in matched
   redshift and i-band-magnitude bins.
4. Keep a base nLAE sample and six additional independently drawn samples. They
   form seven negative-class variants for robustness experiments.
5. Preserve the remaining eligible COSMOS2020 sources as the unlabeled
   prediction catalogue.

**Scientific invariant:** all train/test conclusions depend on the LAE/nLAE
sampling manifest. It must be preserved with a random seed or a frozen table.

### 2. Image construction - `Codes/RGBGeneration.ipynb`

1. Locate each source on Subaru/HSC PSF-homogenized g+, r+ and i+ mosaics.
2. Extract aligned FITS cutouts through WCS coordinates (`SkyCoord`, `Cutout2D`).
3. Create a Lupton RGB image using `make_lupton_rgb(i, r, g)`.
4. Create folder/manifests for training, validation, test and prediction images.

The thesis explains the scientific representation as 32x32 RGB images and
states that a larger 64x64 representation did not improve the experiment.
The notebooks also retain later 64x64 and masked variants. Those are historical
experiments, not automatically interchangeable inputs.

### 3. Classification - `Codes/CLASS.ipynb`

1. Normalize images and fit a binary LAE/nLAE CNN.
2. Compare the initial custom CNN with a Keras Tuner `RandomSearch` variant and
   with reference architectures (VGG19, Xception, ResNet50, DenseNet121 and
   ViT). The thesis selects the lightweight tuned custom model for the final
   prediction workflow.
3. Train the same selected architecture against all seven nLAE variants.
4. Measure accuracy, precision, recall and F1; then apply the model to the
   unlabeled COSMOS catalogue and cross-match candidate predictions to HETDEX.
5. Generate SmoothGrad saliency maps, including analysis of high-confidence
   errors.

**Important implementation discrepancy:** the thesis describes the final model
with `(32, 32, 3)` input, while the recovered `CLASS.ipynb` creates the saved
historical prediction table with `models/64x64 MASK_Hyperparams.h5`. That
artifact is absent from both the recovered snapshot and `Onirb/FLAEMING`.
Therefore, the historical 64x64 prediction table cannot yet be claimed as an
exactly reproducible run.

### 4. Regression - `Codes/REG.ipynb` and `Codes/REGRESSION.ipynb`

Regression uses only the labeled LAE sample. Targets are redshift, Lyman-alpha
luminosity and `log10(EW0)`; luminosity is robust-scaled and EW is log-scaled.
The preserved regression prediction manifest has 3,316 known SC4K/COSMOS
cross-matched LAEs. It is therefore a characterization set, not the unlabeled
approximately 190 thousand-source COSMOS candidate catalogue.
Three strategies were explored:

1. **Independent CNNs:** one model per target. Redshift and EW were the stronger
   independent targets; luminosity was the weakest.
2. **Chained model:** feed the redshift prediction into the luminosity network
   after the image feature extractor. This modestly improved luminosity.
3. **Joint multi-target CNN:** predict all three targets together. The thesis
   identifies it as the strongest overall result, while noting that per-target
   final metrics were not retained.

Operationally, classification is the first gate for the broad photometric
catalogue: it identifies LAE-like candidates where spectroscopy would be
expensive. Regression is the second stage: it characterizes the selected
candidates with redshift, luminosity and equivalent-width estimates. The
historical regression experiments are validated on known LAEs because only
they provide supervised target labels.

The archived repository contains four regression model artifacts. Only
`REG_32X32-MUTUAL.h5` matches byte-for-byte between GitHub and the recovered
snapshot; the other local variants differ and are retained as separate
artifacts. See `GITHUB_ARCHIVE_AUDIT.md`.

### 5. Interpretation and limits

The thesis reports stable classification behaviour across the seven negative
samples, but a conservative classifier: high precision in the HETDEX check and
lower recall. Saliency analyses point primarily to compact central emission in
LAEs; blending, nearby objects and background/contrast calibration are plausible
failure modes.

The stated future directions are more photometric bands, improved background
calibration, alternate resolutions, multiple saliency methods and testing on
new surveys. These are scientific extensions, not prerequisites for recovering
the original pipeline.

## Safe order for the revisit

| Stage | Objective | Status | Why it comes here |
| --- | --- | --- | --- |
| 0 | Preserve and inventory sources | Complete | Avoid overwriting the recovered snapshot. |
| 1 | Link historical GitHub sources and audit provenance | Complete | Establish which artifact belongs to which history. |
| 2 | Validate one classification chain: table -> image -> available model -> prediction | Complete, non-exact checkpoint | Confirms current environment and image access. |
| 3 | Validate regression artifacts against their saved tables/manifests | Complete for redshift and luminosity | Two model/table pairs agree to floating-point precision on ten rows. |
| 4 | Recover the exact classifier or reproduce its training inputs | Pending | Required for exact classification reproduction. |
| 5 | Rebuild selection and RGB generation from original catalogues/FITS | Deferred | Computationally heavy; needed only if artifacts cannot be recovered. |
| 6 | Modernize or extend the science | Future decision | Must begin from a validated baseline. |

## Immediate next action

Trace the EW model/table pair, whose output does not yet agree with the
preserved table. This keeps the remaining uncertainty isolated without
regenerating FITS cutouts or training new networks.

## What must not be done yet

- Do not run the original notebooks top-to-bottom: they mix exploratory cells,
  hard-coded Linux paths and historical outputs.
- Do not replace local model files with GitHub versions.
- Do not regenerate images or train models before a versioned manifest and
  preprocessing contract are established.
