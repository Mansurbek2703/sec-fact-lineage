from paths import P, OUT, CACHE
import urllib.request,urllib.parse,json,time,pandas as pd,sys
ev=pd.read_csv(P('events_item402_2020_2025.csv'),dtype=str)
ours=set(ev.accessionNumber)
import calendar
tot=0
for y in range(2020,2026):
  got={}
  for m in range(1,13):
    a=f'{y}-{m:02d}-01';b=f'{y}-{m:02d}-{calendar.monthrange(y,m)[1]}'
    n=0
    while True:
      u='https://efts.sec.gov/LATEST/search-index?'+urllib.parse.urlencode({'q':'"4.02" "previously issued financial statements"','forms':'8-K','dateRange':'custom','startdt':a,'enddt':b,'from':n})
      for t in range(4):
        try: d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'AcademicResearch FactLineage'}),timeout=60));break
        except Exception as e: time.sleep(3);d=None
      if not d: print('fail',a,n);break
      h=d['hits']['hits']
      for x in h:
        s=x['_source']
        if '4.02' in (s.get('items') or []): got[s['adsh']]=(s['file_date'],s['form'],s['display_names'][0])
      n+=100
      time.sleep(.25)
      if n>=min(d['hits']['total']['value'],9900) or not h: break
  miss=[(k,v) for k,v in got.items() if k not in ours]
  print(y,'efts 4.02',len(got),'in ours',len(got)-len(miss),'missing',len(miss),flush=True)
  print(miss[:6]); print('dec25' if y==2025 else '', [v for k,v in got.items() if v[0]>='2025-11-25'])
