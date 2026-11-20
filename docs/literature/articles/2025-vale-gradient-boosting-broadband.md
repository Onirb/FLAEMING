# Gradient boosting with broadband photometry (reading note)

## Bibliographic record

- **ID:** `doi-10.1051-0004-6361-202555170`
- **Citation:** Vale et al. (2025), *A gradient boosting and broadband
  approach to finding Lyman-alpha emitting galaxies beyond narrowband surveys*,
  A&A 701, A223. DOI: https://doi.org/10.1051/0004-6361/202555170.
- **Status:** refereed and accepted 2025-07-28.
- **Primary source:** local publisher PDF, pages 1–18; canonical DOI above.
- **Project tags:** `lae`; `sc4k`; `cosmos2020`; `broadband-photometry`;
  `gradient-boosting`; `lightgbm`; `xgboost`; `catboost`; `candidate-selection`;
  `spectroscopic-validation`; `model-agreement`.

## Fact — question, data and representation

- The paper tests whether tabular optical/NIR broadband photometry can
  distinguish SC4K-derived LAEs from matched COSMOS2020 galaxies at 2≤z≤6.
  **Source:** PDF p. 1, abstract.
- It uses a pre-filter cross-match containing 3346 SC4K sources and 196713
  COSMOS2020 sources. Five balanced negative samples match the LAE sample in
  i-band magnitude and redshift. The authors explicitly caution that COSMOS
  sources outside SC4K can still contain unselected LAEs because SC4K samples
  discrete slices and relies partly on human validation. **Source:** PDF p. 3.
- Features are fluxes, aperture magnitudes and derived colours from nine
  optical/NIR bands (`u*`, `g`, `r`, `i`, `z`, `Y`, `J`, `H`, `K`); the models
  are LightGBM, XGBoost and CatBoost with soft voting. **Source:** PDF pp. 4–5.

## Fact — results and diagnostics

- Across the five samples, test F1 is approximately 0.86–0.88 for the three
  boosted-tree algorithms; it declines above z>4 alongside reduced sample
  availability. **Source:** PDF pp. 6, 8 and 10.
- The paper reports more than 7000 candidates in unanimous model agreement and
  60 ML-predicted LAEs with spectroscopic confirmation in its external
  compilation. **Source:** PDF pp. 10 and 15.
- Flux-error perturbation reduces F1 but keeps it above 0.81; perturbing the
  prediction table can change high-score counts, showing that score stability
  needs to be reported. **Source:** PDF p. 7.
- Removing `u*` and `g` degrades F1 by roughly 6–17%, while removing the most
  NIR bands (`Y`, `J`, `H`) changes it by less than 1% in these experiments.
  **Source:** PDF p. 10.

## Fact — boundary with the thesis CNN

The thesis trains a CNN on 32x32 Subaru `g+`, `r+`, `i+` RGB cutouts. The
boosting paper learns tabular multi-band flux, magnitude and colour relations;
its representation is broader spectrally but discards the spatial arrangement
within the image. **Thesis:** `docs/rag/thesis/chapter-02-data.md`, section
2.3, PDF p. 38 (thesis p. 22). **Boosting paper:** PDF pp. 1, 4.

## Inference — what agreement would mean

Agreement between the CNN and the boosted models would be meaningful evidence
that separate representations of *broadband observational information* carry a
shared predictive signal. It is not independent physical confirmation: both
approaches depend on overlapping SC4K/COSMOS-derived labels and their negative
classes can contain unselected LAEs. Their headline F1 values cannot rank the
models because feature sets, source subsets, splits and evaluation pipelines
differ.

## Decision — use in FLAEMING

- Treat the paper as the primary comparison arm for a future **candidate
  agreement study**, once its candidate table/scores and an identifier crosswalk
  are locally available.
- Define evidence tiers as `SC4K-known`, `CNN-only`, `boosting-only`,
  `model-agreement`, and `spectroscopically corroborated`; none is synonymous
  with confirmation except the documented spectroscopy tier.
- Do not retrain either method, merge scores, compare F1 as a ranking, or
  import a candidate catalogue until source identifiers, score semantics and
  selection versions are verified.

## Review status

- **Reviewed:** complete 18-page publisher PDF, including methods, evaluation,
  perturbations, survey subsets, conclusions and candidate appendix.
- **Not performed:** candidate-table download, external cross-match, training
  or score fusion.
