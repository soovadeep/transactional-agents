# Who Holds the Wallet? — Replication Package

Manuscript source, dataset and analysis code for the multivocal literature review
**"Who Holds the Wallet? A Multivocal Review of Authorization and Recovery Disclosures in Transactional AI Agents"**
by Apurba Bose, Sandip Nandi, Aishwarya Bose and Soovadeep Bakshi, prepared for *Information and Software Technology* (Elsevier).

- Dataset version: `v2.4` (24 core workflows, 37 sources, 38 claims, 144 assessment cells)
- Eligibility cutoff: workflows live or announced by 10 December 2026; sources checked until 17 December 2026
- Search window: 1 January 2022 – 10 December 2026

## Layout

| Path | Contents |
| :--- | :--- |
| `manuscript/who-holds-the-wallet_preprint.pdf` | Compiled manuscript (preprint, not peer reviewed). |
| `manuscript/who-holds-the-wallet_supplementary.pdf` | Supplementary material (S1–S5: guardrail mechanisms, background incidents and METR case, pilot leads, worked extraction example, search pathway of each workflow). |
| `manuscript/latex/` | Manuscript in LaTeX (`elsarticle`, `main.tex`) and figures. `supplementary.tex` is the supplementary material; `counts.tex` holds every count quoted in the text, generated from the data. All figures are TikZ; Figures 4–7 are generated from the data by the scripts below. |
| `replication/dataset/` | Seven linked CSV tables (`01_workflows` … `07_workflow_profiles`) and the same data as an Excel workbook. |
| `replication/data_dictionary.csv` | Every table and column, with key roles and allowed values. |
| `replication/reporting_checklist.csv` | Reporting checklist RC-01–RC-10 (Table 5), machine-readable. |
| `replication/search_log/` | Database and grey-literature search records, title/abstract and full-text screening decisions, and the exclusion audit. |
| `replication/coding_reliability/` | Per-coder grades for all four coding rounds (disclosure grades and workflow profiles) and the agreement statistics reported in Section 4. |
| `supplement/` | Search strategy and Boolean strings, coding guide, and checklist narrative. |

## Reproduce

Requires Python 3.9+ with pandas and openpyxl, and TeX Live with `elsarticle` (`texlive-publishers`) and TikZ.

```bash
pip install pandas openpyxl
python replication/analyze_dataset.py            # integrity checks + counts in Section 5
python replication/make_counts_tex.py            # every count quoted in the text -> manuscript/latex/counts.tex
python replication/make_selection_flow_tikz.py   # Figure 4 (selection flow)
python replication/make_heatmap_tikz.py          # Figure 5 (disclosure heatmap)
python replication/make_profile_figures_tikz.py  # Figures 6 and 7 (human intervention; failure response and evidence types)
python replication/search_log/make_exclusion_audit_sample.py   # exclusion-audit sample (fixed seed)
cd manuscript/latex && latexmk -pdf main.tex && latexmk -pdf supplementary.tex
```

## Data model

1. `01_workflows` (PK `workflow_id`) — distinct operational workflows
2. `02_observations` (PK `observation_id`, FK `workflow_id`) — dated, versioned snapshots
3. `03_sources` (PK `source_id`) — source metadata, category, peer-review status, URL
4. `04_claims` (PK `claim_id`, FK `observation_id`) — atomic claims with evidence type and control group
5. `05_evidence_links` (PK `link_id`, FKs `claim_id`, `source_id`) — claim–source links with passage locators
6. `06_assessments` (PK `assessment_id`) — disclosure grades (D/P/NR/NA) per workflow and dimension (Figure 5)
7. `07_workflow_profiles` (PK `workflow_id`) — human-intervention and failure-response profile per workflow (Figures 7–8)

Background cases (`BG-*`) and the hypothetical example (`EX-*`) are separated by `evidence_set_status` and excluded from core totals.

## Source archiving

Full source text is not redistributed where licensing restricts it. Every claim can be traced through `source_id`,
publication and access dates, passage locators and URLs in `03_sources` and `05_evidence_links`.

## License

- Code (`*.py`): MIT, see `LICENSE`.
- Data, supplement and figures: CC BY 4.0, see `LICENSE-DATA`.

## Citation

Cite the paper and this repository: https://github.com/soovadeep/transactional-agents (dataset v2.4). No DOI is issued; see `CITATION.cff`.
