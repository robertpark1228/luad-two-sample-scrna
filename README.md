# Two-sample lung adenocarcinoma single-cell reanalysis

**Status: workflow prepared; analysis not yet executed.** NGS Analysis Workbench
0.2.18 on Windows currently converts Linux SSH paths to Windows paths during
readiness checks. No expression results, figures, or biological conclusions are
claimed in this initial repository version.

This project implements a descriptive reanalysis of two public primary lung
adenocarcinoma specimens from [GSE131907](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907).

| Sample | GEO sample | Public patient ID | Deposited cells |
|---|---|---|---:|
| LUNG_T06 | GSM3827125 | P0006 | 3,426 |
| LUNG_T08 | GSM3827126 | P0008 | 3,765 |

These counts were verified against the deposited cell annotation and feature
summary. They are input metadata, not results produced by this workflow.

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
command is documented for reproducibility but has not been used to bypass the
blocked Workbench execution in this project.

## Expected outputs (not yet generated)

`objects/`: raw count audit and analyzed AnnData.
`tables/`: cell QC, composition, markers, cluster-label concordance and pseudobulk.
`figures/`: QC, UMAP, composition, canonical markers and supplemental panels.
`report/`: result summary, English Methods/Results draft and figure legends.
`provenance/`: versions, original source identifiers and file checksums.

Large public matrices are downloaded from GEO rather than committed to Git.
No private research files, server credentials or personal server addresses belong
in this public repository. Source data remain subject to their original terms.

## Limitations

Deposited cells have already passed the original authors' filtering. Empty-droplet
and FASTQ QC cannot be reconstructed. Published cell labels are reused and reviewed,
not independently validated. Doublet scores are exploratory flags; ambient RNA is
not corrected. Patient biology and technical effects are confounded. Results are
exploratory and require a larger independent cohort before discovery claims.
