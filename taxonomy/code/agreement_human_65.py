"""Agreement on the 65 double-annotated rows: human A, human B, Claude model labels, ANTV-R0 auto labels."""
import os, numpy as np, pandas as pd
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rd = lambda w: pd.read_excel(os.path.join(BASE, "human", "done", f"human_annotate_65_annotator{w}_DONE.xlsx"),
                             sheet_name="annotate", dtype=str).fillna("")
A, B = rd("A"), rd("B")
M = pd.read_csv(os.path.join(BASE, "gold", "gold_set_v1_model_labels.csv"), dtype=str, keep_default_na=False)
M = M[M.gold_id.isin(A.gold_id)].set_index("gold_id")
A = A.set_index("gold_id"); B = B.set_index("gold_id")
ids = sorted(A.index); assert set(ids) == set(B.index) == set(M.index) and len(ids) == 65
L = {"A": A.loc[ids, "gold_primary"].str.strip(), "B": B.loc[ids, "gold_primary"].str.strip(),
     "Model": M.loc[ids, "gold_primary"], "Auto": M.loc[ids, "auto_primary"].replace("", "none")}

def kappa(x, y):
    x, y = np.asarray(x), np.asarray(y); cats = sorted(set(x) | set(y))
    po = (x == y).mean(); pe = sum((x == c).mean() * (y == c).mean() for c in cats)
    return (po - pe) / (1 - pe) if pe < 1 else 1.0, po
def boot(x, y, n=2000, seed=0):
    r = np.random.default_rng(seed); x, y = np.asarray(x), np.asarray(y); k = []
    for _ in range(n):
        i = r.integers(0, len(x), len(x)); k.append(kappa(x[i], y[i])[0])
    return np.percentile(k, [2.5, 97.5])
def fleiss(cols):
    cats = sorted(set().union(*[set(c) for c in cols])); n = len(cols)
    T = np.array([[sum(c.iloc[i] == k for c in cols) for k in cats] for i in range(len(cols[0]))])
    P = ((T * (T - 1)).sum(1) / (n * (n - 1))).mean(); pj = T.sum(0) / T.sum(); Pe = (pj ** 2).sum()
    return (P - Pe) / (1 - Pe)

out = ["# Agreement on the 65 double-annotated rows", "",
       "A and B are human annotators (blind). Model = Claude Opus 5.5 silver labels. Auto = ANTV-R0 rules.", "",
       "## Primary class (C0–C8, X)", "", "| pair | raw agreement | Cohen's κ | 95% CI (bootstrap) |", "|---|---|---|---|"]
res = {}
for a, b in [("A", "B"), ("A", "Model"), ("B", "Model"), ("A", "Auto"), ("B", "Auto"), ("Model", "Auto")]:
    k, po = kappa(L[a], L[b]); lo, hi = boot(L[a], L[b]); res[(a, b)] = (k, po)
    out.append(f"| {a}–{b} | {po*100:.1f}% ({int(round(po*65))}/65) | {k:.3f} | [{lo:.2f}, {hi:.2f}] |")
out += ["", f"Fleiss' κ (A, B, Model): {fleiss([L['A'], L['B'], L['Model']]):.3f}", ""]
agreeAB = L["A"] == L["B"]
consensus = L["A"].where(agreeAB)
cm = (consensus[agreeAB] == L["Model"][agreeAB])
out.append(f"Where A and B agree ({agreeAB.sum()} rows), the model matches them in {cm.sum()} ({100*cm.mean():.1f}%).")
ca = consensus[agreeAB] == L["Auto"][agreeAB]
out.append(f"Auto rules match the A=B consensus in {ca.sum()} of {agreeAB.sum()} ({100*ca.mean():.1f}%).")
# C6 subtype and irregularity where both humans say C6
both6 = (L["A"] == "C6") & (L["B"] == "C6")
sa = A.loc[ids, "gold_c6_subtype"][both6]; sb = B.loc[ids, "gold_c6_subtype"][both6]
ia = A.loc[ids, "gold_irregularity"][both6]; ib = B.loc[ids, "gold_irregularity"][both6]
out += ["", "## Within rows both humans call C6", "",
        f"- C6 subtype (C6a/C6b): agreement {(sa==sb).sum()}/{both6.sum()}, κ = {kappa(sa,sb)[0]:.3f}",
        f"- Irregularity: agreement {(ia==ib).sum()}/{both6.sum()}, κ = {kappa(ia,ib)[0]:.3f}"]
# per-class
out += ["", "## Per class (A vs B)", "", "| class | A | B | Model | both A and B |", "|---|---|---|---|---|"]
for c in ["C0","C1","C2","C3","C4","C5","C6","C7","C8","X"]:
    out.append(f"| {c} | {(L['A']==c).sum()} | {(L['B']==c).sum()} | {(L['Model']==c).sum()} | {((L['A']==c)&(L['B']==c)).sum()} |")
cmx = pd.crosstab(L["A"], L["B"])
out += ["", "## Confusion matrix (rows = A, columns = B)", "", "| A \\ B | " + " | ".join(cmx.columns) + " |",
        "|---" * (len(cmx.columns) + 1) + "|"]
for r in cmx.index:
    out.append(f"| {r} | " + " | ".join(str(v) for v in cmx.loc[r]) + " |")
# confidence
for w, D in (("A", A), ("B", B)):
    m = pd.to_numeric(D.minutes_spent, errors="coerce")
    out.append(f"\n{w}: confidence {D.gold_confidence.value_counts().to_dict()}, minutes total {m.sum():.0f}, mean {m.mean():.1f}")
# disagreements
rows = []
for g in ids:
    a, b, m = L["A"][g], L["B"][g], L["Model"][g]
    if not (a == b == m):
        rows.append(dict(gold_id=g, company=A.at[g, "company"], concept=A.at[g, "concept"].split(":")[-1][:45],
                         A=a, A_conf=A.at[g, "gold_confidence"], B=b, B_conf=B.at[g, "gold_confidence"],
                         Model=m, Auto=L["Auto"][g],
                         type="A≠B" if a != b else "humans agree, model differs",
                         A_note=(A.at[g, "notes"] or A.at[g, "gold_evidence_quote"])[:220],
                         B_note=(B.at[g, "notes"] or B.at[g, "gold_evidence_quote"])[:220],
                         Model_quote=M.at[g, "gold_evidence_quote"][:220]))
D = pd.DataFrame(rows).sort_values(["type", "gold_id"])
D.to_csv(os.path.join(BASE, "human", "disagreements_65.csv"), index=False)
out += ["", f"## Disagreements ({len(D)} rows; full text in human/disagreements_65.csv)", "",
        "| gold_id | company | A | B | Model | Auto | type |", "|---|---|---|---|---|---|---|"]
for r in D.itertuples():
    out.append(f"| {r.gold_id} | {r.company[:30]} | {r.A} ({r.A_conf}) | {r.B} ({r.B_conf}) | {r.Model} | {r.Auto} | {r.type} |")
open(os.path.join(BASE, "human", "AGREEMENT_REPORT_65.md"), "w").write("\n".join(out) + "\n")
print("\n".join(out))
