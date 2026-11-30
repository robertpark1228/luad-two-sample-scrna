# Data and method references

The original dataset must be cited whenever these derived analyses are reused.
This project analyzes two specimens only; findings from the full source study
are not findings of this reanalysis.

1. Kim N, Kim HK, Lee K, et al. Single-cell RNA sequencing demonstrates the molecular and cellular reprogramming of metastatic lung adenocarcinoma. *Nature Communications*. 2020;11:2285. https://doi.org/10.1038/s41467-020-16164-1
2. NCBI Gene Expression Omnibus. GSE131907: Single cell RNA sequencing of lung adenocarcinoma. https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907 . Selected records: GSM3827125 and GSM3827126. Accessed 2026-11-30.
3. Wolf FA, Angerer P, Theis FJ. SCANPY: large-scale single-cell gene expression data analysis. *Genome Biology*. 2018;19:15. https://doi.org/10.1186/s13059-017-1382-0
4. Wolock SL, Lopez R, Klein AM. Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. *Cell Systems*. 2019;8:281–291.e9. https://doi.org/10.1016/j.cels.2018.11.005
5. McInnes L, Healy J, Saul N, Großberger L. UMAP: Uniform Manifold Approximation and Projection. *Journal of Open Source Software*. 2018;3(29):861. https://doi.org/10.21105/joss.00861
6. Traag VA, Waltman L, van Eck NJ. From Louvain to Leiden: guaranteeing well-connected communities. *Scientific Reports*. 2019;9:5233. https://doi.org/10.1038/s41598-019-41695-z

## Attribution and scope

The source UMI matrix and author annotations are from Kim et al. The workflow
generates new QC summaries, embeddings, descriptive rankings and plots. Author
cell-type labels are retained with explicit attribution. Published cohort-level
conclusions are not replicated by selecting two samples.

The software license in this repository applies to newly authored code and
documentation; it does not relicense the deposited source data or third-party
packages. Refer to the source records and package licenses for their terms.
