# GitHub archive audit

Date: 2026-08-22

## Purpose

The historical repository `Onirb/FLAEMING` is connected as the read-only
remote `origin` of the `flaeming-revisit` project. It is an archival source,
not the canonical copy of the research data and not a source to be merged into
the recovered local snapshot automatically.

## Remote snapshot

- repository: `Onirb/FLAEMING` (private)
- branch fetched: `origin/main`
- latest remote commit: `dbe25a2b641837bfa9e4671d154809de67105745`
- latest remote commit date: 2023-08-04
- tracked files: 65

The archive contains the documented selection, RGB generation, classification
and regression notebooks; selected tables, result plots and four regression
model artifacts. It does **not** contain the raw survey data or the historical
64x64 classification artifact `models/64x64 MASK_Hyperparams.h5` needed to
exactly reproduce the saved classification predictions.

## Path comparison with recovered local snapshot

At the original relative paths, 47 of the 65 GitHub-tracked files are present
in the recovered snapshot. Eighteen are absent at those exact paths. This is
not, by itself, evidence that all 18 were lost: several were relocated in the
snapshot.

### Regression model artifacts

| Artifact | Local location checked | Relationship to GitHub artifact |
| --- | --- | --- |
| `REG_32X32-EWlog.h5` | `models/` | Different bytes; local is larger. |
| `REG_32X32-LymanLum.h5` | `models/` | Different bytes; local is slightly larger. |
| `REG_32X32-MUTUAL.h5` | `models/` | Exact byte-for-byte match. |
| `REG_32X32-redshift.h5` | `models/` | Different bytes; local is smaller. |

The three non-identical models must be treated as distinct artifacts until a
scientific comparison establishes their provenance. They must not be silently
replaced by the GitHub versions.

## Working rule

1. Keep the recovered snapshot immutable.
2. Use `origin/main` to inspect historical code and artifacts.
3. Compare or copy a named artifact only through an explicit, reviewed action.
4. Treat absence from either location as an incomplete-transfer or
   version-history question, not evidence about the thesis result itself.
