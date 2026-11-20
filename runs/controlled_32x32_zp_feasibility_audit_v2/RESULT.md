# Result — z+ feasibility audit v2

## Fact

The frozen controlled GRI manifest contains 6,634 sources. Read-only matching
by historical cutout index finds 6,632 local z+ counterparts: 3,316 COSMOS and
3,316 SC4K. Every available cutout has the required WCS header keys
(`CRPIX*`, `CRVAL*`, `CTYPE*`) and is 32x32 pixels.

| Class | Frozen records | z+ available and WCS-complete | Missing |
| --- | ---: | ---: | ---: |
| COSMOS / nLAE | 3,317 | 3,316 | 1 |
| SC4K / LAE | 3,317 | 3,316 | 1 |
| Total | 6,634 | 6,632 | 2 |

The missing records are training sources only: COSMOS ID `1448040` and
SC4K/COSMOS-matched ID `1574171`, both historical cutout index `3316`. The
frozen validation and test populations have complete z+ coverage.

**Sources:** `summary.json`; `per_source.csv`; `scripts/audit_zp_feasibility.py`.

## Inference

The local z+ archive is technically sufficient for a controlled GRIz
extension. A GRIz train/validation/test contract must exclude the two missing
training records symmetrically, yielding 3,316 sources per class for the new
input representation while preserving the reference test set unchanged.

This will be a new Track B comparison, not a thesis replay or a replacement for
the frozen GRI baseline. The correct comparison keeps the reference model and
reports the small train/validation exclusion explicitly.

## Decision gate

The remaining choice is representational, not a data-availability problem:

1. **recommended — four-channel GRIz CNN:** retain all g+, r+, i+, z+ cutouts
   as independent numerical channels. It gives the clearest answer to whether
   z+ adds information, but changes the CNN input from 3 to 4 channels.
2. **three-channel GRI/z+ composite:** maintain RGB shape but discard or merge
   one original band. It is closer to the historical rendering interface, but
   confounds the effect of z+ with removal/remapping of a useful GRI channel.

No representation was generated and no model was trained at this gate.
