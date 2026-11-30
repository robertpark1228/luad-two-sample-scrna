# Analysis plan — 30 November 2026

Question: Which major cellular compartments and expression patterns are represented
in two public primary lung adenocarcinoma samples, and how reproducibly can their
published annotations be described with a transparent counts-to-report workflow?

Selected source: GSE131907; GSM3827125 (LUNG_T06, patient P0006, 3,426 cells)
and GSM3827126 (LUNG_T08, patient P0008, 3,765 cells). Selection is based on
availability of the first two primary tumour samples listed in the study, not
on observed expression results. Both are tumour tissue; neither is a control.
The feature summary reports stage IA and IB, respectively. GEO reports stage I.

The experimental unit is the patient (n=2). Samples are unpaired and neither
treatment contrasts nor population-level differential expression is identifiable.
Sex, smoking, stage and genotype differ or are incompletely known and cannot be
adjusted with this design. These differences will not be assigned causal effects.

Observed input: published UMI counts and author cell annotations. The source used
Cell Ranger 2.1.0 and GRCh38. Exact reference bundle and 10x chemistry version are
not established from sample records. We will not re-align reads or claim FASTQ QC.
The deposited cells have already been filtered by the original authors.

Methods: validate integer, nonnegative counts and exact barcode matching; inspect
per-sample gene, UMI, mitochondrial and nuisance metrics; recheck original published
core QC limits (200–10,000 genes, 100–150,000 UMIs, <=20% mitochondrial fraction).
Retain all cells with flags in an audit object; analyze core-QC-passing cells.
Use sample-wise robust MAD flags for review only, not additional hard exclusions.
Assess potential doublets per sample with Scrublet, retaining scores and calls
without automatic deletion. Ambient RNA is not estimable reliably from the supplied
filtered matrix; no correction will be claimed.

Normalize to 10,000 counts per cell, natural log1p, select 2,000 batch-aware HVGs,
PCA (30 components), k=15 neighbors, UMAP and Leiden (resolution 0.5, seed 42).
No batch correction: patient biology and technical effects are confounded. Source
labels will be overlaid after unsupervised clustering; marker panels and cluster
purity will document consistency. Annotation disagreements remain visible.
Markers are descriptive expression/detection contrasts without inferential p-values.
Pseudobulk raw counts will be exported by sample and source cell type, without DE tests.

Evidence gates: two expected sample counts; unique cell and feature identifiers;
integer nonnegative input; no positional metadata alignment; finite embeddings;
all cells represented in audit metadata; sample proportions sum to one; count sums
preserved in pseudobulk; reproducibility metadata and file checksums retained.

Deliverables: server execution through NGS Analysis Workbench, PC results copy,
public GitHub code/figures/tables and English Methods, Results, legends, data/code
availability and limitations. Large source data remain linked to GEO; no private
project data or credentials enter the repository. Original third-party data retain
their source terms; a software license does not relicense the underlying data.
