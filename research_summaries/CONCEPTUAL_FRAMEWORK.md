# Conceptual framework

## Evidence: the pipeline layers
1. **Signal and features.** Passive contextual sensing (ExtraSensory; F3 119 features).
2. **Score generator.** One per-participant gradient-boosting classifier; log-odds mapped to [0, 1] by a monotone empirical CDF fitted on calibration data.
3. **Decision policy.** Converts a score stream into an authenticated or locked state (threshold; margin; dwell; combinations; moving average, EWMA, majority vote, debounce, trust model, SPRT).
4. **Outcomes.** Event-level: excess state transitions, FRR, FAR, recovery failure, recovery latency.

## Conceptual separations (project rule)
| Pair | Why they must not blur |
|---|---|
| Classification vs authentication | A good classifier score is not a good authentication decision. |
| Authentication performance vs temporal stability | Stability can be bought with lockout, hiding genuine-user rejection (Table 4). |
| Temporal smoothing vs decision-level improvement | Smoothing the score changes the generator; the decision layer is compared on a fixed generator. |
| Experimental evidence vs proposed future work | Untested items are listed as limitations. |

## Evidence: the comparison logic
A single score generator, a matched operating point (one-sided calibration FAR band), event-level metrics, unseen impostors, and a frozen analysis plan. Each choice answers a documented flaw: leakage and impostor-in-training (Eberz et al. 2017; Georgiev et al. 2022; Kapoor & Narayanan 2023), operating-point reporting (Sugrim et al. 2019).

## Interpretation
The unit of analysis is the decision policy, not the model. This keeps the claim narrow: the contribution is a protocol and a finding about composition, not a new mechanism.

## Recommendation
Keep the four separations visible in any write-up of this work.
