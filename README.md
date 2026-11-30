# Two-sample lung adenocarcinoma single-cell reanalysis

**Status: completed and reviewed on 2026-11-30.** NGS Analysis Workbench
executed this native Snakemake workflow on an SSH server. The final recovery
attempt completed with exit code 0 after two source-format fixes.

All 7,191 selected cells passed the core-QC recheck. The analysis includes
29,634 genes, 14 Leiden clusters and eight published broad cell types.
T-cell fractions were 43.8% and 55.9% in LUNG_T06 and LUNG_T08, respectively.
These are descriptive observations from two patients.

See the [reviewed manuscript](publication/report/manuscript_reviewed.md),
[result review](publication/report/result_review.md),
[figures](publication/figures), and [tables](publication/tables).

This project implements a descriptive reanalysis of two public primary lung
adenocarcinoma specimens from [GSE131907](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907).

| Sample | GEO sample | Public patient ID | Deposited cells |
|---|---|---|---:|
| LUNG_T06 | GSM3827125 | P0006 | 3,426 |
| LUNG_T08 | GSM3827126 | P0008 | 3,765 |

These counts were verified against deposited annotations and the feature
summary, then confirmed by exact-ID extraction from the source count matrix.

## Pipeline

1. Download public UMI matrix, author cell annotations, and study feature summary.
2. Extract the two samples using exact cell identifiers; validate integer counts.
3. Recheck published core QC criteria and preserve all cells with QC flags.
4. Normalize, select sample-aware HVGs, compute PCA/UMAP and Leiden clusters.
5. Review published labels with canonical markers and cluster-label consistency.
6. Export descriptive markers, sample composition, raw-count pseudobulk and AnnData.
7. Generate PDF/PNG figures and an English manuscript draft from actual results.

The pipeline does not perform patient-group differential testing. Two specimens
do not provide biological replication for a disease or treatment contrast.

## Run

See [workflow runtime and commands](workflow/README.md),
[analysis plan](docs/analysis_plan.md), and [execution status](docs/execution_status.md).
Copy `config.example.json` and adjust executable paths to an existing environment.
The requested execution route is NGS Analysis Workbench: register the SSH target,
save this native Snakemake workflow, inspect runtime, check readiness, create an
immutable plan, then invoke its native execution approval. A direct Snakemake
command is documented for reproducibility. All three attempts were launched
through native Workbench plans and execution approval.

## Outputs

`objects/`: raw count audit and analyzed AnnData.
`tables/`: cell QC, composition, markers, cluster-label concordance and pseudobulk.
`figures/`: QC, UMAP, composition, canonical markers and supplemental panels.
`report/`: result summary, English Methods/Results draft and figure legends.
`provenance/`: versions, original source identifiers and file checksums.

Large public matrices are downloaded from GEO rather than committed to Git.
The public publication folder contains figures, derived tables, provenance and
English manuscript materials. Large cell-level matrices and AnnData objects
are retained in the local result package and can be regenerated with the pipeline.
All 16 pseudobulk groups were verified against raw counts; 40,704,194 UMIs were
conserved exactly. See the [data dictionary](docs/data_dictionary.md) and
[references](docs/references.md) for output semantics and attribution.
No private research files, server credentials or personal server addresses belong
in this public repository. Source data remain subject to their original terms.

## Limitations

Deposited cells have already passed the original authors' filtering. Empty-droplet
and FASTQ QC cannot be reconstructed. Published cell labels are reused and reviewed,
not independently validated. Doublet scores are exploratory flags; ambient RNA is
not corrected. Patient biology and technical effects are confounded. Results are
exploratory and require a larger independent cohort before discovery claims.
