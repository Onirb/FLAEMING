# Selection provenance - recovered FLAEMING snapshot

Date: 2026-08-22

## Confirmed chain

The recovered SELECTION.ipynb records this sequence:

~~~
SC4K/COSMOS positional cross-match
  -> 3,330 sources after the i-band / IP selection
  -> remove 14 sources below the final magnitude cut
  -> 3,316 final LAEs
  -> one matched nLAE sample plus six independent perturbations
~~~

The saved artifacts support this chain exactly:

| Artifact | Rows | Evidence |
| --- | ---: | --- |
| Crossmatch.csv at the research root | 3,330 | Contains every final LAE ID. |
| SC4K_COSMOS2020.pkl | 3,316 | Final LAE set. |
| Difference | 14 | IDs present before, and removed by, the final selection. |
| sample.pkl, sample_2.pkl ... sample_6.pkl | 3,316 each | Seven nLAE draws used in robustness experiments. |

Every pair of the seven nLAE samples has zero ID overlap. This is strong
evidence that they are independent negative-class draws rather than duplicated
files.

## A second, earlier cross-match export

SC4K TABLES/Crossmatch.csv has 3,346 IDs. It contains all final LAE IDs but
has 30 additional IDs. It is preserved as an earlier or differently exported
stage. Its relationship to the 3,345 count printed by the notebook has not yet
been resolved, so it must not replace the 3,330-root Crossmatch.csv in any
reproduction.

## What is absent

The notebook expects:

- cosmos2020/COSMOS2020_CLASSIC_R1_v2.1_p3.fits
- cosmos2020/CROSSMATCH2020 (FITS)

Neither original raw input is present in the recovered snapshot. The
COSMOS_IP_REDSHIFT.pkl intermediate is present (193,656 rows, 754 columns),
but is already downstream of the first filtering stage.

## Reproduction boundary

The saved intermediates are sufficient to reconstruct and validate the
post-selection LAE/nLAE manifests. They are not sufficient to reproduce the
original catalogue cross-match from raw catalogues. A future raw-data rebuild
must be a separate versioned experiment, with original catalogue versions,
matching settings and selection code recorded explicitly.

## Repeatable audit

From the project directory:

~~~powershell
python scripts\audit_selection_artifacts.py
~~~

The script is read-only and reports counts, set containment and overlap.
