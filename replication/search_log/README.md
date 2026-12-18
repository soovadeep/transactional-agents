# Search and screening records

Search window: 1 January 2022 – 10 December 2026. Searches run on 13 December 2026.

| File | Contents |
| :--- | :--- |
| `search_log_rerun.csv` | One row per database: query, filters, run date, records retrieved. |
| `screening_rerun.csv` | All 475 database records with duplicate flag, title/abstract decision, exclusion code and reason. |
| `grey_screening_rerun.csv` | All 277 Google results (six fixed queries G1–G6, first five pages each) with decision, code and reason. |
| `fulltext_screening_rerun.csv` | The 29 records assessed at full text, with eligibility criteria and decision. |
| `exclusion_audit_sample.csv` | 100 AI-excluded records re-screened blind by an author, with the full-text check of flagged records. |
| `make_exclusion_audit_sample.py` | Draws the stratified audit sample (fixed seed). |

Title/abstract and grey-literature screening used an AI pre-screen; every inclusion, flagged record and full-text decision was checked by an author.

Exclusion codes follow the coding guide (`supplement/03_coding_guide_v2.0.md`), plus `off_topic`, `not_primary_study`, `excluded_outlet`, `known_core_workflow` and `candidate_to_fulltext` at the screening stages.
| `workflow_entry_crosswalk.csv` | How each included workflow entered the corpus, and whether the 13 December re-run retrieved it (with record references). |
