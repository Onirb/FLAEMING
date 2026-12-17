# Decision log — FLAEMING revisit

This is the durable record for choices that affect reproducibility,
interpretation, scope, or future work. Add a new numbered entry rather than
rewriting an earlier decision.

## Template

### DNNN — short title

- **Date:** YYYY-MM-DD
- **Status:** proposed | accepted | superseded
- **Question:**
- **Fact:** directly supported observations, with source links or local paths.
- **Inference:** interpretation of those facts; state uncertainty.
- **Decision:** action taken and its boundary.
- **Consequences:** what becomes possible, deferred, or invalid.
- **Validation:** artifact(s), test(s), or review needed.

---

### D001 — Preserve the 32x32 classifier as the reproduction baseline

- **Date:** 2026-08-24
- **Status:** accepted
- **Question:** Which input image size is the baseline for reproducing thesis
  classification results?
- **Fact:** the thesis workflow and original project material identify 32x32
  RGB inputs as the classifier dataset. The 64x64 material was an internal
  experiment and did not replace the reported workflow.
- **Sources:** `docs/THESIS_32X32_MODEL_LINEAGE.md`; thesis and source
  notebooks recorded in that report.
- **Inference:** a 64x64 rerun would be a new experiment, not a direct
  reproduction.
- **Decision:** use 32x32 as the only reproduction baseline. Version any
  64x64 comparison as an extension.
- **Consequences:** historical metrics remain comparable; higher-resolution
  exploration is deferred until the baseline is reproducible.
- **Validation:** controlled split and replay artifacts in `runs/`.

### D002 — Separate historical band labels from physical redshift interpretation

- **Date:** 2026-08-24
- **Status:** accepted
- **Question:** How should the historical `redshift` field be used?
- **Fact:** original selection code assigns that field from filter/band for
  grouping and sampling. Public SC4K metadata provides a nominal redshift tied
  to each selection filter, while neither field is an individual spectroscopic
  measurement by itself.
- **Sources:** `docs/SC4K_SELECTION_REDSHIFT_PROVENANCE.md`; `Codes/SELECTION.ipynb`
  (historical source snapshot); Sobral et al. 2018, SC4K.
- **Inference:** using the historical label as an individual physical redshift
  would overstate the precision of the source data.
- **Decision:** retain historical labels only for historical replay and use
  public nominal filter redshift with an explicit limitation in new analyses.
- **Consequences:** plots and reports must name the redshift type used.
- **Validation:** `runs/sc4k_public_redshift_audit_v1/`.

### D003 — Evidence-first documentation contract

- **Date:** 2026-08-24
- **Status:** accepted
- **Question:** How should future technical and scientific decisions be
  communicated?
- **Fact:** project context is distributed across the thesis, notebooks,
  catalogues, papers, and derived artifacts.
- **Decision:** document non-trivial work as Fact → Inference → Decision and
  attach sources near the claim. State uncertainty rather than filling gaps.
- **Consequences:** results are easier to audit and hand over; unsupported
  interpretations are visibly separated from measured results.
- **Validation:** review each new `runs/` report against this template.

### D004 — Page-traceable local retrieval corpus for the thesis

- **Date:** 2026-08-24
- **Status:** accepted
- **Question:** How should the thesis be made easier to search without losing
  citation precision or changing the canonical PDF?
- **Fact:** the source thesis has 121 PDF pages and six numbered chapters;
  chapter boundaries were confirmed from its contents and title pages.
- **Sources:** local thesis PDF; `docs/rag/thesis/manifest.json`.
- **Inference:** chapter-level Markdown plus page anchors supports targeted
  retrieval more reliably than a single unstructured extracted-text file.
- **Decision:** generate `docs/rag/thesis/` from the read-only PDF using
  `scripts/build_thesis_rag.py`. Preserve PDF and printed-thesis page anchors,
  expose topic tags in `TAG_INDEX.xml`, and cite the page block used.
- **Consequences:** the corpus is a retrieval aid, not an independent source;
  it must be regenerated when the input PDF changes.
- **Validation:** XML parses, all eight corpus documents are present, and each
  expected PDF page is represented once.

### D005 — Gate calibrated narrow-band photometry behind direct measurements

- **Date:** 2026-08-24
- **Status:** accepted
- **Question:** Can the curve-aware excess proxy be promoted to calibrated
  flux or EW for current candidates?
- **Fact:** local COSMOS columns provide direct NB711/NB816 photometry but no
  NB392/NB501 measurement columns. NB392 and NB501 are INT/WFC filters, while
  NB711/NB816 are Subaru/Suprime-Cam filters.
- **Sources:** `docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md`; Sobral et
  al. (2018), SC4K, section 2.2.
- **Inference:** adjacent broad/intermediate-band photometry cannot recreate an
  unobserved narrow-band measurement with its uncertainty and survey-specific
  correction.
- **Decision:** retain the proxy as exploratory. Start calibrated work only
  when all direct-measurement, continuum, aperture, transmission, uncertainty,
  and validation gates are met.
- **Consequences:** prevents candidates from being misreported as calibrated
  LAEs; NB711/NB816 may become a later local pilot.
- **Validation:** gate checklist and validation against known SC4K sources.

### D006 — Freeze the controlled 32x32 baseline for Track B

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** Which run is the reference for controlled extensions?
- **Fact:** the controlled source-ID split and baseline training contract are
  explicit and its 664-image test metrics are preserved; the historical
  checkpoint remains absent.
- **Sources:** `docs/REPRODUCIBILITY_REPORT_V2.md`; controlled run outputs.
- **Inference:** the controlled baseline is comparable to future controlled
  changes, whereas the historical reconstruction is not an optimisation target.
- **Decision:** freeze `controlled_32x32_baseline_v1` as the Track B reference.
- **Consequences:** future runs must retain its manifest and modify one declared
  factor only; they cannot overwrite historical claims.
- **Validation:** each extension compares its complete metrics against the
  frozen baseline.

### D007 — Do not adopt channel standardization as baseline preprocessing

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** Should train-only RGB channel standardization replace `x/255`?
- **Fact:** under the frozen manifest and model contract, it yielded accuracy
  0.7560 and LAE F1 0.7568, versus baseline 0.7575 and 0.7643. Ranking AUCs
  increased slightly while LAE recall fell.
- **Sources:** `runs/controlled_32x32_channel_standardization_v1/RESULT.md`.
- **Inference:** it is not an overall improvement under the primary metrics
  declared for this classification baseline.
- **Decision:** keep baseline `x/255` preprocessing; retain this run as a
  controlled negative/neutral result.
- **Consequences:** the next Track B extension changes another single factor.
- **Validation:** metrics and predictions are saved with the run.

### D008 - Preserve the thesis AGN-exclusion policy in local reproductions

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** How should the 3,346-source boosting sample and the 3,316-row recovered thesis sample be compared?
- **Fact:** the boosting study retained 30 AGNs. The thesis workflow removes bright sources with `SC_ip_MAG_APER3 > 22` to reduce AGN contamination; the recovered thesis table has 3,316 rows. The exact 30-object reconciliation is project provenance supplied by the thesis author.
- **Sources:** `docs/METHODOLOGY_RECONSTRUCTION.md`, steps 1-2; thesis RAG Chapter 2 data-selection section; Vale et al. (2025), section 3.1; author provenance, 2026-08-25.
- **Inference:** the 30-row difference is a deliberate scientific selection difference, not a missing-data discrepancy. It does not determine the per-filter difference in usable broadband coverage.
- **Decision:** keep the AGN-excluded thesis sample as the local historical baseline. Label SED results as a thesis-policy reproduction. A direct comparison with the boosting paper must recreate its pre-cut sample and use its direct-flux eligibility rule as a separate, versioned analysis.
- **Consequences:** no numerical agreement claim across the two policies; filter-slice counts retain their own coverage audit.
- **Validation:** `runs/vale_broadband_sed_reproduction_v1/COMPARABILITY_AUDIT.md`.

### D009 - Freeze the current direct-flux SED interpretation with its limitation

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** How should the current SED stacks be used before the original Figure 1 selection is recovered?
- **Fact:** the historical coordinate rebuild recovers 3,346 mutual matches and the article reports valid SED counts of 100, 11, 42 and 108 for NB392, NB501, NB711 and NB816. The preserved 3,345-row direct-flux snapshot yields 92, 15, 35 and 74 when at least six of the nine model broadbands have positive fluxes. Counting all 33 available `FLUX_APER3` columns yields 101, 15, 48 and 110 instead. Neither rule recovers the published counts.
- **Sources:** `runs/historical_cosmos2_crossmatch_v1/RECONCILIATION.md`; `runs/vale_broadband_sed_historical_flux_v1/ELIGIBILITY_INTERPRETATION_AUDIT.md`; Vale et al. (2025), section 3.1 and Figure 1.
- **Inference:** the missing SED criterion is not determined by the available publication text and public notebooks. It may concern a different band set, quality condition, or source-state detail.
- **Decision:** retain the current nine-broadband direct-flux stacks as the operational reference for qualitative comparison only. Do not claim exact Figure 1 replication or use their eligibility counts as a published result.
- **Consequences:** future analysis may compare SED shapes, but exact count-level reproduction remains blocked until the original selection cell, eligible-ID table, band list, or versioned input is recovered.
- **Validation:** J-normalization passes and all output paths are recorded in `runs/vale_broadband_sed_historical_flux_v1/summary.json`.

### D010 - Retain border-median subtraction as a sensitivity test, not baseline preprocessing

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** Should per-channel subtraction of a 2-pixel border median replace the frozen `x/255` preprocessing?
- **Fact:** on the frozen 664-image test set, the controlled run yielded accuracy 0.7560, LAE F1 0.7679, recall 0.8072 and ROC AUC 0.8178, compared with baseline 0.7575, 0.7643, 0.7861 and 0.8221. It recovered 7 additional LAEs while creating 8 additional false positives. The diagnostic audit predicted about 41% median potential pixel clipping under this operation.
- **Sources:** `runs/controlled_32x32_border_background_v1/RESULT.md`; `runs/controlled_32x32_background_audit_v1/background_summary_by_split_and_class.csv`.
- **Inference:** the result is a small recall/F1 trade-off rather than a clear improvement, and a single seed/split cannot establish robustness. The RGB rendering does not support a calibrated physical-background interpretation.
- **Decision:** retain `x/255` as the frozen baseline and preserve border-median subtraction only as a documented controlled sensitivity result.
- **Consequences:** it cannot alter thesis reproduction claims. A future adoption test requires predeclared repeated evaluations; a physical correction requires calibrated per-band inputs and uncertainty treatment.
- **Validation:** output metrics, predictions, training history and inspected examples are retained in `runs/controlled_32x32_border_background_v1/`.

### D011 - Freeze a SmoothGrad interpretability reference for the controlled CNN

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** How should the thesis saliency analysis be carried forward when the historical checkpoint is missing?
- **Fact:** `Codes/Saliency.ipynb` uses class-targeted SmoothGrad with 20 samples and noise 0.20. Applied to the frozen controlled baseline's 664-image test set, both class stacks peak centrally, while SC4K has a higher inner/outer mean-saliency ratio (13.35) than COSMOS (9.07).
- **Sources:** `runs/controlled_32x32_saliency_smoothgrad_v1/RESULT.md`; `Codes/Saliency.ipynb`, cells 35-36 and 99; thesis Chapter 5.3, PDF pp. 93-98 (thesis pp. 77-82).
- **Inference:** the current controlled replay is qualitatively compatible with the thesis interpretability narrative, but its maps remain model- and rendering-dependent diagnostics.
- **Decision:** retain this run as the controlled interpretability reference. Use identical SmoothGrad settings and explicit stack rules for later comparisons; do not report radial saliency as physical size or Ly-alpha escape evidence.
- **Consequences:** later preprocessing/model comparisons can test whether their attention pattern changes without conflating that test with source physics.
- **Validation:** 664 maps, CSV provenance, class/error stacks and visual inspection are stored in `runs/controlled_32x32_saliency_smoothgrad_v1/`.

### D012 - Do not adopt border subtraction after saliency comparison

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** Does the border-subtraction preprocessing preserve the controlled CNN's interpretability pattern?
- **Fact:** using identical true-class SmoothGrad settings on 664 test images, SC4K's inner/outer saliency ratio falls from 13.35 in the baseline to 9.89 with border subtraction, while COSMOS changes from 9.07 to 8.90. The border model has 502 correct predictions versus 503 in baseline.
- **Sources:** `runs/controlled_32x32_border_background_saliency_v1/RESULT.md`; `runs/controlled_32x32_border_background_v1/RESULT.md`.
- **Inference:** border subtraction changes the spatial attention structure, particularly broadening the relative SC4K activation, without a clear predictive benefit.
- **Decision:** retain baseline preprocessing. Treat border subtraction as a negative/neutral sensitivity result both in predictive metrics and in controlled interpretability.
- **Consequences:** any future background method must preserve its exact preprocessing contract and be evaluated against both classification metrics and the saliency reference.
- **Validation:** 664 maps and the inspected comparison figure are retained in `runs/controlled_32x32_border_background_saliency_v1/`.

### D013 - Close the initial preprocessing block with the original scaling retained

- **Date:** 2026-08-25
- **Status:** accepted
- **Question:** Does train-only channel standardization offer a controlled interpretability or metric advantage over `x/255`?
- **Fact:** standardization yields accuracy 0.7560 and LAE F1 0.7568 against baseline 0.7575 and 0.7643. Its SC4K inner/outer SmoothGrad ratio remains 13.34 versus 13.35 baseline, while COSMOS rises from 9.07 to 11.35.
- **Sources:** `runs/controlled_32x32_channel_standardization_v1/RESULT.md`; `runs/controlled_32x32_channel_standardization_saliency_v1/RESULT.md`.
- **Inference:** it does not improve the selected classification metrics and reduces the contrast of this controlled saliency summary between classes.
- **Decision:** retain `x/255` as the reference preprocessing. The initial preprocessing sensitivity block is complete: standardization and border subtraction remain recorded alternatives, not replacements.
- **Consequences:** the next Track B work should change a different, explicitly declared factor rather than iterate normalization variants.
- **Validation:** metrics, 664 maps and the inspected figure are retained in `runs/controlled_32x32_channel_standardization_saliency_v1/`.

### D014 - Retain a non-historical robustness envelope for negative-class composition

- **Date:** 2026-08-26
- **Status:** accepted
- **Question:** Does the current controlled CNN remain stable when nLAE test composition changes?
- **Fact:** seven models with fixed LAE splits and disjoint 331-object nLAE test groups yield mean accuracy 0.7798 (SD 0.0110), LAE F1 0.7787 (SD 0.0124), and LAE recall 0.7741 (SD 0.0265). No negative source leaks from train/validation into its run's test group.
- **Sources:** `runs/controlled_32x32_negative_composition_robustness_v1/RESULT.md`; `CONTRACT.json`; `aggregate_metrics.json`.
- **Inference:** aggregate metrics are stable under this controlled negative-composition variation, while recall has meaningful but bounded run-to-run variation.
- **Decision:** preserve these runs as a robustness envelope and keep `controlled_32x32_baseline_v1` as the single reference model. Report aggregate mean and dispersion; do not select the strongest individual run.
- **Consequences:** this supports a bounded robustness statement for the new design only. It does not reproduce or replace the historical perturbation claim.
- **Validation:** seven manifests, outputs and inspected metric figure are retained in `runs/controlled_32x32_negative_composition_robustness_v1/`.

### D015 - Preserve GRI and audit z+ before adding a band

- **Date:** 2026-08-31
- **Status:** accepted
- **Question:** Which current rendered GRI channel carries the controlled CNN's predictive sensitivity, and what should precede an additional-band experiment?
- **Fact:** with the frozen 664-image source-ID test manifest, masking g+/blue yields accuracy 0.6310 and LAE F1 0.6305; masking r+/green yields 0.7214 and 0.7105; masking i+/red yields 0.7154 and 0.7216. The unmasked baseline is 0.7575 accuracy and 0.7643 LAE F1. g+ masking changes 202 thresholded source predictions, compared with 68 and 70 for r+ and i+.
- **Sources:** `runs/controlled_32x32_channel_ablation_v1/RESULT.md`; `CONTRACT.json`; `summary.csv`; `runs/controlled_32x32_baseline_v1/outputs/test_metrics.json`.
- **Inference:** g+ is the most consequential channel for this CNN and rendered dataset; r+ and i+ are also useful because none of the masked inputs matches the reference. This is representation sensitivity evidence, not a calibrated Ly-alpha or causal-band measurement.
- **Decision:** retain the original three-band GRI input as the frozen reference. Before any added-band model, conduct the z+ feasibility audit (source availability, WCS and cutout completeness) and then explicitly choose a four-channel GRIz architecture or a new RGB composite. Do not replace g+ as a shortcut.
- **Consequences:** the next action is an audit of read-only source FITS, not new training or an external data download. Any GRIz result remains a new Track B extension, not thesis reproduction.
- **Validation:** three model directories, per-source delta tables and inspected metric plot are retained in `runs/controlled_32x32_channel_ablation_v1/`.

### D016 - Establish local z+ technical feasibility; retain representation choice as a gate

- **Date:** 2026-08-31
- **Status:** accepted
- **Question:** Are local z+ cutouts complete and geometrically compatible with the frozen 32x32 GRI manifest?
- **Fact:** 6,632 of 6,634 sources have one z+ counterpart. All 6,632 available FITS cutouts have complete checked WCS headers and 32x32 pixel shape. The two missing entries, COSMOS ID 1448040 and SC4K/COSMOS-matched ID 1574171, are both in training; validation and test coverage is complete.
- **Sources:** `runs/controlled_32x32_zp_feasibility_audit_v2/RESULT.md`; `summary.json`; `per_source.csv`.
- **Inference:** a technically controlled GRIz extension can be built locally after symmetric training-only exclusions, while retaining the frozen test population. This remains a new Track B contract because the historical input representation is altered.
- **Decision:** retain the audit as the z+ availability and WCS record. Do not create a composite or train a model until the representation is chosen explicitly: four-channel GRIz or a three-channel remapping.
- **Consequences:** the reference GRI baseline remains unchanged. A future GRIz contract must record the two exclusions and compare only against the frozen GRI model.
- **Validation:** `astropy==8.0.1` validates the headers in a read-only pass; full per-source provenance is retained in `runs/controlled_32x32_zp_feasibility_audit_v2/`.

### D017 - Pursue paired raw-array and Lupton-plus-z extension paths

- **Date:** 2026-08-31
- **Status:** accepted
- **Question:** How should z+ be integrated without conflating added information with RGB remapping?
- **Fact:** the historical `Array_GIRZ` artefacts contain four separate 32x32 FITS image extensions in `g+, i+, r+, z+` order. The local paired cohort has 6,632 sources with full validation/test z+ coverage. The existing RGB JPEGs preserve the historical Lupton path.
- **Sources:** `Codes/RGBGeneration.ipynb`, cells 40-41; `runs/historical_girz_array_audit_v4/summary.json`; `runs/controlled_32x32_gri_griz_twin_preflight_v2/summary.json`.
- **Inference:** a fused RGB channel would discard/entangle information from at least one useful GRI band. Parallel paired controls isolate the scientific question in two representations.
- **Decision:** implement (A0,A1) raw `[g,r,i]` versus `[g,r,i,z]` arrays, and (B0,B1) paired historical Lupton RGB versus Lupton RGB plus a z+ channel. Reorder historical extensions explicitly to `g,r,i,z`; preserve the original JPEGs for Path B.
- **Consequences:** A1-A0 is the primary added-band test; B1-B0 tests continuity from the original visual pipeline. Neither result replaces the frozen GRI baseline or constitutes calibrated Ly-alpha photometry.
- **Validation:** full contract and data-quality policy are recorded in `docs/GRI_GRIZ_TWIN_PATHS.md`.

### D018 - Retain z+ as a documented neutral/negative controlled extension

- **Date:** 2026-08-31
- **Status:** accepted
- **Question:** Does appending local `z+` provide a clear controlled improvement over paired GRI inputs?
- **Fact:** all four completed v4 models use the same ordered 664-source paired test manifest and labels; probabilities are finite/bounded and all stored metrics recompute exactly. In raw arrays, A1 GRIz versus A0 GRI changes accuracy from 0.8042 to 0.7952, LAE F1 from 0.7962 to 0.7785, and recall from 0.7651 to 0.7199. In the Lupton continuation path, B1 versus B0 changes accuracy from 0.7696 to 0.7500, LAE F1 from 0.7613 to 0.7601, and recall from 0.7349 to 0.7922, with false positives increasing from 65 to 97.
- **Sources:** `runs/controlled_32x32_gri_griz_twin_paths_v4/summary.csv`; `validation.json`; `RESULT.md`; inspected `twin_path_metrics.png`.
- **Inference:** there is no clear across-metric improvement from z+ under the paired cohort, fixed preprocessing, architecture, threshold, one seed and one split. The Lupton result is a recall/false-positive trade-off, not a default-model improvement. This does not establish that z+ has no astrophysical information.
- **Decision:** preserve v4 as a completed neutral/negative Track B extension. Retain the frozen GRI reference and do not adopt z+ as a default fourth channel. Any continuation must be a separately predeclared repeated-seed test of A0/A1 or a new science-driven architecture/photometry extension.
- **Consequences:** the z+ integration question is documented and paused without changing the thesis baseline or claiming calibrated Ly-alpha inference.
- **Validation:** `scripts/validate_gri_griz_twin_paths.py` passes and records the complete checks in `validation.json`.

### D019 - Publish the revisit on top of the original repository history

- **Date:** 2026-11-19
- **Status:** accepted
- **Question:** How should the reproducibility revisit be published without exposing machine-specific research state or discarding the original GitHub lineage?
- **Fact:** the local workspace contains approximately 153 MB of Keras models, 111 MB of NumPy arrays and 63 MB of detailed CSV tables under `runs/`, including metadata with absolute local paths. The existing `Onirb/FLAEMING` main branch contains the historical notebooks and a limited set of previously published tables, snapshots and model weights.
- **Sources:** `docs/PUBLICATION_BOUNDARY.md`; Git tree `origin/main` at `dbe25a2`.
- **Inference:** publishing every new local artefact would expose machine-specific state and obscure the reviewed evidence, while replacing the remote branch would destroy useful historical provenance.
- **Decision:** merge the revisit onto the original Git history. For new material, publish code, tests, portable documentation, reviewed Markdown reports, compact figures and small public filter references; keep new weights, arrays, detailed per-source tables, raw snapshots and local-path metadata untracked.
- **Consequences:** the original public artefacts remain historically traceable, but their presence does not define the policy for new runs. A fresh clone supports documentation review and data-independent checks; full scientific replay still requires separately configured source data.
- **Validation:** test and compile the clean export, scan staged files for credentials and absolute paths, enforce the documented size/type boundary, and merge without force-pushing.

### D020 - Retain GRI after the paired seven-seed raw-array check

- **Date:** 2026-11-19
- **Status:** accepted
- **Question:** Does the repeated-seed A0/A1 comparison justify adopting raw GRIz over raw GRI?
- **Fact:** on the same 664-source controlled test split across seven paired seeds, A0 GRI has mean LAE F1 0.8080 (sample SD 0.0050) and recall 0.8180 (0.0201); A1 GRIz has mean F1 0.8022 (0.0066) and recall 0.7986 (0.0127). A1 improves mean precision by 0.0073 but changes mean F1 by -0.0058, recall by -0.0194, ROC AUC by -0.0024 and PR AUC by -0.0013. The F1 delta is negative in six of seven seed pairs.
- **Sources:** `runs/controlled_32x32_gri_griz_raw_seed_robustness_v1/RESULT.md`; local `aggregate_metrics.json` and `paired_seed_deltas.csv` generated by `scripts/train_gri_griz_raw_seed_robustness.py`.
- **Inference:** the extra z+ channel creates a small precision/recall trade-off rather than a consistent overall gain under this architecture and split. Seven seeds characterize initialization variability but are not a significance test and do not test alternative z+ representations or calibrated photometry.
- **Decision:** retain A0 raw GRI as the controlled raw-array reference and preserve A1 GRIz as a neutral/negative extension. Do not select a favorable seed or adopt A1 as the default.
- **Consequences:** additional z+ work requires a separately motivated representation, architecture or photometric question; it should not repeat the same comparison without a new scientific rationale.
- **Validation:** paired aggregate metrics, direction counts and the inspected robustness figure are retained in the versioned run.

### D021 - Close the frozen-CNN C1.5 counterfactual sensitivity block

- **Date:** 2026-12-16
- **Status:** accepted
- **Question:** Does the frozen 32x32 Lupton-RGB Track B CNN (`controlled_32x32_baseline_v1`) respond specifically to spectroscopic Ly-alpha transmission, or to central `g+`-dominated chromatic contrast, spatial compactness, and representation-dependent cues?
- **Fact:** across `69,564` controlled classifications and `10,098` SmoothGrad maps (plus `561`-map `refbase0` parity gate) on the 261 primary `g+`-only HETDEX/control pairs in both native resolution (`ref`) and PSF-matched (`A`) representations with the frozen checkpoint (`SHA-256: 9b445763490fa3c814518de7daa6e5ff9ea87e3b3bcb8eac27ebac0ebdb7fed7`):
  - **C1.5.1-3** (`21,318` inferences): central `g+` exceeds equal-flux flat continuum (`g - flat`: `+16.86 pp` `ref` / `+18.01 pp` `A` in HETDEX; `+20.31 pp` / `+15.71 pp` in controls), `flat3` (`+7.28` to `+9.96 pp`), and `i+` (`+22.22` to `+25.67 pp`), while `r+` is strongly representation-dependent (`g - r`: `+5.36 pp [-0.38, 11.11]` in `ref` HETDEX vs `+21.46 pp [15.71, 27.20]` in `A` HETDEX). Offsetting `g+` by `1.20"` (`d8`) lowers positive rates by `6.99-10.25 pp`.
  - **C1.5.4** (`14,586` inferences): positive rates fall monotonically with exponential scale radius `r_s` (`0.00"` to `1.50"`) even at matched in-crop flux (`rs000 - rs150_eq`: `+9.96 pp [6.51, 13.79]` `ref` HETDEX, `+13.41 pp [9.58, 17.62]` `A` HETDEX, `+9.58 pp [6.13, 13.41]` controls in `ref` and `A`). At fixed pre-crop flux (`tot`), median captured crop fraction drops from `98.96%` (`0.00"`) to `49.44%` (`1.50"`), amplifying `rs000 - rs150_tot` to `+15.71`–`+17.24 pp`.
  - **C1.5.5:** raw Spearman correlation of `g_minus_off` with `T_g+` (`0.508-0.620`) tracks `z_hetdex` (`0.514-0.627`). Controlling for `(z_hetdex, g_nJy)`, partial Spearman for `T_g+` collapses to `-0.018` to `+0.011` (`-0.040` to `+0.021` across all five contrasts) because `rho(T, z)` spans `0.854-1.000` within strata; `sn` and `flux_lya` correlate negatively with score gain (`partial_rho` `-0.096` to `-0.219`).
  - **C1.5.6** (`33,660` inferences, 5 seeds): all five zero-mean noise perturbations remain near `off` (`delta_off` `-1.92 pp` to `+2.30 pp`), versus `+19.54 pp` to `+25.29 pp` for central `g+`; adding empirical sky noise on top of `g+` (`sky_on_g`) preserves or slightly increases positives (`+0.61` to `+2.68 pp`).
  - **SmoothGrad** (`tf-keras-vis 0.8.7`, `10,098` maps): `refbase0` parity gate against C1.4 matches exactly (`mean_abs_m8 = 0.000000`, `stack_pearson_r = 1.000000`). Central saliency mass `mass8` (`r < 8 px`) tracks compactness monotonically at matched crop flux (`A` HETDEX: `71.39%` `g` -> `70.47%` `0.30"` -> `69.46%` `0.60"` -> `68.42%` `1.50"` vs `68.00%` `off` and `67.93%` `rms_psf_g`), and `d8_xp` (`+8 px` in `+x`) shifts the saliency centroid by `+0.73` to `+0.90 px` (95% CI excluding zero) while raising `mass_shift4` around `(+8, 0)` from `5.96%-7.07%` to `9.70%-10.80%`.
  - Sensitivity checks on the `valid` (`n = 250`) subset preserve all primary conclusions.
- **Sources:** `runs/lya_c15_controls_v1/README.md`, `summary.csv`, `contrasts.csv`; `runs/lya_c15_extended_v1/README.md`, `c154_summary.csv`, `c154_contrasts.csv`, `c155_correlations.csv`, `c155_strata.csv`, `c156_summary.csv`, `saliency_summary.csv`, `saliency_contrasts.csv`, `saliency_validation.txt`; local `runs/lya_c14_line_v1/README.md`; `docs/PUBLICATION_BOUNDARY.md`.
- **Inference:** the frozen Lupton-RGB CNN is not driven by zero-mean noise or Lupton/JPEG variance artifacts, but responds jointly to central `g+`-dominated chromatic contrast, spatial compactness within `r < 8 px`, and representation-dependent PSF/`r+` structure. The apparent association with filter transmission `T_g+` is confounded with redshift and injected `g+` flux in this sample, providing no independent evidence of spectroscopic Ly-alpha recognition. Matched-control positive rates cannot be interpreted as population false-positive rates, and these results characterize the frozen Track B checkpoint rather than the missing historical `32x32MODEL.h5`.
- **Decision:** close the C1.5 (1-6 + SmoothGrad) counterfactual block on the frozen `controlled_32x32_baseline_v1` checkpoint without retraining, threshold tuning, or overclaiming physical Ly-alpha specificity. Publish only the reviewed Markdown reports and compact figures for `runs/lya_c15_controls_v1/` and `runs/lya_c15_extended_v1/`, retaining binary/tabular/script artefacts outside Git per `docs/PUBLICATION_BOUNDARY.md`. Do not run additional marginal perturbations on the same frozen RGB checkpoint; gate the next phase on an explicit choice among: (1) a compact C1.5 diagnostic replay on the already-trained linear raw-array `A0` GRI reference (`D018`/`D020`, `runs/controlled_32x32_gri_griz_twin_paths_v4/A0_raw_gri/` and `runs/controlled_32x32_gri_griz_raw_seed_robustness_v1/`) to separate Lupton/JPEG rendering artifacts from intrinsic broadband CNN behavior; (2) advancing the calibrated `NB711`/`NB816` narrow-band pilot after fulfilling gates G3-G6 (`D005`, `docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md`); or (3) a new versioned Track B training contract explicitly targeting the measured PSF, scale, and centering sensitivities.
- **Consequences:** the interpretability and counterfactual mechanism of the frozen 32x32 Lupton-RGB reference is settled and traceable; future broadband or narrow-band work starts from an explicit decision gate rather than ad-hoc follow-up probes.
- **Validation:** frozen model SHA-256 and weight fingerprint verified before and after every script; `validated` / `validated_c155` / `validated_saliency` markers and `refbase0` exact parity gate recorded; all figures inspected and 28-file SHA-256 manifest verified in `runs/lya_c15_extended_v1/outputs.sha256`.

### D022 - Close Frente 1: linear A0_raw_gri C1.5 counterfactual and SmoothGrad check

- **Date:** 2026-12-16
- **Status:** accepted
- **Question:** Does replacing Lupton-RGB JPEG rendering with linear `Array_GIRZ` `[g, r, i]` and train-fitted signed robust `asinh` normalization (`A0_raw_gri`, `D018`/`D020`) remove the C1.5 chromatic, compactness, centering, and PSF/`r+` sensitivities observed in `D021`?
- **Fact:** across `403,920` controlled classifications (`90` passes x `561` sources x `8` frozen `A0_raw_gri` models: `A0_v4` plus the 7 paired seeds `20260902..20260908`) and `10,098` SmoothGrad maps on `A0_v4` (`tf-keras-vis 0.8.7`, `smooth_samples=20`, `smooth_noise=0.20`):
  - **Integrity, overlap, and crossmatch gates:** Gate 1 (`A0_v4` 664-source internal test parity) passed (`max_abs_diff = 1.79e-07`, `argmax_match = True`); Gates 3 and 4 confirmed `0.0` `zero=True` invariance and immutable weight SHA-256 fingerprints across all 8 models. `Array_GIRZ` COSMOS ID matching identified `10` overlaps with the 561 cohort (`8` primary pairs -> `253` `unseen_primary`, shifting `A0_7seed_mean` by `< 0.6 pp` and `valid_unseen` `n = 245` by `< 1.0 pp`). Exact spherical crossmatch of all `3,316` `SC4K` (`crossmatch`) entries (`3,316/3,316` matched to `sc4k_reference_metadata.csv`; `0` exact `cosmos_id` overlaps) against all `561` cohort coordinates found `0` matches within `<= 1.0"` (global minimum `1.4617"`), `3` within `<= 2.0"` (`2` primary pairs), `11` within `<= 4.8"` (`10` primary donors -> `243` `unseen_strict_4p8`), `19` within `<= 7.2"`, and `32` within `<= 10.0"`. Removing both COSMOS ID and `<= 4.8"` SC4K overlaps (`n = 243`) shifts `A0_v4` across the six primary contrasts by at most `1.334 pp` vs `all_261` and `1.363 pp` vs `unseen_primary_253`.
  - **Counterfactuals (`n = 261`, `7/7` seeds unanimous on all primary contrasts and `g - sky_on_g`):** in `A0_7seed_mean`, central `g+` exceeds `off` (`+17.95` to `+20.58 pp`; `A0_v4` `+22.61` to `+28.35 pp`), `flat` (`+13.46` to `+15.22 pp`), `flat3` (`+5.31` to `+6.29 pp`), and `i+` (`+21.57` to `+25.62 pp`). The `ref` vs `A` asymmetry in `r+` persists: `g - r` in HETDEX rises from `+4.60 ± 3.02 pp` (`ref`, `+10.73 pp` `A0_v4`) to `+19.16 ± 4.35 pp` (`A`, `+29.89 pp` `A0_v4`), and in controls from `+17.02 ± 4.45 pp` (`ref`) to `+22.55 ± 3.37 pp` (`A`). Compactness (`g - rs150_eq` = `+10.51` to `+12.26 pp`, `A0_v4` `+14.94` to `+22.61 pp`) and centering (`g - d8` = `+9.36` to `+11.11 pp`, `A0_v4` `+13.70` to `+20.21 pp`) persist, while zero-mean noise perturbations remain near `off` (`-1.32` to `+1.55 pp` in `A0_7seed_mean`) and `sky_on_g` increases positives (`g - sky_on_g` = `-1.28` to `-1.88 pp`).
  - **SmoothGrad (`A0_v4` linearization gate `max_abs_softmax_diff = 0.00e+00`):** `mass8` spans `54.4%–59.1%` (lower than Lupton `63.7%–72.0%`) yet preserves monotonic compactness ordering (`g - rs150_eq` = `+0.40` to `+0.54 pp`, 95% CI > 0 in all 4 groups), the `ref r+` sign flip (`g - r = -0.95 pp` in `ref HETDEX` vs `+0.77 pp` in `A HETDEX`), and the `d8_xp` centroid shift (`g - d8_xp` in `cx_offset` = `-0.123` to `-0.190 px`, 95% CI excluding zero; `mass_shift4` rises `7.00%–7.90%` -> `8.01%–8.83%`).
- **Sources:** `runs/lya_c15_raw_a0_v1/README.md`, `a0_summary.csv`, `a0_contrasts.csv`, `a0_vs_lupton_comparison.csv`, `a0_saliency_summary.csv`, `a0_saliency_contrasts.csv`, `a0_saliency_validation.txt`, `cohort_a0_audit.csv`, `sc4k_coordinate_crossmatch.csv`, `sc4k_crossmatch_summary.json`; `runs/controlled_32x32_gri_griz_twin_paths_v4/A0_raw_gri/`; `runs/controlled_32x32_gri_griz_raw_seed_robustness_v1/`.
- **Inference:** the C1.5 behavior is not an artifact of Lupton stretch or JPEG quantization; under linear `asinh` `[g, r, i]` inputs, the same CNN architecture and frozen training contract retain `g+`-dominated color contrast, `ref`/`A` PSF/`r+` coupling, central compactness bias, and centering sensitivity.
- **Decision:** close frozen broadband GRI counterfactual diagnostics across both Lupton-RGB (`D021`) and linear `A0_raw_gri` representations without additional frozen-model follow-up probes. Proceed sequentially to (1) Frente 2: local snapshot audit and calibrated `NB711`/`NB816` photometry gates G3–G6 (`D005`, `docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md`), followed by (2) Track B modeling (`Frente 3B` color-vs-morphology decomposition and `Frente 3A` PSF/augmentation controlled training) on the identity-verified `6,572`-source manifest (local `runs/gri_zp_identity_rebuild_v1/verified_manifest_tagged.csv`). Publish only the reviewed Markdown report and compact figures for `runs/lya_c15_raw_a0_v1/`, retaining binary/tabular/script artefacts outside Git per `docs/PUBLICATION_BOUNDARY.md`.
- **Consequences:** any broadband modeling improvement requires modifying the training data/PSF/architecture contract rather than switching image stretch or JPEG encoding alone.
- **Validation:** `validated_a0_c15`, `validated_a0_saliency`, and `validated_sc4k_crossmatch` markers logged; both figures inspected; 22-file `outputs.sha256` manifest verified (`22/22 OK`).

### D023 - Complete Frente 2: NB711 and NB816 calibrated narrow-band photometry pilot (gates G1-G6)

- **Date:** 2026-12-16
- **Status:** accepted
- **Question:** Can the local snapshot support calibrated `NB711` and `NB816` line fluxes and equivalent widths passing gates G1-G6 (`D005`, `docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md`), and how does that apply to `CNN p >= 0.9` candidates?
- **Fact:** auditing `COSMOS2020.csv` (`191,847` rows, `0` matches to the `157` SC4K `NB711`/`NB816` rows), `SC4K_COSMOS2020.pkl` (`157/157` matches: `48` `NB711`, `109` `NB816`), and the preserved filter curves (`Subaru_Suprime.NB711.dat`: `W_eff = 78.40 A`, `FWHM = 72.34 A`; `Subaru_Suprime.NB816.dat`: `W_eff = 120.34 A`, `FWHM = 119.64 A`; broadband `Subaru_Suprime.i.dat` absent -> documented constant `1389.0 A` flagged in provenance):
  - **Gate G3 empirical field locus (`cosmos_field_locus_sample.csv`, `n = 10,000`):** in `APER2` (`20 <= NB <= 24`), `(SC_ip - SC_NB)` fits yielded `NB711` (`n = 91`, `m = -0.1633`, `b = -0.0208`, `post_MAD = 0.0745`) and `NB816` (`n = 111`, `m = +0.4094`, `b = -0.0913`, `post_MAD = 0.0825`).
  - **Gate G4 & G6 validation vs SC4K Table A1:** Table A1 `sc4k_selection_bb_mag` tracks `SC_ip_MAG_APER2` (`NB711` median `+0.098 mag`, `MAD = 0.100`, `r = 0.970`; `NB816` median `+0.038`, `MAD = 0.200`, `r = 0.795`). Applying Bunker (1995)/Sobral (2018) equations to Table A1 magnitudes reproduces Table A1 `sc4k_lya_flux` (`NB711`: `MAD = 2.50e-6 dex`, `rho = 0.994`, `+0.1204 dex` offset due to `W_eff = 78.40 A` vs Table A1's narrower ~58 A width; `NB816`: `MAD = 1.54e-6 dex`, `rho = 1.000`, `med = -0.0189 dex`). On local `COSMOS2020 APER2` with empirical colour correction (`local_aper2_color_corr`), `NB711` recovers `48/48` positive fluxes (`100% SNR >= 3`, `med_dlogF = +0.1208 dex`, `MAD = 0.0932`, `rho_F = 0.742`, `rho_EW0 = 0.860`, `MAD_EW0 = 0.1405 dex`), whereas `NB816` improves over raw (`MAD_F` `0.2264 -> 0.1648 dex`, `rho_F` `0.560 -> 0.636`, `n+ = 108/109`) but retains high scatter (`MAD_EW0 = 0.3006 dex`, `65.1% SNR >= 3`) rooted in native-vs-COSMOS2020 `NB816` discrepancy (`MAD = 0.425 mag`, `r = 0.523`). Analytical and 2,000-draw Monte Carlo errors agree within `1.02–1.05x` (flux) and `1.17–1.51x` (EW).
  - **CNN `p >= 0.9` candidates (`narrowband_excess_response_v2`):** only `1` candidate selects `NB711` (`ID = 1391108`, `CNN p = 0.9629`, `lp_zBEST = 4.8558`, `selection_filter_stable_l68_to_u68 = False`, `F_line = (4.72 ± 5.13)e-18 erg s^-1 cm^-2`, `SNR = 0.92 < 3`) and `0` select `NB816`.
- **Sources:** `runs/narrowband_nb711_nb816_calibrated_v1/README.md`, `audit_summary.json`, `calibration_pilot_summary.json`, `calibration_validation_metrics.csv`, `sc4k_nb711_nb816_adapter_output.csv`, `candidates_nb711_nb816_adapter_output.csv`; `docs/NARROWBAND_PHOTOMETRY_CALIBRATION_GATES.md`.
- **Inference:** local COSMOS2020 `APER2` supports a qualified calibrated pilot for `NB711` (explicitly flagging the external `1389.0 A` broadband width and `+0.319 mag` `APER2` offset), whereas `NB816` fails strict G4/G6 photometric interchangeability without re-extracting photometry on original images, and `NB392`/`NB501` remain locally blocked. Moreover, `CNN p >= 0.9` broadband candidates almost never fall in `NB711`/`NB816` redshift windows.
- **Decision:** close Frente 2 with the 13-column calibrated adapter in `runs/narrowband_nb711_nb816_calibrated_v1/`, retain all failing/qualified gate rows explicitly flagged via `validity_flags`, do not download external data, and advance to Track B modeling (`Frente 3B` and `Frente 3A`) on the identity-verified `6,572`-source dataset.
- **Consequences:** narrow-band physical line-flux/EW calibration cannot turn current `CNN p >= 0.9` broadband candidates into confirmed high-z LAEs; Track B modeling work focuses strictly on characterizing and testing broadband image representation and PSF/morphology bias.
- **Validation:** `validated_stage1a_audit` and `validated_nb711_nb816_pilot` recorded; `nb711_nb816_calibration_validation.png` inspected; `outputs.sha256` verified (`100% OK`).

### D024 - Complete Frente 3B: color vs. morphology decomposition on the identity-verified 6,572-source GRI dataset

- **Date:** 2026-12-16
- **Status:** accepted
- **Question:** How much of the linear 2D CNN (`A0_raw_gri`) discriminative performance and counterfactual C1.5 behavior comes from integrated aperture photometry/color versus 2D spatial morphology?
- **Fact:** extracting exact linear `[g+, r+, i+]` `32x32` cutouts from the identity-verified `6,572`-source split (`4,727` train, `1,184` val, `661` test; `30/30` JPEG parity gate `max_mae = 0.0`) and `924` sealed HETDEX LAEs (`runs/trackb_verified_gri_dataset_v1/`), and evaluating 4 image-derived tabular feature sets (`color_only` 3f, `phot_color` 6f, `morph_achromatic` 8f, `phot_plus_morph` 20f) alongside 3 seeds (`20261216..20261218`) of `cnn_a0_verified` and spatial-destruction controls:
  - **Discriminative hierarchy (`661` test, `924` HETDEX, 3-seed MLP mean vs 3-seed CNN):** `morph_achromatic_MLP` achieves only `F1 = 0.5930` (`ROC AUC = 0.5690`, `HETDEX = 60.14%`); `color_only_MLP` reaches `F1 = 0.6944` (`ROC AUC = 0.7712`, `HETDEX = 70.71%`); `phot_color_MLP` reaches `F1 = 0.7288` (`ROC AUC = 0.7838`, `HETDEX = 71.32%`); `phot_plus_morph_MLP` reaches `F1 = 0.7382` (`ROC AUC = 0.7966`, `HETDEX = 70.13%`); and 2D `cnn_a0_verified` achieves `F1 = 0.7566 ± 0.0078` (`ROC AUC = 0.8299`, `PR AUC = 0.8248`, `HETDEX = 78.28% ± 4.57%`, `z >= 3 = 54.75%`).
  - **Spatial-destruction controls on `cnn_a0_verified`:** azimuthal radial averaging (`cnn_a0_azimuth_avg`, destroying all non-axisymmetric 2D structure while preserving color and radial profile) preserves `F1 = 0.7592` (`ROC AUC = 0.8208`, `HETDEX = 74.42%`), whereas per-source spatial pixel shuffling (`cnn_a0_pixel_shuffle`) collapses performance (`F1 = 0.4853`, `ROC AUC = 0.6730`, `HETDEX = 57.28%`).
  - **C1.5 counterfactual decomposition (`261` primary `g+`-only HETDEX pairs):** `phot_color_MLP` (`g - r = +22.09 pp` `ref` vs `+18.52 pp` `A`) and `phot_plus_morph_MLP` (`+22.61 pp` `ref` vs `+21.97 pp` `A`) show no `ref`-vs-`A` collapse in `r+`, whereas `cnn_a0_verified` shows the sharp `+10.98 pp` `r+` shift (`g - r = +13.54 pp` `ref` vs `+24.52 pp` `A`).
- **Sources:** local `runs/trackb_verified_gri_dataset_v1/metadata.json`; `runs/trackb_color_vs_morphology_v1/README.md`, `model_comparison_summary.csv`, `c15_decomposition_comparison.csv`, `decomposition_summary.json`, `color_vs_morphology_decomposition.png`.
- **Inference:** most of the empirical SC4K/COSMOS separability comes from broadband aperture photometry/color (`86.0%` of the ROC AUC gain above `0.50` in 6-feature `phot_color_MLP`) plus azimuthally symmetric radial profile (`97.2%` preserved under azimuthal averaging), while the `ref`-vs-`A` `r+` asymmetry is induced specifically by pixel-level 2D CNN spatial filtering without PSF/shift invariance.
- **Decision:** lock `cnn_a0_verified` (3 seeds `20261216..20261218`) as the clean baseline for Frente 3A controlled training interventions targeting PSF/shift/scale invariance; keep `morph_achromatic` excluded as a standalone discriminator; publish only the reviewed Markdown report and compact figure while retaining checkpoints, arrays, tables and scripts outside Git per `docs/PUBLICATION_BOUNDARY.md`.
- **Consequences:** Frente 3A can test single-factor training augmentations directly against `cnn_a0_verified` on internal test F1/AUC, external 924 HETDEX recall, and the C1.5 `r+`/shift/scale counterfactuals.
- **Validation:** `validated_verified_gri_extract` and `validated_frente3b_decomposition` recorded; `color_vs_morphology_decomposition.png` inspected; SHA-256 manifests verified (`5/5` and `100% OK`).

### D025 - Complete Frente 3A: single-factor PSF and spatial-shift training interventions on verified A0_raw_gri

- **Date:** 2026-12-16
- **Status:** accepted
- **Question:** Do single-factor or combined linear-space training augmentations (`D4`+shift `[-4, +4] px` with sky border fill, and shared/differential Gaussian PSF blur `0.3-1.8 px`) mitigate the C1.5 `d8`, compactness (`rs150_eq`), and `ref`-vs-`A` `r+` biases of `cnn_a0_verified` without degrading internal or external HETDEX performance?
- **Fact:** across `3` paired seeds (`20261216..20261218`) under the identical `train_gri_griz_twin_paths.py::model(3)` architecture, frozen train-only `asinh` normalization, and identity-verified `6,572`-source split (`4,727 / 1,184 / 661`, `924` HETDEX, `261` C1.5 pairs):
  - **Internal test (`661`) vs external HETDEX (`924`):** `baseline` (`cnn_a0_verified`, `D024`) scores `F1 = 0.7566 ± 0.0078`, `ROC AUC = 0.8299 ± 0.0078`, `HETDEX = 78.28% ± 4.57%` (`majority vote = 78.25%`). `shift_rot_aug` achieves `F1 = 0.7646 ± 0.0032` (`ROC AUC = 0.8301`), `psf_blur_aug` achieves `F1 = 0.7632 ± 0.0112` (`ROC AUC = 0.8316`), and `shift_plus_psf_aug` achieves `F1 = 0.7657 ± 0.0045` (`ROC AUC = 0.8290`). However, every augmentation reduces external HETDEX recall (`shift_rot_aug`: `71.93%`, majority `-6.60 pp` `[-8.66, -4.55]`, `p = 2.72e-10`; `psf_blur_aug`: `74.42%`, `-3.79 pp` `[-5.30, -2.27]`, `p = 2.06e-06`; `shift_plus_psf_aug`: `75.65%`, `-1.95 pp` `[-3.79, -0.11]`, `p = 0.0474`).
  - **C1.5 counterfactuals (`261` primary pairs):** `g - d8` (`1.20"`) remains unchanged across all arms (`9.77 / 10.76 pp` `baseline`, `10.70 / 9.77` `shift_rot`, `10.44 / 11.24` `psf_blur`, `10.09 / 10.03` `shift_plus_psf` in HETDEX `ref`/`A`). Compactness `g - rs150_eq` remains `11.88–15.20 pp`. Meanwhile, `ref` `g - r` in HETDEX drops from `+13.54 ± 0.80 pp` (`baseline`) to `+6.77` (`shift_rot`), `+6.39` (`psf_blur`), and `+0.89 ± 1.97 pp` (`shift_plus_psf`), widening `|(g-r)_A - (g-r)_ref|` from `+10.98 ± 2.69 pp` (`baseline`) to `+15.84`, `+14.30`, and `+21.07 ± 1.76 pp` (and raising control `r+` gap to `+10.34 ± 2.33 pp` in `shift_plus_psf`).
- **Sources:** `runs/trackb_a0_psf_shift_aug_v1/README.md`, `frente3a_performance_summary.csv`, `frente3a_c15_comparison.csv`, `frente3a_summary.json`, `frente3a_interventions.png`.
- **Inference:** linear-space `±4 px` shift and Gaussian PSF augmentations do not cure `d8`, `rs150_eq`, or `ref`/`A` `r+` coupling under this `Flatten -> Dense(128)` CNN architecture; instead they trade away external HETDEX recall (`-1.95` to `-6.60 pp`) for slight internal precision gains and amplify spurious `ref r+` response when differential PSF blur is introduced.
- **Decision:** reject promoting all three augmentation arms over `cnn_a0_verified`; retain `cnn_a0_verified` (`D024`) as the clean identity-verified linear GRI reference, publish only the reviewed Markdown report and compact figure for `runs/trackb_a0_psf_shift_aug_v1/` while retaining checkpoints, tables and scripts outside Git per `docs/PUBLICATION_BOUNDARY.md`, and gate any further Track B broadband modeling on explicit architectural invariance (no fixed-grid `Flatten()`) or explicit photometry-plus-morphology separation rather than ad-hoc input augmentation.
- **Consequences:** the end-to-end diagnostic and intervention arc from frozen RGB counterfactuals (`D021`), linear counterfactuals (`D022`), NB711/NB816 calibration gates (`D023`), color-vs-morphology decomposition (`D024`), and augmentation interventions (`D025`) is complete and closed.
- **Validation:** `baseline` reload matched `D024` within `< 1e-5`; `validated_frente3a_interventions` logged; `frente3a_interventions.png` inspected; `outputs.sha256` verified (`100% OK`).
