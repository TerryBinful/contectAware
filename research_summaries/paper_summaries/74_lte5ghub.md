# Summaries of paper read — 74

**Paper Title:** PHY Measurements (RSRP/RSRQ/SINR/RSSI) in 5G NR

**Author(s):** NOT ESTABLISHED FROM AVAILABLE EVIDENCE

**Year of publication:** 0

**Full reference (APS / Springer Basic style):** LTE5GHub, PHY measurements (RSRP/RSRQ/SINR/RSSI) in 5G NR. https://lte5ghub.com/measurements

| Record field | Value |
|---|---|
| Category | White paper / preprint / standard / book |
| Literature group | Standards and handbooks |
| Relevance tier (1 = most relevant) | 5 |
| Role in this study | Mention (practitioner source for typical TTT values) |
| Evidence level of this summary | Full text read |
| Verification source | https://lte5ghub.com/measurements |
| Reference status | Partially verified — see notes |

**Citation discrepancies against project materials:** The clue gives a shortened/descriptive title rather than the fetched page title. The supplied text does not establish authors, a publication year beyond the clue's n.d., a scholarly venue, or a DOI. Non-academic web resource; author/date NOT ESTABLISHED. Recommend replacing with 3GPP TS 38.215 in the manuscript.

## Summary

Answers are written in the author's own words from the source named above. Statements marked [Reviewer assessment] are interpretation, not claims made by the paper's authors. Where the summary rests on an abstract only, deeper detail is NOT ESTABLISHED FROM AVAILABLE EVIDENCE.

**1. What did the authors set out to do?**

The page sets out to explain the measurement quantities a 5G NR UE reports and how configuration determines measurement filtering, event evaluation, and reporting. It also aims to clarify practical interactions among A3, hysteresis, and timeToTrigger.

**2. Considering what the authors did, how did they achieve what they set out to do?**

It explains the 3GPP measurement framework through definitions, configuration descriptions, event inequalities, and worked examples. The supplied text reports no dataset-based or experimental evaluation.

**3. What novel approach did the authors use in their work? Or did the authors use an existing technique of which they improved?**

The page presents standards-based explanatory material and practitioner interpretation; it does not claim a novel algorithm or an improvement over an existing authentication technique. Its treatment of hysteresis and persistence is relevant background, but it is not framed as a contribution to authentication decision policies.

**4. What are the gaps?**

[Reviewer assessment] The supplied text does not provide empirical validation, so it cannot establish how well the described settings perform in practice. It also does not evaluate authentication, smartphone context data, or the ExtraSensory dataset.

**5. If it was a review paper, how can you extend the paper?**

Not applicable (not a review paper).

**6. What are the limitations of their approach? How can you improve upon these limitations?**

[Reviewer assessment] The account is useful for understanding configured radio-event logic, but the supplied text does not demonstrate that its illustrative settings generalise across devices or deployment conditions. Validation across implementations and measured scenarios would strengthen the guidance; authentication-specific evaluation would be needed before applying it to this study's domain.

**7. What are the strengths of the paper?**

[Reviewer assessment] The page's strength is its technical detail: it connects measurement configuration, filtering, event inequalities, hysteresis, and timeToTrigger with worked examples. This makes it useful practitioner background for temporal persistence concepts, although it does not establish research impact or authentication performance.

**8. What are the weaknesses of the paper?**

[Reviewer assessment] The source is not an empirical study of context-based continuous authentication, and its 5G mobility setting differs from this study's decision-layer problem. The supplied text also does not establish peer-review status or provide experimental evidence.

**9. Additional comments (if any) that you would like to provide to the paper.**

The page is relevant by analogy: A3 event triggering combines a margin (hysteresis), persistence over time (timeToTrigger), and filtered measurements, which are concepts that can inform comparison with dwell/persistence, hysteresis-margin, and EWMA policies. It does not discuss trust models, SPRT, continuous authentication, or ExtraSensory, so it should be cited as practitioner background rather than evidence for authentication results.

**10. What are the paper's areas for improvement? / How can the paper be improved?**

[Reviewer assessment] To better support this study's review, the source could be complemented with peer-reviewed authentication studies that define and evaluate dwell, hysteresis, EWMA, trust, and SPRT decision policies on ExtraSensory or comparable data. The page itself would be more directly applicable if it explicitly distinguished radio-measurement persistence from authentication decision persistence and discussed the limits of that analogy.
