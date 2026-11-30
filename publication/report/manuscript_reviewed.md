# A reproducible exploratory reanalysis of two public lung adenocarcinoma single-cell transcriptomes

## Abstract — working draft
We implemented a reproducible counts-to-report workflow to characterize two primary lung adenocarcinoma specimens from the public GSE131907 dataset. The analysis included 7,191 deposited cells from two patients, of which 7,191 passed rechecked core quality criteria. Unsupervised analysis yielded 14 Leiden clusters, while published annotations represented 8 broad cell types. The workflow produces auditable cell metadata, raw-count pseudobulk matrices, descriptive marker tables, and publication figures. These results constitute a technical and descriptive reanalysis; two patients do not support population-level differential expression or clinical inference.

## Methods
### Public data and sample selection
GSE131907 UMI counts, cell annotations, and the feature summary were obtained from NCBI GEO. The first two primary tumour entries in the study listing, LUNG_T06 (GSM3827125; P0006) and LUNG_T08 (GSM3827126; P0008), were selected by availability rather than expression results. They are distinct, unpaired patients, both with stage I lung adenocarcinoma (feature-summary substages IA and IB). No normal control was analyzed. The source used Cell Ranger 2.1.0 and GRCh38; this study reanalyzed deposited counts, not raw reads. The exact original reference bundle and chemistry version were not independently verified.

### Quality assessment
Only the two selected samples entered the analysis. Count matrices were validated as nonnegative integers and aligned to metadata by exact cell identifiers. The public matrix is already author-filtered; original cell calling and rejected barcodes cannot be reconstructed. We rechecked the published core bounds: 200–10,000 detected genes, 100–150,000 UMIs, and mitochondrial count fraction <=20%. Gene/UMI distributions, mitochondrial fractions and count-complexity relationships were visualized separately for each sample. Three-MAD deviations were retained as review flags without further exclusion. Raw counts and all cell flags were retained in an audit AnnData object. Scrublet was attempted independently for each sample with an assumed expected doublet rate of 6% and random seed 42; scores and flags are exploratory and were not used for exclusion. Its realized status is recorded in analysis_summary.json. No ambient RNA correction was performed because empty droplets were unavailable.

### Unsupervised analysis and annotation review
Counts were normalized to 10,000 per cell and natural-log transformed. We selected 2,000 highly variable genes using Scanpy's Seurat-flavor dispersion procedure with sample-aware ranking, followed by 30 principal components, a 15-neighbor graph, UMAP, and Leiden clustering (resolution 0.5; igraph implementation; two iterations; seed 42). No batch correction was applied because patient effects and technical variation cannot be separated reliably here. Published cell-type labels were overlaid after clustering and evaluated against canonical marker expression and a cluster-label contingency table. These labels remain author annotations, not independently validated diagnoses; epithelial identity alone was not treated as proof of malignancy.

### Descriptive outputs and statistical scope
Cell-type fractions use analyzed cells within each sample as denominators. Marker candidates were ranked by log2 ratios of arithmetic mean normalized expression (pseudocount 0.1), requiring >=25% detection within a cluster and >=10 percentage-point excess over remaining cells. Up to 30 candidates per cluster were retained. This is descriptive ranking, without p-values or multiple-testing claims. Raw counts were aggregated by sample and author cell type; conservation of total counts was checked. Patients, not cells, are biological replicates. No between-patient differential expression, differential abundance, survival or treatment-response test was performed. Sample selection, preprocessing and annotation uncertainty limit generalization.

### Reproducibility
Snakemake orchestrated download, exact-ID extraction, analysis and reporting on an SSH-connected server through NGS Analysis Workbench. Source download hashes, software versions, seed, configuration, run identity and output checksums are retained. PDF figures and CSV/Matrix Market tables accompany counts-preserving AnnData objects. Software versions are reported in provenance/software_versions.json; the full environment is captured in provenance/pip_freeze.txt.

## Results
The input comprised 7,191 cells and 29,634 genes. The core-QC recheck retained 7,191 cells.

- LUNG_T06 (P0006): 3,426/3,426 cells retained; median 1,194 genes, 3,838 UMIs, and 3.72% mitochondrial counts.
- LUNG_T08 (P0008): 3,765/3,765 cells retained; median 1,082 genes, 3,479 UMIs, and 3.60% mitochondrial counts.

Unsupervised clustering identified 14 clusters. Published annotations covered 8 broad cell types. The adjusted Rand index between Leiden partitions and published broad labels was 0.529; this describes partition agreement and is not an accuracy estimate. In LUNG_T06, the most represented published compartment was T lymphocytes (43.8% of analyzed cells). In LUNG_T08, the most represented published compartment was T lymphocytes (55.9% of analyzed cells). Differences between the two specimens are descriptive and may reflect sampling, biology, dissociation or technical effects.

## Discussion and limitations
This workflow provides an auditable demonstration of public lung cancer single-cell reanalysis. It does not establish a novel biomarker, treatment mechanism, diagnostic classifier or population effect. The two-patient design lacks replication for any group contrast, and covariates cannot be disentangled. Deposited counts omit the original discarded cells and empty droplets. Doublet predictions are assumptions-dependent and retained cells may include multiplets. Published annotations were reused and checked for marker consistency rather than independently validated; malignant-cell status and copy-number alterations were not inferred. UMAP distances and apparent separation do not themselves establish biological significance. Expanded patient cohorts, a prespecified contrast and independent validation are required for biological discovery claims.

## Data and code availability
Original data are available from NCBI GEO under GSE131907: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907 . The public software repository, deposited derived artifacts and exact commit identifier should be cited from the accompanying release record. Original data retain their original terms. No newly collected human samples or private project data were used.

## Author review required before journal submission
Confirm author list, affiliations, funding, competing interests, institutional requirements for secondary public-data analysis, target-journal formatting, and bibliographic metadata. This is an evidence-linked draft, not a submitted or peer-reviewed article.

## Post-run review
All 16 pseudobulk groups were independently checked against integer sums of cell-level counts; the total of 40,704,194 UMIs was conserved. All 7,191 cell identifiers and their order matched the extracted input. The 14 clusters produced 420 descriptive marker entries. T-cell fractions were 43.8% and 55.9%, B-cell fractions were 15.2% and 26.9%, and epithelial fractions were 4.2% and 1.1% in LUNG_T06 and LUNG_T08, respectively. These fractions describe recovered cells from two patients only. The uncorrected embedding shows substantial sample-specific structure within some broad lineages; no disease or stage effect can be separated from patient, sex or technical differences. Cluster 4 contained mixed published T/NK labels, so it was not assigned a new validated subtype. Scrublet successfully scored both specimens, flagging 1 and 35 cells; those cells were retained.

The executed code and curated results are publicly available at https://github.com/robertpark1228/luad-two-sample-scrna . The exact Workbench run and immutable workflow checksum are documented in docs/execution_status.md. The source archive required two gzip decompression layers and conversion of the selected R data.frame into a sparse count matrix. Source provenance retains the original download manifest; recovery-manifest timestamps refer to cached-file verification and copying.

## References
1. Kim N, Kim HK, Lee K, et al. Single-cell RNA sequencing demonstrates the molecular and cellular reprogramming of metastatic lung adenocarcinoma. *Nature Communications*. 2020;11:2285. https://doi.org/10.1038/s41467-020-16164-1
2. NCBI Gene Expression Omnibus. GSE131907: Single cell RNA sequencing of lung adenocarcinoma. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907 . Selected records: GSM3827125 and GSM3827126. Accessed 2026-11-30.
3. Wolf FA, Angerer P, Theis FJ. SCANPY: large-scale single-cell gene expression data analysis. *Genome Biology*. 2018;19:15. https://doi.org/10.1186/s13059-017-1382-0
4. Wolock SL, Lopez R, Klein AM. Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. *Cell Systems*. 2019;8:281–291.e9. https://doi.org/10.1016/j.cels.2018.11.005
5. McInnes L, Healy J, Saul N, Großberger L. UMAP: Uniform Manifold Approximation and Projection. *Journal of Open Source Software*. 2018;3(29):861. https://doi.org/10.21105/joss.00861
6. Traag VA, Waltman L, van Eck NJ. From Louvain to Leiden: guaranteeing well-connected communities. *Scientific Reports*. 2019;9:5233. https://doi.org/10.1038/s41598-019-41695-z