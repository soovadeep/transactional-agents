# Coding reliability

Final disclosure grades are in `../dataset/06_assessments.csv`. These files hold the independent grades behind them.

| Round | Cells | Workflows | Files | Agreement | Cohen's kappa | Weighted kappa |
| :--- | ---: | :--- | :--- | ---: | ---: | ---: |
| 1 | 78 | WF-01..WF-13 | `round1_agreement.csv` | 69/78 | 0.76 (95% CI 0.62–0.88) | 0.83 |
| 2 | 48 | WF-14..WF-21 | `round2_agreement.csv` | 37/48 | 0.55 | 0.67 |
| 3 | 6 | WF-22 | `round3_agreement.csv` | 6/6 | — | — |
| 6 | 12 | WF-23, WF-24 | `round6_agreement.csv` | 11/12 | — | — |
| Pooled | 144 | all | | 123/144 | 0.70 | 0.78 |

**Workflow profiles (Figures 7–8, `../dataset/07_workflow_profiles.csv`).** Round 4: both coders coded all 22 workflows × 9 fields blind (`round4_profiles_agreement.csv`): 185/198 agree, kappa 0.90 (intervention fields 99/110, kappa 0.72; failure-response fields 86/88, kappa 0.89). The 13 disagreements were resolved by consensus; `previous_code` is the profile before round 4 (reconstructed from the original figures for WF-01..13, AI-drafted and author-checked for WF-14..22).

**Round 6 (WF-23, WF-24).** Both coders coded the 12 grades, 18 profile fields and (in round 5) 8 timing fields blind. Grades: 11/12 agree; the one disagreement (WF-24 C3, NR vs P) was resolved to P, consistent with WF-14, where payment through Stripe Link is also coded P. Profiles: 18/18 agree (`round6_profiles_agreement.csv`).

**Approval timing (round 5, `round5_timing_agreement.csv`).** Both coders coded the four `ap_*` fields blind for 24 workflows (WF-01..WF-24): 91/96 agree, kappa 0.80. The 5 disagreements (WF-03 handback, WF-06 final terms, WF-08 advance mandate, WF-18 handback, WF-21 final terms) were resolved by consensus, all to Y; WF-23 and WF-24 are included.

Both coders graded blind from the same sources. Weighted kappa uses linear weights on NR < P < D.
All disagreements were between adjacent codes and were resolved by discussion between the two coders.

`ai_check` (rounds 2, 3 and 6) holds grades from a generative AI model (Claude Opus 5.5) recorded for transparency only; they did not enter the final grades.
