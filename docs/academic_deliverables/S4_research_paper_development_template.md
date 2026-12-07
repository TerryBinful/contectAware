# S4 — Research Paper Development Document

## Purpose

Coordinate the development of the MSc research paper/thesis from the research question through methods, verified results, interpretation and final argument. This is a planning and evidence-control document, not a substitute for the actual thesis or manuscript.

## 1. Research identity

- **Working title:**
- **Research area:**
- **Research problem:**
- **Primary research question:**
- **Supporting questions:**
- **General objective:**
- **Specific objectives:**
- **Scope and exclusions:**

## 2. Contribution statement

State the proposed contribution in terms of:
- the problem addressed;
- the precise gap;
- the method or comparison;
- the evidence produced;
- the limits of the claim.

**Contribution statement:**

## 3. Research argument map

| Manuscript claim | Evidence needed | Evidence location | Analysis required | Status |
|---|---|---|---|---|
| | | | | |

## 4. Methodology and reproducibility

Document:
- research design;
- dataset and provenance;
- participant or sample eligibility;
- feature definition and exclusions;
- train / calibration / test separation;
- impostor or comparison protocol;
- preprocessing and leakage controls;
- models and algorithms;
- decision mechanisms and parameter selection;
- benchmark construction;
- outcome definitions;
- statistical analysis;
- software, versions, seeds and hardware where relevant;
- ethical, privacy and data-governance considerations.

All values must be taken from the final verified protocol and execution artefacts. Do not copy a parameter from a superseded plan without checking its status.

## 5. Results register

| Result ID | Research question / objective | Metric | Estimate | Uncertainty / test | Source artefact | Verification status |
|---|---|---|---|---|---|---|
| | | | | | | |

## 6. Interpretation

For every primary result:
1. state what was observed;
2. quantify uncertainty;
3. explain what it means for the research question;
4. compare it with relevant prior work;
5. identify alternative explanations;
6. state what it does not establish.

## 7. Thesis alignment

Use the department's five-chapter outline as the structural baseline.

### Chapter 1 — Introduction
Background; motivation; problem statement; objectives; scope; justification and significance; methodology and tools; expected results and possible use; thesis organisation.

### Chapter 2 — Literature Review
Relevant concepts and research; critical analysis of existing knowledge; research gaps; at least five related existing computer-based systems; feature-based comparison of those systems, including strengths and weaknesses.

### Chapter 3 — Analysis and Detailed Design of the Proposed System
Requirements and design appropriate to the actual research. For an empirical comparative study, include experimental design and evaluation architecture rather than forcing an unrelated conventional application design.

### Chapter 4 — System Implementation, Testing and Documentation
Implementation and experimental execution; testing; evaluation; results; performance analysis; technical documentation. Distinguish software testing from research evaluation.

### Chapter 5 — Conclusion and Recommendations
Synthesis of findings; objective achievement; contribution; limitations; recommendations and future work.

### References
Complete, consistent bibliography in the required style.

## 8. Manuscript quality control

- The abstract reflects the final verified study, not an earlier plan.
- The introduction makes a narrow, evidence-based gap claim.
- The literature review synthesises rather than lists papers.
- The methods are reproducible and consistent with code and configuration.
- Results are traceable to immutable artefacts.
- Statistical conclusions match the reported tests and uncertainty.
- The discussion does not overgeneralise beyond the dataset and benchmark.
- Limitations include construct validity, dataset scope and benchmark design where applicable.
- All citations are verified and all references are cited in the text.

## 9. Change control

| Date | Section / claim changed | Previous state | New state | Evidence / rationale | Commit or artefact |
|---|---|---|---|---|---|
| | | | | | |
