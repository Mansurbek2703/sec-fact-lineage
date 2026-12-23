from paths import P, OUT, CACHE
import pandas as pd,numpy as np
v=pd.read_csv(P('poolB_axis_coverage.csv'),dtype=str,keep_default_na=False)
rng=np.random.default_rng(1);v['one']=1
def boot(g,c):
    m=g.groupby('cik')[[c,'one']].sum().to_numpy(float);n=len(m);x=[m[rng.integers(0,n,n)].sum(0) for _ in range(2000)];x=[a/b for a,b in x if b]
    return f"{int(m[:,0].sum())}/{int(m[:,1].sum())} = {100*m[:,0].sum()/m[:,1].sum():.1f}% [{100*np.percentile(x,2.5):.1f},{100*np.percentile(x,97.5):.1f}] cos {n}"
print(v.drop_duplicates('new_accn').instance_status.value_counts());print(v.instance_status.value_counts())
o=v[v.instance_status=='OK'].copy();o['ax']=(o.axis_in_filing=='AXIS_NONDIM')*1;o['any']=(o.axis_in_filing!='NONE')*1
o['form']=o.new_form;o['am']=o.form.str.endswith('/A');o['rep']=o.signatures.str.contains('ROUND|SCALE|SIGN|SPLIT')
l=pd.read_csv(P('event_filing_links.csv'),dtype=str);lk=set(l[l.status=='OK'].accn);o['inw']=o.new_accn.isin(lk)
S={'all':o,'excl representation':o[~o.rep],'in window':o[o.inw],'outside':o[~o.inw],'in win, amend':o[o.inw&o.am],'in win, orig':o[o.inw&~o.am],'in win excl rep':o[o.inw&~o.rep],'in win amend excl rep':o[o.inw&o.am&~o.rep],'in win orig excl rep':o[o.inw&~o.am&~o.rep],'outside excl rep':o[~o.inw&~o.rep],'rep only':o[o.rep]}
for k,g in S.items(): print(k,boot(g,'ax'),'| any',boot(g,'any'))
