# Research evolution

Source: the project's independent audit (`07_research_state_audit_independent.md`, 15 September 2026) and later reviews 10-13. Each shift is judged as legitimate refinement, methodological improvement, or risk of confirmation bias or HARKing.

| Stage | Document | Change | Judgement |
|---|---|---|---|
| S1 | Extended Abstract | Critique of ambient noise and magnetometer signals; original question, never tested | Starting point |
| S2 | Abstract | Question replaced by hysteresis and transition logic | Narrowing; the sensor question was dropped, not disguised as tested (legitimate) |
| S3 | CSCD601 rewrite | Both questions coexist; hypothesis H1 never tested | Coherence break: question stated without an experiment |
| S4 | Excluded PDF | Within-subjects human study described | Not used; describes a study not conducted |
| S5 | Big Data coursework | ExtraSensory and gradient boosting built for a coursework task | Risk: instrument built before the hypothesis |
| S6 | Partial fulfilment (Feb 2026) | Hysteresis empirical paper; absence-based novelty claim | High risk: claim falsified by Kiyani et al. 2020 and Mondal & Bours 2017; arithmetic inconsistencies |
| S7 | Paper draft stub | No content | None |
| S8 | Pivot audit (Sept 2026) | Comparative, matched-operating-point comparison of nine mechanisms | Methodological improvement; replaces the absence claim |
| S9 | Stage 2 reviews (docs 10-12) | Plan revised after audits: one-sided calibration band, recovery floor dropped, nested 2 x 2 comparison | Improvement; changes documented and made before confirmatory scores |
| S10 | Paper draft v2 and manuscript | Frozen plan, confirmatory run, null reported as headline | Confirmatory, with exploratory items labelled |

## Evidence of discipline
The plan, grid and commitment to report a null were committed before the confirmatory scores (commits 4802aa5, f42f55c; results a4a34a5). An earlier exploratory run overlapped the cohort, so the work is described as re-registration.

## Interpretation
The shifts S2 to S8 were driven by audit findings, not by results chasing, but S3 and S6 show how an unfalsifiable framing can persist. The final design is the strongest link in the chain.

## Recommendation
Keep a changelog in the repository mapping each shift to the commit and the audit that motivated it.
