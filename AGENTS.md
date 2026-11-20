# FLAEMING revisit — working contract

## Purpose

Reproduce the completed MSc thesis workflow before extending it. Preserve the
historical record and make every new result traceable, reviewable, and
scientifically qualified.

## Evidence and decisions

- Do not infer scientific values or methodology when a primary project source
  can answer the question. Check the thesis, original notebooks, catalogue
  metadata, and the original paper first.
- In reports and decisions, distinguish **Fact**, **Inference**, and
  **Decision**. A decision must state its rationale and evidence.
- Cite the supporting source close to every non-trivial scientific conclusion.
  Prefer the thesis, original survey/catalogue documentation, and refereed
  papers. Record a URL/DOI or local path plus the relevant section, table, or
  notebook cell when available.
- If sources conflict or leave a methodological ambiguity, stop and request a
  decision. Do not silently choose a value or procedure.

## Source hierarchy

1. Thesis and original project notebooks for reproducing the historical work.
2. Original catalogue release and survey/paper documentation for physical
   interpretation and new analyses.
3. Local derived files only when their provenance is recorded and verified.

Historical labels, weights, outputs, and transformations are evidence of the
thesis implementation; they are not automatically physical ground truth.

## Data and outputs

- Treat raw and source-snapshot data as read-only.
- Never overwrite or replace a historical result. Put new analyses in a new,
  versioned `runs/<analysis>_vN/` directory.
- Each reproducible run must record inputs, code entry point, environment or
  dependencies, timestamp, outputs, and limitations.
- Do not download external data, modify source data, publish, or use a remote
  service without explicit approval.

## Known scientific guardrails

- The thesis classifier uses 32x32 RGB images made from Subaru/Suprime-Cam
  `g+`, `r+`, and `i+`; do not substitute 64x64 inputs for reproduction.
- The historical `redshift` field assigned from `Band` is a sampling/
  stratification label, not an individual physical or spectroscopic redshift.
  Use the SC4K public nominal filter redshift only with its stated limitation.
- A magnitude-difference or curve-weighted proxy is not a calibrated line
  flux, equivalent width, or LAE confirmation. Do not present it as one.

## Validation

- Test scripts before reporting completion.
- Inspect numerical results and generated figures, not only whether a script
  exits successfully.
- Preserve failures and provenance gaps in the relevant report instead of
  hiding them.
