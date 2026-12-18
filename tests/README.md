# Adapter validation

Run local contract checks from the repository root:

```bash
bash tests/run-tests.sh
```

These checks cover R syntax, unambiguous RDS discovery, comma-separated
parameter translation, all three canonical output-bundle routes, App Panel
bindings, selected/all cell-category collection controls, v4 runtime selection,
the Code Ocean Dockerfile checksum,
adapter-summary provenance constants, and managed-source hashes.

They do **not** restore a representative Seurat object or validate Code Ocean.
Before release, the exact merged commit must run all three aggregation modes
in Code Ocean, including supported legacy `SCTAssay` restoration, and the raw
and continuous bundles must be consumed by their documented downstream tools.

## Pooled integration

The pooled integration job uses the published v4 digest and the fixture
generator from the same canonical revision as the managed export. It exercises
the adapter entry point on Linux. Code Ocean validation remains separate.

For local testing use full Seurat and OmixSeurat >= 0.5.0. Generate a
temporary synthetic RDS from the matching OMIX checkout and exercise the
actual adapter entry point from the adapter root.

```bash
work=$(mktemp -d)
Rscript "$OMIX_ROOT/modules/OMIX-Seurat-Pseudobulk/tests/fixtures/generate_synthetic_seurat_fixture.R" "$work/fixture.rds"
Rscript tests/test-pooled-adapter.R "$work/fixture.rds"
```

This tests the default one-category path, conflicting saved fields, all three
pooled aggregation methods and the root-level handoff. A temporary copy has
one missing category in D1, group A. With a minimum of two cells, the
Monocytes profile retains two cells and the pooled profile retains three.
The test checks the exact per-gene contribution of the unannotated cell and
confirms the other seven count profiles are unchanged. Run this separately
from the dependency-light contract suite.
