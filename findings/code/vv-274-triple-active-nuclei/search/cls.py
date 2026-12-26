"""Step 4. Activity type of every spectrum from its own lines: B broad lines or quasar, S Seyfert, l and r LINER with strong or weak hydrogen, C mixed, H star forming."""
# classify members of groups with their own spectra
import numpy as np,pandas as pd,sys
def kew01n(x): return 0.61/(x-0.47)+1.19
def kau(x): return 0.61/(x-0.05)+1.3
def classify(D):
    g=lambda k:D[k].astype(float)
    def sn(k): return g(k+'_FLUX')*np.sqrt(np.maximum(g(k+'_FLUX_IVAR'),0))
    with np.errstate(all='ignore'):
        snm=np.minimum.reduce([sn(k) for k in ['HBETA','OIII_5007','HALPHA','NII_6584']])
        n2=np.log10(g('NII_6584_FLUX')/g('HALPHA_FLUX'));o3=np.log10(g('OIII_5007_FLUX')/g('HBETA_FLUX'))
        s2f=g('SII_6716_FLUX')+g('SII_6731_FLUX');s2=np.log10(s2f/g('HALPHA_FLUX'));o1=np.log10(g('OI_6300_FLUX')/g('HALPHA_FLUX'))
        ok=snm>=3
        ab=ok&((o3>kew01n(n2))|(n2>=0.47)); comp=ok&~ab&((o3>kau(n2))|(n2>=0.05))
        ss=(sn('SII_6716')>3)&(sn('SII_6731')>3)
        sy2=ss&((o3>0.72/(s2-0.32)+1.30)|(s2>0.32))&(o3>1.89*s2+0.76)
        so=sn('OI_6300')>3
        sy1=so&((o3>0.73/(o1+0.59)+1.33)|(o1>-0.59))&(o3>1.18*o1+1.30)
        S=ab&(sy2|sy1); 
        S|=ab&~ss&~so&(o3>0.6)          # no SII/OI: high excitation
        L=ab&~S
        fw=2.3548
        ha=(sn('HALPHA_BROAD')>=5)&(g('HALPHA_BROAD_SIGMA')*fw>=1500)
        hb=(sn('HBETA_BROAD')>=5)&(g('HBETA_BROAD_SIGMA')*fw>=1500)
        mg=(sn('MGII_2796')>=5)&(g('MGII_2796_SIGMA')*fw>=1200); c4=(sn('CIV_1549')>=5)&(g('CIV_1549_SIGMA')*fw>=1200)
        ne5=(sn('NEV_3426')>=5)
        Q=D['SPECTYPE']==b'QSO'
    B=ha|hb|mg|c4|Q
    t=np.full(len(D),'-',dtype='U2'); t[ok&~ab&~comp]='H';t[comp]='C';t[L]='l';t[L&(g('HALPHA_EW')<3)]='r';t[S]='S';t[B]='B'
    return dict(t=t,n2=n2,o3=o3,s2=s2,o1=o1,snm=snm,ewha=g('HALPHA_EW'),ha=g('HALPHA_FLUX'),hab=g('HALPHA_BROAD_FLUX'),habfw=g('HALPHA_BROAD_SIGMA')*fw,habsn=sn('HALPHA_BROAD'),o3f=g('OIII_5007_FLUX'),o3sn=sn('OIII_5007'),q=Q,mass=g('LOGMSTAR'),ne5=ne5,bits=D['AGN_MASKBITS'],otype=D['OPT_UV_TYPE'])
if __name__=='__main__':
    P=pd.read_pickle('P.pkl')
    res=[]
    for j in range(12):
        d=np.load(f'd{j}.npy',mmap_mode='r'); k=np.unique(P.i.values[P.f.values==j]); res.append(classify(np.asarray(d))['t'])
    t=np.concatenate(res); print(pd.Series(t).value_counts())
    S=pd.read_pickle('sdss.pkl'); sc=S.subClass.fillna('').astype(str)
    st=np.full(len(S),'-',dtype='U2'); st[sc.str.startswith('STAR')]='H'; st[sc.str.startswith('AGN')]='s'; st[sc.str.contains('BROADLINE').values|(S['class']=='QSO').values]='B'
    print(pd.Series(st).value_counts()); T=np.r_[t,st]; np.save('T.npy',T)
    G=pd.read_pickle('groups.pkl'); G['t']=T[G.index]
    # one type per distinct object: best
    rank={'B':6,'S':5,'s':4,'l':3,'C':2,'r':1,'H':1,'-':0}
    G['rk']=G.t.map(rank); O=G.sort_values(['src','rk'],ascending=[True,False]).groupby(['g','obj']).agg(t=('t',lambda x:''.join(sorted(set(x)-{'-'}))),rk=('rk','max'))
    n=O.groupby('g').agg(nobj=('rk','size'),n4=('rk',lambda x:(x>=4).sum()),n2=('rk',lambda x:(x>=2).sum()))
    n.to_pickle('n.pkl'); G.to_pickle('G2.pkl'); print(pd.crosstab(n.n4,n.nobj.clip(upper=8))); print(pd.crosstab(n.n2,n.n4))
