# Journal on Information Security — submission adaptation and evidence-control memo

**Prepared:** 7 December 2026  
**Primary venue:** *Journal on Information Security* (Springer Nature; formerly *EURASIP Journal on Information Security*)  
**Intended article type:** Research Article  
**Source manuscript:** `docs/academic_deliverables/Research_Paper_Submission_Draft_v1.md`  
**Branch:** `academic-deliverables-review`

## 1. Submission argument

This manuscript evaluates the security consequences of converting a stream of smartphone sensor-derived authentication scores into persistent access decisions. The primary scientific contribution is a controlled, calibration-matched factorial comparison of margin and dwell mechanisms using identical per-user authentication-score streams. Its contribution is an evaluation protocol and an empirically bounded negative finding, **not** the invention of a novel authentication algorithm.

The principal comparison did **not** establish that margin plus dwell provides incremental excess-transition reductions relative to either component. At the prespecified FAR calibration target, the two Holm-adjusted comparisons each gave p = 0.688. Against dwell alone, margin plus dwell increased FRR by 0.074 (95% bootstrap CI [0.032, 0.119]); the FRR non-inferiority criterion was not met. Do not convert this result into a superiority claim.

The journal-facing introduction and cover letter should state explicitly why security depends on the temporal decision layer: false acceptance, false rejection, access-state instability, impostor detection and genuine-user recovery are coupled outcomes of the same policy.

## 2. Evidence provenance and interpretive limits

- **Population:** ExtraSensory dataset, 60 participants overall; 31 meeting the regular-cadence eligibility criterion.
- **Benchmark:** 179 constructed genuine → impostor → genuine-recovery sequences of 180 frames each, approximately one frame per minute.
- **Model and control:** Per-user gradient boosting, with a shared score stream across compared policies; F3 excludes location, device-state and smartwatch variables.
- **Data separation:** Chronological genuine splits and participant-disjoint impostor pools.
- **Selection:** Threshold selection per feasible margin/dwell cell followed by calibration-only selection of the best feasible cell within each policy class.
- **Primary inference:** Participant-level paired comparisons and multiplicity adjustment. Do not substitute descriptive secondary mechanism rankings for the primary endpoint.
- **Disclosure:** v2 was re-registered after exploratory analysis, before v2 score generation. The later secondary moving-average implementation correction must remain disclosed.
- **Generalisability:** No evidence of live deployment performance, sub-minute responsiveness or naturally observed identity handovers. Missingness-only AUC of approximately 0.758 is a construct-validity warning.

Sources: `docs/Stage2/V2_RESULTS.md`, `docs/Stage2/CITATIONS_VERIFIED.md`, `docs/academic_deliverables/MANUSCRIPT_PROVENANCE.md` and the current manuscript. All numeric values above are transcribed from the manuscript or repository research record, not newly recomputed.

## 3. Journal adaptation plan

1. Retain the original empirical findings, study design, negative conclusion and caveats.
2. Tighten the title and abstract around information-security decision policies rather than handover novelty.
3. Revise the introduction to state the security threat model, access-state interpretation and calibration-matched comparison clearly.
4. Use the journal's Research Article structure and manuscript formatting; convert references only after bibliographic validation.
5. Create submission-ready figures and tables from the recorded result artefacts, without manufacturing new results.
6. Supply the required declarations and metadata only from verified records or author-approved statements.
7. Re-run final analyses, check all reported values, and archive an immutable release before submission.

## 4. Metadata verification status

The current manuscript explicitly contains `[Author name]`, `[Department, institution]` and `[Email address]`. The academic-deliverables README and submission checklist also identify these as unresolved. The inspected `docs/Stage2/V2_RESULTS.md` and `docs/Stage2/CITATIONS_VERIFIED.md` do not establish the corresponding-author affiliation. A GitHub account name is not sufficient evidence of legal author name, institution or email. These are **unverified in the sources inspected**, not necessarily absent from every repository file.

Do not insert guessed metadata. Search earlier thesis cover pages, Project attachments and repository academic documents before requesting it again. Likewise, do not assert ethics exemption, funding absence or no competing interests without evidence or author confirmation.

## 5. Submission blockers

- Verified title-page author details and author order.
- Institutional determination applicable to secondary analysis; dataset use/citation compliance.
- Funding, competing interests, CRediT and acknowledgements.
- Final bibliographic audit, including the previously flagged Mondal & Bours source.
- Journal-specific manuscript/figure/reference formatting and AI-assistance disclosure.
- Independent result reproduction and persistent code/results release.

**Status:** Venue selected and journal-specific adaptation scoped. The research manuscript is not yet submission-ready; no submission or acceptance is claimed.
