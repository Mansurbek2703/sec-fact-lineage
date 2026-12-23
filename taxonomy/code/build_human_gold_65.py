"""Final human-adjudicated gold for the 65 double-annotated rows, and accuracy of model and auto labels against it."""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = os.path.join(BASE, "human", "done")
rd = lambda w: pd.read_excel(os.path.join(H, f"human_annotate_65_annotator{w}_DONE.xlsx"), sheet_name="annotate", dtype=str).fillna("").set_index("gold_id")
A, B = rd("A"), rd("B")
J = pd.read_excel(os.path.join(H, "adjudication_AB_DONE.xlsx"), dtype=str).fillna("").set_index("gold_id")
M = pd.read_csv(os.path.join(BASE, "gold", "gold_set_v1_model_labels.csv"), dtype=str, keep_default_na=False).set_index("gold_id")
F = ["primary", "secondary", "c6_subtype", "c7_subtype", "irregularity", "evidence_type", "evidence_quote", "evidence_location", "confidence"]
srcA = {"primary": "gold_primary", "secondary": "gold_secondary", "c6_subtype": "gold_c6_subtype", "c7_subtype": "c7_subtype",
        "irregularity": "gold_irregularity", "evidence_type": "gold_evidence_type", "evidence_quote": "gold_evidence_quote",
        "evidence_location": "gold_evidence_location", "confidence": "gold_confidence"}
rows = []
for g in sorted(A.index):
    a, b = A.at[g, "gold_primary"].strip(), B.at[g, "gold_primary"].strip()
    r = {"gold_id": g, "A_primary": a, "B_primary": b}
    if a == b:
        for f in F: r[f"final_{f}"] = A.at[g, srcA[f]]
        r["final_source"] = "A=B"
        if A.at[g, "gold_c6_subtype"] != B.at[g, "gold_c6_subtype"] or A.at[g, "gold_irregularity"] != B.at[g, "gold_irregularity"]:
            r["final_source"] = "A=B (primary); subfield differs, A kept"
    else:
        for f in F: r[f"final_{f}"] = J.at[g, f"final_{f}"]
        r["final_source"] = "adjudicated:" + J.at[g, "resolution"]
    r["model_primary"] = M.at[g, "gold_primary"]; r["auto_primary"] = M.at[g, "auto_primary"] or "none"
    r["auto_rule"] = M.at[g, "auto_rule"]; r["auto_confidence"] = M.at[g, "auto_confidence"]
    for c in ["company", "concept", "period", "old_value", "new_value", "adj_value", "new_form", "new_filed"]:
        r[c] = A.at[g, c]
    rows.append(r)
G = pd.DataFrame(rows)
G["label_source"] = "HUMAN_ADJUDICATED"
G.to_csv(os.path.join(BASE, "gold", "gold_human_65_v1.csv"), index=False)

def kappa(x, y):
    x, y = np.asarray(x), np.asarray(y); cats = sorted(set(x) | set(y))
    po = (x == y).mean(); pe = sum((x == c).mean() * (y == c).mean() for c in cats)
    return (po - pe) / (1 - pe), po
y = G.final_primary
out = ["# Human-adjudicated gold (65 rows) and label accuracy", "",
       "Gold = A and B consensus where they agree (60 rows), joint adjudication where they differ (5 rows).", "",
       "| labeller | accuracy vs gold | Cohen's κ vs gold | macro-F1 |", "|---|---|---|---|"]
def macro_f1(t, p):
    fs = []
    for c in sorted(set(t)):
        tp = ((p == c) & (t == c)).sum(); fp = ((p == c) & (t != c)).sum(); fn = ((p != c) & (t == c)).sum()
        fs.append(0 if tp == 0 else 2 * tp / (2 * tp + fp + fn))
    return np.mean(fs)
for name, p in [("Human A", G.A_primary), ("Human B", G.B_primary), ("Claude model", G.model_primary), ("ANTV-R0 auto", G.auto_primary)]:
    k, po = kappa(y, p)
    out.append(f"| {name} | {po*100:.1f}% ({int(round(po*65))}/65) | {k:.3f} | {macro_f1(y.values, p.values):.3f} |")
out += ["", "## Gold class distribution", "", "| class | n |", "|---|---|"]
for c, n in y.value_counts().items(): out.append(f"| {c} | {n} |")
out += ["", "## Auto accuracy by auto confidence", "", "| auto_confidence | n | correct |", "|---|---|---|"]
for c, g in G.groupby("auto_confidence"):
    out.append(f"| {c} | {len(g)} | {(g.auto_primary==g.final_primary).sum()} ({100*(g.auto_primary==g.final_primary).mean():.0f}%) |")
wrongM = G[G.model_primary != y]
out += ["", f"## Model errors ({len(wrongM)})", "", "| gold_id | gold | model |", "|---|---|---|"]
for r in wrongM.itertuples(): out.append(f"| {r.gold_id} | {r.final_primary} | {r.model_primary} |")
cm = pd.crosstab(G.auto_primary, y)
out += ["", "## Auto vs gold (rows = auto, columns = gold)", "", "| auto \\ gold | " + " | ".join(cm.columns) + " |", "|---" * (len(cm.columns) + 1) + "|"]
for r in cm.index: out.append(f"| {r} | " + " | ".join(str(v) for v in cm.loc[r]) + " |")
open(os.path.join(BASE, "human", "GOLD_65_RESULTS.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
