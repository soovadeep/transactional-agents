# Search Strategy, Keyword Blocks, and Database-Adapted Boolean Strings

*Companion protocol artifact for Sections 4.1–4.2.*
**Search window:** 1 January 2022 – 10 December 2026 | **Language:** English

## 1. Conceptual Keyword Blocks

- **Block A (Agent terms):**
  `"AI agent*" OR "LLM agent*" OR "agentic AI" OR "agentic system*" OR "autonomous agent*" OR "tool-using agent*" OR "computer-use agent*"`
- **Block B (Operational-deployment terms):**
  `"production" OR "deployed" OR "deployment" OR "operational" OR "live" OR "pilot" OR "launch*" OR "rollout" OR "real-world" OR "discontinued"`
- **Block C (Transaction-domain terms — Payments, Commerce, Travel):**
  - *Payments:* `"payment*" OR "refund*" OR "invoice*" OR "checkout" OR "wallet" OR "card network" OR "tokenized payment*" OR "banking"`
  - *Commerce:* `"e-commerce" OR "ecommerce" OR "shopping" OR "cart" OR "purchase*" OR "merchant" OR "retail" OR "order*"`
  - *Travel:* `"travel booking" OR "flight booking" OR "hotel booking" OR "reservation*" OR "itinerary" OR "rebooking"`
- **Block D (Supplementary safety, security, recovery, and adverse-event terms):**
  `"safety" OR "security" OR "guardrail*" OR "prompt injection" OR "authorization" OR "permission*" OR "approval" OR "human-in-the-loop" OR "spending limit*" OR "recovery" OR "reconciliation" OR "incident" OR "failure" OR "outage" OR "unauthorized"`

## 2. Query Structure

- **Primary query:** `Block A AND Block B AND Block C`
- **Secondary recall query (omits deployment label):** `Block A AND Block C` (filtered during screening for operational workflows)
- **Supplementary adverse-event/safeguard query:** `Block A AND Block C AND Block D`

## 2a. What the 13 December 2026 re-run actually ran

The re-run did not run the three queries above separately. For each database it ran the single combined string in section 3 (agent terms AND domain terms AND deployment-or-safeguard terms); the secondary recall query (agent AND domain only) was not run. Grey literature used six fixed Google queries (G1–G6; `replication/search_log/grey_screening_rerun.csv`). The original November–December 2026 searches were not logged at query level. `replication/search_log/workflow_entry_crosswalk.csv` records how each included workflow entered the corpus.

## 3. Scholarly Database Adaptations

### Scopus (`TITLE-ABS-KEY`)
```
TITLE-ABS-KEY(("AI agent*" OR "LLM agent*" OR "agentic AI" OR "autonomous agent*")
  AND ("payment*" OR "refund*" OR "checkout" OR "e-commerce" OR "shopping" OR "purchase*" OR "travel booking" OR "reservation*" OR "itinerary")
  AND ("production" OR "deployed" OR "operational" OR "pilot" OR "safety" OR "security" OR "guardrail*" OR "authorization" OR "prompt injection" OR "recovery"))
  AND PUBYEAR > 2021 AND PUBYEAR < 2027 AND LANGUAGE(english)
```

### Web of Science (`TS=`)
```
TS=(("AI agent*" OR "LLM agent*" OR "agentic AI" OR "autonomous agent*")
  AND ("payment*" OR "refund*" OR "checkout" OR "e-commerce" OR "shopping" OR "purchase*" OR "travel booking" OR "reservation*" OR "itinerary")
  AND ("production" OR "deployed" OR "operational" OR "pilot" OR "safety" OR "security" OR "guardrail*" OR "authorization" OR "prompt injection" OR "recovery"))
  AND PY=(2022-2026) AND LA=(English)
```

### ACM Digital Library (`AllField` / Abstract)
```
("AI agent" OR "LLM agent" OR "agentic AI" OR "autonomous agent")
  AND ("payment" OR "refund" OR "checkout" OR "e-commerce" OR "shopping" OR "travel booking" OR "reservation")
  AND ("deployment" OR "production" OR "safety" OR "security" OR "guardrail" OR "authorization" OR "recovery")
```
*(Publication Date filter: Jan 2022 – Dec 2026)*

### IEEE Xplore (`All Metadata`)
```
("AI agent" OR "LLM agent" OR "agentic AI" OR "autonomous agent")
  AND ("payment" OR "refund" OR "checkout" OR "e-commerce" OR "shopping" OR "travel" OR "booking" OR "reservation")
  AND ("production" OR "deployment" OR "safety" OR "security" OR "guardrail" OR "authorization" OR "prompt injection")
```
*(Year filter: 2022–2026)*

### arXiv (`cs.SE`, `cs.CR`, `cs.AI`, `cs.HC`)
```
all:("AI agent" OR "LLM agent" OR "agentic") AND all:("payment" OR "commerce" OR "checkout" OR "refund" OR "travel booking") AND all:("safety" OR "security" OR "guardrail" OR "authorization" OR "deployment")
```

## 4. Grey-Literature Search Protocol & Stopping Rule (Section 4.2)

- **Included outlet types:** Engineering blogs, developer/API documentation, corporate announcements, security incident disclosures, verifiable conference keynote transcripts/slides, official code repositories, and independent industry/technical analyses.
- **Excluded outlet types:** Anonymous posts, unverified social commentary, and vague announcements lacking an identifiable transactional workflow.
- **Stopping rule:** Fixed search engine queries adapted from Blocks A–D; screen the **first 50 ranked results per query**. Broken or paywalled links are logged as `inaccessible` at their original rank without backfilling from lower ranks.
- **Snowballing:** Backward and forward citation/link chasing from included sources and targeted follow-ups for version changes, pivots, and service closures (e.g., Odessia acquisition, Klarna May 2025 rebalancing, OpenAI Instant Checkout to ChatGPT Wallet).
