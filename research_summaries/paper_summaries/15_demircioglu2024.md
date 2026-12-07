# Summaries of paper read — 15

**Paper Title:** Applying oversampling before cross-validation will lead to high bias in radiomics

**Author(s):** Aydin Demircioğlu

**Year of publication:** 2024

**Full reference (APS / Springer Basic style):** A. Demircioğlu, Applying oversampling before cross-validation will lead to high bias in radiomics. Sci. Rep. 14, 11563 (2024). https://doi.org/10.1038/s41598-024-62585-z

| Record field | Value |
|---|---|
| Category | Research paper (peer-reviewed) |
| Literature group | Leakage, statistics and reproducibility |
| Relevance tier (1 = most relevant) | 3 |
| Role in this study | Experiment (oversampling-before-split bias) |
| Evidence level of this summary | Full text read |
| Verification source | https://www.nature.com/articles/s41598-024-62585-z |
| Reference status | Verified |

**Citation discrepancies against project materials:** The clue gives a different title: “Bias in machine learning studies with oversampling and simplified cross-validation”; the verified title is “Applying oversampling before cross-validation will lead to high bias in radiomics.” Author, year, venue, volume and article number match. Project drafts carried an incorrect title; corrected.

## Summary

Answers are written in the author's own words from the source named above. Statements marked [Reviewer assessment] are interpretation, not claims made by the paper's authors. Where the summary rests on an abstract only, deeper detail is NOT ESTABLISHED FROM AVAILABLE EVIDENCE.

**1. What did the authors set out to do?**

The author set out to estimate how much bias arises when resampling is applied before cross-validation rather than only to the training data. The study also examined whether the bias affects calibration and whether its magnitude is associated with class imbalance.

**2. Considering what the authors did, how did they achieve what they set out to do?**

The author compared correct and incorrect resampling protocols across 15 radiomic datasets using repeated stratified five-fold cross-validation, and evaluated predictive and calibration metrics. A separate simulation with randomly generated data tested whether the leakage effect could also produce apparently strong performance when no genuine predictive signal was expected.

**3. What novel approach did the authors use in their work? Or did the authors use an existing technique of which they improved?**

The paper frames its contribution as measuring the extent of an existing methodological error, not as introducing a new resampling technique. The empirical comparison across datasets and the simulation provide a radiomics-focused quantification of the problem; the underlying principle that test data should not be used in training is not presented as new.

**4. What are the gaps?**

[Reviewer assessment] The analysis is limited to binary outcomes, five-fold cross-validation, 15 collected radiomic datasets and a selected set of resampling methods. The author also notes that normalisation was performed upfront, creating another form of leakage, and that results may depend on the dataset and modelling choices. These boundaries mean the results should not be assumed to quantify bias identically for other domains or validation designs.

**5. If it was a review paper, how can you extend the paper?**

Not applicable (not a review paper).

**6. What are the limitations of their approach? How can you improve upon these limitations?**

[Reviewer assessment] The selected datasets and methods constrain how broadly the measured bias can be generalised, and upfront normalisation may complicate interpretation even though the paper says it would affect methods similarly. Broader evaluation across outcome types, resampling algorithms, datasets and validation schemes could clarify generalisability; preprocessing should also be confined to training folds to avoid the acknowledged additional leakage.

**7. What are the strengths of the paper?**

[Reviewer assessment] The paper addresses an important and preventable source of inflated model performance, and compares both predictive performance and calibration rather than relying on a single metric. Its use of multiple radiomic datasets alongside a random-outcome simulation strengthens the methodological case that leakage can create misleadingly favourable results.

**8. What are the weaknesses of the paper?**

[Reviewer assessment] The empirical scope is restricted, so the results do not establish the size of the effect for all machine-learning domains or validation protocols. There is also a numerical inconsistency in the supplied text: the results section gives a Brier-score bias of up to −0.184, whereas the discussion describes a bias of up to −0.14. This should be reconciled for clarity.

**9. Additional comments (if any) that you would like to provide to the paper.**

The paper is not a study of continuous smartphone authentication, the ExtraSensory dataset or temporal decision policies such as dwell, hysteresis, EWMA, trust models or SPRT. Its relevance is methodological: any evaluation of such policies should keep test data isolated from training and preprocessing, so that validation does not overstate performance. The paper does not test or compare those decision-layer methods.

**10. What are the paper's areas for improvement? / How can the paper be improved?**

[Reviewer assessment] The paper could make its scope boundaries more explicit when interpreting the findings beyond radiomics and reconcile the differing Brier-score figures in the results and discussion. Further studies could assess whether the observed leakage effects hold across additional datasets, outcome types, resampling techniques and validation schemes.
