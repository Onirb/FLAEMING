# JWST/NIRSpec ionizing budget and reionization (reading note)

## Bibliographic record

- **ID:** `arxiv-2607.22834`
- **Citation:** Giovinazzo et al. (2026), *Reionization driven by the few: the
  ionizing budget of galaxies at z=5-10 from JWST/NIRSpec*.
- **Status at review:** arXiv v1; submitted to A&A.
- **Primary source:** https://arxiv.org/html/2607.22834v1
- **Project tags:** `jwst`; `nirspec`; `reionization`; `ionizing-escape`;
  `spectroscopy`; `selection-bias`; `physical-context`.

## Fact — method and evidence

- The paper fits JWST/NIRSpec spectra of 1428 galaxies at 5<z<10 with a
  picket-fence escape model, deriving posteriors for ionizing escape fraction
  and effective ionizing output. **Source:** abstract and section 2.
- It combines those estimates with UV luminosity functions to derive an
  ionizing budget. The reported conclusion that ≈20% of sources with
  f_esc>10% contribute ≈87% of ionizing photons belongs to that model and
  sample. **Source:** abstract.
- The paper itself discusses selection bias in a spectroscopy-based sample;
  mass-complete and spectroscopic samples need not have the same redshift
  trends. **Source:** section 3.1.

## Fact — boundary with the thesis

FLAEMING does not have JWST/NIRSpec spectra, direct LyC measurements or
per-source escape-fraction posteriors. Its local task is broadband-image
preselection at SC4K/COSMOS redshifts. **Thesis:**
`docs/rag/thesis/chapter-01-introduction.md`, sections 1–2; and
`chapter-02-data.md`, sections 2.1–2.3.

## Inference — relevance and limit

It strengthens the broad scientific motivation for transparent candidate
prioritisation and follow-up, but it does not establish that a selected
FLAEMING candidate has high f_esc, contributes to reionization or lies at the
same redshift.

## Decision — use in FLAEMING

- Retain as high-redshift motivation and a reminder to expose selection bias.
- Exclude f_esc, ionizing budget and reionization claims from local candidate
scores unless future spectroscopy and a separately validated model are added.

## Review status

- **Reviewed:** arXiv HTML abstract, methodology framing and selection-bias
  discussion.
- **Not performed:** JWST data access, spectral fitting or new inference.
