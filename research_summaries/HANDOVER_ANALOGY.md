# The handover analogy

## Evidence: the 3GPP conditions
In 3GPP TS 38.331 (V15.1.0, clauses 5.5.3.2, 5.5.4.1, 5.5.4.4), an Event A3 condition is entered when the neighbour measurement exceeds the serving measurement by an offset plus hysteresis, and left when it falls below by that offset minus hysteresis. Entering must hold for a time-to-trigger, with allowed values from 0 ms to 5120 ms (maximum 5.12 s). Measurements are first smoothed by a Layer-3 exponential filter. The cited release is the CASTLE mirror; confirm the current official release before submission.

## What transfers
| Handover concept | Authentication counterpart | Status |
|---|---|---|
| Hysteresis (separate enter and leave levels) | Margin around the threshold | Transfers structurally |
| Time-to-trigger | Dwell: k consecutive frames | Transfers structurally |
| Layer-3 filter | EWMA or moving average | Transfers; compared as a separate family |

## What does not transfer
1. **Time scale.** Handover time-to-trigger is 160-320 ms typically and at most 5.12 s. ExtraSensory frames are about 60 s apart, so a two-frame dwell is about 120 s, roughly 23 times the standard's maximum. Persistence of this length is a different design problem.
2. **Comparison geometry.** Handover compares two noisy measurements (serving and neighbour). Authentication compares one score with a threshold.
3. **Cost asymmetry.** A late handover degrades throughput; a late authentication lock lets an impostor use the phone, and an unnecessary lock locks the owner out. These costs differ.

## Interpretation
The analogy gives a vocabulary and a design family, not a justification. It must be tested against simpler mechanisms, and in this benchmark the composition does not beat its components (Holm p 0.688).

## Recommendation
Describe the margin and dwell as "handover-inspired", cite the standard for the definitions, and state the three non-transfers explicitly.
