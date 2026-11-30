# Execution status

Completed and reviewed on 2026-11-30 (Asia/Seoul).

## Final execution

- Engine: Snakemake 9.13.7, eight CPU cores on a Linux SSH target.
- Route: NGS Analysis Workbench native plan and execution approval.
- Final run: snakemake-luad-two-sample-20261130-20261130-053056-cc98d0b3.
- Registry ID: 09aa2951-0e61-4699-83c1-a709be49ca8b.
- Workflow version: version-d19bb6e880e636cab4ad3e017d2b3020.
- Workflow SHA-256: 30fb42e3404752cd8ecf6e15f3907fccbfa11f25093fe7c9bbdfd3b6f1b23bd3.
- Plan: ngs-plan-717752f0f18f8d7c.
- Plan checksum: sha256:717752f0f18f8d7c5cfe27186498acb3f9184432055fe6243134f3cabe57e047.
- Completed with exit code 0, 4/4 steps, at 2026-11-30 14:32:58 Asia/Seoul.

## Recovery history

Initial readiness was blocked by Windows/SSH path handling and Windows plan storage in Workbench 0.2.18. Narrow local compatibility fixes preserved POSIX remote paths and used a Windows-compatible temporary-file permission call. Approval, checksum validation and immutable registration remained intact.

Attempt 1 downloaded the sources but failed because the GEO gzip archive contains another gzip stream. Attempt 2 handled nested compression and loaded the 29,634-by-208,506 source data.frame, but failed at direct conversion to a sparse matrix. Attempt 3 converts only the 7,191 selected columns to a matrix before sparse conversion and completed successfully. Failed attempts remain separately recorded and reviewed. First-run lineage: snakemake-luad-two-sample-20261130-20261130-051741-9f49e393.

Cached sources were checked against the first download's exact sizes and SHA-256 fingerprints before copying. Recovery source_manifest.json timestamps represent cache verification/copy time; original_download_manifest.json preserves actual first network retrieval timestamps.

## Verification

Selected cell identifiers and their order match the source subset. Raw counts in the analyzed object match the audit object exactly. Every one of 16 pseudobulk groups matches an independently summed integer count vector; total UMIs equal 40,704,194. Embedding coordinates are finite. The workflow selected 2,000 HVGs and produced 420 descriptive marker entries. Six PDF/PNG figure pairs were visually inspected. All 35 transferred workflow artifacts matched remote SHA-256 checksums.

Both Scrublet assessments succeeded, flagging 1 and 35 cells, retained in analysis. Relevant software versions are public; the full host environment is retained locally. Host PATH dependencies are documented but not platform-locked.

## Scientific scope

Two patients support descriptive reanalysis only. No patient-group differential expression, differential abundance, malignant-cell classification, clinical inference or independent annotation validation was performed.
