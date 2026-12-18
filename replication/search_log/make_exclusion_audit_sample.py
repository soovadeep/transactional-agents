"""Draw a stratified random sample of AI-excluded records for human audit.

Strata: scholarly track (by exclusion_code) and grey track (by exclusion_code),
allocated proportionally (largest remainder). Seed fixed for reproducibility.
Output: exclusion_audit_sample.csv (blind: AI reason not included).
"""
import csv, random, urllib.parse
from pathlib import Path
from collections import defaultdict

HERE = Path(__file__).parent
SEED, N_DB, N_GREY = 20261214, 65, 35

def alloc(groups, n):
    tot = sum(len(v) for v in groups.values())
    raw = {k: n * len(v) / tot for k, v in groups.items()}
    out = {k: int(r) for k, r in raw.items()}
    for k in sorted(raw, key=lambda k: raw[k] - out[k], reverse=True)[: n - sum(out.values())]:
        out[k] += 1
    return out

def draw(rows, n, rng):
    g = defaultdict(list)
    for r in rows:
        g[r["exclusion_code"]].append(r)
    picks = []
    for k, m in sorted(alloc(g, n).items()):
        picks += rng.sample(sorted(g[k], key=lambda r: r["_id"]), m)
    return picks

rng = random.Random(SEED)
db = [r for r in csv.DictReader(open(HERE / "screening_rerun.csv")) if r["decision"] == "exclude"]
for r in db:
    r["_id"] = f'{r["database"]}:{r["source_id"]}'
grey = [r for r in csv.DictReader(open(HERE / "grey_screening_rerun.csv")) if r["decision"] == "exclude"]
for r in grey:
    r["_id"] = f'{r["query_id"]}:{r["rank"]}'

out = []
for r in draw(db, N_DB, rng):
    if r["database"] == "arXiv":
        link = "https://arxiv.org/abs/" + r["source_id"]
    else:
        link = "https://scholar.google.com/scholar?q=" + urllib.parse.quote(r["title"])
    out.append(dict(audit_id="", track="scholarly", record_ref=r["_id"], title=r["title"], where=r["database"], link=link, ai_exclusion_code=r["exclusion_code"]))
for r in draw(grey, N_GREY, rng):
    link = "https://www.google.com/search?q=" + urllib.parse.quote(f'"{r["title"]}" site:{r["domain"]}')
    out.append(dict(audit_id="", track="grey", record_ref=r["_id"], title=r["title"], where=r["domain"], link=link, ai_exclusion_code=r["exclusion_code"]))
rng.shuffle(out)
for i, r in enumerate(out, 1):
    r["audit_id"] = f"AU-{i:03d}"
with open(HERE / "exclusion_audit_sample.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]) + ["human_decision", "human_note", "auditor"])
    w.writeheader()
    for r in out:
        w.writerow(r)
print(len(out), "records;", len(db), "db excluded;", len(grey), "grey excluded")
