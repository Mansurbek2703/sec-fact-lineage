from paths import P, OUT, CACHE
import pandas as pd, numpy as np
r=lambda f,**k: pd.read_csv(P(f),dtype=str,**k)
rng=np.random.default_rng(1)
e=r('lineage_edges.csv');e['p']=pd.to_numeric(e.prior_value);e['q']=pd.to_numeric(e.restated_value);e=e[e.p!=e.q].copy()
e['rel']=(e.q-e.p).abs()/e.p.abs().replace(0,np.nan)
e['pe']=e.period.str.split('--').str[-1]
print('n',len(e),'prior0',(e.p==0).sum(),'rel q',e.rel.quantile([.1,.25,.5,.75,.9]).to_dict(),'<0.1%',(e.rel<.001).mean(),'<1%',(e.rel<.01).mean(),'<5%',(e.rel<.05).mean(),'sign flip',((e.p*e.q)<0).mean())
H=['NetIncomeLoss','OperatingIncomeLoss','StockholdersEquity','RetainedEarningsAccumulatedDeficit','Liabilities','Assets','NetCashProvidedByUsedInOperatingActivities','EarningsPerShareBasic','EarningsPerShareDiluted','IncomeTaxExpenseBenefit','AdditionalPaidInCapital']
al=r('lineage_edges.csv');al['ch']=pd.to_numeric(al.prior_value)!=pd.to_numeric(al.restated_value)
for h in H:
    g=e[e.concept=='us-gaap:'+h];a=al[al.concept=='us-gaap:'+h]
    down=((g.q<g.p)).mean()
    # company-equal weighting
    cm=g.groupby('cik').rel.median().median()
    print(h,len(a),len(g),g.cik.nunique(),'med rel %.3f IQR %.3f-%.3f'%tuple(g.rel.quantile([.5,.25,.75])),'co-med %.3f'%cm,'sign %.3f'%((g.p*g.q)<0).mean(),'down %.3f'%down)
print('all company median of median',e.groupby('cik').rel.median().median())
print('concentration: top10 companies share',e.cik.value_counts().head(10).sum()/len(e), e.cik.value_counts().describe())
# non-reliance window
l=r('event_filing_links.csv');l=l[['accn','cik','event_accn','event_date','link_type']]
m=e.merge(l,left_on=['cik','restating_accn'],right_on=['cik','accn'])
print('edges in linked',m.drop_duplicates(['cik','concept','period','unit_cf','prior_value','restated_value']).shape)
m=m[(m.orig_filed<m.event_date)&(m.pe<=m.event_date)]
key=['cik','concept','period','unit_cf','prior_value','restated_value','restating_accn']
m['gap']=(pd.to_datetime(m.restating_filed)-pd.to_datetime(m.event_date)).dt.days
m=m.sort_values('event_date').drop_duplicates(key,keep='last') # nearest preceding event
print('disowned candidate',len(m),m.cik.nunique(),m.link_type.value_counts().to_dict(),m.gap.describe(percentiles=[.1,.25,.5,.75,.9]))
for t,g in m.groupby('link_type'): print(t,len(g),g.cik.nunique(),g.gap.quantile([.25,.5,.75,.9]).to_dict(),'gap>0',(g.gap>0).sum(),(g.gap>0).mean(),'>=30',(g.gap>=30).mean(),'>=90',(g.gap>=90).mean())
ev=m.groupby(['cik','event_accn']).gap.min();print('event-level first correction gap',len(ev),ev.quantile([.25,.5,.75,.9]).to_dict(),(ev>0).mean(),(ev>=30).mean(),(ev>=90).mean())
g=m.assign(y=m.event_date.str[:4]).groupby(['y','cik','event_accn']).gap.min().reset_index();print(g.groupby('y').gap.agg(['size','median',lambda s:s.quantile(.75)]))
ev.to_csv(OUT+'/event_first_correction_gap.csv')
v=r('validation_sample.csv');print(v.validation.value_counts(),v.cik.nunique(),(pd.to_numeric(v.prior_value)!=pd.to_numeric(v.restated_value)).sum())
