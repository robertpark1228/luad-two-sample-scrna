"""Descriptive, provenance-preserving two-patient scRNA-seq analysis."""
import argparse
import importlib.metadata as im
import json
import platform
import subprocess
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import sparse, io
import scanpy as sc
import anndata as ad
from sklearn.metrics import adjusted_rand_score

SEED = 42
MARKERS = {'Epithelial':['EPCAM','KRT8','KRT18','KRT19'],
 'T cells':['CD3D','CD3E','TRAC'], 'NK cells':['NKG7','GNLY','KLRD1'],
 'B cells':['MS4A1','CD79A','CD74'], 'Plasma cells':['MZB1','JCHAIN','SDC1'],
 'Myeloid':['LYZ','LST1','FCER1G','CD68'], 'Endothelial':['PECAM1','VWF','KDR'],
 'Fibroblasts':['COL1A1','COL1A2','DCN'], 'Mast':['TPSAB1','KIT','CPA3']}

def savefig(fig, out, name):
    fig.savefig(out/'figures'/f'{name}.pdf', bbox_inches='tight')
    fig.savefig(out/'figures'/f'{name}.png', dpi=220, bbox_inches='tight')
    plt.close(fig)

def plain(values): return np.asarray(values).ravel()

def main():
    p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output',required=True)
    args=p.parse_args(); inp=Path(args.input); out=Path(args.output)
    for d in ['figures','tables','objects','report','provenance']: (out/d).mkdir(parents=True,exist_ok=True)
    np.random.seed(SEED); sc.settings.n_jobs=8
    plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
    obs=pd.read_csv(inp/'cells.tsv',sep='\t',index_col=0)
    genes=pd.read_csv(inp/'genes.tsv',sep='\t')['gene'].astype(str)
    x=io.mmread(inp/'matrix.mtx').T.tocsr().astype(np.float32)
    assert x.shape==(len(obs),len(genes)) and obs.index.is_unique and genes.is_unique
    assert np.isfinite(x.data).all() and (x.data>=0).all() and np.equal(x.data,np.floor(x.data)).all()
    a=ad.AnnData(x, obs=obs, var=pd.DataFrame(index=genes.to_numpy()))
    a.obs['sample']=a.obs['Sample'].astype(str)
    a.obs['donor']=a.obs['sample'].map({'LUNG_T06':'P0006','LUNG_T08':'P0008'})
    a.obs['author_cell_type']=a.obs['Cell_type'].fillna('Unknown').astype(str)
    a.var['mt']=a.var_names.str.startswith('MT-')
    a.var['ribo']=a.var_names.str.match(r'^RP[SL]')
    a.var['hb']=a.var_names.str.match(r'^HB[ABDEGQZ]')
    sc.pp.calculate_qc_metrics(a,qc_vars=['mt','ribo','hb'],percent_top=None,log1p=False,inplace=True)
    a.obs['passes_core_qc']=(a.obs.n_genes_by_counts.between(200,10000)&a.obs.total_counts.between(100,150000)&(a.obs.pct_counts_mt<=20))
    a.obs['robust_qc_review']=False
    for s in sorted(a.obs['sample'].unique()):
        mask=a.obs['sample']==s
        for metric in ['n_genes_by_counts','total_counts','pct_counts_mt']:
            vals=a.obs.loc[mask,metric].to_numpy(); vals=np.log1p(vals) if metric!='pct_counts_mt' else vals
            med=np.median(vals); mad=np.median(abs(vals-med))
            if mad>0: a.obs.loc[mask,'robust_qc_review'] |= (abs(vals-med)>3*mad)
    fig,axes=plt.subplots(2,4,figsize=(16,7))
    for i,s in enumerate(sorted(a.obs['sample'].unique())):
        q=a.obs[a.obs['sample']==s]
        for j,key in enumerate(['n_genes_by_counts','total_counts','pct_counts_mt']):
            axes[i,j].hist(q[key],bins=45,color=['#2563a6','#d97636'][i],alpha=.85)
            axes[i,j].set(xlabel=key,ylabel='Cells',title=f'{s} (n={len(q):,})')
        axes[i,0].axvline(200,color='black',ls='--'); axes[i,0].axvline(10000,color='black',ls='--')
        axes[i,1].set_xscale('log')
        axes[i,2].axvline(20,color='black',ls='--')
        axes[i,3].scatter(q.total_counts,q.n_genes_by_counts,c=q.pct_counts_mt,s=3,cmap='viridis',rasterized=True)
        axes[i,3].set(xscale='log',yscale='log',xlabel='UMIs',ylabel='Detected genes',title='Color: mitochondrial %')
    fig.tight_layout(); savefig(fig,out,'Figure1_QC')
    a.obs['doublet_score']=np.nan; a.obs['predicted_doublet']=False
    doublet_status={}
    for s in sorted(a.obs['sample'].unique()):
        b=a[(a.obs['sample']==s)&a.obs.passes_core_qc].copy()
        try:
            sc.pp.scrublet(b,expected_doublet_rate=.06,random_state=SEED,verbose=False)
            a.obs.loc[b.obs_names,'doublet_score']=b.obs.doublet_score.to_numpy()
            a.obs.loc[b.obs_names,'predicted_doublet']=b.obs.predicted_doublet.to_numpy()
            doublet_status[s]={'status':'scored; flags retained, not excluded','n_flagged':int(b.obs.predicted_doublet.sum()),'expected_rate_assumption':.06}
        except Exception as e:
            doublet_status[s]={'status':'unavailable','reason':str(e)}
        del b
    a.obs.to_csv(out/'tables/cell_qc_all.csv.gz')
    a.write_h5ad(out/'objects/raw_counts_with_qc.h5ad',compression='gzip')
    raw_n=int(a.n_obs); raw_g=int(a.n_vars)
    a=a[a.obs.passes_core_qc].copy()
    assert a.n_obs>100 and a.obs['sample'].nunique()==2
    a.layers['counts']=a.X.copy()
    # Raw pseudobulk preserves every input gene; no inferential comparisons are run.
    pb=[]; groups=[]
    for (s,t),idx in a.obs.groupby(['sample','author_cell_type'],observed=True).indices.items():
        pb.append(sparse.csr_matrix(a.layers['counts'][idx].sum(axis=0)))
        groups.append({'sample':s,'author_cell_type':t,'n_cells':len(idx)})
    bulk=sparse.vstack(pb).T.tocsc()
    assert np.isclose(float(bulk.sum()),float(a.layers['counts'].sum()))
    io.mmwrite(out/'tables/pseudobulk_counts.mtx',bulk.astype(np.int64))
    pd.DataFrame(groups).to_csv(out/'tables/pseudobulk_groups.csv',index=False)
    pd.Series(a.var_names,name='gene').to_csv(out/'tables/pseudobulk_genes.csv',index=False)
    sc.pp.normalize_total(a,target_sum=1e4); sc.pp.log1p(a)
    sc.pp.highly_variable_genes(a,n_top_genes=2000,batch_key='sample',flavor='seurat')
    a.var.to_csv(out/'tables/gene_metadata.csv.gz')
    sc.pp.pca(a,n_comps=30,mask_var='highly_variable',random_state=SEED)
    sc.pp.neighbors(a,n_neighbors=15,n_pcs=30,random_state=SEED)
    sc.tl.umap(a,random_state=SEED)
    sc.tl.leiden(a,resolution=.5,random_state=SEED,flavor='igraph',n_iterations=2,key_added='leiden')
    assert np.isfinite(a.obsm['X_umap']).all()
    fig,axes=plt.subplots(1,3,figsize=(20,5))
    for ax,key,title in zip(axes,['sample','leiden','author_cell_type'],['Sample','Unsupervised Leiden clusters','Published author annotation']):
        sc.pl.umap(a,color=key,ax=ax,show=False,title=title,frameon=False,size=8)
    fig.tight_layout(); savefig(fig,out,'Figure2_UMAP')
    fig,axes=plt.subplots(1,2,figsize=(15,5))
    for ax,s in zip(axes,sorted(a.obs['sample'].unique())):
        sc.pl.umap(a[a.obs['sample']==s],color='author_cell_type',ax=ax,show=False,title=s,frameon=False,size=10)
    fig.tight_layout(); savefig(fig,out,'SupplementaryFigure1_UMAP_by_sample')
    comp=pd.crosstab(a.obs['sample'],a.obs['author_cell_type'])
    prop=comp.div(comp.sum(axis=1),axis=0)
    assert np.allclose(prop.sum(axis=1),1)
    comp.to_csv(out/'tables/cell_type_counts.csv'); prop.to_csv(out/'tables/cell_type_proportions.csv')
    fig,ax=plt.subplots(figsize=(10,5)); prop.plot.bar(stacked=True,ax=ax,colormap='tab20',width=.65)
    ax.set(ylabel='Fraction of analyzed cells',xlabel='',ylim=(0,1)); ax.tick_params(axis='x',rotation=0)
    ax.legend(title='Author annotation',bbox_to_anchor=(1.02,1),loc='upper left',frameon=False)
    savefig(fig,out,'Figure3_Composition')
    ct=pd.crosstab(a.obs['leiden'],a.obs['author_cell_type']); ct.to_csv(out/'tables/cluster_author_crosstab.csv')
    purity=pd.DataFrame({'dominant_author_label':ct.idxmax(axis=1),'purity':ct.max(axis=1)/ct.sum(axis=1),'n_cells':ct.sum(axis=1)})
    purity.to_csv(out/'tables/cluster_label_consistency.csv')
    fig,ax=plt.subplots(figsize=(11,6)); imshow=ax.imshow(ct.div(ct.sum(axis=1),axis=0),aspect='auto',cmap='Blues',vmin=0,vmax=1)
    ax.set_xticks(range(len(ct.columns)),ct.columns,rotation=60,ha='right'); ax.set_yticks(range(len(ct)),ct.index)
    ax.set(xlabel='Published author annotation',ylabel='Leiden cluster'); fig.colorbar(imshow,ax=ax,label='Within-cluster fraction')
    savefig(fig,out,'SupplementaryFigure2_Annotation_consistency')
    panels={k:[g for g in v if g in a.var_names] for k,v in MARKERS.items()}; panels={k:v for k,v in panels.items() if v}
    dp=sc.pl.dotplot(a,panels,groupby='author_cell_type',standard_scale='var',return_fig=True,show=False)
    dp.make_figure(); savefig(dp.fig,out,'Figure4_Canonical_markers')
    # Descriptive ranks use arithmetic mean normalized expression, not log-space ratios.
    linear=a.X.copy(); linear.data=np.expm1(linear.data)
    marker_rows=[]
    for label in sorted(a.obs.leiden.unique(),key=int):
        inside=(a.obs.leiden==label).to_numpy(); n=int(inside.sum()); no=int((~inside).sum())
        mean_in=plain(linear[inside].mean(axis=0)); mean_out=plain(linear[~inside].mean(axis=0))
        frac_in=plain((linear[inside]>0).mean(axis=0)); frac_out=plain((linear[~inside]>0).mean(axis=0))
        fc=np.log2((mean_in+.1)/(mean_out+.1)); eligible=np.flatnonzero((frac_in>=.25)&(frac_in-frac_out>=.1)&(fc>0))
        top=eligible[np.argsort(-fc[eligible],kind='stable')[:30]]
        for rank,j in enumerate(top,1): marker_rows.append(dict(cluster=label,rank=rank,gene=a.var_names[j],log2_mean_ratio=float(fc[j]),fraction_in=float(frac_in[j]),fraction_out=float(frac_out[j]),mean_normalized_in=float(mean_in[j]),mean_normalized_out=float(mean_out[j]),n_in=n,n_out=no))
    pd.DataFrame(marker_rows).to_csv(out/'tables/descriptive_cluster_markers.csv',index=False)
    a.obs['UMAP1']=a.obsm['X_umap'][:,0]; a.obs['UMAP2']=a.obsm['X_umap'][:,1]
    a.obs.to_csv(out/'tables/analyzed_cell_metadata.csv.gz')
    a.uns['analysis_scope']='Descriptive two-patient reanalysis; no population-level hypothesis testing'
    a.write_h5ad(out/'objects/analyzed.h5ad',compression='gzip')
    allqc=pd.read_csv(out/'tables/cell_qc_all.csv.gz',index_col=0)
    qs=[]
    for s,q in allqc.groupby('sample'):
        passed=q[q.passes_core_qc]
        qs.append({'sample':s,'donor':q.donor.iloc[0],'input_cells':len(q),'analyzed_cells':len(passed),'excluded_core_qc':int((~q.passes_core_qc).sum()),'median_genes':float(passed.n_genes_by_counts.median()),'median_umis':float(passed.total_counts.median()),'median_mito_percent':float(passed.pct_counts_mt.median()),'doublet_flags':int(q.predicted_doublet.sum())})
    pd.DataFrame(qs).to_csv(out/'tables/sample_qc_summary.csv',index=False)
    versions={p:im.version(p) for p in ['scanpy','anndata','numpy','scipy','pandas','matplotlib','scikit-learn','igraph','leidenalg','snakemake']}
    (out/'provenance/software_versions.json').write_text(json.dumps({'python':platform.python_version(),'packages':versions},indent=2))
    freeze=subprocess.check_output([__import__('sys').executable,'-m','pip','freeze'],text=True)
    (out/'provenance/pip_freeze.txt').write_text(freeze)
    summary={'accession':'GSE131907','n_patients':2,'input_cells':raw_n,'input_genes':raw_g,'analyzed_cells':a.n_obs,'n_clusters':a.obs.leiden.nunique(),'n_author_cell_types':a.obs.author_cell_type.nunique(),'sample_qc':qs,'doublet_assessment':doublet_status,'annotation_cluster_ARI':float(adjusted_rand_score(a.obs.leiden,a.obs.author_cell_type)),'seed':SEED,'differential_testing':'Not performed; inadequate independent biological replication for a group contrast','ambient_RNA':'Not corrected; empty-droplet matrix unavailable','batch_correction':'None; patient biology confounded with technical variation','validation':{'integer_nonnegative_counts':True,'cell_id_matching':True,'finite_embedding':True,'pseudobulk_sum_preserved':True,'composition_sums_to_one':True}}
    summary={k:int(v) if isinstance(v,np.integer) else v for k,v in summary.items()}
    (out/'report/analysis_summary.json').write_text(json.dumps(summary,indent=2))
    write_manuscript(out,summary,prop)
    print(json.dumps(summary,indent=2),flush=True)

def write_manuscript(out,s,prop):
    q=s['sample_qc']
    results='\n'.join(f"- {r['sample']} ({r['donor']}): {r['analyzed_cells']:,}/{r['input_cells']:,} cells retained; median {r['median_genes']:,.0f} genes, {r['median_umis']:,.0f} UMIs, and {r['median_mito_percent']:.2f}% mitochondrial counts." for r in q)
    dominant=' '.join(f"In {sample}, the most represented published compartment was {prop.loc[sample].idxmax()} ({prop.loc[sample].max()*100:.1f}% of analyzed cells)." for sample in prop.index)
    text=f'''# A reproducible exploratory reanalysis of two public lung adenocarcinoma single-cell transcriptomes

## Abstract — working draft
We implemented a reproducible counts-to-report workflow to characterize two primary lung adenocarcinoma specimens from the public GSE131907 dataset. The analysis included {s['input_cells']:,} deposited cells from two patients, of which {s['analyzed_cells']:,} passed rechecked core quality criteria. Unsupervised analysis yielded {s['n_clusters']} Leiden clusters, while published annotations represented {s['n_author_cell_types']} broad cell types. The workflow produces auditable cell metadata, raw-count pseudobulk matrices, descriptive marker tables, and publication figures. These results constitute a technical and descriptive reanalysis; two patients do not support population-level differential expression or clinical inference.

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
The input comprised {s['input_cells']:,} cells and {s['input_genes']:,} genes. The core-QC recheck retained {s['analyzed_cells']:,} cells.

{results}

Unsupervised clustering identified {s['n_clusters']} clusters. Published annotations covered {s['n_author_cell_types']} broad cell types. The adjusted Rand index between Leiden partitions and published broad labels was {s['annotation_cluster_ARI']:.3f}; this describes partition agreement and is not an accuracy estimate. {dominant} Differences between the two specimens are descriptive and may reflect sampling, biology, dissociation or technical effects.

## Discussion and limitations
This workflow provides an auditable demonstration of public lung cancer single-cell reanalysis. It does not establish a novel biomarker, treatment mechanism, diagnostic classifier or population effect. The two-patient design lacks replication for any group contrast, and covariates cannot be disentangled. Deposited counts omit the original discarded cells and empty droplets. Doublet predictions are assumptions-dependent and retained cells may include multiplets. Published annotations were reused and checked for marker consistency rather than independently validated; malignant-cell status and copy-number alterations were not inferred. UMAP distances and apparent separation do not themselves establish biological significance. Expanded patient cohorts, a prespecified contrast and independent validation are required for biological discovery claims.

## Data and code availability
Original data are available from NCBI GEO under GSE131907: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE131907 . The public software repository, deposited derived artifacts and exact commit identifier should be cited from the accompanying release record. Original data retain their original terms. No newly collected human samples or private project data were used.

## Author review required before journal submission
Confirm author list, affiliations, funding, competing interests, institutional requirements for secondary public-data analysis, target-journal formatting, and bibliographic metadata. This is an evidence-linked draft, not a submitted or peer-reviewed article.
'''
    (out/'report/manuscript_draft.md').write_text(text)
    legends='''# Figure legends

**Figure 1. Per-sample quality assessment of deposited cells.** Histograms show detected genes, total UMI counts and mitochondrial count percentage. Dashed lines indicate the published gene and mitochondrial criteria. Scatter plots relate UMIs to detected genes, colored by mitochondrial fraction. These are author-filtered deposited cells, not all sequenced droplets.

**Figure 2. Unsupervised UMAP overview.** The same embedding is colored by sample, Leiden cluster and published author cell type. Coordinates derive from 30 PCs of sample-aware highly variable genes. Sample-specific patterns may combine technical and biological effects. UMAP geometry does not constitute a statistical test.

**Figure 3. Descriptive cellular composition.** Stacked bars show published cell-type proportions among core-QC-passing cells in each specimen. Patients are independent biological units (n=2); no abundance significance test was performed.

**Figure 4. Canonical marker expression by published cell type.** Dot size indicates the fraction of cells expressing each gene. Color shows mean log-normalized expression scaled separately per gene. The panel assesses consistency with coarse published labels; it does not independently validate malignancy or fine subtypes.

**Supplementary Figure 1. Per-sample views of the shared UMAP.** Coordinates are from the joint uncorrected embedding, split by specimen, with published labels overlaid.

**Supplementary Figure 2. Cluster and author-label agreement.** Heatmap entries are within-cluster fractions assigned to each published broad cell type. Mixed clusters and fine partitions of a broad label are retained visibly.

**Supplementary tables.** sample_qc_summary: per-sample QC denominators; cell_type_counts/proportions: descriptive composition; descriptive_cluster_markers: ranked expression/detection contrasts without p-values; cluster_author_crosstab and cluster_label_consistency: annotation consistency; pseudobulk_counts.mtx with groups and genes: raw-count aggregates; cell_qc_all and analyzed_cell_metadata: cell-level provenance and QC/embedding metadata.
'''
    (out/'report/figure_legends.md').write_text(legends)

if __name__=='__main__': main()
