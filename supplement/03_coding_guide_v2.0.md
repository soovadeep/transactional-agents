# Versioned Coding Guide (v2.0)

*Companion methodology artifact for Sections 4.3–4.5 and 4.7.*

## 1. Core Operational Workflow Eligibility (Section 4.3)
A candidate record enters **Evidence Set 1 (Core Operational Workflows)** only if all four criteria hold:
1. **AI Agent:** Software using a trained model to select actions/tools toward a goal and adapt steps from system feedback (excludes purely rule-based automation).
2. **Transactional Action:** Prepares, authorizes, executes, modifies, or reverses a payment, purchase, or travel booking (excludes read-only advice, general coding, or infrastructure ops).
3. **Named Organization & Concrete Actions:** Names an operating organization and describes specific agent actions or tool integrations.
4. **Operational State:** Documents a live production deployment, operational pilot, or discontinued operational service from an identifiable source.

### Standardized Exclusion Codes (Full-Source Screening)
- `no_identifiable_workflow`: Vague announcement or conceptual marketing without a concrete transaction workflow.
- `non_operational_context`: Sandbox demo, protocol spec, or benchmark only (routed to Evidence Set 2 if informative).
- `insufficient_agent_behavior`: Traditional deterministic automation or read-only Q&A without transactional tool use.
- `duplicate`: Exact duplicate or secondary syndication already captured under an existing `source_id` / `evidence_family_id`.
- `inaccessible`: Broken link or paywalled artifact logged at original search rank.

## 2. Five Evidence Types (Section 4.4)
Every row in `04_claims` must carry exactly one `evidence_type`:
1. **`requirement`**: Normative rule specifying what a system *must* enforce (e.g., AP2 v0.2 cryptographic mandate binding).
2. **`capability`**: Feature or safeguard a platform *supports* on paper (e.g., an announcement stating users can set spending limits).
3. **`configuration`**: Concrete setting showing a control is *enabled and parameterized* in a named live workflow (e.g., Otto's uploaded corporate travel policy and single-traveler flight limit).
4. **`execution_report`**: Observed runtime behavior, incident, or operational change (e.g., Klarna's May 2025 rebalancing back to human support; Odessia's post-acquisition closure).
5. **`outcome_claim`**: Quantitative or empirical performance/safety result with measurement method and denominators (e.g., PayPal's WebMCP sandbox speed benchmark; Klarna's first-month resolution volume).

**Rule:** Never upgrade a `capability` announcement to `configuration` or `outcome_claim`.

## 3. Control Groups (`C1`–`C5`, Section 2.3)
- **`C1`** — Input & output checks (content filters, prompt-injection classifiers, provenance checks).
- **`C2`** — Proposed-action checks (deterministic policy rules, spending/itinerary parameter validation before execution).
- **`C3`** — Access & communication limits (scoped credentials, tokenized payment cards, egress restrictions, environment isolation).
- **`C4`** — Human decisions (pre-execution customer confirmation, mid-execution operator escalation, post-execution dispute review).
- **`C5`** — Outcome verification & recovery (independent settlement checks, token revocation, cancellation, refund, disruption rebooking).

## 4. Field-Level Disclosure Codes (`06_assessments`)
- **`D` (Concrete disclosure):** Specific operational detail stated in source (verbatim passage required).
- **`P` (Partial disclosure):** High-level mention without key operational parameters (e.g., mentions approval gate but omits what details the user sees).
- **`NR` (Not reported):** Inspected sources do not report the field (`claim_id` left blank; never interpreted as proof a control is absent).
- **`NA` (Not applicable):** Field does not apply to the workflow (brief justification required).

## 5. Mandatory Evidentiary Boundaries
- **Accidental vs. adversarial:** Code operational reliability errors separately from adversarial manipulation.
- **Source-reported vs. reviewer-proposed:** Never code a theoretical risk as a documented incident.
- **Containment vs. recovery:** Stopping execution or revoking a token (`containment`) is coded separately from reversing charges or reconciling records (`recovery`).
- **Intermediate step vs. settlement:** Checkout initiation or refund submission does not establish confirmed settlement.
- **Deduplication (`evidence_family_id`):** Multiple articles repeating the same press release or incident share one `evidence_family_id` so repetition is never counted as independent confirmation.
- **Selected observation (`is_selected_observation`):** For workflows with multiple dated snapshots (e.g., Klarna `OBS-09A`/`OBS-09B`, OpenAI `OBS-10A`/`OBS-10B`), mark exactly one snapshot `True` for Table 6 cross-workflow totals.

## 6. Worked Hypothetical Example (`EX-WF-01`, Supplementary Table S4)
- **Statement:** *"Platform offers an optional feature to route refunds above a configured limit to a support operator for approval."*
- **Coding:** `workflow_id = EX-WF-01`, `record_type = hypothetical_example`, `evidence_type = capability`, `control_group = C4`, `risk_origin = reviewer_proposed`. Disclosure: approval trigger/role = `P`; displayed details, reviewer access checks, and post-approval changes = `NR`; attack/execution outcomes = `unknown`.
