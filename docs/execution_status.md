# Execution status

Prepared on 2026-11-30 (Asia/Seoul).

- Scientific design and public sample metadata verified.
- SSH connectivity, memory/disk availability, R/Matrix and Python analysis imports verified.
- Snakemake 9.13.7 installed in a dedicated user environment, reusing existing
  scientific packages; Scanpy 1.12.4 and AnnData 0.13.4 imported successfully.
- Native Snakemake workflow registered in NGS Analysis Workbench.
- Python source compilation passed.
- Workbench readiness failed before a plan or run could be created.
- No raw UMI matrix has been downloaded by the workflow, no analysis was executed,
  and no result objects or figures have been generated.

## Observed blocker

On the Windows controller, Workbench 0.2.18 `resolve_run_directory` constructs
`Path(PurePosixPath(...))` for remote paths. This produces backslashes, which the
Linux-side validation rejects as a non-absolute path. The remote-input helper has
the same conversion. The observed failure is in readiness, not a scientific failure.

A compatibility fix should preserve `PurePosixPath` for SSH run/input paths and
keep preparation joins and comparisons in that same flavor. Reconnecting the
plugin is necessary to load changed Python modules. Approval, checksum validation,
symlink validation, and execution gates must remain intact.

A narrow local fix has now been applied with backups. Fresh-process checks passed
for POSIX preservation, invalid-path rejection, generated configuration matching,
and read-only SSH directory validation. The live plugin still needs reconnection;
these compatibility checks are not an analysis execution or completed result.

## Resume checklist

1. Load the Windows/SSH path compatibility fix (or a corrected plugin release).
2. Refresh target runtime; rerun readiness with the prepared workflow/configuration.
3. Inspect the complete immutable plan and invoke Workbench native execution approval.
4. Monitor the resulting durable run ID to a terminal state.
5. Inspect actual QC, figures, counts, labels, and manuscript text; correct problems
   through a new version and approved run if needed.
6. Save the agent-authored result review to Workbench; copy verified results to the PC.
7. Publish validated result figures/tables and manuscript materials with exact provenance.

No workflow result should be described as completed until these steps are verified.
