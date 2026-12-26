"""ASAS-SN (Sky Patrol V3) nightly brightness of the giant, each camera and field on its own zero point."""
import pandas as pd,numpy as np
def nights(f='v3.csv'):
    d=pd.read_csv(f,comment='#');d=d[(d.detected==1)&(d.mag<20)&(d.quality.isin([0]))].copy();d['mjd']=d.bjd-2400000.5
    d['z']=d.camera+d.field+d.band+d.curve.astype(str);d=d[d.groupby('z').mag.transform('size')>30];
    d['yr']=np.floor((d.mjd-58000)/365.25);
    d['dm']=d.mag-d.groupby('z').mag.transform('median');d['s']=d.groupby('z').dm.transform(lambda v:1.4826*np.median(abs(v-np.median(v))));d=d[d.s<.12]
    return d
def bin1(d,w=.6):
    d=d.sort_values('mjd');g=np.r_[0,np.cumsum(np.diff(d.mjd)>w)]
    return d.assign(g=g).groupby(['g','band']).agg(t=('mjd','mean'),dm=('dm','median'),n=('dm','size'),sc=('dm',lambda v:v.std())).reset_index()
if __name__=='__main__':
    r=pd.read_csv('v3.csv',comment='#');print(r.quality.value_counts().head(8).to_dict(),r.band.value_counts().to_dict())
    d=nights();print(len(d),d.groupby('band').s.median());b=bin1(d);b.to_csv('nights.csv',index=False);print(len(b),'nights',1.4826*np.median(abs(b.dm)))
    P=457.68;q=(b.t-58769.7+P/2)%P-P/2;print(b.assign(q=q,cyc=((b.t-58769.7)/P))[(b.dm>.09)&(b.n>1)].round(3).to_string())
