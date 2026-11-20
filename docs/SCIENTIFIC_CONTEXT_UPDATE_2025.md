# Scientific context update — thesis, broadband boosting and MOONS

**Status:** planning and literature consolidation only. No new experiment is
authorised by this document.

## Fact — what the thesis established

The thesis tested a CNN on 32x32 GRI RGB images from broadband photometry,
with `g+`, `r+`, and `i+` mapped to blue, green, and red. It reports the 64x64
variant did not improve results. **Thesis:**
`docs/rag/thesis/chapter-02-data.md`, section 2.3, PDF p. 38 (thesis p. 22).

Its scientific claim is that image-based broadband morphology/colour contains
information useful for preselecting LAE-like sources. It does not make a
photometric candidate a spectroscopically confirmed LAE.

## Fact — 2025 gradient-boosting paper

Vale et al. (2025), *A gradient boosting and broadband approach to finding
Lyman-alpha emitting galaxies beyond narrowband surveys*, uses SC4K LAEs and
COSMOS2020 nLAEs at z=2–6, but represents sources with tabular optical/NIR
broadband photometry: nine bands, fluxes, aperture magnitudes and their colour
permutations (54 features). It evaluates LightGBM, XGBoost and CatBoost across
five nLAE samples, with a 75/10/15 train/validation/test split and soft voting.

The paper reports F1 scores around 87%, about 7000 candidates unanimously
selected by its models, and 60 candidates with public spectroscopic
confirmation. **Source:** Vale et al. 2025, A&A 701 A223, DOI
https://doi.org/10.1051/0004-6361/202555170, pages 1–4 and conclusions.

## Inference — what is and is not independently corroborated

The CNN thesis and the boosting paper test different model families and input
representations:

| Aspect | Thesis CNN | Vale et al. 2025 boosting |
| --- | --- | --- |
| Input | 32x32 GRI RGB images | broadband fluxes, magnitudes and colours |
| Model family | convolutional neural network | LightGBM, XGBoost, CatBoost |
| Shared basis | SC4K/COSMOS2020-derived LAE/nLAE labels | SC4K/COSMOS2020-derived LAE/nLAE labels |
| Main strength | uses image representation | uses rich tabular broadband representation and model agreement |

Agreement between the two approaches would be strong evidence that broadband
information carries a robust predictive signal across representations. It is
not, by itself, independent physical confirmation because training labels and
the parent catalogues overlap. Independent spectroscopy, or a holdout survey
with independently established labels, is required for that claim.

Headline F1 values must not be compared as a model ranking: the data subsets,
features, splits, sample construction and evaluation procedures differ.

## Fact — MOONS relevance

MOONS is designed for about 1000 simultaneous optical-to-near-infrared spectra;
the official ESO specification gives continuous 0.65–1.8 micrometre coverage in
medium resolution. **Source:** https://www.eso.org/sci/facilities/develop/instruments/MOONS.html .

The December 2025 IA update describes broadband ML LAE preselection as a way to
make spectroscopic follow-up more efficient and connects it to MOONS. It also
describes MOONRISE as a survey of more than half a million galaxies. **Source:**
https://divulgacao.iastro.pt/pt/2025/12/23/moons/ .

As of the latest official ESO planning material found during this update,
commissioning on UT1 was planned for June–September 2026. This is a schedule,
not evidence that routine science operations have begun. **Source:**
https://www.hq.eso.org/sci/facilities/paranal/cfp/cfp117/foreseen-changes.html .

## Decision — pause model experiments

Freeze Track B after the baseline and the completed channel-standardization
ablation. Do not train a new CNN, modify a threshold, or acquire new datasets
until this comparison and candidate-provenance plan is reviewed.

## Recommended next analytical sequence (no model training)

1. **Comparability map:** record exact overlap/differences among thesis CNN,
   boosting-paper samples, labels, source identifiers, features and candidate
   definitions.
2. **Candidate agreement study:** when the published boosting candidate table is
   locally available, match it to the existing CNN candidate table by COSMOS
   identifier and report agreement, disagreement and confidence distributions.
3. **Evidence tiers:** label each candidate as SC4K-known, CNN-only,
   boosting-only, model-agreement, and spectroscopically corroborated. Never
   equate a tier with confirmation.
4. **MOONS-oriented prioritisation concept:** only after (2)–(3), define a
   transparent ranking that combines model agreement, photometric quality,
   redshift compatibility, existing spectroscopy and observing constraints.
   This is a target-prioritisation aid, not a MOONS observing proposal.

## Open requirements

- Published candidate catalogue and model outputs from Vale et al. 2025, with
  their documented identifiers and scores.
- A source-level crosswalk to the local CNN candidate table.
- Any future MOONS target-selection or survey-operations requirements from
  official documentation.
