from paths import P, OUT, CACHE
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'text.color':'#222','axes.labelcolor':'#444','xtick.color':'#444','ytick.color':'#222'})
B='#257de0';G='#9a9a9a';I='#222'
# Fig 1 timeline
f,a=plt.subplots(figsize=(7.2,3.1),dpi=300);a.set_xlim(0,100);a.set_ylim(0,46);a.axis('off')
def box(x,w,t,s,c,y=30):
    a.add_patch(FancyBboxPatch((x,y),w,13,boxstyle='round,pad=0,rounding_size=1.2',fc='white',ec=c,lw=1.4));a.text(x+w/2,y+9.3,t,ha='center',va='center',fontweight='bold',fontsize=8.6);a.text(x+w/2,y+4.1,s,ha='center',va='center',fontsize=7.8)
box(1,25,'Form 10-Q','receivables $8,043,000',G);box(37,26,'Form 8-K, Item 4.02','reliance withdrawn',G);box(74,25,'Form 10-Q/A','receivables $5,213,000',B)
a.annotate('',(74,41),(26,41),arrowprops=dict(arrowstyle='-',lw=0))
a.plot([4,97],[20,20],color='#555',lw=1.2)
for x,d in((13.5,'6 July 2020'),(50,'14 August 2020'),(86.5,'17 August 2020')):
    a.plot([x,x],[20,30],color='#bbb',lw=.9);a.plot(x,20,'o',ms=6,color=I);a.text(x,16.2,d,ha='center',fontsize=8)
for x0,x1,t1,t2,c in((13.5,50,'K = 8,043,000','status: current',G),(50,86.5,'K = 8,043,000','status: withdrawn','#f47230'),(86.5,98,'K = 5,213,000','status: current',B)):
    a.plot([x0+.8,x1-.8],[11.5,11.5],color=c,lw=5,solid_capstyle='butt');m=(x0+x1)/2 if x1<90 else 90.5;a.text(m,7.2,t1,ha='center',fontsize=8);a.text(m,3.4,t2,ha='center',fontsize=8)
a.text(1,11.5,'State',va='center',fontsize=8,color='#555')
f.savefig(OUT+'/fig1_lineage_timeline.png',bbox_inches='tight',facecolor='white')
# Fig 2
rows=[('All facts, all periods',2.23,1.86,2.64,5.82,5.08,6.60),('Headline facts, all periods',4.83,3.92,5.78,12.64,11.20,14.17),('All facts, periods ending\nin previous 365 days',7.13,6.13,8.28,1.29,1.11,1.47),('Headline facts, periods ending\nin previous 365 days',14.91,12.56,17.07,3.48,3.04,3.98)]
f,a=plt.subplots(figsize=(7.2,3.3),dpi=300)
for i,r in enumerate(rows):
    y=len(rows)-1-i
    for dy,(v,l,h),c,n in((.16,r[1:4],B,'Latest value'),(-.16,r[4:7],G,'First value')):
        a.barh(y+dy,v,.28,color=c,label=n if i==0 else None);a.plot([l,h],[y+dy]*2,color=I,lw=1);a.text(h+.3,y+dy,f'{v:.1f}%',va='center',fontsize=8.5)
a.set_yticks(range(4),[r[0] for r in rows][::-1]);a.set_xlim(0,20);a.set_xticks([0,5,10,15,20]);a.set_xlabel('Lookups that differ from the value known on the query date (%)')
for s in('top','right','left'):a.spines[s].set_visible(False)
a.tick_params(axis='y',length=0);a.xaxis.grid(True,color='#eee');a.set_axisbelow(True);a.legend(frameon=False,loc='upper right',title='Storage policy')
f.savefig(OUT+'/fig2_point_in_time_error.png',bbox_inches='tight',facecolor='white')
