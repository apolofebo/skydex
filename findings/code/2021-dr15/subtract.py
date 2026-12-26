"""Post-inspection background sensitivity check. No changes to the primary positions or cuts."""
from measure import *
import os
os.chdir(Path(__file__).resolve().parent)
def check(verbose=True):
    data=pd.read_csv('images.csv').query('not record').reset_index(drop=True)
    temp=pd.read_csv('templates.csv')
    p=pd.read_csv('patches.csv')
    bg=pd.read_csv('empty.csv')
    y,x=np.mgrid[-35:36,-35:36]
    d=np.hypot(x,y)
    result=[]
    for i,r in enumerate(data.itertuples()):
        a=p[r.key].values.reshape(x.shape)
        b=bg[r.key].values.reshape(x.shape)
        w=temp.fw[i]
        f=max(w,r.fw)
        a=gaussian_filter(a,np.sqrt(f*f-r.fw**2)/2.355)
        b=gaussian_filter(b,np.sqrt(f*f-w**2)/2.355)
        use=(d>9)&(d<32)&np.isfinite(a+b)
        # Avoid regression dilution using only the brighter parts of the static sky.
        m=use&(gaussian_filter(b,1.)>1.05)
        s=(a[m]@b[m])/(b[m]@b[m])
        g=a-b*s
        score=gaussian_filter(g,f/2.355)-gaussian_filter(g,f*2.)
        noise=1.4826*np.nanmedian(abs(score[use]-np.nanmedian(score[use])))
        z=(score[35,35]-np.nanmedian(score[use]))/noise
        cx,cy,dist,rel,pk,sn,sc=cent(g,35,35,f)
        if verbose:print(r.key,'template pixels',m.sum(),'scale',round(s,2),'filtered',round(z,2),'miss',round(dist*.263,3),'width',round(rel,2),'east north',np.round([.263*(35-cx),.263*(35-cy)],3))
        result.append(g)
    return result
if __name__=='__main__':check()
