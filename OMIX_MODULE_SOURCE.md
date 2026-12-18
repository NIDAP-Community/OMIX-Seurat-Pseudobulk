# Canonical OMIX Module Source

## Canonical module

- **Module:** [OMIX Seurat Pseudobulk](https://github.com/NIDAP-Community/OMIX/tree/main/modules/OMIX-Seurat-Pseudobulk)
- **Canonical path:** `modules/OMIX-Seurat-Pseudobulk/`
- **Canonical module version:** `0.7.0`
- **Canonical interface version:** `2`
- **Canonical release tag:** **Pending** — no validated namespaced module tag is established.
- **Canonical source reference:** [`8bce112a5fe988564d10de73b3b471b4b9523445`](https://github.com/NIDAP-Community/OMIX/commit/8bce112a5fe988564d10de73b3b471b4b9523445)
- **Interface schema:** [schemas/interface.yml](https://github.com/NIDAP-Community/OMIX/blob/8bce112a5fe988564d10de73b3b471b4b9523445/modules/OMIX-Seurat-Pseudobulk/schemas/interface.yml)
- **Module contract:** [OMIX module contract](https://github.com/NIDAP-Community/OMIX/blob/main/docs/module-contract.md)

## Adapter release record

| Field | Recorded value |
| --- | --- |
| Adapter version | **Pending** — baseline tag not yet established. |
| Adapter release tag | **Pending** representative platform validation and explicit approval. |
| Platform release | **Pending** Code Ocean capsule creation, validation, and release approval. |
| Canonical runtime profile | `r-seurat-conversion` |
| Published OMIX runtime | `ghcr.io/nidap-community/omix-r-seurat-conversion:r4.4.3-v4`; immutable public identity `ghcr.io/nidap-community/omix-r-seurat-conversion@sha256:db759bef24f361f9da8788293252ab57d904646b92981e325db5cbcc8b65a98a` |
| Runtime source commit | [`4c9227596b577d7714c6f813cf81ce6b8e6a5504`](https://github.com/NIDAP-Community/OMIX/commit/4c9227596b577d7714c6f813cf81ce6b8e6a5504) |
| Runtime lockfile | `starter-environments/r-seurat-conversion/renv.lock` at runtime source commit `4c9227596b577d7714c6f813cf81ce6b8e6a5504`; SHA-256 `a0af1162d74d10fcf8cda9313e67b9db575d72adc04ed9b9d56f4909d0b08b29` |
| Runtime publication evidence | [GitHub Actions run 50156395360](https://github.com/NIDAP-Community/OMIX/actions/runs/50156395360) |
| Runtime verification evidence | [GitHub Actions run 50161959537](https://github.com/NIDAP-Community/OMIX/actions/runs/50161959537) |
| Exact downstream handoff | [GitHub Actions run 50161965230](https://github.com/NIDAP-Community/OMIX/actions/runs/50161965230) |
| Adapter-selected base image | `codeocean/omix-r-seurat-conversion:r4.4.3-v4` |
| Code Ocean environment identity | OMIX Seurat Conversion (4) deployed. The build log confirms the v4 tag. Internal registry digest **Pending** authenticated resolution. |
| Isolated runtime check | Private verification capsule `9489825`, build log `7568114`, passing run `7568251` on 2026-12-17 (Code Ocean local date). |
| Capsule run | **Pending** representative adapter validation of all three aggregation modes. |
| Syncweaver mapping | `.syncweaver-lock.json` **Pending** generation by Syncweaver; the initial interim Harbor export and hashes are recorded below. |

The source commit, canonical tag, adapter tag, public OCI digest, Code Ocean
environment identity, capsule run, and platform release are separate facts.

## Exported scientific files

| Canonical file | Adapter copy | SHA-256 | Purpose |
| --- | --- | --- | --- |
| `R/Seurat_Pseudobulk.R` | `code/functions/Seurat_Pseudobulk.R` | `93b8568a812d29c7eab2828694601e5696b6f919a7172432ccbf6ed25e027eed` | Canonical aggregation and single, pooled and collection bundles |

The complete canonical `R/` tree contains this one file at the recorded source
commit. The adapter copy is byte-identical; no formatting or behavioral edit
was applied. Version 0.7.0 retains interface 2 and adds an explicit pooled
single bundle alongside the existing label-specific modes.

## Syncweaver mapping

- **Canonical source directory:** `modules/OMIX-Seurat-Pseudobulk/R/`
- **Adapter destination:** `code/functions/`
- **Generated lockfile:** **Pending** Syncweaver generation. Do not hand-author
  `.syncweaver-lock.json`.
- **Interim content verification:** SHA-256 and exact-file-set checks are in
  `tests/test-source-parity.py`.
- **Host-side drift:** None in this initial export.

## Pooled-mode runtime

Code Ocean loaded `codeocean/omix-r-seurat-conversion:r4.4.3-v4` on
Linux x86_64 with R 4.4.3, Seurat 5.3.0 and OmixSeurat 0.5.0. The private
runtime check matched the lockfile SHA-256 and all 148 package versions.
For 24 synthetic cells in eight donor/group profiles, RNA sums and Harmony
and SCT bridge means matched direct calculations. One unannotated cell
contributed its exact RNA counts in pooled mode.

The build log reports the internal tag. The registry required authentication
to read the manifest, so its digest remains unconfirmed. The check exercised
the installed bridge only. The adapter still requires a separate platform run.

## Interface translation

All canonical user-settable fields retain their schema names and defaults.
`seurat_rds` and `cell_category_selection` are represented by Code Ocean file
selectors. The RDS can also be resolved from exactly one `.rds` below `/data`.
`output_dir` is intentionally hidden and fixed to `/results` by the platform
adapter. Comma-delimited App Panel values for `metadata_columns` and
`cell_filter_values` are translated to the canonical character-vector
arguments without changing their contents. The App Panel cannot express
conditional required fields. The adapter requires `cell_category_column`
outside `pooled`, `cell_category` only in `one`, and `cell_category_selection`
only in `selected`. All three fields must be blank for `pooled`.

The adapter delegates pooling and category selection to the canonical function.
In selected/all mode,
it retains the root collection catalog and manifest plus every nested ordinary
bundle so the downstream Limma collection route can validate and consume the
complete collection.

## Platform-validation status

The internal starter digest and representative adapter
capsule runs remain **Pending**. Historical v1- and v2-runtime runs do not
validate the pooled-mode candidate: raw run `1149091` and SCT run `1149544`
exercised the pre-v2 adapter, while Harmony run `1149333` failed and motivated
the bridge/runtime correction. No cross-environment equivalence claim is made.

## Canonical registration

The canonical module's `deployment_adapters` list and README register
`https://github.com/NIDAP-Community/OMIX-Seurat-Pseudobulk`. Code Ocean
configuration remains solely in this deployment repository.

The canonical contract fixes `feature_id_column` to `GeneName`, the only value
implemented by the bundle writer and supported by downstream DEG and Limma
handoffs. The App Panel presents that fixed allowed value without widening or
reimplementing the canonical interface.

## Synchronization procedure

1. Make scientific or reusable-interface changes in canonical OMIX.
2. Validate its function, schema, CLI, tests, README, changelog, and version.
3. Export the complete released canonical `R/` tree byte-for-byte into
   `code/functions/` through Syncweaver, or the documented interim Harbor
   process while automation remains unavailable.
4. Update the immutable source reference and per-file hashes in the same
   reviewable adapter pull request.
5. Have Beacon verify file parity, App Panel/schema translation, fixture
   behavior, and runtime provenance.
6. Validate the exact merged adapter commit in Code Ocean before recording a
   tag or platform release.

If a deployment run exposes a scientific issue, backport the correction to
canonical OMIX before updating this managed export.
