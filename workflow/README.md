# Lung adenocarcinoma two-sample workflow, version 1.0.0

Native Snakemake workflow for GSE131907 LUNG_T06 and LUNG_T08. The source is
downloaded from GEO; patient-level counts are extracted by exact cell ID. Analysis
starts with published, already cell-filtered raw UMI counts, not FASTQ files.

Runtime contract: Python 3.12, Snakemake 9.13.7, Scanpy 1.12.4, AnnData 0.13.4,
NumPy, SciPy, pandas, matplotlib, igraph, leidenalg, scikit-learn, scikit-image,
and R with Matrix. No package installation is performed by workflow rules.
The exact installed environment is exported with results.

Configuration accepts `python` and `rscript` executable paths. Run:

```sh
snakemake --snakefile /path/to/workflow/Snakefile --directory /path/to/results --cores 8 --configfile /path/to/config.json
```

Expected resources: 8 CPU threads, at least 64 GB available memory recommended
for loading the parent RDS, 10 GB disk. No GPU required. The complete source
matrix is downloaded because GEO supplies a cohort-level matrix; only the two
specified samples enter analysis. Downloads are hashed after retrieval.

Outputs: QC panels and cell flags, counts-preserving AnnData, PCA/UMAP and Leiden
clusters, author-label concordance, descriptive marker ranks, sample and
cell-type pseudobulk counts, figures (PDF/PNG), and English manuscript materials.

Scope: exploratory reanalysis of two distinct patients. No between-patient
hypothesis testing, differential abundance p-values, causal or clinical claims.
Source labels are preserved as author annotations, not claimed as new validation.
