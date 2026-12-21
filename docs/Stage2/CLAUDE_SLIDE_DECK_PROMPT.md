# Claude Production Prompt: 10–12-Slide MSc Presentation Deck

Copy this prompt into Claude in a workspace that contains the reconciled manuscript and repository files.

---

Produce the final 10–12-slide academic presentation for this MSc Computer Science paper:

**Does the Handover Margin Earn Its Place? A Factorial Comparison of Temporal Decision Policies for Context-Based Continuous Smartphone Authentication**

## Source hierarchy

1. `docs/Stage2/14_PAPER_DRAFT_v3_RECONCILED.md` — canonical narrative, claims, terminology and references.
2. `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/` — numerical authority.
3. `docs/Stage2/figures/CAPTIONS.md`, `CHECKS.md`, rendered figures and generated tables — visual and numerical authority.
4. `docs/Stage2/CITATIONS_VERIFIED.md` — citation authority.
5. Earlier drafts/reviews — context only; never overwrite later corrections.

If sources conflict, stop and report the conflict. Do not invent or interpolate data.

## Objective

Create a coherent 10–12-slide viva/conference-style deck for a technically informed MSc audience. Explain the problem, narrow gap, design, preregistered test, negative primary result, trade-off, construct-validity limitations and defensible contribution. Machine learning is the experimental instrument, not the novelty. Do not turn the null primary result into a success claim.

## Scientific constraints

- The core question is whether a handover-inspired **margin** adds useful stabilisation beyond **dwell**.
- Use **margin + dwell** for the composed policy. Do not call that policy “hysteresis”; the handover hysteresis term is the margin, while time-to-trigger is dwell.
- Preserve the primary verdict: **Margin plus dwell offers no measurable advantage over its components on this benchmark and is FRR-inferior to dwell alone.**
- Primary excess-transition comparisons: adjusted p = 0.69 against dwell and p = 0.69 against margin.
- FRR difference versus dwell: +0.074, 95% CI [0.032, 0.119], failing the +0.02 non-inferiority limit.
- Say **calibration-defined decision-layer FAR target of 0.05**, with preregistered feasible interval 0.04–0.05.
- Dwell (m = 0, k = 2) descriptively reduces excess transitions from 2.012 to 0.466 while FRR rises from 0.042 to 0.052. State that this cell comparison is unpaired/descriptive.
- Do not claim a universally best mechanism. The family result is a security–stability–responsiveness trade-off.
- SPRT is secondary/exploratory because it had the largest grid and greatest selection opportunity.
- 71.7% of instantaneous test sequences have zero excess transitions; five of 30 participants account for 65.6% of participant-level excess transitions.
- F3 mean AUC is 0.990; missingness-only F7 mean AUC is 0.758; paired difference 0.232 [0.191, 0.273]. Treat this as a serious construct-validity warning.
- ExtraSensory is a context-recognition dataset, not an authentication dataset.
- Controlled 60–60–60 sequences use real observations but are not naturally observed takeover sessions.
- Keep Evidence, Interpretation and Recommendation visibly distinct.

## Required architecture

Produce **11 slides by default**. Use 10 or 12 only if flow materially improves.

1. **Title and one-sentence answer** — title, candidate/program placeholders, and the finding that the margin did not earn its place.
2. **Problem: scores are not states** — distinguish classifier score from persistent authentication state; show boundary flicker; explain why AUC alone is insufficient.
3. **Gap and research question** — prior combinations versus the unresolved incremental margin effect under equal tuning and a common operating point.
4. **Handover analogy** — two columns: what transfers and what does not; define margin and dwell separately.
5. **Experimental contract** — 31 participants, chronological enrolment/calibration/test, unseen final impostors, fixed score stream, controlled 60 genuine → 60 impostor → 60 recovery; use `fig5_sequence_schematic`.
6. **Factorial design and preregistered test** — instantaneous, dwell, margin, margin + dwell; FAR target; calibration-only selection; participant-level paired inference; three success criteria.
7. **Primary result: margin fails** — p = 0.69 for both stability contrasts; FRR +0.074 [0.032, 0.119] versus dwell; highlighted mechanical verdict.
8. **Response surface: why zero flips misleads** — use `fig1_factorial_surface`; explain stability–lockout shape, unequal feasible sets and unpaired cells.
9. **No mechanism escapes the trade-off** — use `fig2_stability_lockout`; lower left is better; no universal dominance; short dwell/debounce as the simplest first intervention; SPRT exploratory.
10. **Threats to validity** — use `fig3_instability_concentration` and `fig4_score_validity_f3_f7`; sparse instability, contextual/device shortcut, synthetic controlled sequences.
11. **Contribution and closing answer** — evidence, interpretation and recommendation; end: “The margin did not earn its place on this benchmark.”

Optional Slide 12: reproducibility/questions with commit `f42f55c`, seed 20260918, scikit-learn 1.6.1 and repository link. Omit if it crowds the scientific story.

## Visual requirements

- 16:9 widescreen.
- Clean, high-contrast academic design; no decorative stock photographs.
- One restrained accent colour for margin + dwell; neutral palette for comparators.
- Minimum 28 pt body and 36 pt titles.
- One message and one dominant visual per slide.
- Avoid dense tables; move full tables to notes/appendix.
- Use existing rendered figures without changing values or axes. Cropping whitespace is allowed; redrawing data is not.
- Add readable source text and author–year citations.
- No unverified claims, TODOs, `[VERIFY]`, `[FIG]`, or unresolved placeholders except candidate/supervisor title metadata.

## Speaker notes

Provide 70–120 words per slide. State what the audience should notice, separate evidence from interpretation, include cautions against overclaiming, and transition to the next slide.

On Slide 7, say that failure to reject is not proof of equality; the stronger evidence against margin + dwell is failure of FRR non-inferiority versus dwell.

On Slide 10, state: **EVIDENCE NOT ESTABLISHED IN THE PROJECT MATERIALS** for any claim that the score represents behavioural identity independently of context or device.

## Deliverables

1. Editable `.pptx` with 10–12 slides.
2. PDF export.
3. Slide-by-slide Markdown outline.
4. Audit table mapping every numerical claim to exact source file and row/key.
5. QA report confirming slide count, terminology, numerical consistency, citations and no placeholders.

## Final checks

- Search for `hysteresis`; it may appear only when defining the margin term or legacy naming, never as the label for margin + dwell.
- Inspect every use of “significant,” “best,” “proves,” “real-world,” and “biometric identity” for overclaiming.
- Verify every number against frozen CSV/JSON or generated tables.
- Put the primary null result and FRR-inferiority conclusion on Slides 7 and 11.
- Present limitations before the final contribution claim.
- Ensure the deck can be delivered in 10–12 minutes without reading paragraphs.

Do not rewrite the paper. Do not rerun experiments. Do not change the research direction. Produce the deck from the reconciled manuscript and frozen evidence.
