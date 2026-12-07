# Temporal Decision Policies for Continuous Smartphone Authentication: A Calibration-Matched Factorial Evaluation of Margin and Dwell

**Target journal:** *Journal on Information Security* (Springer Nature)  
**Article type:** Research Article  
**Author(s):** [Verify against original thesis title page and institutional records]  
**Affiliation(s):** [Verify department, university and country against source documents]  
**Corresponding author:** [Verify institutional email address; do not infer from repository account]  
**Submission status:** Full-length research article draft; final metadata and declarations pending verification  

---

## Abstract

Continuous smartphone authentication (CA) systems must convert a stream of authentication scores into persistent access states. This decision layer can produce repeated state reversals when scores fluctuate around a threshold, but suppressing reversals may also increase false rejection or delay recovery. This study tests whether a handover-inspired score margin adds value beyond temporal persistence (dwell) when both operate on an identical authentication-score stream. A per-user gradient-boosting score generator was trained using the ExtraSensory smartphone-sensing dataset. The primary analysis included 31 participants meeting a regular-cadence criterion and used a feature set excluding location, device-state and smartwatch variables. Genuine observations were chronologically separated; fitting, calibration and test impostors were drawn from participant-disjoint pools. Decision policies were evaluated on 179 controlled 180-frame sequences, each comprising genuine, impostor and genuine-recovery blocks. The v2 analysis was specified after earlier exploratory work but frozen before generation of its score dumps; this re-registration and the subsequent secondary-analysis correction are disclosed.

At a calibration-defined decision-layer false-accept-rate (FAR) target of 0.05, margin plus dwell did not significantly reduce excess state transitions relative to dwell alone or margin alone (Holm-adjusted p = 0.688 for both comparisons). Compared with dwell alone, margin plus dwell increased the false-reject rate (FRR) by 0.074 (95% bootstrap CI [0.032, 0.119]); FRR non-inferiority was not established against either component. A secondary comparison found that simpler temporal policies reduced transitions relative to instantaneous thresholding, but stronger stabilisation often carried security or recovery costs. A missingness-only probe achieved mean AUC 0.758, indicating a material construct-validity concern.

The findings do not establish that margins are universally ineffective. They show that, under this dataset, score generator, calibration procedure and constructed transition benchmark, the margin did not demonstrate incremental value beyond its components. The study therefore supports evaluating temporal stability jointly with FAR, FRR, detection and recovery rather than treating fewer state transitions as an unqualified improvement.

**Keywords:** continuous authentication; smartphone sensing; behavioural biometrics; temporal decision layer; hysteresis margin; dwell; false accept rate; false reject rate; authentication-state stability.

---

**Publication positioning.** This is a security evaluation of the *decision layer* that converts continuous biometric scores into persistent authentication states. The study does not propose a new biometric feature extractor or claim novelty for the margin, dwell or hysteresis mechanisms individually. Its contribution is the controlled comparison of their marginal effects at calibration-matched operating points, including false acceptance, false rejection, transition instability and genuine-user recovery. The primary conjunctive success criterion was not met; this negative result is reported without post hoc promotion of secondary outcomes.

## 1. Introduction

Conventional smartphone authentication generally verifies a user at a point of entry. Once a device has been unlocked, the resulting session may remain accessible even if the device is subsequently used by another person. Continuous authentication (CA) seeks to reduce this exposure by repeatedly assessing whether the current user remains consistent with the enrolled owner. Smartphone sensors and behavioural signals provide a means of performing these assessments without requiring repeated explicit login actions.

A CA classifier, however, does not by itself determine how a device should behave. The classifier produces a score or likelihood, while a separate decision layer converts that evidence into a persistent state, such as authenticated or rejected. The distinction matters because a stream of noisy scores can cross a fixed threshold repeatedly. A system that responds to every crossing may oscillate between states, creating unnecessary lockouts and inconsistent access decisions. Conversely, a system that suppresses state changes too aggressively may remain authenticated during an impostor interval or may fail to restore access promptly when the genuine user returns.

The decision layer therefore presents a multi-objective problem. Security requires that impostor evidence lead to rejection with acceptable delay. Usability requires that genuine users are not repeatedly or persistently rejected. Temporal stability requires that the system does not reverse state unnecessarily. These objectives can conflict: a policy can reduce the number of state transitions simply by remaining in one state for too long. Transition count alone is consequently an insufficient measure of decision quality.

Cellular handover provides a useful conceptual analogy. In LTE radio-resource control, Event A3 uses a relative signal-strength offset (hysteresis) to determine when a neighbouring cell is sufficiently better than the serving cell; a time-to-trigger condition adds a persistence requirement before the event is reported (3GPP, 2024). The underlying design intuition is that a decision should not change in response to a small, transient fluctuation. In an authentication setting, a score margin can create a separation between the evidence required to accept and reject, while a dwell condition can require a specified number of consecutive observations before changing state.

The analogy is not a direct equivalence. Radio handover compares signal measurements between cells, whereas authentication compares evidence about identity. False acceptance and false rejection have different security and usability consequences, and an authentication state may persist while the evidence source is missing or irregular. Furthermore, the time scale of the ExtraSensory data used in this study is approximately one observation per minute, not the much shorter measurement intervals used in cellular mobility management. The study therefore tests the general decision principle rather than transferring cellular parameter values.

Prior continuous-authentication research has already explored temporal trust, thresholding, score fusion and confidence accumulation. Bours and Mondal (2015) developed action-based evaluation measures for continuous authentication, while Mondal and Bours (2015) examined combinations of fusion, threshold setting, score boosting and static or dynamic trust models. Mondal and Bours (2017) proposed a dynamic trust model for keystroke and mouse biometrics. Kiyani et al. (2020) used alert and final thresholds within a recurrent confidence model. More recent work has also applied smoothing and temporal fusion to continuous authentication (Zeeshan et al., 2025), while Fonseca et al. (2026) proposed a dual-state Markov framework with unidirectional transitions and adaptive verification windows. Thus, neither temporal decision logic nor threshold separation is claimed as a new idea in this paper.

The narrower question is whether a handover-inspired margin provides an incremental benefit when added to dwell, once both mechanisms operate on the same underlying authentication scores and are selected under the same calibration rule. The study decomposes the margin and dwell components in a factorial decision-layer design. This isolates the effect of the decision policy from changes in the upstream classifier.

The research question is:

> **At a calibration-defined decision-layer FAR target, does adding a score margin to temporal dwell reduce excess authentication-state transitions without unacceptable false rejection or detection failure?**

The study makes three contributions. First, it provides a controlled decomposition of margin and dwell using a shared per-user score stream. Second, it evaluates decision policies using security, stability and responsiveness measures rather than relying only on frame-level discrimination. Third, it reports a negative primary finding: the margin-plus-dwell policy did not meet the pre-specified criteria for incremental benefit over its components on the benchmark. The contribution is therefore an empirical and methodological assessment of a design choice, not a claim that a new authentication algorithm has been invented.

## 2. Related Work

### 2.1 Continuous authentication and temporal decision policies

CA systems use behavioural or physiological evidence to reassess identity during an active session. Mobile implementations have considered touch interactions, keystroke dynamics, application usage, motion and other sensor-derived signals. Roy et al. (2014), for example, used a hidden Markov model to model mobile touch behaviour over time. Mahbub et al. (2019) examined continuous smartphone authentication based on application usage. These approaches illustrate that the temporal structure of user behaviour can be relevant to authentication, although their primary modelling objectives differ from a direct comparison of downstream state-transition policies.

A key distinction is between the generation of identity evidence and the policy used to act on that evidence. A model may output a score at each observation, but a deployed CA system must decide whether one low score is sufficient to reject the user, whether evidence should accumulate, and how the system should recover after a rejection. Temporal smoothing, majority voting, debounce rules, dual thresholds, trust accumulation and sequential tests are possible approaches to this decision problem.

Several prior studies demonstrate that such mechanisms are established rather than novel. Mondal and Bours (2015) evaluated combinations of classifier fusion, threshold settings, score boosting and static or dynamic trust models using continuous mouse dynamics. Their analysis varied several factors together and reported continuous-authentication performance using action-oriented measures. In a separate paper, Mondal and Bours (2017) proposed a dynamic trust model for a combined keystroke- and mouse-based authentication system. Kiyani et al. (2020) used an ensemble classifier with a recurrent confidence model and two thresholds—an alert threshold and a final threshold—to govern access decisions. These studies establish prior use of threshold separation and accumulated trust in CA.

Temporal smoothing is also present in more recent work. Zeeshan et al. (2025) describe the use of exponential weighted moving averages to stabilise decisions in a resource-constrained continuous-authentication framework. Their work motivates smoothing as a practical design choice, but does not provide the same factorial decomposition of a score margin and dwell under a common score stream.

Fonseca et al. (2026) introduce VIGIL, a dual-state Markov framework for multimodal continuous authentication. VIGIL uses unidirectional state transitions, a three-zone verification model and an adaptive verification window. Its central temporal principle is that, in the absence of biometric observations, confidence should decay rather than increase through state-transition backflow. VIGIL is relevant because it addresses temporal state management directly. Its evaluation is analytical and scenario-based, however, rather than an empirical head-to-head comparison of margin-only, dwell-only and margin-plus-dwell policies on a common authentication-score stream. The present study asks a narrower empirical question and does not claim to supersede VIGIL's broader state-space design. Recent studies also continue to improve upstream representation and fusion. Li et al. (2026) introduced TCTAuth, a convolutional-transformer approach evaluated on HMOG, DAKOTA and a custom dataset, reporting a maximum EER of 1.81% and F1-score of 98.13% with a one-second authentication sample. Aseres et al. (2026) compared machine-learning models and feature- and decision-level fusion using tap and swipe data from 400 participants. These studies address sensor representation and multimodal fusion, rather than the incremental effect of a downstream score margin combined with dwell. Chhibbar et al. (2026) provide a recent review that broadens biometric CA assessment beyond accuracy to privacy, security, efficiency, adaptability and lightweight design. The present study addresses only a subset of these system-level requirements, focusing on security, stability and responsiveness.

### 2.2 Evaluation of continuous-authentication systems

Evaluation of CA differs from conventional one-time verification. Bours and Mondal (2015) argue that static metrics such as false-match and false-non-match rates do not fully describe continuous systems, and discuss average numbers of impostor and genuine actions (ANIA and ANGA) as measures of the time or activity available to an impostor before detection and the burden placed on genuine users. Sugrim et al. (2019) similarly show that EER, maximum accuracy and AUC can conceal important operating-point trade-offs. They recommend richer reporting that makes the distribution of scores and the relevant false-positive operating region visible.

Evaluation design also affects reported performance. Eberz et al. (2017) demonstrate that attacker-model choices and training-data selection can substantially underestimate error rates in behavioural biometric systems. Georgiev et al. (2022) identify additional pitfalls in touch-based authentication, including small samples, device-model mixing, non-contiguous training data and the inclusion of attacker samples in training. Kapoor and Narayanan (2023) provide a broader account of data leakage and its consequences for machine-learning research. These findings motivate the use of chronological genuine-user splits, participant-disjoint impostor pools and training-only preprocessing in the present study.

The ExtraSensory dataset introduces a further construct-validity issue. It was collected for in-the-wild context recognition rather than as an authentication benchmark (Vaizman et al., 2017). Stragapede et al. (2023), in their development of BehavePassDB, explicitly identify the difficulty of separating user identity from device identity in mobile behavioural biometrics. This concern is relevant when a model is trained to distinguish one participant from other participants using data recorded on each participant's personal device. A model may exploit behavioural identity, device characteristics, sensor availability, collection conditions or a combination of these factors.

### 2.3 Research gap and study rationale

The broad proposition that temporal stabilisation or hysteresis-like decision logic has not been studied in CA is not defensible. Prior work includes dynamic trust models, dual thresholds, confidence accumulation and temporal state models. Likewise, multi-factor decision-layer comparisons have precedents in continuous biometrics.

The more limited gap addressed here concerns the incremental contribution of a score margin when combined with dwell. The reviewed literature does not establish whether a handover-inspired margin reduces state-transition instability beyond dwell alone when the upstream score stream is held constant, the mechanisms are evaluated on the same constructed identity-transition sequences, and calibration is governed by a common decision-layer FAR target. VIGIL provides a recent analytical temporal-state architecture but does not answer this particular empirical factorial question.

The study therefore does not claim universal novelty or the absence of all comparable work. Its contribution is the explicit test of this component-level question under a specified dataset, score generator, calibration rule and benchmark.

## 3. Methods

### 3.1 Study design and analysis status

The study used an offline, within-score-stream comparison of temporal decision policies. A single per-user score generator produced the authentication evidence. The decision policies were then applied to the same score sequences, so differences in state behaviour could be attributed to the downstream decision rule rather than to separate classifier fits.

The experiment evolved through an exploratory Stage 2 v1 and a subsequent v2 analysis. The v2 analysis plan was specified after the dataset and earlier exploratory results had already been examined. It was frozen before generation of the v2 score dumps, and the primary analysis criteria were not selected after observing the v2 test results. This is best described as a **re-registration of the analysis after exploratory work**, not as a prospective preregistration conducted before any access to the dataset. Prior data exposure and the exploratory phase are disclosed because prior knowledge can influence secondary-data analysis even when later analytical decisions are frozen (Baldwin et al., 2022).

The v2 score-generation run used seed 20260918 and was recorded as originating from repository commit `f42f55c`. The primary factorial analysis was specified before those score dumps were generated. A later documented correction at commit `d39ee79` changed the numerical implementation of the moving-average policy in the **secondary tuned-family analysis only**, to make its rolling mean bit-for-bit consistent with the reference implementation at exact threshold ties. The correction affected approximately 0.111% of frame decisions in the secondary moving-average analysis. It did not change the score dumps, the preregistered primary margin-by-dwell mechanism, the primary selection rule or the primary factorial results. The same later commit parameterised the primary decision criterion for the declared FAR sensitivity analyses. These changes are disclosed rather than described as an unchanged analysis codebase.

### 3.2 Dataset and participant eligibility

The study used the ExtraSensory dataset, which contains smartphone and smartwatch sensor measurements collected from 60 participants during everyday activities. The repository's dataset audit identified 377,346 observations and 225 feature columns across the 60 participant files. The original ExtraSensory collection procedure scheduled a 20-second sensor-recording session once per minute; the 20-second recording duration should not be confused with a 20-second observation cadence (Vaizman et al., 2017).

The repository's temporal audit found a median inter-observation gap of 60 seconds and a mean gap of 128.9 seconds across the dataset. Approximately 71.0% of all gaps were between 59 and 61 seconds, while 5.5% exceeded 90 seconds. For the primary experiment, a participant was eligible only if at least 95% of consecutive gaps were between 59 and 61 seconds and the participant had at least 1,500 observations. This rule yielded 31 regular-cadence participants; the remaining 29 participants were excluded from the primary analysis because their observation sequences were too fragmented or irregular for the same frame-based temporal interpretation.

The primary cohort therefore represents a selected subset of ExtraSensory rather than all 60 participants. The exclusion rule was applied at participant level and was not based on the performance of the authentication model or decision policies.

### 3.3 Feature set and score generation

The primary score generator used feature set F3, labelled `F3_NO_LOC_NO_DEVSTATE` in the repository. It includes phone-motion features (accelerometer, gyroscope and magnetometer), audio features and low-frequency ambient measurements. It excludes location features, device-state features and smartwatch features. The resulting feature set contains 119 variables according to the repository's feature-family inventory.

One Gradient Boosting classifier was trained for each enrolled participant. The model configuration used 200 estimators, learning rate 0.1, maximum depth 6, minimum split size 100, minimum leaf size 50, subsampling 0.8 and square-root feature subsampling. For a given participant, the same fitted classifier generated the score stream supplied to every decision policy. No decision policy refitted the classifier.

Each participant's genuine observations were sorted chronologically and divided into enrolment/training, calibration and test partitions in a 60:20:20 ratio. Equal timestamps were not allowed to straddle partition boundaries. The 60 participants were also partitioned by seed into disjoint impostor-fitting, impostor-calibration and impostor-test pools of 24, 12 and 24 participants respectively. The enrolled participant was excluded from their own impostor pools. Consequently, test impostors were not represented in either the fitting or calibration impostor pools.

Median imputation and robust scaling were fitted using training rows only. The pipeline did not use SMOTE. The classifier's raw decision variable was the log-odds score. A monotone empirical cumulative distribution function (ECDF), fitted on calibration scores only, was then used to normalise the score stream. The same score stream and calibration normaliser were supplied to all decision policies for that participant.

### 3.4 Controlled identity-transition benchmark

The test benchmark comprised constructed sequences of 180 frames. Each sequence contained:

1. 60 genuine-user frames;
2. 60 impostor frames;
3. 60 genuine-user recovery frames.

Each block was sampled as a contiguous run of real observations. A new segment began whenever the gap between consecutive observations exceeded 90 seconds. No interpolation, forward filling, backfilling or temporal resampling was used. Genuine and recovery blocks were selected without reusing the same source rows. Impostor blocks were drawn from the participant-disjoint test pool.

The transitions between blocks were constructed by splicing observations from different participants. They were therefore controlled identity-transition events, not naturally observed handovers or live session-takeover recordings. The primary test outputs contained 179 available sequences across the 31 eligible participants, with up to six test sequences per participant.

The dataset's approximate one-minute cadence means that one frame represents roughly one minute. A 60-frame block therefore represents approximately one hour of observations, and a complete 180-frame sequence represents approximately three hours of observation time. The exact time span varies with the source observations and the permitted gaps. All dwell parameters are consequently reported in frames, not seconds.

### 3.5 Decision policies and factorial design

The primary factorial design separated a score margin from a dwell requirement. Let (s_t) be the normalised authentication score at frame (t), (	heta) the participant-specific decision threshold, (m) the margin and (k) the dwell length.

When the current state was AUTHENTICATED, a frame qualified for rejection if:

[
s_t < 	heta - rac{m}{2}.
]

When the current state was REJECTED, a frame qualified for acceptance if:

[
s_t geq 	heta + rac{m}{2}.
]

The state changed only after (k) consecutive qualifying frames. A non-qualifying frame reset the consecutive-frame counter. All sequences began in the AUTHENTICATED state.

This construction gives four interpretable cases:

- (m=0, k=1): instantaneous thresholding;
- (m=0, k>1): dwell only;
- (m>0, k=1): a dual-threshold margin without dwell;
- (m>0, k>1): margin plus dwell.

The primary grid used margin values (m in {0, 0.05, 0.10, 0.20}) and dwell lengths (k in {1,2,3,5,10}). Only the score threshold (	heta) was tuned within each factorial cell. The margin and dwell values were fixed by the analysis plan. The term **margin plus dwell** is used for the combined mechanism because the margin and the time-to-trigger/dwell are distinct components; the combined policy should not be confused with a margin-only rule.

### 3.6 Calibration and primary selection rule

For each participant and factorial cell, candidate thresholds were evaluated on calibration sequences only. A candidate was eligible if it passed a structural reachability check and its calibration decision-layer FAR lay in the one-sided interval:

[
0.04 leq FAR_{mathrm{cal}} leq 0.05.
]

Among eligible candidates, the selection rule chose the minimum calibration FRR, followed by lower policy complexity, lower calibration FAR and then candidate-grid order as tie-breaks. If no candidate met the eligibility rule, the cell was recorded as infeasible for that participant; no substitute candidate was inserted.

The score-dump configuration contains a descriptive field inherited from an earlier configuration that refers to a symmetric tolerance interval. The score-generation stage itself did not apply a decision rule. All decision-layer selection was performed offline by the v2 analysis code using the one-sided interval specified in `PREREGISTRATION_v2.md`. The one-sided rule above is the rule used for the reported primary results.

After a threshold had been selected for every feasible ((m,k)) cell, a second calibration-only selection step chose one cell per participant for each primary policy class. The margin-plus-dwell class (`cell_H`) was the feasible cell with (m>0,k>1) having the lowest calibration FRR; the dwell-only class (`cell_D`) was the feasible cell with (m=0,k>1) having the lowest calibration FRR; and the margin-only class (`cell_M`) was the feasible cell with (m>0,k=1) having the lowest calibration FRR. Ties were resolved by smaller (m+k), then lower calibration FAR, then cell name. The primary comparisons therefore contrast calibration-selected policy classes, not one fixed margin–dwell pair across all participants. No test outcomes were used in either selection step.

The primary comparisons were margin plus dwell against (i) dwell only and (ii) margin only. The primary hypothesis required all three criteria to be met against both comparators:

1. **Stability superiority:** fewer participant-level excess transitions, assessed by paired two-sided Wilcoxon signed-rank tests with Holm correction across the two primary comparisons;
2. **FRR non-inferiority:** the upper bound of the participant-level paired 95% bootstrap confidence interval for the FRR difference had to be below +0.02;
3. **Detection-failure non-inferiority:** the upper bound of the corresponding 95% bootstrap confidence interval had to be below +0.02.

The primary claim was conjunctive: a policy was not considered to have demonstrated an overall benefit if it reduced transitions but failed the FRR or detection-failure criterion.

### 3.7 Secondary policy-family comparison

A secondary analysis compared instantaneous thresholding with nine temporal policy variants: moving average, exponentially weighted moving average (EWMA), majority vote, debounce/dwell, dual-threshold margin, margin plus dwell, dual-threshold trust accumulation, single-threshold trust accumulation and sequential probability ratio testing (SPRT). Candidate parameters were selected from calibration data only.

SPRT has a precedent in sequential score fusion for multibiometric verification (Allano et al., 2010), although that work concerns a single verification decision rather than session-level continuous authentication. This comparison is descriptive and secondary. The policy families had different parameter-grid sizes and therefore different selection opportunities. The SPRT grid was particularly large (4,725 candidate combinations), giving it the greatest opportunity for calibration-set selection optimism. Its performance is therefore not treated as a confirmatory finding or as a new primary contribution.

### 3.8 Outcome measures

Security, stability and responsiveness were assessed separately.

- **False-accept rate (FAR):** the proportion of impostor frames for which the decision state was AUTHENTICATED.
- **False-reject rate (FRR):** the proportion of genuine and recovery frames for which the decision state was REJECTED.
- **State transitions:** the number of changes between AUTHENTICATED and REJECTED within a sequence.
- **Excess transitions:** (max(n_{mathrm{transitions}}-2,0)), because a sequence with one genuine-to-impostor transition and one impostor-to-genuine recovery transition has two expected state changes.
- **Flip events:** state changes followed or preceded by another change within three frames.
- **Detection latency:** the number of frames from the genuine-to-impostor boundary until the system reached a stable rejected state, defined as three consecutive rejected frames, within the impostor block.
- **Detection failure:** failure to reach that stable rejected state before the recovery block began. Such cases were not assigned zero latency; latency was censored at the 60-frame impostor-block limit.
- **Recovery latency:** the number of frames from the impostor-to-genuine boundary until the system reached three consecutive authenticated frames.
- **Recovery failure:** failure to recover to a stable authenticated state within the 60-frame recovery block. Recovery latency was censored at the block limit in such cases.

The participant was the inferential unit. Sequence-level outcomes were averaged within participant before paired tests. This avoids treating individual frames as independent observations. It does not remove all dependence: participants share a test-impostor pool, and source observations may recur across different constructed sequences.

### 3.9 Statistical analysis and construct-validity probe

The primary paired comparisons used two-sided Wilcoxon signed-rank tests with zero differences retained using the z-split convention. Holm correction was applied across the two primary stability comparisons. Participant-level bootstrap confidence intervals were based on 2,000 resamples of paired participant differences.

A separate construct-validity probe compared the primary F3 feature set with F7, a missingness-only representation consisting of binary missing-value indicators for the same F3 columns. The F7 probe used the same participant and sequence structure but did not apply a decision layer. Its purpose was to estimate how much identity discrimination could be obtained from sensor-feature availability alone. It cannot identify whether missingness is caused by device identity, participant behaviour, operating-system differences, context or collection conditions.

## 4. Results

### 4.1 Primary factorial comparison

The primary hypothesis was not supported. Margin plus dwell did not significantly reduce excess transitions relative to either component after Holm correction. It also failed the FRR non-inferiority criterion against both comparators. The detection-failure non-inferiority criterion was met in both comparisons.

**Table 1. Primary participant-level comparisons at calibration FAR target 0.05**

| Quantity | Margin + dwell vs dwell only | Margin + dwell vs margin only |
|---|---:|---:|
| Participants paired | 30 | 24 |
| Participants without feasible margin + dwell cell | 1 | 1 |
| Participants without feasible comparator cell | 0 | 6 |
| Mean excess transitions, margin + dwell | 0.203 | 0.237 |
| Mean excess transitions, comparator | 0.332 | 0.436 |
| Mean paired difference | -0.129 | -0.199 |
| Median paired difference | 0.000 | 0.000 |
| Wilcoxon p-value | 0.475 | 0.344 |
| Holm-adjusted p-value | 0.688 | 0.688 |
| FRR difference [95% CI] | +0.074 [0.032, 0.119] | +0.030 [-0.008, 0.069] |
| Detection-failure difference [95% CI] | 0.000 [0.000, 0.000] | -0.007 [-0.021, 0.000] |
| Stability superiority criterion | Not met | Not met |
| FRR non-inferiority criterion | Not met | Not met |
| Detection-failure non-inferiority criterion | Met | Met |

Against dwell alone, 20 of 30 participants had identical excess-transition counts; six participants favoured margin plus dwell and four favoured dwell alone. Against margin alone, 13 of 24 participants tied; seven favoured margin plus dwell and four favoured margin alone. The median paired difference was zero in both comparisons. These ties, including participants with no excess transitions under either policy, indicate a floor effect in the benchmark for a substantial proportion of participants. They do not establish equivalence between the policies. In the calibration-only class selection, the chosen margin was (m=0.05) for 26 of the 30 participants with a feasible `cell_H`, and (m=0.10) for the remaining four. The selected dwell-only cell used (k=2) for 26 of 31 participants. These are selected settings, not evidence that the same fixed setting is optimal for every user.

The FRR result is important. Relative to dwell alone, margin plus dwell increased FRR by 7.4 percentage points, with a 95% confidence interval that excluded zero. Relative to margin alone, the estimated increase was 3.0 percentage points; the interval included zero but its upper bound exceeded the pre-specified +0.02 non-inferiority margin. Thus, the study did not establish that adding the margin preserves FRR at an acceptable level.

### 4.2 Factorial response surface

The factorial response surface illustrates the stability–lockout trade-off. At the primary target, instantaneous thresholding had mean excess transitions of 2.012 per sequence and FRR of 0.042. Dwell with (k=2) had mean excess transitions of 0.466 and FRR of 0.052. The margin-plus-dwell cell with (m=0.05, k=2) had mean excess transitions of 0.288 and FRR of 0.079. These are descriptive cell means: feasible participant sets differ between cells, so they are not paired causal contrasts.

**Table 2. Selected factorial cells at target FAR 0.05**

| Margin (m) | Dwell (k) | Policy class | Feasible participants | Excess transitions / sequence | FRR | Test FAR | Recovery failure |
|---:|---:|---|---:|---:|---:|---:|---:|
| 0.00 | 1 | Instantaneous | 30 | 2.012 | 0.042 | 0.043 | 0.042 |
| 0.00 | 2 | Dwell only | 29 | 0.466 | 0.052 | 0.049 | 0.044 |
| 0.00 | 3 | Dwell only | 22 | 0.194 | 0.059 | 0.062 | 0.035 |
| 0.05 | 1 | Margin only | 20 | 0.913 | 0.061 | 0.035 | 0.063 |
| 0.05 | 2 | Margin + dwell | 14 | 0.288 | 0.079 | 0.053 | 0.055 |
| 0.05 | 3 | Margin + dwell | 20 | 0.187 | 0.140 | 0.063 | 0.155 |
| 0.10 | 3 | Margin + dwell | 17 | 0.059 | 0.210 | 0.062 | 0.320 |
| 0.20 | 2 | Margin + dwell | 8 | 0.000 | 0.356 | 0.073 | 0.604 |

The most aggressive cell shown achieved zero excess transitions among eight feasible participants, but its FRR was 0.356 and its recovery-failure rate was 0.604. This demonstrates why fewer transitions cannot be interpreted independently of access security and recovery. A system that remains rejected for much of the genuine recovery period may appear stable while providing poor authentication service.

### 4.3 Secondary tuned-family comparison

All temporal policy variants reduced excess transitions relative to instantaneous thresholding in the secondary tuned-family comparison. However, the magnitude of the reduction and its cost differed. Trust accumulation with dual thresholds produced the lowest mean excess-transition count, but also had high FRR and recovery latency. SPRT showed a comparatively favourable descriptive profile, but its result remains exploratory because of its large candidate grid and unequal selection opportunity.

**Table 3. Secondary tuned-family results at target FAR 0.05**

| Policy | Feasible users | Excess transitions / sequence [95% CI] | FRR | Test FAR | Recovery failure | Censored recovery latency (frames) |
|---|---:|---:|---:|---:|---:|---:|
| Instantaneous | 30 | 2.01 [0.97, 3.31] | 0.042 | 0.043 | 0.042 | 2.7 |
| Moving average | 31 | 0.53 [0.26, 0.87] | 0.060 | 0.047 | 0.041 | 5.3 |
| EWMA | 31 | 0.52 [0.23, 0.91] | 0.067 | 0.045 | 0.041 | 6.1 |
| Majority vote | 31 | 0.43 [0.21, 0.68] | 0.048 | 0.052 | 0.041 | 3.8 |
| Debounce / dwell | 31 | 0.32 [0.12, 0.56] | 0.049 | 0.056 | 0.041 | 3.9 |
| Margin (dual threshold) | 26 | 0.40 [0.14, 0.74] | 0.083 | 0.038 | 0.103 | 7.5 |
| Margin + dwell | 30 | 0.20 [0.10, 0.31] | 0.124 | 0.059 | 0.145 | 12.0 |
| Trust model (dual threshold) | 31 | 0.04 [0.00, 0.09] | 0.172 | 0.059 | 0.138 | 19.1 |
| Trust model (single threshold) | 31 | 0.17 [0.08, 0.29] | 0.080 | 0.049 | 0.041 | 7.8 |
| SPRT | 31 | 0.32 [0.15, 0.55] | 0.036 | 0.047 | 0.035 | 2.7 |

The secondary family analysis should not be used to claim that SPRT is the best CA policy. Its 4,725-candidate grid creates a greater calibration-selection opportunity than the smaller grids used for several other policies. A fresh, separately specified test set would be required to evaluate that result confirmatorily.

The test FAR values also show that calibration to a target does not guarantee the same FAR on held-out test sequences. For example, the secondary margin-plus-dwell family had a mean test FAR of 0.059 against a calibration target of 0.05, while debounce had a mean test FAR of 0.056. This calibration-to-test drift is one reason the study describes the operating point as calibration-defined rather than claiming that all policies achieved identical test FAR.

### 4.4 Sensitivity analyses

The primary decision criterion was also evaluated at declared sensitivity targets of FAR 0.03 and 0.07. At FAR 0.03, the stability-superiority criterion was not met after Holm correction in either primary comparison, and FRR non-inferiority was not established. At FAR 0.07, the stability-superiority criterion was met against both dwell-only and margin-only (Holm-adjusted p = 0.008 for each comparison), but FRR non-inferiority still failed: the upper 95% confidence bounds for the FRR differences were +0.056 against dwell and +0.060 against margin. Detection-failure non-inferiority was met. The full conjunctive criterion was therefore not met at either sensitivity target.

These sensitivity results qualify the primary finding. At a higher target FAR, margin plus dwell reduced excess transitions more clearly, but the reduction was accompanied by an FRR cost that exceeded the pre-specified tolerance. The evidence does not support a general claim that margin plus dwell is beneficial once security and usability are considered together.

### 4.5 Score discrimination and missingness probe

The primary F3 feature set achieved mean AUC 0.990 across the 31 participants. The F7 missingness-only representation achieved mean AUC 0.758. The mean difference was 0.232, with a 95% participant-level bootstrap confidence interval of [0.191, 0.273].

This result indicates that the presence or absence of sensor-feature values carries substantial identity-discriminative information. It does not establish that missingness explains all discrimination in F3, nor does it identify whether the missingness signal arises from device identity, operating-system behaviour, participant context or data-collection patterns. The F3 model retained high discrimination despite excluding location, device-state and smartwatch features, but the dataset cannot fully separate person identity from device and collection effects.

## 5. Discussion

### 5.1 Principal finding

The primary result is that the margin did not demonstrate incremental value beyond dwell or margin alone under the specified benchmark and calibration procedure. Although the mean excess-transition differences favoured margin plus dwell, neither paired comparison met the stability-superiority criterion after multiplicity correction. The median difference was zero in both comparisons, and a large proportion of participants had tied outcomes.

The result should not be described as proof that the margin has no effect. The study was not an equivalence trial, and the large number of ties limits the information available to distinguish small differences. The appropriate conclusion is narrower: the primary analysis did not establish a statistically reliable stability advantage for margin plus dwell, and it failed the pre-specified FRR non-inferiority criterion.

The comparison with dwell alone is particularly consequential. The mean FRR increase was 7.4 percentage points, and the confidence interval excluded zero. Thus, even if the negative mean excess-transition difference suggests a possible stability benefit, that benefit was not demonstrated statistically and came with a material FRR penalty in the paired comparison. Against margin alone, the FRR estimate was also higher, and the confidence interval was too wide to establish non-inferiority.

### 5.2 Temporal persistence and the stability–lockout trade-off

The factorial response surface suggests that temporal persistence accounts for a substantial proportion of the observed reduction in excess transitions. Dwell with two consecutive frames reduced the descriptive mean excess-transition count from 2.012 under instantaneous thresholding to 0.466, with a comparatively small increase in FRR. More aggressive settings reduced transitions further in some cells, but the reductions were accompanied by higher FRR and recovery failure.

The result illustrates a general evaluation principle: state stability is not intrinsically beneficial. A decision policy can appear stable because it delays all state changes, including the transition back to authenticated status after the genuine user returns. This is why the present study reports FRR, detection failure, recovery failure and censored latency alongside transition counts. A policy should not be selected on the basis of transition count alone.

### 5.3 Relationship to prior work

The findings are consistent with the broader CA literature in which decision policies, trust accumulation and temporal evidence processing affect the relationship between security and usability. Bours and Mondal (2015), Mondal and Bours (2015, 2017) demonstrate that continuous-authentication evaluation requires more than a static classifier metric and that trust models can influence lockout and detection behaviour. Kiyani et al. (2020) show that alert and final thresholds can be integrated into a recurrent confidence process. Zeeshan et al. (2025) provide a recent example of smoothing decisions using EWMA. VIGIL (Fonseca et al., 2026) extends temporal state management through a dual-state Markov architecture and adaptive verification windows.

The present study does not claim that these approaches are inferior or that the tested margin is a substitute for their broader architectures. Instead, it isolates one design question: whether adding a margin to dwell improves state behaviour when the score stream is held fixed. The primary result suggests that the additional margin did not earn its place under the chosen experimental conditions.

The study also aligns with prior evaluation work emphasising operating points and temporal measures. Bours and Mondal (2015) proposed ANGA and ANIA to represent the amount of genuine or impostor activity before a system locks or detects an intruder. Sugrim et al. (2019) argue that summary measures such as EER and AUC can hide operating-point trade-offs. Eberz et al. (2017) and Georgiev et al. (2022) show that attacker modelling, temporal splitting and device-related factors can distort authentication performance. The present benchmark extends this concern by separating score generation from the downstream decision policy and reporting both security and temporal outcomes.

### 5.4 Implications for decision-layer design

For systems with a similarly sampled score stream, a short dwell or debounce rule is a more defensible initial stabilisation choice than assuming that a margin-plus-dwell combination will necessarily improve performance. The tested results do not support transferring a handover-inspired margin as a default addition. Designers should first establish whether the instability is sufficiently frequent to justify additional state logic and then assess whether the reduction in transitions is accompanied by increased false rejection, FAR drift or delayed recovery.

The practical implication is not a deployment threshold. The ExtraSensory sampling cadence is too coarse to support claims about real-time, sub-minute authentication response. Rather, the result is a design and evaluation recommendation: decision policies should be compared on the same score stream, calibrated using a security-relevant criterion, and evaluated with separate measures for false acceptance, false rejection, state stability and recovery.

### 5.5 Construct validity

The use of ExtraSensory provides a large, publicly available collection of in-the-wild smartphone observations, but the dataset was designed for context recognition rather than identity authentication. The high F3 AUC and the substantial F7 missingness-only AUC show that the per-user classifier can exploit more than a narrowly defined behavioural identity signal. Although location and device-state features were excluded from F3, the retained motion, audio and ambient features may still encode context, device-specific characteristics or logging patterns.

Stragapede et al. (2023) identify user–device confounding as a central issue in mobile behavioural biometrics and introduce BehavePassDB to enable more direct assessment of device bias. The current study cannot fully resolve that issue because the ExtraSensory participants used their own devices and the benchmark does not include a controlled same-device impostor condition. The F7 probe should therefore be interpreted as evidence that missingness is informative, not as proof of a specific confounding mechanism.

### 5.6 Methodological contribution and novelty boundaries

The methodological contribution lies in the combination of (i) one shared per-user score generator, (ii) chronological genuine-user partitions, (iii) participant-disjoint impostor pools, (iv) calibration-only decision selection, (v) controlled identity-transition sequences, and (vi) separate security, stability and responsiveness outcomes. These elements assemble established evaluation practices into a controlled test of a specific decision-layer component.

The paper does not claim that this framework is a new general-purpose CA evaluation standard. It also does not claim that margin, dwell, trust accumulation, smoothing or sequential testing are new. The defensible empirical contribution is the negative finding for the margin's incremental value under the defined benchmark, together with the evidence that stronger stabilisation can trade lower transition counts for higher lockout and recovery costs.

## 6. Limitations and Future Work

Several limitations constrain interpretation.

First, the ExtraSensory dataset was collected for context recognition, not authentication. The model's score may reflect participant behaviour, device characteristics, context or missing-data patterns. The F7 result confirms that missingness alone carries substantial discrimination. Future work should use a dataset designed to separate user identity from device identity, ideally with multiple participants using the same device and the same participant using multiple devices.

Second, only 31 of the 60 participants met the primary regular-cadence eligibility criterion. The primary result may not generalise to participants with fragmented observations or to continuous-authentication datasets with a different sampling process. The approximately one-minute cadence also means that the tested dwell lengths correspond to minutes rather than seconds. The experiment cannot support claims about sub-minute response or real-time deployment.

Third, the identity transitions were constructed by splicing contiguous genuine, impostor and recovery blocks. This provides a controlled test sequence but does not reproduce naturally occurring device handovers, opportunistic takeovers, shared-device use or adversarial behaviour in a live session. The results should not be presented as measured takeover-detection performance in a deployed system.

Fourth, the 31 participant-level summaries are not fully independent. Participants share a final-test impostor pool, and source observations may recur across different constructed sequences. Averaging within participant prevents frame-level pseudoreplication but does not eliminate all dependence. The relatively small participant cohort and concentration of instability in a subset of users also limit power.

Fifth, calibration FAR does not equal test FAR. The family results show measurable calibration-to-test drift for some policies. The comparison is therefore a comparison under a common calibration-defined target, not proof that every mechanism achieved identical held-out test FAR. Future work should assess alternative calibration strategies and larger independent test sets without changing the primary analysis after observing results.

Sixth, the v2 analysis followed an exploratory phase. Although the v2 decision rules were frozen before the v2 score dumps were generated, prior exposure to the dataset and earlier results means the analysis cannot be treated as a fully prospective, untouched-data preregistration. The secondary moving-average correction was also made after the original analysis freeze and is disclosed above. The primary factorial result was unaffected, but an independent replication on a new dataset would provide stronger confirmatory evidence.

Finally, the tuned-family comparison used unequal parameter-grid sizes. In particular, the SPRT family had a substantially larger candidate grid and thus greater selection opportunity. Its favourable descriptive results should not be promoted to a primary finding without a separate pre-specified evaluation and independent test data.

Future work should prioritise a same-device impostor benchmark, cross-device evaluation, a more frequent observation cadence, naturally observed transitions and an independent replication. It should also investigate whether a score stream with stronger construct validity changes the relative value of margin and dwell. New algorithms or additional policy families should not be added merely to search for a positive result; the immediate priority is to test the current conclusion under a better authentication-specific data design.

## 7. Conclusions

This study examined whether a handover-inspired score margin adds value when combined with temporal dwell in continuous smartphone authentication. Using a common per-user score generator and a calibration-defined decision-layer FAR target, the primary factorial comparison did not establish a statistically reliable reduction in excess transitions for margin plus dwell relative to either component. The policy also failed the pre-specified FRR non-inferiority criterion, most clearly against dwell alone.

The wider results show that temporal decision policies can reduce state transitions, but more aggressive stabilisation may increase false rejection, FAR drift, recovery failure or recovery latency. The missingness-only probe further demonstrates that the ExtraSensory score stream contains identity-discriminative information beyond the intended behavioural signal, limiting construct validity.

The evidence therefore does not justify treating a handover-inspired margin as a default addition to dwell in this setting. The principal contribution is a controlled, transparent comparison that demonstrates why decision-layer stability must be assessed together with security and responsiveness. The conclusion is bounded to the dataset, score generator, calibration protocol and constructed benchmark used here; it is not a universal rejection of hysteresis or temporal margins in continuous authentication.

---

## Declarations

*The following author-specific declarations are retained as verification fields rather than asserted without documentary support. They must be completed before journal submission.*


**Ethics approval:** This study is a secondary analysis of the publicly available, de-identified ExtraSensory dataset. The original data collection documentation reports institutional review-board approval and participant consent (Vaizman et al., 2017). The institutional determination applicable to this secondary analysis should be inserted here: [insert institutional ethics determination or approval reference, if required].

**Consent to participate:** No new participants were recruited or contacted for this secondary analysis. Original participant consent was obtained as reported by the dataset authors.

**Consent for publication:** Not applicable to this secondary analysis of de-identified data.

**Data availability:** The ExtraSensory dataset is publicly available from the dataset authors' repository at https://extrasensory.ucsd.edu/, subject to its stated citation conditions. The raw dataset is not included in the research code repository. The analysis code, configurations, preregistration, derived analysis outputs and manuscript materials are maintained at https://github.com/TerryBinful/contectAware. For publication, the authors should archive an immutable release and provide a persistent DOI.

**Code availability:** The project repository is https://github.com/TerryBinful/contectAware. The analysis implementation and results are located under `experiment_Files/Stage2/` and `docs/Stage2/`. The score-dump provenance and post-freeze secondary-analysis correction are documented in the repository. The exact release/commit used for the final submitted version should be inserted before submission.

**Funding:** [Insert funding statement, or state “This research received no external funding” only if confirmed.]

**Competing interests:** [Confirm and insert a declaration. Do not assume “none” without author confirmation.]

**Author contributions:** [Insert CRediT author-contribution statement after confirming the authors and their contributions.]

**Acknowledgements:** [Insert acknowledgements, or remove this section if none.]

---

## Transparency and reproducibility note

This manuscript is based on the frozen Stage 2 v2 research record and repository analyses; it has not been independently rerun in this manuscript-adaptation step. The v2 protocol was re-registered after exploratory work and before generation of the v2 score dumps. A subsequent correction affected a secondary moving-average implementation, not the primary margin-by-dwell result. The original dataset, reproducibility scripts, score-dump provenance, and code version must be reconciled with an immutable release before submission. Editorial or AI-assisted drafting does not constitute independent empirical verification; the responsible human authors must review and approve the final text and any journal-required disclosure.

## References

Aseres, A. K., Beyene, A. M., & Tegegne, L. K. (2026). Mobile touch dynamics-based user classification using machine learning and fusion techniques. *Journal of Cyber Security, 8*(1), 559–576. https://doi.org/10.32604/jcs.2026.086559

Allano, L., Dorizzi, B., & Garcia-Salicetti, S. (2010). Tuning cost and performance in multi-biometric systems: A novel and consistent view of fusion strategies based on the Sequential Probability Ratio Test (SPRT). *Pattern Recognition Letters, 31*(9), 884–890. https://doi.org/10.1016/j.patrec.2010.01.028

Chhibbar, L. D., Bhatia, A., & Wang, S. (2026). Privacy-preserving biometric continuous authentication: A comprehensive review. *Journal on Information Security, 2026*, Article 24. https://doi.org/10.1186/s13635-026-00243-9

Baldwin, J. R., Pingault, J.-B., Schoeler, T., Sallis, H. M., & Munafò, M. R. (2022). Protecting against researcher bias in secondary data analysis: Challenges and potential solutions. *European Journal of Epidemiology, 37*(1), 1–10. https://doi.org/10.1007/s10654-021-00839-0

Bours, P., & Mondal, S. (2015). Performance evaluation of continuous authentication systems. *IET Biometrics, 4*, 220–226. https://doi.org/10.1049/iet-bmt.2014.0070

Eberz, S., Rasmussen, K. B., Lenders, V., & Martinovic, I. (2017). Evaluating behavioral biometrics for continuous authentication: Challenges and metrics. In *Proceedings of the 2017 ACM Asia Conference on Computer and Communications Security* (pp. 386–399). https://doi.org/10.1145/3052973.3053032

Fonseca, A., Atreya, U., Belman, A. K., & Chen, F. S. (2026). VIGIL: Verifying identity via gated intermittent likelihoods for continuous biometric authentication. *arXiv preprint* arXiv:2607.16651. https://doi.org/10.48550/arXiv.2607.16651

Georgiev, M., Eberz, S., Turner, H., Lovisotto, G., & Martinovic, I. (2022). Common evaluation pitfalls in touch-based authentication systems. In *Proceedings of the 17th ACM Asia Conference on Computer and Communications Security* (pp. 1049–1063). https://doi.org/10.1145/3488932.3517388

Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns, 4*(9), 100804. https://doi.org/10.1016/j.patter.2023.100804

Li, Z., Liu, G., Chen, Y., Wang, Q., Zhao, X., & Zhang, Y. (2026). TCTAuth: Triple convolutional transformer-based continuous authentication on smartphones. *Applied Soft Computing, 191*, 114669. https://doi.org/10.1016/j.asoc.2026.114669

Kiyani, A. T., Lasebae, A., Ali, K., Ur Rehman, M., & Haq, B. (2020). Continuous user authentication featuring keystroke dynamics based on robust recurrent confidence model and ensemble learning approach. *IEEE Access, 8*, 156177–156189. https://doi.org/10.1109/ACCESS.2020.3019467

Mahbub, U., Komulainen, J., Ferreira, D., & Chellappa, R. (2019). Continuous authentication of smartphones based on application usage. *IEEE Transactions on Biometrics, Behavior, and Identity Science, 1*(3), 165–180. https://doi.org/10.1109/TBIOM.2019.2918307

Mondal, S., & Bours, P. (2015). A computational approach to the continuous authentication biometric system. *Information Sciences, 304*, 28–53. https://doi.org/10.1016/j.ins.2014.12.045

Mondal, S., & Bours, P. (2017). A study on continuous authentication using a combination of keystroke and mouse biometrics. *Neurocomputing, 230*, 1–22. https://doi.org/10.1016/j.neucom.2016.11.031

Roy, A., Halevi, T., & Memon, N. (2014). An HMM-based behavior modeling approach for continuous mobile authentication. In *2014 IEEE International Conference on Acoustics, Speech and Signal Processing*. https://doi.org/10.1109/ICASSP.2014.6854310

Stragapede, G., Vera-Rodriguez, R., Tolosana, R., & Morales, A. (2023). BehavePassDB: Public database for mobile behavioral biometrics and benchmark evaluation. *Pattern Recognition, 134*, 109089. https://doi.org/10.1016/j.patcog.2022.109089

Sugrim, S., Liu, C., McLean, M., & Lindqvist, J. (2019). Robust performance metrics for authentication systems. In *Proceedings of the Network and Distributed System Security Symposium (NDSS)*. https://doi.org/10.14722/ndss.2019.23351

Vaizman, Y., Ellis, K., & Lanckriet, G. (2017). Recognizing detailed human context in-the-wild from smartphones and smartwatches. *IEEE Pervasive Computing, 16*(4), 62–74. https://doi.org/10.1109/MPRV.2017.3971131

Zeeshan, N., Bakyt, M., Moradpoor, N., & La Spada, L. (2025). Continuous authentication in resource-constrained devices via biometric and environmental fusion. *Sensors, 25*(18), 5711. https://doi.org/10.3390/s25185711

3rd Generation Partnership Project. (2024). *E-UTRA; Radio Resource Control (RRC); Protocol specification* (ETSI TS 136 331 V18.2.0; 3GPP TS 36.331, Release 18). European Telecommunications Standards Institute.
