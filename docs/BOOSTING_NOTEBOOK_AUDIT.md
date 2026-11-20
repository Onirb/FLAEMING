# Audit of the Vale et al. (2025) public notebooks

## Scope

This note records what the public `FLAEMING-Classification` notebooks do and
do not provide for the FLAEMING revisit.  The notebooks were inspected remotely
on 2026-08-25; no code or data was imported into the source snapshot.

## Fact — bands preserved in the local snapshot

The local LAE snapshot `SC4K_COSMOS2020.pkl` has 3-arcsec aperture-magnitude
columns for the following COSMOS2020 narrow/intermediate filters:

`IB427`, `IB464`, `IA484`, `IB505`, `IA527`, `IB574`, `IA624`, `IA679`,
`IB709`, `IA738`, `IA767`, `IB827`, `NB711`, `NB816`, and `UVISTA_NB118`.

It has **no** local `SC_NB392_*` or `SC_NB501_*` photometry columns, and it
does not preserve the direct `*_FLUX_APER3` columns used by the boosting
notebooks.  The broadband `MAG_APER3` columns can still be converted to flux
density with the documented COSMOS2020 AB convention; this does not restore an
unobserved NB392/NB501 measurement.

**Sources:** local read-only snapshot header; COSMOS2020 Classic column
documentation, https://irsa.ipac.caltech.edu/data/COSMOS/gator_docs/cosmos2020c_colDescriptions.html .

## Fact — public boosting workflow

- *Data preprocessing (Part 1)* maps each SC4K selection `Band` to a nominal
  redshift.  It includes NB392, NB501, NB711 and NB816 plus the intermediate
  bands, but only as grouping labels.
- *Data preprocessing (Part 2)* constructs five nLAE samples by matching
  **coarse** redshift bins `[2,3,4,5,6]` and one-magnitude `HSC_i_MAG_APER3`
  bins.  The LAE redshift input is the band-derived nominal label; the nLAE
  input is `lp_zBEST`.
- The model/prediction feature list is nine broadband `APER3` magnitudes and
  their direct flux columns: `CFHT_ustar`, `HSC_g/r/i/z`, and
  `UVISTA_Y/J/H/Ks`, followed by magnitude colours.  `SC_B` and `SC_V` colours
  appear in exploratory prediction-notebook cells but are not in the explicit
  final feature list `col`.
- No inspected notebook builds a median SED, fits an SED, estimates an
  equivalent width, or creates a nLAE control for each individual SC4K
  narrow/intermediate filter slice.

**Sources:** public notebooks [Part 1](https://github.com/valeafonso/FLAEMING-Classification/blob/main/Notebooks/1.%20Data%20preprocessing%20(Part%201).ipynb), [Part 2](https://github.com/valeafonso/FLAEMING-Classification/blob/main/Notebooks/1.%20Data%20preprocessing%20(Part%202).ipynb), and [prediction](https://github.com/valeafonso/FLAEMING-Classification/blob/main/Notebooks/3.%20Predicting%20in%20COSMOS2020.ipynb).

## Inference

The earlier broadband SED reproduction is compatible with the article because
it uses the same nine broadband families.  A direct LAE-versus-nLAE comparison
inside NB392/NB501/NB711/NB816 slices is not already supplied by the boosting
workflow.  NB711 and NB816 are locally measurable candidates for a future
calibrated narrowband analysis; NB392 and NB501 remain blocked by missing
direct local measurements, per Decision D005.

## Decision

Keep the current SED products descriptive.  If slice-specific nLAE controls
are authorized, label them as a new controlled extension and document whether
they follow the paper's coarse-bin strategy or a different matching design.
Do not call `lp_zBEST` an individual narrowband-selection redshift.
