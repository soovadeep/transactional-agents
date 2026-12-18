# Replication package (dataset v2.4)

- `dataset/` — seven CSV tables and `transactional_agents_dataset_v2.4.xlsx` (same data, one tab per table).
- `data_dictionary.csv` — schema for all seven tables.
- `reporting_checklist.csv` — checklist RC-01–RC-10 (Table 5).
- `analyze_dataset.py` — checks primary/foreign keys and reproduces the Section 5 counts and Figure 5 totals.
- `make_selection_flow_tikz.py`, `make_heatmap_tikz.py`, `make_profile_figures_tikz.py` — regenerate Figures 5–8 from the data.
- `search_log/` — search and screening records (see its README).
- `coding_reliability/` — per-coder grades and agreement (see its README).

```bash
python analyze_dataset.py
```
