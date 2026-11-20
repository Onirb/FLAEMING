# DESI DR1: hidden LAEs (reading note)

## Bibliographic record

- **ID:** `arxiv-2605.12503`
- **Citation:** Chan et al. (2026), *Unveiling Hidden Lyman Alpha Emitters in
  the DESI DR1 Data*.
- **Status at review:** arXiv v1; submitted to ApJ.
- **Primary source:** https://arxiv.org/html/2605.12503v1
- **Keywords:** `Lyman-alpha galaxies`; `convolutional neural networks`;
  `galaxy spectroscopy`.
- **Project tags:** `lae`; `desi`; `spectroscopy`; `cnn`; `visual-labels`;
  `completeness`; `selection-function`.

## Fact — method and evidence

- The model consumes DESI spectral S/N arrays from 3600 to 5550 Å, not galaxy
  images. Its first CNN identifies line-location probability and a second
  component fits the candidate Ly-alpha line/redshift. **Source:** section
  III and Fig. 5.
- The truth set was built by visual inspection. The test set has 984 objects
  (492 LAEs and 492 non-LAEs); reported purity, completeness and ROC AUC are
  0.952, 0.959 and 0.988. **Source:** section III.3 and Table 2.
- Detection is S/N-dependent: the article reports >95% completeness down to
  Ly-alpha S/N=7, declining to about 60% at S/N=5. **Source:** Fig. 6
  discussion.
- Their full DR1 application identifies 19,685 LAEs at approximately
  2<z<3.5. The authors document failure modes for rare double-peaked and broad
  Ly-alpha profiles that are underrepresented in training. **Source:**
  abstract; Appendix B.

## Fact — boundary with the thesis

The thesis CNN receives 32x32 RGB images constructed from Subaru `g+`, `r+`
and `i+`, with SC4K/COSMOS2020-derived labels. **Thesis:**
`docs/rag/thesis/chapter-02-data.md`, sections 2.1.2–2.3, PDF pp. 31–38
(thesis pp. 15–22).

## Inference — relevance and limit

The shared use of CNNs is superficial: this paper learns a resolved spectral
line pattern; FLAEMING learns a broadband image representation without that
line. Its headline metrics therefore cannot rank or validate the thesis CNN.
Its practical contribution is methodological: record label provenance,
investigate performance by signal quality, and preserve known populations that
the training set may miss.

## Decision — use in FLAEMING

- Use as a future template for stratified error analysis if a *local,
  frozen-split* study is authorised.
- Do not adopt its architecture, score threshold, S/N cut or numerical metrics
  in the image classifier.
- Add any future spectroscopy cross-match as an **independent evidence tier**,
  never as retroactive ground truth unless identifiers and selection rules are
  documented.

## Review status

- **Reviewed:** arXiv HTML sections I–V, performance, and documented failure
  modes.
- **Not performed:** DESI data download, spectral inference or model training.
