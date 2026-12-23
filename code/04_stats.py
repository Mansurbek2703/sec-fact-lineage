"""Step 4: dataset statistics and validation summary (markdown)."""
import sys, pandas as pd
W, OUT, DATA = sys.argv[1:4]
ev = pd.read_csv(f"{DATA}/events_item402_2020_2025.csv", dtype=str)
comp = pd.read_csv(f"{DATA}/companies.csv", dtype=str)
links = pd.read_csv(f"{W}_links.csv", dtype=str)
allr = pd.read_csv(f"{OUT}/restatement_records_all.csv", dtype=str)
canon = pd.read_csv(f"{OUT}/restatement_facts_dedup.csv", dtype=str)
edges = pd.read_csv(f"{OUT}/lineage_edges.csv", dtype=str)
L = []; p = L.append
ev8 = ev[ev.form == "8-K"].copy(); ev8["event_id"] = ev8.cik + "_" + ev8.accessionNumber; ev8["year"] = ev8.filingDate.str[:4]
links["n_restatement_groups"] = pd.to_numeric(links.n_restatement_groups, errors="coerce").fillna(0)
per_event = links.groupby("event_id").agg(n_filings=("accn", "nunique"), n_amend=("link_type", lambda s: (s == "AMENDMENT").sum()),
                                          has_axis=("n_restatement_groups", lambda s: (s > 0).any()))
ev8 = ev8.merge(per_event, left_on="event_id", right_index=True, how="left")
ev8["n_filings"] = ev8.n_filings.fillna(0); ev8["has_axis"] = ev8.has_axis.fillna(False).astype(bool)
ev8 = ev8.merge(comp[["cik", "sic"]], on="cik", how="left"); ev8["spac_sic6770"] = ev8.sic == "6770"
rec_by_cik_ev = allr.merge(links[["accn", "event_id"]].drop_duplicates(), on="accn")
ev_with_A = set(rec_by_cik_ev[rec_by_cik_ev.tier == "A_reconciled"].event_id)
ev8["has_reconciled"] = ev8.event_id.isin(ev_with_A)
p("# SEC Item 4.02 restatement dataset (2020–2025): statistics\n")
p(f"- Item 4.02 filings (8-K + 8-K/A): **{len(ev)}**; unique 8-K events: **{len(ev8)}**; companies: **{ev.cik.nunique()}**")
p(f"- Linked periodic filings (amendments + next 3 originals within 400 days): **{links.accn.nunique()}** ({(links.drop_duplicates('accn').link_type=='AMENDMENT').sum()} amendments)")
st = links.drop_duplicates("accn").status.fillna("NA").str.split(":").str[0].value_counts().to_dict(); p(f"- Instance download status: {st}")
p(f"- Events with ≥1 filing using RestatementAxis: **{ev8.has_axis.sum()}** ({ev8.has_axis.mean():.1%}); with ≥1 arithmetically reconciled triple: **{ev8.has_reconciled.sum()}** ({ev8.has_reconciled.mean():.1%})\n")
p("## Events by year\n"); t = ev8.groupby("year").agg(events=("event_id", "count"), spac=("spac_sic6770", "sum"), with_axis=("has_axis", "sum"), with_reconciled=("has_reconciled", "sum"))
p(t.to_markdown()); p("")
p("## Restatement records\n")
p(f"- All records (fact groups using RestatementAxis, incl. repeats across filings): **{len(allr)}**")
p(f"- Deduplicated restated facts: **{len(canon)}**")
p(canon.tier.value_counts().rename("deduplicated facts").to_frame().to_markdown()); p("")
a = canon[canon.tier.isin(["A_reconciled", "B_prior_and_restated"])]
p(f"- Of tier A+B facts, value actually changed (restated ≠ previously reported): **{(a.changed=='True').sum()}** ({(a.changed=='True').mean():.1%})")
chk = canon[canon.tier.isin(["A_reconciled", "C_mismatch"])]
p(f"- Arithmetic check (prior + adjustment = restated) where all three are tagged: {(chk.tier=='A_reconciled').mean():.1%} match ({(chk.tier=='A_reconciled').sum()}/{len(chk)}); exact {(canon.check=='MATCH_EXACT').sum()}, within rounding {(canon.check=='MATCH_ROUNDING').sum()}\n")
p("## Adjustment subtype (tier A)\n"); p(canon[canon.tier == "A_reconciled"].adj_subtypes.fillna("NA").value_counts().head(10).to_markdown()); p("")
p("## Lineage to original filing (companyfacts)\n"); p(a.lineage_status.value_counts().to_markdown()); p("")
nd = a[a.lineage_status.isin(["LINKED", "NO_EARLIER_REPORT", "EARLIER_VALUE_DIFFERS"])]
p(f"- Linkage rate on non-dimensional standard-taxonomy facts: **{(nd.lineage_status=='LINKED').mean():.1%}** ({(nd.lineage_status=='LINKED').sum()}/{len(nd)})")
p(f"- Lineage edges: **{len(edges)}**, companies: {edges.cik.nunique()}; restated value also present in companyfacts under restating accession: {(a[a.lineage_status=='LINKED'].restated_in_cf=='True').mean():.1%}\n")
edges["lag_days"] = (pd.to_datetime(edges.restating_filed) - pd.to_datetime(edges.orig_filed)).dt.days
p(f"- Original → restated lag (days): median {edges.lag_days.median():.0f}, p90 {edges.lag_days.quantile(.9):.0f}\n")
p("## Top concepts (lineage edges)\n"); p(edges.concept.value_counts().head(15).to_markdown())
open(f"{OUT}/STATS.md", "w").write("\n".join(L)); print("\n".join(L))
