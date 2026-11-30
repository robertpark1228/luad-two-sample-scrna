# Derived data dictionary

This dictionary describes the workflow's output schema. A file is an actual
result only when it is present in a completed, reviewed run. Source annotation
fields retain the original authors' meaning and should not be interpreted as
independently validated labels.

## Analysis objects

| Object | Cells | Expression representation |
|---|---|---|
| `raw_counts_with_qc.h5ad` | All selected deposited cells | `X`: unnormalized UMI counts; QC and doublet flags in `obs` |
| `analyzed.h5ad` | Cells passing the specified core criteria | `X`: natural log of 1 plus counts normalized to 10,000 per cell; `layers['counts']`: unnormalized UMIs |

Both objects contain the input gene identifiers without a custom renaming step.
In the analyzed object, `var['highly_variable']` identifies genes selected for
PCA. All genes remain available for marker plots and descriptive rankings.
`obsm['X_pca']` and `obsm['X_umap']` hold the calculated embeddings;
`obsp` contains graph matrices. `obs['leiden']` is an unsupervised cluster
identifier whose numeric value does not imply an order or a biological type.

## Cell metadata

| Field | Meaning |
|---|---|
| Row identifier | Exact public cell identifier, including sample suffix |
| `sample` | LUNG_T06 or LUNG_T08 |
| `donor` | Public study patient identifier P0006 or P0008 |
| `author_cell_type` | Published broad annotation copied from source `Cell_type` |
| `n_genes_by_counts` | Number of genes with a positive UMI count in the cell |
| `total_counts` | Sum of UMI counts across input genes |
| `pct_counts_mt` | Percentage of counts assigned to gene names starting with MT- |
| `passes_core_qc` | Inclusive bounds: 200–10,000 genes, 100–150,000 UMIs, mitochondrial fraction at most 20% |
| `robust_qc_review` | More than three median absolute deviations in any reviewed metric within sample; not an exclusion |
| `doublet_score` | Scrublet score where scoring succeeded; missing values mean unavailable |
| `predicted_doublet` | Exploratory Scrublet flag; consult run summary before interpreting false values as scored singlets |
| `UMAP1`, `UMAP2` | Embedding coordinates; not interpretable as expression or physical distance |

`cell_qc_all.csv.gz` includes deposited cells before this workflow's QC filter.
`analyzed_cell_metadata.csv.gz` includes retained cells and embeddings. Input
cells were already filtered by the original study; neither file represents all
sequenced droplets. Mitochondrial, ribosomal and hemoglobin flags are based on
gene-name patterns, not a separate annotation database.

## Composition and annotation agreement

`cell_type_counts.csv` contains retained-cell counts per sample and published
cell type. `cell_type_proportions.csv` divides each row by that sample's total
retained cells. These are fractions of recovered, selected cells, not estimates
of absolute tissue abundance.

`cluster_author_crosstab.csv` crosses Leiden cluster with published broad type.
`cluster_label_consistency.csv` reports the largest label fraction in each
cluster, called `purity`, along with the corresponding label and cell count.
This fraction is agreement with a reused annotation, not classification
accuracy against independent ground truth. ARI in the JSON summary is also
partition agreement rather than an accuracy estimate.

## Descriptive markers

`descriptive_cluster_markers.csv` contains up to 30 candidates per cluster.
The table uses the following fields:

| Field | Meaning |
|---|---|
| `cluster`, `rank`, `gene` | Cluster identifier, descending-ratio rank, input gene name |
| `mean_normalized_in`, `mean_normalized_out` | Arithmetic mean counts normalized to 10,000, before the log transform |
| `log2_mean_ratio` | log2 of the ratio of those means after adding 0.1 to each |
| `fraction_in`, `fraction_out` | Fraction of cells with positive expression within and outside the cluster |
| `n_in`, `n_out` | Number of cells in the two partitions |

Candidates require `fraction_in >= 0.25`, a detection-fraction excess of at
least 0.10 and a positive mean ratio. There are no p-values, adjusted p-values,
or patient-level differential-expression claims in this table.

## Pseudobulk

`pseudobulk_counts.mtx` is a genes-by-groups integer Matrix Market matrix.
Rows follow `pseudobulk_genes.csv`; columns follow `pseudobulk_groups.csv`.
The latter identifies sample, published cell type and number of contributing
cells. Aggregation uses retained-cell raw counts and preserves their total.
Two patients still provide only two independent biological units; aggregation
does not create additional patient replication.

## Provenance and missing information

The source manifest records observed download sizes and SHA-256 hashes. These
are post-download fingerprints, not comparisons to publisher-supplied SHA-256
values. Software versions and environment listings document the observed run
environment; they do not by themselves guarantee identical results on a new
platform. See execution status and the final review for incomplete steps,
warnings, any unavailable doublet scores and the actual outputs validated.
