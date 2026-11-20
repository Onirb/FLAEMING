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
