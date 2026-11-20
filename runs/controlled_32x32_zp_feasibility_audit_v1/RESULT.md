# Result — z+ feasibility audit v1

## Fact

The read-only audit reconciled the 6,634 records in the frozen controlled GRI
manifest against local z+ FITS cutouts using the historical cutout index in the
filename.

| Class | Frozen records | z+ present | z+ missing |
| --- | ---: | ---: | ---: |
| COSMOS / nLAE | 3,317 | 3,316 | 1 |
| SC4K / LAE | 3,317 | 3,316 | 1 |
| Total | 6,634 | 6,632 | 2 |

The two missing z+ counterparts are both training sources with historical
cutout index `3316`: COSMOS ID `1448040` and SC4K/COSMOS-matched ID `1574171`.
No duplicate z+ match was found.

The local snapshot also contains the z+ matched-PSF mosaic collection and
per-source z+ cutouts for the remaining objects. However, the project virtual
environment does not currently contain `astropy`; FITS headers, WCS and pixel
shape were intentionally not validated rather than inferred.

**Sources:** `summary.json`; `per_source.csv`; source directories declared in
`README.md`; `scripts/audit_zp_feasibility.py`.

## Inference

Local data availability is almost complete but not exact. A strict GRIz model
cannot retain the frozen baseline manifest unchanged: it would need either a
documented two-source exclusion across the relevant splits or regenerated z+
cutouts. Neither choice should be made before checking FITS/WCS integrity.

The missing COSMOS and SC4K records occur in training, not in the frozen test
set, so the evaluation population can remain intact if a later, explicitly
versioned training-only exclusion is accepted. That would nevertheless make
the GRIz experiment a new comparison contract, not the original baseline.

## Decision

Do not build an RGB composite or train a four-channel model yet. The next
technical gate is a read-only FITS/WCS validation of the 6,632 available z+
cutouts. It requires installing `astropy` in the project `.venv`, unless an
already available FITS-capable local library can be shown to perform the same
header validation. No raw data download is required.
