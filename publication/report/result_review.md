Takeaway: All 7,191 cells passed QC; 14 clusters and eight author cell types support a descriptive two-patient reanalysis.

This completed analysis examined public primary lung adenocarcinoma specimens LUNG_T06 and LUNG_T08 from GSE131907. The independent biological units are two patients, not thousands of replicate cells. Native Workbench attempt 3 completed all four Snakemake steps with exit code 0 after resolving nested gzip and R data.frame input handling. The final dataset contains 7,191 cells and 29,634 genes, with 14 Leiden clusters and eight published broad labels. Both specimens are dominated by author-annotated T lymphocytes, at 43.8% and 55.9% of recovered cells. The results support a reproducible exploratory description, without population-level significance, independently validated annotation or malignant-cell identification.

## Scientific context

The selected specimens are distinct stage I LUAD patients with no normal controls. Samples were selected from the study listing before expression inspection. Counts are already author-filtered UMI counts, not raw FASTQ or empty droplets. Patient sex, other biology and technical effects are confounded in this small design.

## Lifecycle and provenance

Registry ID: 09aa2951-0e61-4699-83c1-a709be49ca8b.
Run: snakemake-luad-two-sample-20261130-20261130-053056-cc98d0b3.
Workflow version: version-d19bb6e880e636cab4ad3e017d2b3020.
Plan: ngs-plan-717752f0f18f8d7c.
Status: completed, exit code 0; 4/4 steps on 2026-11-30 at 14:32:58 Asia/Seoul.
Failed input-format attempts were preserved and reviewed separately. The same scientific settings and source files were retained during recovery.

## Observed findings

| Metric | LUNG_T06 | LUNG_T08 |
|---|---:|---:|
| Input and retained cells | 3,426 | 3,765 |
| Median detected genes | 1,194.5 | 1,082 |
| Median UMIs | 3,837.5 | 3,479 |
| Median mitochondrial percentage | 3.72 | 3.60 |
| Exploratory doublet flags retained | 1 | 35 |
| T lymphocytes | 1,499 (43.8%) | 2,106 (55.9%) |
| B lymphocytes | 521 (15.2%) | 1,014 (26.9%) |
| Myeloid cells | 588 (17.2%) | 270 (7.2%) |
| Fibroblasts | 485 (14.2%) | 206 (5.5%) |
| Epithelial cells | 145 (4.2%) | 42 (1.1%) |

Endothelial, mast and NK annotations comprise the other broad labels. No cells were removed by the repeated core-QC criteria. That is compatible with reuse of an already-filtered matrix and does not demonstrate absence of residual artifacts.

Canonical expression patterns broadly agree with reused labels: EPCAM and keratins in epithelial annotations; CD3D/CD3E/TRAC in T cells; MS4A1/CD79A in B cells; LYZ/LST1 in myeloid cells; COL1A1/COL1A2/DCN in fibroblasts; PECAM1/VWF in endothelium; and TPSAB1/KIT/CPA3 in mast cells. This is a qualitative consistency review, not external validation.

Cluster 4 has mixed T/NK author labels (69.4% dominant T label) and cytotoxic markers including FGFBP2, NKG7 and KLRD1. B-lineage clusters include immunoglobulin/JCHAIN-rich profiles. Broad source labels were retained without assigning new fine subtypes. ARI between clusters and broad labels is 0.529; the different annotation granularity and within-type partitions make this an agreement statistic, not accuracy. Sample-specific separation, especially within T cells, remains visible in the uncorrected UMAP.

## Verification and artifacts

Read-only inspection of server objects confirmed exact cell ID order, 29,634 genes, 2,000 HVGs and finite UMAP coordinates. The raw-count layer equals the audit object's counts exactly. All 16 pseudobulk columns were independently reconstructed as integer sums by sample and author type and matched exactly. Total UMIs are 40,704,194. There are 420 descriptive cluster-marker rows.

Six PDF/PNG figure pairs were visually reviewed for labels, legends and layout. QC, UMAP, composition, marker-dotplot and annotation-consistency figures support the descriptive interpretation above. The 35 transferred workflow artifacts matched server SHA-256 hashes. The PC package contains figures, tables, both AnnData objects, extracted two-sample input matrix, English reports and software/source provenance.

## Limitations

Two specimens cannot establish a disease, stage or treatment effect. UMAP separation can reflect patient biology, sex or technical variation. The 36 doublet flags were retained and are sensitive to the assumed 6% expected rate; a negative flag is not ground truth. Ambient RNA was not corrected because empty droplets were unavailable. Epithelial identity does not establish malignancy. Source download hashes are observed fingerprints without independent publisher SHA-256 verification. Host environment versions are recorded but do not constitute a portable lockfile.

## Publication use and next step

The manuscript is an English draft for author review, accompanied by figure legends, references and a data dictionary. Preserve the two-patient scope, cite the original study and code version, and review author details, institutional requirements and journal formatting before submission. Biological discovery claims require additional independently sampled patients and validation. No further workflow rerun is needed to use the completed exploratory outputs.
