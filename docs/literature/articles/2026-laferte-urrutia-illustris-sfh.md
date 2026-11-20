# IllustrisTNG LAE star-formation histories (reading note)

## Bibliographic record

- **ID:** `arxiv-2606.25126`
- **Citation:** Laferte-Urrutia et al. (2026), *The new era of Lyman alpha
  emitters (LAEs): Typical star formation histories of LAEs in the ILLUSTRIS
  simulation*.
- **Status at review:** arXiv v1; accepted proceedings contribution.
- **Primary source:** https://arxiv.org/html/2606.25126v1
- **Project tags:** `lae`; `illustristng`; `simulation`; `star-formation-history`;
  `kmeans`; `physical-context`.

## Fact — method and evidence

- The paper studies an empirically selected IllustrisTNG100 z≈2 LAE sample,
  follows its star-formation histories through merger trees and applies KMeans
  to peak-SFR timing. **Source:** sections 2.1–2.3.
- It adopts four clusters as its physically preferred solution and reports
  fractions of 35%, 33%, 21% and 11%, corresponding to peak activity at the
  observation epoch and progressively earlier bursts. **Source:** sections 3–5.
- The text contains a small count discrepancy: the abstract says 6051 LAEs,
  while section 2.1 says 6070 before later analysis. This note preserves that
  discrepancy rather than selecting one number. **Source:** abstract; section
  2.1.

## Fact — boundary with the thesis

The thesis has observational SC4K/COSMOS labels, broadband image inputs and no
star-formation history time series or simulation subhalo IDs. **Thesis:**
`docs/rag/thesis/chapter-02-data.md`, sections 2.1.1–2.3.

## Inference — relevance and limit

The work provides a plausible interpretation that LAEs are heterogeneous in
their star-formation histories. It cannot validate local predicted luminosity,
EW or morphology: simulation selection, empirical prescriptions and available
variables are different from the observational workflow.

## Decision — use in FLAEMING

- Use as a discussion reference for population heterogeneity and for the
  distinction between physically interpretable clustering and a supervised
  classifier.
- Do not train KMeans, add simulation labels or infer SFH classes from the
  current catalogue without a dedicated, authorised observational bridge.

## Review status

- **Reviewed:** full arXiv HTML, including methods, results and conclusion.
- **Not performed:** Illustris data acquisition or analysis.
