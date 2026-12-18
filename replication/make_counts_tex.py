#!/usr/bin/env python3
"""Write manuscript/latex/counts.tex: every dataset count quoted in the manuscript text,
as LaTeX macros computed from the CSV tables, so the text cannot drift from the data."""
import os
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
DS = os.path.join(BASE, "dataset")
OUT = os.path.join(BASE, "..", "manuscript", "latex", "counts.tex")
R = lambda f: pd.read_csv(os.path.join(DS, f), dtype=str, keep_default_na=False)

wf, obs, src, cl, lnk, ass, prof = (R(f) for f in [
    "01_workflows.csv", "02_observations.csv", "03_sources.csv", "04_claims.csv",
    "05_evidence_links.csv", "06_assessments.csv", "07_workflow_profiles.csv"])

core = wf[wf.evidence_set_status == "included_core"]
cobs = obs[obs.workflow_id.isin(core.workflow_id)]
sel = cobs[cobs.is_selected_obs == "True"]
ccl = cl[cl.observation_id.isin(cobs.observation_id)]
csrc = src[src.evidence_set_status == "included_core"]
clnk = lnk[lnk.claim_id.isin(ccl.claim_id)]
bg = wf[wf.evidence_set_status == "background_evidence_set_2"]

m = {}
def put(name, value):
    m[name] = value

put("nWF", len(core)); put("nOrg", core.org_id.nunique()); put("nSrc", len(csrc))
put("nGrey", int((csrc.peer_reviewed != "True").sum())); put("nPeer", int((csrc.peer_reviewed == "True").sum()))
put("nEF", clnk.evidence_family_id.nunique()); put("nObs", len(cobs)); put("nClaims", len(ccl))
put("nClaimsSel", int(ccl.observation_id.isin(sel.observation_id).sum()))
put("nClaimsOther", len(ccl) - m["nClaimsSel"]); put("nBG", len(bg))
for d, k in [("payments", "Pay"), ("commerce", "Com"), ("travel", "Trv")]:
    put("nDom" + k, int((core.domain == d).sum()))
for s, k in [("production", "Prod"), ("pilot", "Pilot"), ("discontinued", "Disc")]:
    put("nSt" + k, int((sel.operating_status == s).sum()))
for e, k in [("capability", "Cap"), ("configuration", "Conf"), ("execution_report", "Exec"), ("outcome_claim", "Out"), ("requirement", "Req")]:
    put("nEv" + k, int((ccl.evidence_type == e).sum()))

# claim counts by control group: primary and any (multi-control coding)
G = {"C1": "One", "C2": "Two", "C3": "Three", "C4": "Four", "C5": "Five", "G9": "Nine"}
for g, k in G.items():
    put("nClP" + k, int((ccl.control_group == g).sum()))
    put("nClA" + k, int(ccl.control_groups_all.str.split(";").apply(lambda x: g in x).sum()))
put("nClNone", int((ccl.control_group == "none").sum()))

# workflow-level disclosure (Figure heatmap): workflows coded D or P per column
dim = {"C1_Input_Output_Guardrails": "One", "C2_Proposed_Action": "Two", "C3_Access_Tokens": "Three",
       "C4_Human_Decisions": "Four", "C5_Containment_Recovery": "Five", "G9_Eval_Safety_Evidence": "Nine"}
a = ass.merge(core[["workflow_id", "domain"]], on="workflow_id")
for d, k in dim.items():
    x = a[a.heatmap_dimension == d]
    put("nWfDP" + k, int(x.disclosure_code.isin(["D", "P"]).sum()))
    put("nWfD" + k, int((x.disclosure_code == "D").sum()))
    for dom, dk in [("payments", "Pay"), ("commerce", "Com"), ("travel", "Trv")]:
        put("nWfDP" + k + dk, int(x[x.domain == dom].disclosure_code.isin(["D", "P"]).sum()))
put("nCells", len(a)); put("nCellD", int((a.disclosure_code == "D").sum()))
put("nCellP", int((a.disclosure_code == "P").sum())); put("nCellNR", int((a.disclosure_code == "NR").sum()))

# profiles
p = prof[prof.workflow_id.isin(core.workflow_id)]
for c, k in [("hi_before_customer", "BeforeCust"), ("hi_during_customer", "DuringCust"), ("hi_during_operator", "DuringOp"),
             ("hi_after_customer", "AfterCust"), ("hi_after_operator", "AfterOp")]:
    put("nHi" + k, int((p[c] == "Y").sum()))
hi_cols = [c for c in p.columns if c.startswith("hi_")]
put("nHiNone", int((p[hi_cols] == "N").all(axis=1).sum()))
for c, k in [("fr_dispute_refund", "Dispute"), ("fr_disruption_rebooking", "Rebook"),
             ("fr_token_revocation", "Revoke"), ("fr_record_reconciliation", "Recon")]:
    put("nFr" + k + "Aware", int((p[c] == "agent_aware").sum()))
    put("nFr" + k + "Deleg", int((p[c] == "delegated").sum()))
    put("nFr" + k + "NR", int((p[c] == "NR").sum()))
for c, k in [("ap_advance_mandate", "Advance"), ("ap_final_terms", "Final"), ("ap_handback", "Handback"),
             ("ap_reapproval_on_change", "Reapproval")]:
    if c in p.columns:
        put("nAp" + k, int((p[c] == "Y").sum()))
put("nVerified", int((p.outcome_independently_verified == "Y").sum()))

# independence levels
ind = set(src.loc[src.independent_of_operator == "True", "source_id"])
j = lnk.merge(cl, on="claim_id").merge(obs, on="observation_id")
j = j[j.workflow_id.isin(core.workflow_id)]
put("nIndAny", j.loc[j.source_id.isin(ind), "workflow_id"].nunique())
put("nIndSel", j.loc[j.source_id.isin(ind) & j.observation_id.isin(sel.observation_id), "workflow_id"].nunique())
put("nFirstOnly", m["nWF"] - m["nIndAny"])
put("nSrcInd", int(csrc.source_id.isin(ind).sum()))

# sensitivity subsets (workflow level)
def subset(ids, key):
    s = a[a.workflow_id.isin(ids)]
    put("nSub" + key, len(ids))
    put("nSub" + key + "Approve", int(p[p.workflow_id.isin(ids)].hi_before_customer.eq("Y").sum()))
    for d, k in dim.items():
        put("nSub" + key + "DP" + k, int(s[s.heatmap_dimension == d].disclosure_code.isin(["D", "P"]).sum()))
subset(list(core[core.workflow_layer != "payment_network_infrastructure"].workflow_id), "NoInfra")
subset(list(core[core.workflow_layer == "end_user_workflow"].workflow_id), "EndUser")
subset(list(sel[sel.operating_status == "production"].workflow_id), "Prod")
subset(list(set(j.loc[j.source_id.isin(ind), "workflow_id"])), "Ind")
with open(OUT, "w") as f:
    f.write("%% Generated by replication/make_counts_tex.py from the dataset. Do not edit.\n")
    for k, v in m.items():
        f.write(f"\\newcommand{{\\{k}}}{{{v}}}\n")
print(f"wrote {len(m)} macros to {os.path.relpath(OUT)}")
