# MSc Academic Deliverables Workspace

**Working branch:** `academic-deliverables-review`  
**Purpose:** Organise the lecturer-prescribed literature-analysis tasks and the five supplementary research-development work products without altering the existing research record.

## Status and source hierarchy

This directory begins as a structured working pack. Templates are not completed literature reviews, and no paper-specific claims should be entered without inspecting the relevant paper.

Use this evidence hierarchy:

1. The lecturer's uploaded assignment instructions govern required structure and questions.
2. The full text of each research paper governs paper-specific summaries and critique.
3. The current repository implementation, experiment artefacts and frozen protocols govern claims about what the project actually executed.
4. Research notes and earlier drafts provide context, but do not override executable evidence.
5. External literature and standards may be added for verification or expansion; clearly distinguish these from the supplied source material.

## Work products

### Lecturer-prescribed documents

| ID | Work product | Required unit of work |
|---|---|---|
| L1 | Individual Research Paper Summaries | One completed summary for every paper read, using all ten lecturer questions |
| L2 | Comparative Analysis of Related Papers | One consolidated comparison, one row per relevant paper, using the six specified columns |
| L3 | Putting Thoughts Together | One integrated argument connecting motivation, literature, difficulty, proposed approach and impact |

### Five supplementary work products

The names below preserve the five-part supplementary set proposed in the planning discussion. Their exact historical titles were not independently recoverable from the available record; therefore these are working titles, not claims about lecturer-prescribed filenames.

| ID | Working title | Purpose |
|---|---|---|
| S1 | Conceptualization File | Develop concepts, illustrations, models, algorithms/frameworks and references |
| S2 | Annotated Bibliography | Maintain a traceable scholarly record of relevant sources |
| S3 | Research Gap and Evidence Matrix | Map claims, supporting/contrary evidence, limitations and the defensible gap |
| S4 | Research Paper Development Document | Connect the research question, methods, evidence, analysis and manuscript structure |
| S5 | Journal Publication Preparation Document | Prepare a target-journal submission package after the study and manuscript are stable |

The MSc thesis/research paper remains the principal research output. It is not replaced by these eight work products. The current manuscript and experiment documents remain in their existing locations; they should be revised only against verified evidence.

## Research-specific framing to preserve

The current research direction in the repository concerns the comparative evaluation of temporal decision-layer stabilisation mechanisms for continuous smartphone authentication. Keep the following distinctions explicit:

- Authentication-score generation is separate from the temporal decision layer.
- Security, temporal stability and responsiveness are separate outcome dimensions.
- A lower transition count is not automatically an improvement if it is achieved through excessive lockout, false rejection or delayed detection.
- A controlled, spliced identity-transition benchmark is not a naturally observed user handover.
- Dataset cadence, temporal units, participant eligibility, feature composition and impostor protocol must be reported as defined in the final verified protocol.
- Do not reinstate the withdrawn claim that hysteresis itself is unexplored in continuous authentication. Any novelty claim must be tied to a verified, appropriately narrow literature gap.
- Do not carry forward historical metrics unless their provenance and computation are verified against the repository.

These are constraints for later research writing, not pre-completed conclusions for the lecturer's literature tasks.

## Recommended workflow

1. Establish the final set of papers and obtain the complete source files.
2. Complete L1 separately for each paper. Record bibliographic details and page/section evidence as you read.
3. Build L2 from the completed L1 records; distinguish technique, method and proposed solution.
4. Complete S2 and S3 as traceability tools, not as substitutes for reading the papers.
5. Complete S1 to clarify the concepts and system/research models.
6. Synthesize the literature into L3. Do not write L3 as a sequence of paper abstracts.
7. Use S4 to align the research argument with the verified experiment and thesis structure.
8. Complete S5 only after the target journal, manuscript scope, results and references have been confirmed.

## Quality controls

- Write summaries in original language; quote sparingly and cite page numbers.
- Separate what an author explicitly reports from your critical interpretation.
- Do not infer an experimental result where the paper reports none.
- Mark an item “not applicable” only with a brief explanation; do not silently omit a lecturer question.
- Distinguish research papers from implemented computer-based systems. The thesis outline separately requires review of at least five related existing systems and a feature-based comparison.
- Do not count five papers as five systems unless each paper describes a distinct system that can be compared on identifiable features.
- Maintain a source register and a decision log for changes to the research question, scope or claims.

## Completion status

All files in this directory are initial templates. Paper-specific entries, system comparisons and research claims remain pending inspection of the final selected source set.


## Current manuscript

- **Submission-oriented research manuscript:** [Research_Paper_Submission_Draft_v1.md](Research_Paper_Submission_Draft_v1.md)
- **Final submission checklist:** [SUBMISSION_READINESS_CHECKLIST.md](SUBMISSION_READINESS_CHECKLIST.md)
- **Internal evidence map:** [MANUSCRIPT_PROVENANCE.md](MANUSCRIPT_PROVENANCE.md)

The manuscript is a complete research-paper draft grounded in the latest Stage 2 v2 repository evidence. It is not yet a journal-formatted final submission: author metadata, institutional ethics determination, funding/conflict declarations, immutable release details and author declarations require confirmation. The selected target is *Journal on Information Security* (Springer Nature), Research Article.

## Selected publication venue (7 December 2026)

- **Primary target:** *Journal on Information Security* (Springer Nature; formerly *EURASIP Journal on Information Security*).
- **Article type:** Research Article.
- **Backups:** *Pervasive and Mobile Computing*; *IEEE Access*.
- **Author instructions:** https://link.springer.com/journal/13635/submission-guidelines/research-article
- **Status:** Venue selected; manuscript remains a draft and has not been submitted. Author/ethics declarations, journal formatting, reference conversion and final reproducibility checks remain outstanding.

## Journal-targeted full research article (7 December 2026)

The full-length journal-targeted paper is `Journal_on_Information_Security_Research_Article.md` (Research Article, *Journal on Information Security*). It preserves the original empirical record and negative primary findings. The earlier `Research_Paper_Submission_Draft_v1.md` remains unchanged as the prior draft. Author identity/affiliation and corresponding email are not verified from inspected sources; placeholders are retained rather than inferred. This is an academic paper deliverable, not a claim of completed journal submission.
