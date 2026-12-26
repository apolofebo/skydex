"""Use existing astrometry only. Compare identical shifted tracks in six images."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from orbit import *
im=pd.read_csv('inputs.csv')
def predictions():
    for i,mask in enumerate([q.label.str.startswith('row').values,(q.site!='W84').values]):
        s=solve(mask.astype(float),np.full(len(q),.16))
        if i==0:print('Old orbit',elements(s))
        vec=sky(s)[-len(im):]
        xy=np.c_[np.degrees(np.arctan2(vec[:,1],vec[:,0]))%360,np.degrees(np.arcsin(vec[:,2]))]
        err=np.linalg.norm((xy-im[['ra%d'%i,'dec%d'%i]].values)*3600,axis=1)
        assert max(err)<.001
        print('Prediction shift, arcseconds',np.round(np.linalg.norm(res(s)[-len(im):],axis=1),3))
def read(items,extra):
    z=np.stack([pd.read_csv(k+extra+'.csv').score.values for k in items])
    return z[:,np.isfinite(z).all(axis=0)]
def run():
    predictions()
    assert not im.used.any() and (im.forced<4).all()
    for rec in [True,False]:
        for extra in ['','-holdout']:
            x=read(im[im.record==rec].k,extra)
            print('Previously reported images',rec,'omit W84',bool(extra),'scores',np.round(x[:,0],3))
            for stat in [x.min(0),x.mean(0),np.clip(x,-3,3).mean(0)]:
                print('shifted responses at least as large',int(sum(stat[1:]>=stat[0])),'/',len(stat)-1)
            if not rec:print('Single frame ranks on joint mask',np.sum(x[:,1:]>=x[:,0,None],axis=1))
if __name__=="__main__":
    run()
    from diagnostic import report
    report()
