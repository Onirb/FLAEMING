# FLAEMING

Reproducible revisit of the MSc research pipeline for identifying
Lyman-alpha emitters (LAEs) from Subaru/Suprime-Cam broadband images.

The project has two deliberately separated tracks:

- **historical reproduction** — reconstruct the thesis workflow and preserve
  its original scientific and implementation choices;
- **controlled extensions** — change one declared factor at a time, keep the
  32x32 source-ID split comparable, and report neutral or negative results as
  carefully as improvements.

The thesis used 32x32 Lupton RGB images built from `g+`, `r+` and `i+` and a
CNN classifier before regression analyses. This repository does not treat
rendered-image diagnostics as calibrated photometry or as direct measurements
of Lyman-alpha escape.

## Animated workflow

![Animated FLAEMING workflow showing Subaru cutouts, Lupton RGB, CNN classification and SmoothGrad](docs/assets/flaeming-workflow.gif)

The animation follows the workflow from three position-matched Subaru/Suprime-Cam
FITS cutouts (`g+` → blue, `r+` → green, `i+` → red) through the 32 × 32 Lupton RGB
composite, CNN classification and SmoothGrad saliency. The cutouts and composite
come from thesis Figure 2.7A–D. The LAE prediction and saliency example are from
Figure 3.9B. The moving filter window and feature-map grids are illustrative.
[Read the thesis at the University of Porto](https://repositorio-aberto.up.pt/bitstream/10216/168379/2/733456.pdf).

## Current state

The reproducibility work has established:

- the 32x32 classifier as the historical baseline;
- a controlled, source-ID-disjoint baseline for Track B;
- explicit provenance for selection, redshift labels and regression scaling;
- a page-traceable local thesis retrieval corpus;
- controlled preprocessing, saliency and negative-composition audits;
- paired GRI/GRIz and Lupton-RGB/RGB+z experiments (`D018`, `D020`);
- broadband counterfactual and SmoothGrad saliency audits across frozen Lupton-RGB (`D021`: [C1.5.1–3](runs/lya_c15_controls_v1/README.md), [C1.5.4–6 & SmoothGrad](runs/lya_c15_extended_v1/README.md)) and linear `A0_raw_gri` (`D022`: [A0 counterfactuals & SC4K crossmatch](runs/lya_c15_raw_a0_v1/README.md));
- a calibrated `NB711`/`NB816` narrow-band photometry pilot evaluated against gates G1–G6 (`D023`: [NB711/NB816 pilot](runs/narrowband_nb711_nb816_calibrated_v1/README.md));
- color-vs-morphology decomposition on the identity-verified `6,572`-source linear GRI split (`D024`: [color vs. morphology](runs/trackb_color_vs_morphology_v1/README.md));
- single-factor linear-space PSF and spatial-shift augmentation interventions (`D025`: [PSF/shift interventions](runs/trackb_a0_psf_shift_aug_v1/README.md)).

The `z+` extension is retained as a documented neutral/negative result. Across
seven paired seeds on the same controlled split, GRIz slightly increased mean
LAE precision but reduced mean recall, F1, ROC AUC and PR AUC relative to GRI.
This does not imply that z+ lacks astrophysical information.

In Track B linear GRI modeling (`D024`–`D025`), aperture photometry/color and
radial profile capture most of the internal separability, whereas linear-space
`±4 px` shift and Gaussian PSF augmentations are retained as a documented
negative result: they slightly raise internal F1 (`0.7566` to `0.7632–0.7657`)
while reducing external HETDEX recall (`-1.95` to `-6.60 pp`) and widening the
`ref r+` asymmetry.

See [the decision log](docs/DECISOES.md),
[the compact reproducibility report](docs/REPRODUCIBILITY_REPORT_V2.md) and
[the GRI/GRIz contract](docs/GRI_GRIZ_TWIN_PATHS.md).

## Repository map

```text
config/                    portable path example; local config is ignored
data/external/             small public reference material only
docs/                      methodology, provenance, decisions and thesis RAG
runs/                      reviewed reports and compact public figures
scripts/                   audit, reconstruction, analysis and training tools
src/flaeming_revisit/      reusable path and sample-resolution helpers
tests/                     data-independent unit tests
```

The original GitHub history also contains historical notebooks and a small set
of previously published artefacts. New large models, arrays, raw FITS/snapshots,
per-source tables and machine-specific run metadata are intentionally not
added. See [the publication boundary](docs/PUBLICATION_BOUNDARY.md).

## Setup

Python 3.12 is the validated local environment.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
Copy-Item config\paths.example.json config\paths.local.json
```

Edit `config/paths.local.json` so `research_root` points to the read-only local
research snapshot. Never commit this file.

## Lightweight validation

These checks do not require the private research snapshot:

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m compileall -q src scripts
.\.venv\Scripts\python.exe scripts\search_thesis_rag.py "Image construction" --tags rgb --limit 1
```

Data-dependent audits use the configured `research_root`. Start with:

```powershell
.\.venv\Scripts\python.exe scripts\audit_workspace.py
.\.venv\Scripts\python.exe scripts\resolve_sample.py
```

Training and reconstruction scripts create versioned outputs under `runs/`;
they must not overwrite historical artefacts.

## Scientific boundaries

- Original/source snapshots are read-only.
- Historical reproduction uses 32x32 RGB, not the later 64x64 test material.
- The historical `redshift` field is a sampling label derived from selection
  band, not an individual spectroscopic redshift.
- Narrow-band excess proxies are not calibrated line flux, equivalent width or
  LAE confirmation without the documented measurements and uncertainties.
- Non-trivial reports separate **Fact**, **Inference** and **Decision** and cite
  the thesis, original notebooks, catalogue release or primary paper.

## Data availability

A clone is sufficient to inspect code, decisions, reports and compact figures
and to run the data-independent tests. Full replay requires the separately
maintained research snapshot and cannot be reconstructed from this repository
alone. This limitation is deliberate and documented rather than silently
filled with inferred data.

## Scientific source

Bruno Cerqueira, *Unveiling the physical conditions for Lyman-alpha photons
escape using Neural Network Activations* (MSc thesis, 2025). The generated
Markdown corpus in `docs/rag/thesis/` is a retrieval aid; the thesis PDF remains
the canonical source.
