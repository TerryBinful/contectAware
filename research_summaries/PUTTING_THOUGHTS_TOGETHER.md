# Putting Thoughts Together

Project: decision-layer stabilisation for context-based continuous smartphone authentication.
Template: lecturer's "Putting Thoughts together" file (Motivation; Why the problem is hard; Approach and result; Consequences and impact).

Labels used throughout: **Evidence** (what a source or the project record establishes), **Interpretation** (reasoning from that evidence), **Recommendation** (what to do). Results quoted are from the project's own manuscript draft and were not re-run from raw outputs in this package. Anything not established is marked as such. Citations are to per-paper summaries in `paper_summaries/` and to the manuscript reference list.

---

## 1. Motivation

### 1.1 What is the problem?

**Evidence.** A continuous (implicit) authentication system re-verifies a user from a stream of passive signals, such as motion, location and ambient sensors, instead of a single login. The score from the classifier is turned into a state (authenticated or locked). If every frame is thresholded independently, noisy scores make the state flip repeatedly. The project's manuscript calls these spurious flips "excess state transitions" and measures them on sequences built from the ExtraSensory dataset (31 participants, one frame about every minute) (Vaizman et al. 2017).

**Evidence (the narrower question).** Handover-inspired rules (a score margin, a time-to-trigger "dwell", or both) are a common proposal for this. Whether combining the margin with a dwell adds anything beyond either part alone had not been tested. That is the question the manuscript tests.

**Interpretation.** The real problem has two layers: (a) decision instability, and (b) the lack of a fair, well-controlled way to compare the rules that claim to fix it.

### 1.2 Why is the problem interesting?

**Evidence.** The analogy comes from cellular networks. In 3GPP TS 38.331 a handover event needs the measurement condition to hold for a time-to-trigger, and a hysteresis separates entering from leaving the condition (3GPP TS 38.331, clauses 5.5.3.2, 5.5.4.1, 5.5.4.4). Authentication decision layers already use related devices: alert and final thresholds (Kiyani et al. 2020), dynamic trust accumulation (Mondal & Bours 2015, 2017), and sequential probability-ratio tests (Allano et al. 2010; Zeeshan et al. 2025).

**Interpretation.** It is interesting because the analogy is attractive but untested. The manuscript finds that the parts of the analogy that transfer (a two-sided state change and a persistence requirement) do not transfer in time scale: the standard's maximum time-to-trigger is 5.12 s, whereas the benchmark's frames are about 60 s apart, so a two-frame dwell lasts about 120 s (about 23 times longer).

### 1.3 Why is the problem important?

**Evidence.** In the project's v1 audit, an earlier pipeline reported about 99% accuracy while the state flipped; an independent audit found the evaluation invalid (closed-set impostors, temporal leakage, metrics on the wrong object), and stability numbers from that version cannot be reused. See `EVIDENCE_AND_LIMITATIONS.md`.

**Evidence (field-wide).** Evaluation flaws are common in the field. Eberz et al. (2017) found 13 of 25 continuous-authentication papers either put impostor data in the negative class or sampled training data across the whole dataset, and report error underestimates of 63% and 81% respectively. Georgiev et al. (2022) quantify further pitfalls, with a combined effect of 8.9 percentage points on equal error rate. Kapoor and Narayanan (2023) catalogue leakage across machine-learning-based science.

**Interpretation.** A stabiliser that looks good because the evaluation leaks, or because it hides genuine-user rejections, would mislead practitioners. A fair comparison protects users from lockouts and protects security teams from false assurance.

---

## 2. Why is the problem hard?

### 2.1 What has eluded researchers?

**Evidence.** Stability and responsiveness pull in opposite directions, and each is easy to improve alone. The manuscript's Table 4 shows that families with the fewest transitions (for example a trust model with dual threshold, 0.04 excess transitions per sequence) pay in false rejections (FRR 0.172) and in slow recovery (19.1 frames), against 2.01 transitions at FRR 0.042 for instantaneous thresholding.

**Interpretation.** What has eluded the field is a comparison that holds the score generator and the operating point fixed, so differences are attributable to the decision layer alone.

### 2.2 What does the literature say?

| Theme | Evidence (what the paper shows) | Papers |
|---|---|---|
| Decision-layer mechanisms exist | Alert and final thresholds; trust models; sequential tests; fusion over time | Kiyani et al. 2020; Mondal & Bours 2015, 2017; Allano et al. 2010; Zeeshan et al. 2025 |
| Evaluation pitfalls inflate performance | Impostor data in training, non-contiguous splits, device mixing, leakage | Eberz et al. 2017; Georgiev et al. 2022; Kapoor & Narayanan 2023 |
| Reporting operating points matters | Fixed-FAR and threshold reporting | Sugrim et al. 2019 |
| Person and device are confounded in datasets | Device identification vs user identification | Stragapede et al. 2023; Vaizman et al. 2017 |
| Closest comparative work | Mondal & Bours 2015 compared configurations, but its content could not be read; whether it already compares threshold and trust-model setups is NOT ESTABLISHED FROM AVAILABLE EVIDENCE | Mondal & Bours 2015 |

**Interpretation.** No paper in the project's reading list was found that factorially isolates a margin plus dwell composition against its components on one score generator. That is an absence in the project's reading list, not proof that no such paper exists.

### 2.3 What are the challenges and obstacles?

**Evidence (from the project's audit).**
- Impostor realism: ExtraSensory has no genuine-then-impostor sequences, so they are spliced (60/60/60 frames) from separate users. Native identity changes are untested.
- Person versus device: each ExtraSensory user is one phone, so a "contextual" score may reflect device or logging habits. Missingness indicators alone reach AUC 0.758 against 0.990 for the full feature set.
- Small sample: 31 participants; some cells have only 6 to 9.
- Selection effects: tuning a threshold inside a calibration band inflates results; test FAR exceeded 0.05 in 13 of 17 feasible cells.

### 2.4 Why is it non-trivial?

**Interpretation.** A decision rule has several free parameters (margin, dwell, thresholds) and a fair comparison must tune each rule equally, against a stated false-acceptance constraint, on unseen impostors, with a plan frozen beforehand, and must not read a non-significant test as proof of equivalence. Each of those has been a source of error in the project's own earlier work.

---

## 3. Approach and result

### 3.1 Approach (Evidence: what was done)

A 4 x 5 factorial over margin m in {0, 0.05, 0.1, 0.2} and dwell k in {1, 2, 3, 5, 10}, with one fixed gradient-boosting score generator per participant. Only the decision threshold is tuned per cell, under a one-sided calibration constraint of FAR in [0.04, 0.05]. The analysis plan, including the commitment to report a null, was frozen before the confirmatory scores were generated (commits 4802aa5, f42f55c; results a4a34a5). This is a re-registration, not a preregistration in the strict sense.

### 3.2 Result (Evidence)

- The composition did not detectably reduce excess transitions against dwell alone or margin alone (Holm p = 0.688 for both).
- Its FRR exceeded dwell alone by +0.074 [0.032, 0.119].
- At FAR 0.07 a stability gain is detectable (Holm p 0.008) but FRR non-inferiority fails.
- Two agreeing frames (k = 2) cut excess transitions from 2.01 to 0.47 for FRR 0.042 to 0.052 (descriptive, unpaired).
- Nine stabiliser families: lowest transition counts come with lockout; several exceed calibrated FAR on test data.

### 3.3 Interpretation

On this benchmark the margin does not earn its place beyond a short dwell. The null is not proof of equivalence; the benchmark has only a 20-second-sensor, minute-frame setting.

### 3.4 Recommendation

Report the finding as a null with a caveat, keep the exploratory SPRT results labelled as exploratory, and test on a dataset with native identity changes before generalising.

---

## 4. Consequences and impact

**Evidence-based consequences.** The protocol (shared score generator, matched operating point, frozen plan, test-FAR reporting) is reusable by other researchers; see `project_artifacts/manuscript_package/` for code and data provenance.

**Interpretation.** For practitioners, a short dwell captures most of the available stability cheaply; a composed margin needs evidence in the target setting. For researchers, the contribution is methodological: a way to isolate a decision-layer component.

**Not claimed.** No new mechanism, metric, or evaluation principle is claimed. Generalisation beyond ExtraSensory, impostor-native sequences, and deployed systems is EVIDENCE NOT ESTABLISHED IN THE PROJECT MATERIALS.

**Recommendation.** Before submission the author should confirm the Mondal & Bours 2015 content gap, complete author declarations, and decide on public release of code and outputs.
