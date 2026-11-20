# Literature map — FLAEMING revisit

**Scope:** living bibliographic review for the post-thesis phase. This index
does not change the frozen 32x32 baseline or authorise a new experiment.

## Reading lanes

| Lane | Question | Current articles | Use in the revisit |
| --- | --- | --- | --- |
| Selection and validation | How are LAEs selected, recovered and checked? | ODIN selection criteria; DESI hidden LAEs; ODIN clustering | Directly informs how to state completeness, contamination, labels and external validation. |
| Physical interpretation | What populations and environments can produce Ly-alpha emission? | Illustris SFHs; JWST bimodality; CGM enrichment; bright/faint evolution | Interprets possible failure modes or heterogeneous sub-populations; it does not validate the classifier. |
| High-redshift context | How does Ly-alpha relate to reionization? | JWST/NIRSpec ionizing budget | Context only: its redshift range and spectroscopy differ from the COSMOS/SC4K task. |

## Priority order for full reading

1. **ODIN selection criteria (2026)** — closest methodological lesson: the
   recovery of narrow-band-selected LAEs changes strongly with the relative
   broadband depth.
2. **DESI hidden LAEs (2026)** — useful contrast between a CNN applied to
   spectra and the thesis CNN applied to broadband RGB images; it is an
   external-validation and scale reference, not a directly comparable model.
3. **ODIN clustering (2024)** — documents spectroscopy-assisted optimisation,
   interloper control and redshift-distribution constraints in a COSMOS-field
   LAE sample.
4. **JWST bimodality (2025)** and **CGM enrichment (2026)** — physical reading
   to frame sub-populations, morphology, mass and environment without adding
   unmeasured labels to the local catalogue.
5. **Illustris SFHs (2026)**, **bright/faint evolution (2018)** and
   **JWST/NIRSpec reionization (2026)** — broad physical context; retain clear
   redshift and selection boundaries.

## Current map

| ID | Article | Status | Priority | Relationship to FLAEMING | Note |
| --- | --- | --- | --- | --- | --- |
| `arxiv-2606.25228` | ODIN selection criteria | accepted proceedings | 1 | Direct selection-function context. | [note](articles/2026-layana-astudillo-odin-selection.md) |
| `arxiv-2605.12503` | Hidden LAEs in DESI DR1 | submitted to ApJ | 2 | CNN / spectroscopy comparison; not broadband imaging. | [note](articles/2026-chan-desi-hidden-laes.md) |
| `arxiv-2406.01803` | ODIN LAE clustering | accepted JCAP version | 3 | Selection, interlopers and DESI follow-up in COSMOS. | [note](articles/2024-white-odin-clustering.md) |
| `arxiv-2507.23654` | JWST LAE bimodality | preprint | 4 | Physical/morphological interpretation only. | [note](articles/2025-ren-jwst-lae-bimodality.md) |
| `arxiv-2605.20622` | CGM enrichment and LAEs | accepted MNRAS | 4 | Environment and line-emission interpretation only. | [note](articles/2026-sebastian-cgm-enrichment.md) |
| `arxiv-2606.25126` | Illustris LAE SFHs | accepted proceedings | 5 | Simulation context for population heterogeneity. | [note](articles/2026-laferte-urrutia-illustris-sfh.md) |
| `arxiv-1803.03789` | Bright/faint LAE evolution | accepted MNRAS | 5 | High-z physical context; outside local redshift regime. | [note](articles/2018-weinberger-bright-faint-evolution.md) |
| `arxiv-2607.22834` | Reionization / JWST NIRSpec | submitted to A&A | 5 | Reionization context only. | [note](articles/2026-giovinazzo-reionization-ionizing-budget.md) |
| `doi-10.1051-0004-6361-202555170` | Gradient boosting / broadband | refereed A&A | 1 | Complementary tabular broadband model; future agreement study. | [note](articles/2025-vale-gradient-boosting-broadband.md) |

## Evidence boundary

- An arXiv abstract supports only the article metadata and high-level claims
  explicitly present in that abstract.
- Full-method notes, figures, numerical comparisons and thesis connections
  require reading the article PDF/HTML and recording page or section anchors
  in its article note.
- Neither physical context nor agreement between papers is evidence that a
  COSMOS candidate is spectroscopically confirmed.

## Workflow for each article

1. Create `articles/<year>-<short-slug>.md` from the stable template.
2. Preserve author keywords separately from project tags in `TAG_INDEX.xml`.
3. Add source URL, version/date, status and page/section anchors.
4. Record **Fact → Inference → Decision**, explicitly naming the boundary with
   the thesis CNN and SC4K/COSMOS data.
5. Add only a concrete follow-up that is local and non-experimental unless
   the user authorises otherwise.

## Source list

The entered links remain in
`data/external/Lista_Artigos/ListaArtigos.md`; this index is the curated
interpretation layer.

## Cross-cutting reviews

- [Compactness, central attention and spatial Ly-alpha structure](reviews/compactness-and-lya-spatial-structure.md)
