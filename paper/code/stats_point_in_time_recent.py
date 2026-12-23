from paths import P, OUT, CACHE
import pandas as pd,numpy as np
d=pd.read_csv(P('point_in_time_results.csv'));print(len(d),d.headline.sum())
# survival of first value + recency-restricted query: recompute from cache
import json,collections,glob
ck=[x.zfill(10) for x in pd.read_csv(P('poolB_company_sample.csv'),dtype=str).cik]
H={"NetIncomeLoss","OperatingIncomeLoss","Assets","Liabilities","StockholdersEquity","RetainedEarningsAccumulatedDeficit","NetCashProvidedByUsedInOperatingActivities","EarningsPerShareBasic","EarningsPerShareDiluted","IncomeTaxExpenseBenefit","GrossProfit","Revenues","RevenueFromContractWithCustomerExcludingAssessedTax"}
grid=[x.strftime('%Y-%m-%d') for x in pd.date_range('2020-03-31','2025-12-31',freq='QE')]
lim={t:(pd.Timestamp(t)-pd.Timedelta(days=365)).strftime('%Y-%m-%d') for t in grid}
S=[]
for c in ck:
    try: cf=json.load(open(f'{CACHE}/cf/{c}.json'))
    except Exception: continue
    a=collections.Counter()
    for n,b in cf.get('facts',{}).get('us-gaap',{}).items():
        for u,arr in b['units'].items():
            s=collections.defaultdict(list)
            for f in arr:
                if '2018-01-01'<=f.get('filed','')<='2025-12-31' and f['end']>='2019-01-01': s[(f.get('start'),f['end'])].append((f['filed'],f['accn'],f['val']))
            for (st,e),v in s.items():
                v.sort();fi,la=v[0][2],v[-1][2]
                for t in grid:
                    if not(lim[t]<=e<=t): continue
                    k=[x for x in v if x[0]<=t]
                    if not k: continue
                    k=k[-1][2]
                    for tag in (('all','head') if n in H else ('all',)):
                        a[tag,'q']+=1;a[tag,'latest']+=la!=k;a[tag,'l1']+=(la!=k and (k==0 or abs(la-k)>.01*abs(k)));a[tag,'first']+=fi!=k;a[tag,'sign']+=la*k<0
    S.append(a)
rng=np.random.default_rng(1)
for tag in('all','head'):
    for m in('latest','l1','sign','first'):
        M=np.array([[a[tag,m],a[tag,'q']] for a in S],float);n=len(M);x=[M[rng.integers(0,n,n)].sum(0) for _ in range(2000)];x=[z[0]/z[1] for z in x]
        print(tag,m,int(M[:,0].sum()),int(M[:,1].sum()),round(M[:,0].sum()/M[:,1].sum(),4),np.percentile(x,[2.5,97.5]).round(4))
