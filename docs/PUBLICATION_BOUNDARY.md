# Public repository boundary

## Fact

The local workspace contains source code and reviewed reports alongside large,
machine-specific research artefacts. Before the first commit, the workspace
contained approximately 153 MB of Keras models, 111 MB of NumPy arrays and
63 MB of detailed CSV tables under `runs/`. Historical JSON metadata also
recorded absolute local paths.

Raw/source snapshots remain outside this repository and are configured through
the ignored `config/paths.local.json` file.

## Inference

Publishing every local run artefact would make the repository heavy, expose
machine-specific paths and blur the boundary between evidence summaries and
source-level data. The scientific conclusions can be reviewed from versioned
reports, figures, decision records and reproducible scripts without committing
trained weights or per-source tables.

## Decision

The public repository includes:

- source code, tests and environment specification;
- the thesis retrieval corpus and scientific decision log;
- reviewed Markdown run reports that do not expose local paths;
- compact figures;
- small public filter-response reference files.

The public repository excludes:

- virtual environments and editor state;
- local path configuration and logs;
- raw/source-snapshot data, FITS files and serialized tables;
- trained model weights and NumPy arrays;
- detailed run CSV/TSV tables;
- historical JSON metadata containing machine-specific paths;
- three historical Markdown reports that contain absolute source paths.

The original GitHub history predates this boundary and already contains a
small set of historical tables, serialized snapshots and model weights. They
are retained as legacy provenance when the revisit is merged onto that history;
this policy governs new additions and does not rewrite or silently erase the
historical record.

These exclusions do not delete local files. They only define what enters Git.
Future public results should store portable identifiers or paths relative to
the repository/configured `research_root` rather than absolute machine paths.

## Validation

Before publication:

1. run the test suite;
2. scan candidate files for credentials and absolute local paths;
3. reject files larger than the documented public limit;
4. verify that Git does not stage ignored data/model artefacts;
5. reproduce at least the lightweight, data-independent checks from a clean
   export.
