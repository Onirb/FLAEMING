# Narrow-band photometry calibration — evidence and gates

## Scope

This document separates the existing narrow-band excess **proxy** from a
calibrated line-flux / equivalent-width (EW) workflow. It does not create a
new physical measurement.

## Fact — instrument and selection provenance

- SC4K uses 12 medium bands plus NB392, NB501, NB711, and NB816. The thesis
  reproduces those selection ranges in Table 2.1. **Thesis:**
  `docs/rag/thesis/chapter-02-data.md`, PDF p. 32 (thesis p. 16).
- NB392 and NB501 are INT/WFC filters, not Subaru/Suprime-Cam filters. NB711
  and NB816 are the Subaru/Suprime-Cam narrow-band components of SC4K.
  **Primary source:** Sobral et al. (2018), SC4K, section 2.2,
  https://academic.oup.com/mnras/article/476/4/4725/4858393 .
- For NB392, CALYMHA used PSF-matched `u`, NB392, and `B` photometry for
  emitter selection and line-flux/EW measurement. It applied an empirical
  colour correction to NB392 based on `u-B`, explicitly to make zero excess
  correspond to zero line flux. **Primary source:** Sobral et al. (2017),
  section 3.1, https://doi.org/10.1093/mnras/stw3090 .

## Fact — local COSMOS input audit

The local source snapshot `FLAEMINGSC4K_COSMOS2020.csv` has 318 columns.
Column-name inspection on 2026-08-24 found:

| Required input family | Available local fields | Calibration status |
| --- | --- | --- |
| NB392 direct measurement | no `NB392` magnitude/error columns | blocked |
| NB392 continuum | `CFHT_u_MAG_APER3`, `CFHT_u_MAGERR_APER3`, `SC_B_MAG_APER3`, `SC_B_MAGERR_APER3` | present, but not sufficient alone |
| NB501 direct measurement | no `NB501` magnitude/error columns | blocked |
| NB501 adjacent continuum candidates | `SC_B_*`, `SC_V_*` aperture magnitude/error columns | present, recipe still unverified |
| 12 SC4K intermediate bands | `SC_IB/IA*_MAG_APER3` plus corresponding errors | present |
| NB711/NB816 direct measurements | `SC_NB711_*`, `SC_NB816_*` aperture magnitude/error columns | present, source-specific calibration still required |

`MAG_APER3` names do not by themselves prove aperture equivalence, zero-point
compatibility, PSF matching, or continuum correction equivalence with the
original selection catalogues. Those are separate gates.

## Inference

The absence of NB392/NB501 columns is consistent with their INT/WFC origin,
whereas the local COSMOS snapshot preserves Subaru S-Cam intermediate bands and
NB711/NB816. This is not evidence that the local `u`/`B`/`V` magnitudes can
reconstruct an unobserved narrow-band flux.

## Decision

1. Keep `narrowband_excess_response_v2` labelled as a **curve-aware
   magnitude/interpolation proxy** only.
2. Do not calculate calibrated line flux, EW, luminosity, or confirmation
   counts for NB392/NB501 from the current COSMOS snapshot.
3. Treat NB711/NB816 as the first possible calibration pilot only after the
   following gates are documented per filter.

## Calibration gates

| Gate | Requirement | Why it is necessary | Current status |
| --- | --- | --- | --- |
| G1 | Exact transmission curve with provenance | Converts a filter measurement into a response-aware quantity | present locally for NB711/NB816; missing locally for NB392/NB501 |
| G2 | Direct narrow-band magnitude and uncertainty | Required to measure narrow-band excess and propagate uncertainty | present locally for NB711/NB816; missing for NB392/NB501 |
| G3 | Exact continuum recipe and correction | Broad-band interpolation is filter/survey specific | NB392 sourced; NB501/NB711/NB816 pending source verification |
| G4 | Aperture, PSF and magnitude-system compatibility | Prevents a colour/excess bias caused by heterogeneous photometry | pending |
| G5 | Explicit flux and uncertainty equations | Prevents proxy values being mislabeled as physical flux/EW | pending |
| G6 | Validation against known SC4K sources | Tests bias and scatter before any candidate interpretation | pending |

## Next local implementation when gates are met

Create one adapter per selection filter family. Each adapter must output:

```text
source_id, selection_filter, nb_mag, nb_mag_error,
continuum_mag, continuum_mag_error, colour_correction,
line_flux, line_flux_error, observed_ew, observed_ew_error,
provenance, validity_flags
```

Rows failing any gate must remain in the output with a `validity_flags` reason,
not be silently converted to a physical value.

## Required sources before proceeding

- Original NB392 and NB501 photometry/catalogue with uncertainty and aperture
  metadata.
- Provenanced NB392/NB501 transmission curves from the responsible survey,
  instrument archive, or a recorded filter-profile service query.
- Original continuum and correction recipe for NB501, NB711, and NB816.
- COSMOS2020 catalogue metadata needed to prove compatibility of the local
  aperture photometry with the chosen recipe.
