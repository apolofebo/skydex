"""Offline replay. Run from any directory with NumPy and pandas."""
from spectrum import ROOT,evaluate
import pandas as pd
import numpy as np
def table(n):return pd.read_csv(ROOT/(n+'.csv'))
def run():
    rows=pd.concat([table(k) for k in ['bright','second','third','inclusive']])
    t=table('input')
    assert len(t)==19 and len(t[t.sky.notna()])==15
    assert t.file.is_unique and t.asn.is_unique
    for r in t[t.sky.notna()].itertuples():
        assert r.bksub=='COMPLETE'
        assert t[t.key==r.sky].file.item()==r.background.replace('_rate','_s3d')
    assert t[t.visit==13].background.nunique()==1 and (t[t.visit==13].bksub=='COMPLETE').all()
    assert t[t.visit==13].background.iloc[0].replace('_rate','_s3d')==t[t.visit==16].file.item()
    print('Sky file',t[t.visit==13].background.iloc[0])
    print(t[t.sky.notna()].groupby(['visit','status']).size())
    for _,q in rows.groupby(['cut','visit','dith','rank']):
        np.testing.assert_allclose(q.signal,q.raw-q.reference,atol=1.e-7)
        z=q[(abs(q.um-3.31283)>.008)&(abs(q.um-3.31283)<.035)]
        assert len(z)>=48 and abs(z.signal.median()-q.cont.iloc[0])<1e-7
    s,m=evaluate(rows)
    first=s[(s.cut==7)&(s['rank']==1)].copy()
    assert len(first)==15
    print('Fractional contrasts on detector rows')
    print(first.round(4).to_string(index=False))
    print(s.groupby(['cut','rank']).contrast.agg(['median','min','max','count']))
    print('Usable median by exposure set',first.groupby('visit').contrast.median())
    print('Additional groups',first.others.describe())
    assert (first.others>0).all()
    ok=first.dropna(subset=['contrast'])
    assert len(ok)==13 and (ok[['q0.5','q1.0','contrast','raw']]>0).all().all()
    assert np.isclose(ok.contrast.median(),.3581,atol=.0001)
    for cut in (1,7):
        q=s[(s.cut==cut)&(s['rank']==1)].dropna(subset=['contrast'])
        print('Mask',cut,'usable',len(q),'positive',(q.contrast>0).sum())
    print('Alternate rows',[(i,len(g),int((g.contrast>0).sum())) for i,g in s[s.cut==7].dropna(subset=['contrast']).groupby('rank')])
    print('Drop one visit medians',[round(ok[ok.visit!=j].contrast.median(),4) for j in first.visit.unique()])
    print('Fully successful visits',ok[ok.visit!=2].contrast.median())
    control=m[m.offset_nm.abs()>=6]
    print('Offsets',len(control),'usable count',control['count'].min(),control['count'].max(),'maximum',control['median'].max())
    assert control['median'].max()<ok.contrast.median()
    print('Top ranks in full shift scan',m.nlargest(4,'median'))
    sunlight=table('sun_rows')
    print('Sampled solar atlas',len(sunlight),sunlight.Q.min(),sunlight.Q.max())
    assert len(sunlight)==2379 and sunlight.Q.max()<.01
    print('Uniform-grid solar test',table('sun').Q.max())
    d=table('detector')
    z=d[(d.x==939)&d.y.between(806,808)]
    a=z[z.visit==13]
    b=z[z.visit==16]
    assert len(a)==12 and len(b)==3
    assert ((a.dq&2)==0).all() and ((a.caldq&2)==2).all() and ((b.dq&2)==2).all()
    assert (b.rate<0).all() and (a.cal>0).all()
    core=table('sky_core')
    print('Finite June sky samples within 2 nm',len(core),'saturation flags',sum((core.dq&2)!=0))
    top=core.nsmallest(5,'rate')
    print(top)
    assert sum((top.x==939)&top.y.between(806,808))==3
    print('Detector rows 806–808, column 939')
    print(z.groupby('visit')[['wave','rate','cal']].agg(['min','max']))
    m=table('maps')
    vals=[]
    for j,g in m.groupby('dith'):
        peak=g.loc[g.Q.idxmax()]
        rec=dict(dith=j,cx=peak.cx,cy=peak.cy,x=peak.x,y=peak.y,corr=peak['corr'],reverse=peak.reversed)
        for name,radius,x,y in [('primary',2.2,peak.cx,peak.cy),('moon',1.4,peak.mx,peak.my),('fixed',1.4,23.5,18)]:
            q=g[np.hypot(g.x-x,g.y-y)<radius]
            rec[name]=q.Q.sum()
            rec[name+'_plus']=q.addback.sum()
        vals.append(rec)
    a=pd.DataFrame(vals).set_index('dith')
    print('June scores in microjanskys and map coordinates')
    print(a.round(4).to_string())
    print('At nominal MK2 in second pointing, fractional decline',1-a.loc[2,'moon_plus']/a.loc[2,'moon'])
    maxdist=np.max(np.hypot(a.cx.values[:,None]-a.cx.values,a.cy.values[:,None]-a.cy.values))
    print('Peak range, x and y',np.ptp(a.x.to_numpy()),np.ptp(a.y.to_numpy()),'primary shift in pixels',maxdist)
    assert a.x.tolist()==[23,23,23,24] and (a.y==18).all()
    assert np.isclose(a.loc[2,'moon'],1.933,atol=.001) and np.isclose(a.loc[2,'moon_plus'],.245,atol=.001)
    print('All offline checks passed')
if __name__=='__main__':run()
