# Evidence and limitations

Evidence = what the project record or a source establishes. Interpretation = reasoning. Recommendation = what to do. Items not established are marked.

## Earlier version (v1) and why its numbers are not used
**Evidence.** An earlier pipeline reported accuracy 99.26%, FAR 0.53%, FRR 7.09% and 597 transitions with a hysteresis layer that "eliminated" oscillation. The project's audits found: closed-set impostors present in training, temporal leakage, shortcut features (location and time), preprocessing fitted on all data, metrics computed on the wrong object, and an internal arithmetic contradiction (597 transitions cannot give 567 oscillation episodes). **Recommendation.** Do not reuse v1 numbers.

## Limitations of the current study
| # | Limitation | Consequence | Mitigation or status |
|---|---|---|---|
| 1 | Constructed (spliced) identity changes | Sequences are not native changes | Native changes untested |
| 2 | Person and device confounded | Score may reflect the device or logging habits | Missingness-only AUC 0.758; not resolved |
| 3 | One score generator, one dataset | Findings may not generalise | Stated |
| 4 | Limited power for the stability criterion | Non-significant is not equivalent | CIs reported |
| 5 | Shared impostor pool, dependence between participants | CIs somewhat optimistic | Future work |
| 6 | Re-registration, not preregistration | An exploratory v1 run overlapped cohort and splits | Wording kept honest |
| 7 | Unequal selection across families | Family rankings exploratory | SPRT tuned on 4,725 candidates |
| 8 | Non-inferiority margin (+0.02) is a judgement | Conclusions depend on it | Flagged |
| 9 | Censored latencies | Recovery latency capped at 60 frames | Reported as censored |
| 10 | Full handover stack untested | Filter plus margin plus dwell not isolated | Future work |
| 11 | Cadence restriction | 31 participants with regular cadence | Stated |

## Not established
- Content of Mondal & Bours 2015 (publisher withholds it): EVIDENCE NOT ESTABLISHED IN THE PROJECT MATERIALS.
- Re-run of the tables from raw outputs: not done in this package; repository not accessible.
- Han et al. 2026 full text: record only.
- Coursework citations with no reference list (Davison & Martinsons 2016, Karapanos 2015, Shi 2021, Cao 2024, Fuentes 2018, Podapati 2025, Qahtani 2024, Quintal 2019, Ryu 2023, Wu 2020) are unidentified gaps.

## Recommendation
Resolve items 1, 2 and 3 first with a dataset that has native identity changes and device-independent scoring.
