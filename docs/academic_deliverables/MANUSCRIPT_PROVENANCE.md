# Manuscript Provenance and Evidence Map

**Manuscript:** `Research_Paper_Submission_Draft_v1.md`  
**Working branch:** `academic-deliverables-review`  
**Evidence cut-off:** 7 December 2026


The manuscript is grounded in the repository's current Stage 2 v2 materials, particularly:

- `docs/Stage2/PREREGISTRATION_v2.md`
- `docs/Stage2/V2_RESULTS.md`
- `docs/Stage2/V2_FORENSIC_AUDIT_AND_PLAN.md`
- `docs/Stage2/CITATIONS_VERIFIED.md`
- `docs/Stage2/LITERATURE_VERIFICATION.md`
- `docs/Stage2/tables/tables.md`
- `experiment_Files/Stage2/results/dataset_audit/DATASET_AUDIT_REPORT.md`
- `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/primary/primary_tests.csv`
- `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/factorial/response_surface.csv`
- `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/families/mechanism_metrics.csv`
- `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/secondary/score_validity_summary.json`
- `experiment_Files/Stage2/src/decision_v2.py`
- `experiment_Files/Stage2/src/protocol.py`
- `experiment_Files/Stage2/src/benchmark.py`

The manuscript should be regenerated from the final immutable repository release after the author metadata, ethics determination, funding and competing-interest declarations, target journal and final citation formatting have been confirmed.


## Additional correction record

The v2 analysis plan is a re-registration following an exploratory v1 run, not a prospective preregistration before data access. The later commit `d39ee79` corrected the secondary moving-average implementation and parameterised the declared sensitivity analysis. It did not alter the primary margin-by-dwell results. This deviation is disclosed in the manuscript's Methods section.

The primary decision-layer selection has two calibration-only stages: (1) threshold selection within each `(m,k)` cell under the one-sided FAR band and minimum-calibration-FRR rule; and (2) per-participant selection of the lowest-calibration-FRR feasible cell within each policy class (`cell_H`, `cell_D`, `cell_M`). No test outcomes are used in either stage.

The latest source files on `main` and `academic-deliverables-review` were compared for the v2 preregistration, results, forensic audit, citation audit, literature verification and primary/family result CSVs; the inspected blob SHAs matched at the time of drafting.
