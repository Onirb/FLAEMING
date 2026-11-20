# Compactness, central attention and spatial Ly-alpha structure

**Purpose:** connect the thesis saliency result to observational literature
without equating a CNN attention map to a physical Ly-alpha surface-brightness
measurement.

## Thesis observation

### Fact

The thesis uses SmoothGrad maps on seven CNNs trained from 32x32 `g+ r+ i+`
RGB images. Stacked LAE maps preferentially activate at the main central
source; nLAE maps are typically weakly central or peripheral. The discussion
interprets this as sensitivity to central compactness and brightness. **Thesis:**
`docs/rag/thesis/chapter-03-methods.md`, section 3.2.1.4, PDF pp. 54–55
(thesis pp. 38–39); `chapter-05-discussion.md`, section 5.3, PDF pp. 93–97
(thesis pp. 77–81); `chapter-06-conclusion.md`, PDF pp. 99–100 (thesis
pp. 83–84).

### Inference

This is evidence of the learned *image decision pattern* under the thesis
dataset, preprocessing, PSF and 32-pixel crop. It is not a direct estimate of
UV half-light radius, a Ly-alpha radial profile, or the physical origin of
every Ly-alpha photon.

## What the observational literature supports

| Evidence layer | Direct finding | Relevance | Boundary |
| --- | --- | --- | --- |
| UV-continuum size | Kim et al. measure 23 lensed LAEs at 1.7<z<3.3 and report unusually small UV-continuum sizes for luminosity, with a negative size–EW(Ly-alpha) relation. | Directly supports compact continuum as a plausible discriminative signal at Cosmic Noon. | Small lensed sample; not the SC4K sample or Subaru 32-pixel measurement. |
| LAE UV morphology | Bond et al. find most z≈3.1 LAEs have observed UV half-light radii below ~2 kpc; Bond et al. (2011) report size dependence on mass/SFR/dust and no EW–size trend in their samples. | Supports “typically compact” while showing it is not universal or controlled by one variable. | Different imaging/depth/selection. |
| Ly-alpha spatial extent | Wisotzki et al. and Leclercq et al. decompose a compact continuum-like Ly-alpha component plus extended haloes; many objects have Ly-alpha emission substantially more extended than the UV continuum. | Prevents treating central CNN attention as the full Ly-alpha emission morphology. | Integral-field/narrowband Ly-alpha measurements, unavailable in FLAEMING RGB inputs. |

## Focused source set

1. **Kim et al. 2026** — lensed LAEs at 1.7<z<3.3, compact UV continuum,
   high SigmaSFR and increasing EW(Ly-alpha) toward smaller effective radius.
   Source: https://arxiv.org/abs/2501.07548; DOI:
   https://doi.org/10.3847/1538-4357/ae1d6c.
2. **Bond et al. 2009** — direct HST rest-UV sizes of z≈3.1 LAEs and
   continuum/Ly-alpha centroid comparison. Source:
   https://arxiv.org/abs/0907.2235.
3. **Bond et al. 2011** — morphology evolution at z≈2.1–3.1, including
   mass/SFR/dust dependencies and the absence of a detected EW–size relation
   in that sample. Source: https://arxiv.org/abs/1104.2880.
4. **Wisotzki et al. 2016** — individual MUSE Ly-alpha haloes at z=3–6;
   extended Ly-alpha versus UV continuum. Source:
   https://arxiv.org/abs/1509.05143.
5. **Leclercq et al. 2017** — 145 MUSE LAEs; two-component Ly-alpha analysis
   and extended halo population. Source: https://arxiv.org/abs/1710.10271.

## Physical reading

### Fact

The focused papers make two simultaneous observations plausible:

1. The stellar/UV continuum associated with LAEs can be compact, and compact
   star formation can imply high star-formation surface density, feedback and
   low-column-density escape channels.
2. Resonant scattering redistributes Ly-alpha spatially, so a substantial
   fraction of observed Ly-alpha flux can reside in a diffuse CGM halo rather
   than the compact continuum core.

### Inference

There is no contradiction. A compact central star-forming/UV source may set
conditions that enable Ly-alpha escape, while the escaping photons can later
scatter into an extended halo. The thesis CNN, using broadbands rather than a
narrow Ly-alpha map, is more plausibly sensitive to the former and to related
colour/morphology/context signals.

### Decision

Use this cautious formulation in future reports:

> The stacked saliency maps are consistent with the CNN assigning high weight
> to compact, centrally concentrated broadband morphology of its SC4K-like LAE
> class. This is compatible with observational work relating compact UV sizes
> and high star-formation surface density to Ly-alpha escape, but it does not
> measure the total Ly-alpha halo or establish a causal mechanism for an
> individual candidate.

## Safe next analysis, if later authorised

Do not retrain. First quantify the **image-domain proxy** already available:

1. define a PSF-aware concentration statistic from the 32x32 RGB cutouts;
2. compare its distribution in the frozen test split, stratified by `ip`
   magnitude and redshift proxy;
3. test whether it remains associated with CNN score after those controls;
4. report it as an image-domain proxy, not a physical radius.

This would test whether the saliency narrative holds numerically without
claiming resolved Ly-alpha morphology. It remains a proposed Track B analysis,
not an authorised experiment.
