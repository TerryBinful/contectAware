# Research summary

**Title.** Does the handover margin earn its place? A factorial comparison of temporal decision policies for context-based continuous smartphone authentication.
**Status.** Manuscript prepared for the Journal on Information Security; not submitted; author placeholders remain.

## Evidence
- **Problem.** Thresholding each frame's score independently makes a continuous-authentication state flip spuriously ("ping-pong").
- **Question.** Does composing a score margin with a dwell (time-to-trigger) requirement reduce those flips beyond either part alone, without raising false rejections?
- **Data.** ExtraSensory, 31 participants, about one frame per minute, 119-feature set (F3); genuine-impostor-recovery sequences spliced 60/60/60 frames with participant-disjoint, unseen impostors.
- **Design.** 4 x 5 factorial over margin {0, .05, .1, .2} and dwell {1, 2, 3, 5, 10}; one fixed gradient-boosting score generator; threshold tuned per cell with calibration FAR in [0.04, 0.05]; analysis plan frozen before confirmatory scores.
- **Findings.** Composition vs dwell alone: Holm p 0.688, FRR +0.074 [0.032, 0.119]. Composition vs margin alone: Holm p 0.688, FRR +0.030 [-0.008, 0.069]. At FAR 0.07 the stability gain is significant (Holm p 0.008) but FRR non-inferiority fails. Dwell of two frames cuts excess transitions from 2.01 to 0.47 (FRR 0.042 to 0.052, descriptive). Across nine families the lowest transition counts come with lockout, and test FAR exceeded 0.05 in 13 of 17 feasible cells.
- **Exploratory.** SPRT (4,725-candidate grid) had the best trade-off but is labelled exploratory. Missingness indicators alone give AUC 0.758 against 0.990 for the full feature set.

## Interpretation
On this benchmark the margin does not add value over a short dwell. A null is not proof of equivalence. Much of the stability gain is available from a two-frame dwell.

## Recommendation
Report as a null with explicit limits; test on data with native identity changes before generalising. See `EVIDENCE_AND_LIMITATIONS.md`.

## Provenance
Numbers come from the manuscript draft (repository commit a4a34a5). They were not re-run from raw outputs in this package.
