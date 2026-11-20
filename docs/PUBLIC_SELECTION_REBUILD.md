# Public selection rebuild result

Date: 2026-08-22

## Result

The Level A public rebuild uses the official SC4K v1.0 catalogue and a
five-column export of the current IRSA COSMOS2020 Classic service. It applies
the preserved one-arcsecond, mutual-nearest-neighbour rule and the two i-band
cuts from SELECTION.ipynb.

| Stage | Historical snapshot | Public rebuild | Difference |
| --- | ---: | ---: | ---: |
| Mutual cross-match | 3,345 | 3,344 | -1 |
| i-band valid: greater than 0, less than 40 | 3,330 | 3,329 | -1 |
| Final i-band cut: greater than 22, less than 40 | 3,316 | 3,315 | -1 |

The rebuilt final set shares 3,315 of 3,316 historical COSMOS IDs. It adds no
new IDs.

## nLAE candidate pool

Applying the historical non-LAE rules to the current public COSMOS export gives
191,826 candidates. This matches the preserved COSMOS2020.pkl working
catalogue exactly: all 191,826 IDs are shared, with no public-only or
historical-only IDs.

This confirms that the public five-column export is sufficient to recover the
negative-class pool and that the single LAE mismatch is isolated to the
one-arcsecond positional boundary.

## Explanation of the one-source difference

The missing historical ID is 825133, associated with SC4K-NB392-79.

- Historical saved separation: 0.985279 arcsec.
- Separation against the current public COSMOS2020 coordinates: 1.001940 arcsec.
- Matching threshold: 1.000000 arcsec.

The source therefore falls only 0.002 arcsec outside the historical threshold
in the current service. The result is consistent with a small astrometric or
catalogue-service revision, not a failure of the matching implementation.

## Reproducibility conclusion

The selection is independently reproduced at 99.97 percent agreement with the
recovered final manifest. For a bitwise historical replay, acquire the archived
Classic release rather than the current IRSA service export. The public Level A
copy remains the recommended input for validating and modernizing the pipeline.

## Outputs

All generated files are kept separate from the recovered snapshot:

~~~text
<research_root>/acquired/selection-level-a-2026-08-22/generated/mutual-1arcsec
~~~

They contain the complete mutual match, each post-cut table and summary.json.
