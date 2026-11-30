# Manuscript preparation — execution pending

## Working title
A reproducible exploratory reanalysis of two public lung adenocarcinoma
single-cell transcriptomes

## Planned Methods
Two primary tumour specimens from GSE131907 are selected for an auditable
counts-to-report analysis: LUNG_T06 (GSM3827125, P0006) and LUNG_T08
(GSM3827126, P0008). Published raw UMI counts are matched to source cell
annotations by exact identifiers. The planned workflow rechecks core QC,
preserves raw counts, performs sample-aware highly variable gene selection,
PCA, UMAP and Leiden clustering, and compares unsupervised partitions with
published broad cell labels. Marker rankings and cell fractions are descriptive.
Sample-by-cell-type pseudobulk matrices preserve raw count sums.

## Results
Pending actual server execution and output review. The 3,426 and 3,765 cell
counts are verified source metadata, not newly generated analysis results.
No cluster number, marker finding or QC-retention result is presently reported.

## Intended figures
1. Per-sample QC distributions and complexity plots.
2. UMAP colored by sample, Leiden partition and published cell type.
3. Per-sample descriptive cellular composition.
4. Canonical marker expression by published cell type.
Supplementary panels: split-sample UMAP and cluster-label agreement.

## Limitations to retain in the final manuscript
Two patients cannot support population-level differential expression or
abundance inference. Both are tumour samples, with no normal control in this
analysis. The matrix is already author-filtered, and original empty droplets
are unavailable. Published annotations are reused, not independently validated.
Epithelial identity does not establish malignancy. Patient biology and technical
effects are inseparable. No diagnostic, therapeutic or causal conclusion is supported.

## Data and code availability
Original data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907

Code: https://github.com/robertpark1228/luad-two-sample-scrna

Derived results and exact version identifiers will be listed only after they
exist and have been verified.
