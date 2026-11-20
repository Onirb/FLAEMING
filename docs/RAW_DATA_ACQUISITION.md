# Raw catalogue acquisition plan

Date: 2026-08-22

## Identity confirmed

The thesis and the preserved selection notebook identify the original inputs as:

1. COSMOS2020 Classic, release R1 v2.1:
   COSMOS2020_CLASSIC_R1_v2.1_p3.fits
2. SC4K catalogue from Sobral et al. (2018):
   SC4K_LAEs_catalogue_v1.0_Table_A1.dat

The selection notebook then creates its own cross-match product, named
CROSSMATCH2020. That second file is not an external download: it must be
recreated from SC4K and COSMOS2020 with the historical matching rule.

## Official sources found

| Product | Source | Access status | Size / scope |
| --- | --- | --- | --- |
| SC4K v1.0 Table A1 | IRSA COSMOS archive | Direct public download | 1.6 MB, 3,908 candidate LAEs. |
| COSMOS2020 Classic | IRSA catalogue service, table cosmos2020c | Public TAP query | 1,720,700 rows, 754 columns. |
| COSMOS2020 Classic, original release filename | ESO Archive / CDS VizieR mirror | Available through archive or mirror | VizieR compressed table is about 3.0 GB. |

The legacy IAP address previously used for the original filename now requires
authentication. It must not be treated as the acquisition route.

## Recommended acquisition levels

### Level A - selection reproduction first

Download SC4K and query only these COSMOS2020 Classic columns through IRSA TAP:

~~~text
ID
ALPHA_J2000
DELTA_J2000
SC_ip_MAG_APER3
lp_zBEST
~~~

This is sufficient to recreate the positional match, remove SC4K sources,
apply the 2 < photo-z < 6 and magnitude cuts, and construct the nLAE sampling
pool. It is the recommended first step because it is much smaller than the
full catalogue and directly tests the historical selection.

### Level B - full provenance archive

Obtain the full Classic catalogue through the ESO archive or the CDS/VizieR
mirror. This preserves all 754 columns needed if later work depends on
properties outside the selection stage. The VizieR compressed mirror is about
3.0 GB, so reserve at least 15 GB free for download, extraction and a
versioned derivative.

## Provenance rules

- Keep downloaded raw files outside the Git repository.
- Save source URL, retrieval date, file size and checksum in a manifest.
- Do not overwrite the recovered historical snapshot.
- Recreate CROSSMATCH2020 in a new generated-data directory and compare its
row count and IDs to the preserved 3,316-source final manifest.

## Decision required before downloading

Choose either Level A for the focused selection rebuild or Level B for a full
raw archive. The download is intentionally not started by this plan.
