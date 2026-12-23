from paths import P, OUT, CACHE
import pandas as pd, numpy as np, re
r=lambda f,**k: pd.read_csv(P(f),dtype=str,**k)
rng=np.random.default_rng(1)
def boot(df,num,den,cl='cik',B=2000):
    g=df.groupby(cl)[[num,den]].sum().to_numpy(float);n=len(g)
    x=[(lambda s:s[0]/s[1])(g[rng.integers(0,n,n)].sum(0)) for _ in range(B)]
    return round(g[:,0].sum()/g[:,1].sum(),4),np.percentile(x,[2.5,97.5]).round(4)
f=r('restatement_facts_dedup.csv');f['pn']=pd.to_numeric(f.prior_value);f['rn']=pd.to_numeric(f.restated_value);f['one']=1
f['ch']=((f.pn!=f.rn)&f.pn.notna()&f.rn.notna())
ac=f[f.tier.isin(['A_reconciled','C_mismatch'])].copy();ac['ok']=(ac.tier=='A_reconciled')*1
print('arith',len(ac),boot(ac,'ok','one')); a2=ac[~((ac.tier=='A_reconciled')&~ac.ch)];print('arith nonzero(changed A + all C)',len(a2),boot(a2,'ok','one'))
a3=ac[ac.ch];print('arith changed both',len(a3),boot(a3,'ok','one'))
nd=f[f.lineage_status.isin(['LINKED','NO_EARLIER_REPORT','EARLIER_VALUE_DIFFERS'])].copy();nd['ok']=(nd.lineage_status=='LINKED')*1
print('link all',len(nd),boot(nd,'ok','one'));x=nd[nd.ch];print('link ch',len(x),boot(x,'ok','one'),x.lineage_status.value_counts().to_dict())
y=x[x.lineage_status!='NO_EARLIER_REPORT'];print('link ch | earlier report exists',len(y),boot(y,'ok','one'))
# events
l=r('event_filing_links.csv');print(l.columns.tolist());ev=r('events_item402_2020_2025.csv');e8=ev[ev.form=='8-K'].copy();e8['event_id']=e8.cik+'_'+e8.accessionNumber
R=r('restatement_records_all.csv',usecols=['accn','period','prior_value','restated_value','tier','concept'])
R['pn']=pd.to_numeric(R.prior_value);R['rn']=pd.to_numeric(R.restated_value);R['pe']=R.period.str.split('--').str[-1]
m=l[['event_id','accn','event_date','link_type']].merge(R,on='accn')
S={'axis':m,'A':m[m.tier=='A_reconciled'],'changed A/B':m[(m.pn!=m.rn)&m.tier.isin(['A_reconciled','B_prior_and_restated'])]}
S['changed A/B covered']=S['changed A/B'][S['changed A/B'].pe<=S['changed A/B'].event_date]
S['changed A covered']=S['changed A/B covered'][S['changed A/B covered'].tier=='A_reconciled']
e8['y']=e8.filingDate.str[:4]
has=set(l.event_id)
print('events with >=1 linked filing',e8.event_id.isin(has).sum(), 'with instance OK', e8.event_id.isin(set(l[l.status=='OK'].event_id)).sum())
for k,v in S.items():
    e8[k]=e8.event_id.isin(set(v.event_id))*1; e8['one']=1; print(k,e8[k].sum(),boot(e8,k,'one'))
print(e8.groupby('y')[['one']+list(S)].sum())
# amendments
e8['amend']=e8.event_id.isin(set(l[l.link_type=='AMENDMENT'].event_id));print('has amendment',e8.amend.sum()); print(e8.groupby('y').amend.mean())
print('multi-event ciks',(e8.groupby('cik').size()>1).sum())
c=r('companies.csv');c['sp']=(c.sic=='6770')|c.name.str.contains(r'acquisition corp|acquisition co\b|merger corp|blank check|capital acquisition|spac',case=False,regex=True)
e8=e8.merge(c[['cik','sp','sic']],on='cik');print('spac sic',(e8.sic=='6770').sum(),'sic or name',e8.sp.sum(),e8.groupby('y').sp.sum().to_dict())
# pool B
v=r('poolB_value_changes_prelabel.csv');v['one']=1;v['ax']=(v.axis_covered=='True')*1
print('B',len(v),v.cik.nunique(),boot(v,'ax','one'))
v['inlinked']=v.new_accn.isin(set(l[l.status=='OK'].accn));print('new_accn parsed',v.inlinked.sum())
w=v[v.inlinked];print('within parsed',len(w),boot(w,'ax','one'));
A=r('restatement_facts_dedup.csv',usecols=['cik','concept','period','prior_value','restated_value','accn','other_dims'])
allr=r('restatement_records_all.csv',usecols=['cik','concept','period','accn','other_dims'])
kk=set(zip(allr.accn,allr.concept,allr.period)); kn=set(zip(*[allr[allr.other_dims.isna()][c] for c in ['accn','concept','period']]))
w=w.copy();w['ax2']=[ (a,c,p) in kn for a,c,p in zip(w.new_accn,w.concept,w.period)];w['ax2']*=1
print('within parsed, axis in the SAME filing nondim',boot(w,'ax2','one'))
def num(x): return pd.to_numeric(x)
w['noise']=w.signatures.fillna('').str.contains('ROUND|SCALE|SIGN|SPLIT');z=w[~w.noise]
print('excluding C3 signatures',len(z),boot(z,'ax2','one'))
z=z.copy();z['pe']=z.period.str.split('--').str[-1]
q=z[(z.link_type=='AMENDMENT')&(z.period_covered=='True')];print('amend+covered',len(q),boot(q,'ax2','one'),q.cik.nunique())
q=z[(z.link_type!='AMENDMENT')&(z.period_covered=='True')];print('next-orig+covered',len(q),boot(q,'ax2','one'),q.cik.nunique())
q=z[(z.period_covered!='True')];print('not covered',len(q),boot(q,'ax2','one'))
print(v.groupby('inlinked').ax.agg(['size','mean']))
