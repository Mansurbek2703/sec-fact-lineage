from paths import P, OUT, CACHE
import pandas as pd, numpy as np
from math import comb,sqrt
r=lambda f,**k: pd.read_csv(P(f),dtype=str,keep_default_na=False,**k)
G=r('gold_human_65_v1.csv');F=r('gold_set_v1_model_labels.csv').set_index('gold_id')
G=G.set_index('gold_id');y=G.final_primary
full=F.loc[G.index]
print(full.pool.value_counts(),full.stratum.nunique(),full.cik.nunique(), full.event_date.str[:4].value_counts().to_dict())
def wil(k,n,z=1.96):
    p=k/n;d=1+z*z/n;c=p+z*z/2/n;h=z*sqrt(p*(1-p)/n+z*z/4/n/n);return (round((c-h)/d,3),round((c+h)/d,3))
def kap(x,yy):
    x=np.array(x);yy=np.array(yy);cs=set(x)|set(yy);po=(x==yy).mean();pe=sum((x==c).mean()*(yy==c).mean() for c in cs);return (po-pe)/(1-pe)
def f1(p):
    out=[]
    for c in sorted(set(y)):
        tp=((p==c)&(y==c)).sum();fp=((p==c)&(y!=c)).sum();fn=((p!=c)&(y==c)).sum();out.append(2*tp/(2*tp+fp+fn))
    return np.mean(out)
# member-only baseline: standard/custom member meaning; generic adjustment -> C6; no member -> none
def tag(row):
    m=row.xbrl_members
    if row.pool.startswith('A'):
        if 'ReclassificationAdjustment' in m: return 'C5'
        if 'AccountingStandardsUpdate' in m or 'ChangeInAccountingPrinciple' in m: return 'C7'
        if 'ChangeInReportingEntity' in m: return 'C4'
        return 'C6'
    return 'none'
PR={'majority':pd.Series('C6',y.index),'R0':G.auto_primary,'model':G.model_primary,'A':G.A_primary,'B':G.B_primary}
rng=np.random.default_rng(1)
for n,p in PR.items():
    k=(p==y).sum();b=[kap(p.values[i],y.values[i]) for i in rng.integers(0,65,(2000,65))]
    print(n,k,round(k/65,3),wil(k,65),'k',round(kap(p,y),3),np.nanpercentile(b,[2.5,97.5]).round(2),'F1',round(f1(p),3))
A=full.pool.str.startswith('A');t=full.apply(tag,axis=1)
print('PoolA n',A.sum(),'tag-only',(t[A]==y[A]).sum(),'R0',(G.auto_primary[A]==y[A]).sum(),'model',(G.model_primary[A]==y[A]).sum(),'maj',(y[A]=='C6').sum(),'B n',(~A).sum(),'R0',(G.auto_primary[~A]==y[~A]).sum(),'model',(G.model_primary[~A]==y[~A]).sum())
print(pd.crosstab(t[A],y[A]))
a=(G.auto_primary==y);m=(G.model_primary==y);b_=(a&~m).sum();c_=(~a&m).sum();n=b_+c_;print('mcnemar',b_,c_,min(1,2*sum(comb(n,i) for i in range(min(b_,c_)+1))/2**n))
ne=y!='C6';print('non C6',ne.sum(),'model',(G.model_primary[ne]==y[ne]).sum(),'R0',(G.auto_primary[ne]==y[ne]).sum())
for w in 'AB':pass
print(G.final_c6_subtype.value_counts().to_dict(),G.final_irregularity.value_counts().to_dict(),G.final_source.value_counts().to_dict())
# non-error members among silver labels, members by std names
P1=F[F.priority=='1'];A1=P1[P1.pool.str.startswith('A')].copy();A1['t']=A1.apply(tag,axis=1)
print(len(A1),pd.crosstab(A1.t,A1.gold_primary))
nm=A1[A1.t.isin(['C5','C7'])&(A1.gold_primary!='C0')&(A1.gold_primary!='X')];k=(nm.gold_primary=='C6').sum();print('non-error tag -> C6',k,len(nm),wil(k,len(nm)))
print('stratum hi',P1.groupby('auto_confidence').apply(lambda g:pd.Series({'n':len(g),'k':(g.auto_primary==g.gold_primary).sum()}),include_groups=False))
# weighted estimate
P1=P1.copy();P1['sp']=P1.stratum_pop.astype(float);ns=P1.groupby('stratum').size();P1['w']=P1.sp/P1.stratum.map(ns)
for pool,g in P1.groupby('pool'):
    print(pool,len(g),'pop',g.groupby('stratum').sp.first().sum(),'weighted agree',np.average(g.auto_primary==g.gold_primary,weights=g.w)); print((g.groupby('gold_primary').w.sum()/g.w.sum()).round(3).to_dict())
q=pd.read_csv(P('poolA_prelabel.csv'),dtype=str,usecols=['auto_primary','auto_confidence','auto_subtype','changed']);print(pd.crosstab(q.auto_primary,q.auto_confidence,margins=True));print(q.changed.value_counts(dropna=False))
for f in ('poolB_concept_migrations.csv','poolB_period_shifts.csv'): x=r(f);print(f,len(x),x.cik.nunique())
