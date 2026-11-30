args <- commandArgs(trailingOnly=TRUE)
suppressPackageStartupMessages(library(Matrix))
src <- args[1]; dst <- args[2]
dir.create(dst, recursive=TRUE, showWarnings=FALSE)
meta <- read.delim(gzfile(file.path(src, 'GSE131907_Lung_Cancer_cell_annotation.txt.gz')), check.names=FALSE)
meta <- meta[meta$Sample %in% c('LUNG_T06','LUNG_T08'), ]
stopifnot(nrow(meta)==7191, !anyDuplicated(meta$Index))
message('Reading public UMI matrix')
rds_path <- file.path(src,'GSE131907_Lung_Cancer_raw_UMI_matrix.rds.gz')
probe <- gzfile(rds_path, 'rb')
magic <- readBin(probe, 'raw', n=2)
close(probe)
con <- gzfile(rds_path, 'rb')
if (identical(magic, as.raw(c(0x1f, 0x8b)))) {
    message('Detected gzip-compressed RDS inside outer GEO gzip archive')
    con <- gzcon(con)
}
x <- readRDS(con)
close(con)
message('Source class: ', paste(class(x),collapse=','), '; dimensions: ', paste(dim(x),collapse=' x '))
if (all(meta$Index %in% colnames(x))) {
    x <- x[,meta$Index,drop=FALSE]
} else if (all(meta$Index %in% rownames(x))) {
    x <- t(x[meta$Index,,drop=FALSE])
} else stop('Cell identifiers do not match; refusing positional alignment')
stopifnot(identical(colnames(x),meta$Index), ncol(x)==7191)
if (is.data.frame(x)) x <- as.matrix(x)
x <- as(x,'dgCMatrix')
stopifnot(all(is.finite(x@x)), all(x@x>=0), all(x@x==round(x@x)))
writeMM(x,file.path(dst,'matrix.mtx'))
write.table(data.frame(gene=rownames(x)),file.path(dst,'genes.tsv'),sep='\t',quote=FALSE,row.names=FALSE)
write.table(meta,file.path(dst,'cells.tsv'),sep='\t',quote=FALSE,row.names=FALSE)
writeLines(capture.output(sessionInfo()),file.path(dst,'R_sessionInfo.txt'))
message('Extracted ',ncol(x),' cells and ',nrow(x),' genes')
