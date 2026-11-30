# Figure legends

**Figure 1. Per-sample quality assessment of deposited cells.** Histograms show detected genes, total UMI counts and mitochondrial count percentage. Dashed lines indicate the published gene and mitochondrial criteria. Scatter plots relate UMIs to detected genes, colored by mitochondrial fraction. These are author-filtered deposited cells, not all sequenced droplets.

**Figure 2. Unsupervised UMAP overview.** The same embedding is colored by sample, Leiden cluster and published author cell type. Coordinates derive from 30 PCs of sample-aware highly variable genes. Sample-specific patterns may combine technical and biological effects. UMAP geometry does not constitute a statistical test.

**Figure 3. Descriptive cellular composition.** Stacked bars show published cell-type proportions among core-QC-passing cells in each specimen. Patients are independent biological units (n=2); no abundance significance test was performed.

**Figure 4. Canonical marker expression by published cell type.** Dot size indicates the fraction of cells expressing each gene. Color shows mean log-normalized expression scaled separately per gene. The panel assesses consistency with coarse published labels; it does not independently validate malignancy or fine subtypes.

**Supplementary Figure 1. Per-sample views of the shared UMAP.** Coordinates are from the joint uncorrected embedding, split by specimen, with published labels overlaid.

**Supplementary Figure 2. Cluster and author-label agreement.** Heatmap entries are within-cluster fractions assigned to each published broad cell type. Mixed clusters and fine partitions of a broad label are retained visibly.

**Supplementary tables.** sample_qc_summary: per-sample QC denominators; cell_type_counts/proportions: descriptive composition; descriptive_cluster_markers: ranked expression/detection contrasts without p-values; cluster_author_crosstab and cluster_label_consistency: annotation consistency; pseudobulk_counts.mtx with groups and genes: raw-count aggregates; cell_qc_all and analyzed_cell_metadata: cell-level provenance and QC/embedding metadata.
