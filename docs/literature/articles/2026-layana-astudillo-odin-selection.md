# ODIN: efficiency in LAE selection criteria (reading note)

## Bibliographic record

- **ID:** `arxiv-2606.25228`
- **Citation:** Layana-Astudillo et al. (2026), *The new era of Lyman alpha
  emitters (LAEs): Efficiency in the selection criteria*.
- **Status at review:** arXiv v1, submitted 2026-06-23; accepted as a
  proceedings contribution according to the arXiv record.
- **Primary source:** https://arxiv.org/html/2606.25228v1
- **Original keywords:** `galaxies: high-redshift`; `galaxies: evolution`;
  `galaxies: photometry`; `methods: observational`; `techniques: photometric`.
- **Project tags:** `lae`; `odin`; `narrowband-selection`;
  `selection-function`; `broadband-depth`; `completeness`;
  `spectroscopic-validation`; `cosmos-boundary`.

## Question addressed by the paper

How does the recovery fraction of narrowband-selected LAEs change when the
broadband continuum images become shallower or deeper relative to the
narrowband images?

## Fact — method and evidence

- ODIN uses DECam narrowbands N419/N501/N673; N419 and N501 target Ly-alpha at
  approximately z=2.4 and 3.1. The article evaluates N419/N501 in the SHELA
  field, not SC4K directly. **Source:** sections 2.1 and 2.2.
- Its selection estimates continuum by a weighted combination of `g` and `r`,
  then applies a narrowband colour-excess criterion. It uses matched-aperture
  photometry, a 2 arcsec aperture and narrowband detection. **Source:**
  sections 3.1–3.2.
- The study varies only broadband depth. In simulations it injects extra
  Gaussian uncertainty into deep COSMOS broadband measurements while
  preserving the PSF; in observational tests it imposes progressively brighter
  broadband magnitude limits. **Source:** sections 3.3.1–3.3.2.
- In the observations, recovery rises from roughly 20% at equal broadband and
  narrowband depth to roughly 70–80% when the broadband is about one magnitude
  deeper; gains are smaller beyond that point. **Source:** section 4 and
  section 5, especially Fig. 2 discussion.
- The authors explicitly limit that conclusion to N419/N501, their depth and
  selection configuration; other filters and luminosity/surface-brightness
  distributions may differ. **Source:** section 5.

## Fact — boundary with the thesis

The thesis builds a label set by cross-matching SC4K with COSMOS2020, then
trains on 32x32 RGB cutouts made from Subaru/Suprime-Cam `g+`, `r+`, and `i+`.
It does not re-apply a narrowband selection criterion or construct an ODIN-like
continuum estimator. **Thesis:** `docs/rag/thesis/chapter-02-data.md`,
sections 2.1.2–2.3, PDF pp. 31–38 (thesis pp. 15–22).

## Inference — relevance and limit

1. The paper gives direct contemporary support for treating an LAE catalogue's
   selection function and photometric depth as part of label provenance. A
   classifier trained on SC4K inherits the selection boundary of SC4K labels;
   it is not trained against an exhaustive physical census of all LAEs.
2. The result does **not** quantify SC4K completeness, calibrate the FLAEMING
   candidates, or imply that `g+ r+ i+` images should be made one magnitude
   deeper. ODIN uses different filters, a different continuum construction,
   redshift slices and a narrowband decision rule.
3. It reinforces the existing rule that a CNN score is a preselection signal,
   not a spectroscopic confirmation or a calibrated line measurement.

## Decision — use in FLAEMING

- Add it to the future **label/selection provenance** discussion and to any
  candidate-agreement report as an external methodological reference.
- Do **not** alter the frozen 32x32 baseline, its `x/255` preprocessing,
  threshold, labels, image construction or candidate score using this paper.
- If a later project investigates selection bias, begin with the SC4K primary
  selection documentation and local catalogue metadata; ODIN may motivate the
  question but cannot supply SC4K calibration parameters.

## Follow-up questions for later reading

- Which SC4K filter-specific depths, apertures and continuum recipes are
  recorded in its primary release?
- Do the SC4K selection bands overlap sufficiently with the local COSMOS
  photometry to study label-selection sensitivity without substituting a proxy
  for a measurement?
- Can candidate evidence tiers explicitly distinguish known SC4K selection,
  broadband-CNN score and independent spectroscopic corroboration?

## Review status

- **Reviewed:** abstract, sections 1–5 and figures described in the arXiv HTML
  version.
- **Not performed:** downloading source data, reproducing ODIN selection,
  fitting a model, or applying a new filter threshold.
