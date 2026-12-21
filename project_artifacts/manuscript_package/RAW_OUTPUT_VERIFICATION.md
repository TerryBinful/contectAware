# Verification of manuscript numbers against repository outputs

Source: `experiment_Files/Stage2/results/mechanism_comparison_v2/analysis/` on `main` (commit 34e10f0), read on 2026-12-07. Earlier QA only checked internal consistency; this checks against the raw CSVs.

| Manuscript item | Raw file | Result |
|---|---|---|
| Table 1: excess transitions H vs D 0.203 vs 0.332; H vs M 0.237 vs 0.436 | primary/primary_tests.csv | Match (0.2028/0.3322; 0.2368/0.4361) |
| Holm p 0.688 for both comparisons | primary/primary_tests.csv | Match (0.6876) |
| FRR difference H vs D +0.074 [0.032, 0.119]; H vs M +0.030 [-0.008, 0.069] | primary/primary_tests.csv | Match |
| n paired 30 and 24 | primary/primary_tests.csv | Match |
| Table 4: excess, FRR, recovery failure, censored latency for all ten families | families/mechanism_metrics.csv | Match to the printed precision (point estimates compared; the bootstrap intervals were not re-compared line by line) |
| Test FAR above 0.05 in 13 of 17 feasible cells at target 0.05 | factorial/response_surface.csv | Match (13 of 17) |

Not re-checked here: Table 2 and Tables S1 to S4 (FAR 0.03 and 0.07 outputs), Table 5 (paired differences), Table 6 and the F3/F7 AUC values. These remain verified only against the draft.

Note: the repository also holds `docs/Stage2/14_PAPER_DRAFT_v3_RECONCILED.md` (about 4,500 words), which is newer than the v2 draft the manuscript was built from. It was not reconciled with the manuscript in this pass, and it uses the word "preregistered", which the manuscript deliberately avoids.

## Addendum: further checks against the frozen outputs

These items were previously listed as not re-checked. They were recomputed from the frozen analysis output files.

- Ties in Section 4.2: 20 of 30 tied against dwell only (6 favour margin + dwell, 4 favour dwell); 13 of 24 tied against margin only (7 and 4). Matches.
- 124 of 173 instantaneous test sequences with no excess transition. Matches.
- 20 of 30 participants had any excess transition, so 10 had none; top-five share 65.6% (generated table). Matches.
- AUC fell for 30 participants, unchanged for 1, rose for 0. Matches.
- No-SPRT subset contains 25 participants. Matches.
- Table 2 matches the generated response-surface table row by row.
- Rank correlations 0.84, 0.89, 0.81, 0.89 match the generated rank table (quoted, not recomputed).
