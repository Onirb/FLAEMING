# ODIN LAE clustering at z=2–3 (reading note)

## Bibliographic record

- **ID:** `arxiv-2406.01803`
- **Citation:** White et al. (2024), *The clustering of Lyman Alpha Emitting
  galaxies at z=2-3*.
- **Status at review:** arXiv v2, stated as revised to match an accepted JCAP
  version.
- **Primary source:** https://arxiv.org/html/2406.01803v2
- **Project tags:** `lae`; `odin`; `desi`; `spectroscopic-follow-up`;
  `interlopers`; `selection-function`; `cosmos`.

## Fact — method and evidence

- The study measures clustering for narrowband-selected ODIN LAEs at z≈2.45
  and z≈3.1, using DESI spectroscopy to optimise selection, estimate
  interlopers and constrain redshift distributions. It reports samples of
  roughly 4000 LAEs in each redshift slice over 9 deg² near COSMOS.
  **Source:** abstract and sections 1–2.
- DESI visual-inspection redshifts are combined into final quality-controlled
  redshift lists. The paper deliberately defines a “refined” sample for
  cosmology, optimising purity, redshift success and controlled interlopers;
  it warns this selection has a complex relationship to samples selected for
  galaxy evolution. **Source:** section 2.3.
- Its clustering calculation explicitly corrects for the estimated interloper
  fraction. **Source:** section 3.

## Fact — boundary with the thesis

SC4K is a narrow/medium-band LAE reference catalogue used for labels, whereas
the thesis classifier uses only broadband Subaru RGB images after selection.
**Thesis:** `docs/rag/thesis/chapter-02-data.md`, sections 2.1.2–2.3, PDF
pp. 31–38 (thesis pp. 15–22).

## Inference — relevance and limit

This is strong evidence that *the purpose of a catalogue selection* changes
its interpretation. A high-purity cosmology sample is not automatically the
same population or selection function as SC4K. The lesson transfers to
candidate reporting: state the intended use, selection and contamination
boundary; do not transfer ODIN cuts or clustering corrections to COSMOS.

## Decision — use in FLAEMING

- Cite it in future provenance/evidence-tier documentation as an example of
  spectroscopy-constrained selection and explicit interloper handling.
- Do not use its colour cuts, redshift slices or clustering measurements in
  the frozen image-classification baseline.

## Review status

- **Reviewed:** arXiv HTML abstract and sections 1–4 relevant to target
  selection, visual inspection and interloper correction.
- **Not performed:** ODIN/DESI catalogue acquisition or clustering analysis.
