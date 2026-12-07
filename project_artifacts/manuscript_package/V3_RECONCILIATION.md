# Reconciliation of the manuscript with the v3 draft

Source: `docs/Stage2/14_PAPER_DRAFT_v3_RECONCILED.md` on `main` (commit 34e10f0). The manuscript `Manuscript_JINS_Handover_Margin_v3.docx` replaces the one built from the v2 draft. The earlier build is kept in `superseded_v2/`.

## Wording reconciled
| v3 wording | Manuscript wording | Reason |
|---|---|---|
| "preregistered" hypothesis, bound, interval, claim | "pre-specified" | An earlier exploratory run overlapped the cohort, splits and impostor pools, so this is a re-registration, not a preregistration in the strict sense |
| "The preregistered factorial comparison" | "The factorial comparison, specified in a frozen analysis plan" | Same |
| Section 3.8 | States the frozen plan or re-registration status, names the repository file PREREGISTRATION_v2, and cites Baldwin et al. 2022 on researcher bias | Honest status |
| Null result | Adds: a non-significant stability difference is not evidence of equivalence; the result is read as no demonstrated advantage | Project rule |
| Mondal and Bours 2015 | Adds: characterisation rests on the published abstract; full text not accessed | Abstract-level evidence only |

## Numbers and references corrected
- Moving average row of the family table: v3 gave FRR 0.058 and latency 5.0; the repository output gives 0.060 and 5.3. The manuscript uses the repository values.
- Georgiev et al. 2022: v3 gives DOI 10.1145/3488932.3517401; Crossref gives 10.1145/3488932.3517388 (pp. 1049-1063). The manuscript uses 3517388.
- Citations added in the text to match the v3 reference list (it had none in the body), plus 3GPP TS 38.331 for the handover definition. 13 references are cited.
- Figures are now the repository's rendered figures (300 dpi, 85 mm) rather than redrawn ones. Figures are numbered by order of appearance (v3 Figure 5 is now Figure 1).

## Checked against repository outputs
Table 2 (surface cells), the primary paired test, the family table (point estimates) and the F3/F7 AUC means. Not re-checked: tie counts in Section 4.2 (20 of 30, 13 of 24), the 124 of 173 and 65.6% concentration figures, the AUC-fell-for-30 count, rank correlations and the 25-participant subset.

## Still open
Authors, declarations, ethics and AI-use statement; public release of the repository; 3GPP release; Additional file 1 is carried over from the v2 build and was not regenerated.
