import gzip,io,numpy as np,pandas as pd,subprocess
from astropy.io import fits
def rd(p):
    h=fits.open(io.BytesIO(gzip.open(p).read()));H=h[0].header
    if h[0].data is not None: D=h[0].data;f,iv,w=D[0],D[1],D[2]
    else: d=h[1].data[0];f,iv,w=d['FLUX'],d['IVAR'],d['WAVELENGTH']
    return H,(w/1.0002765).astype(float),f.astype(float),iv
def ew(a,f,iv,c,hw,cont):
    k=np.concatenate([np.where((a>x)&(a<y))[0] for x,y in cont]);p=np.polyfit(a[k],f[k],1);i=(a>c-hw)&(a<c+hw);C=np.polyval(p,a[i]);dl=np.gradient(a)[i];e=1/np.sqrt(np.where(iv[i]>0,iv[i],np.nan));return ((1-f[i]/C)*dl).sum(),np.sqrt(np.nansum((dl*e/C)**2))
ID={'Ha':(6562.8,12,((6530,6545),(6582,6600))),'Li':(6707.8,4,((6698,6703.5),(6712,6718))),'NaI':(8189,16,((8155,8172),(8206,8225))),'KI':(7699,5,((7680,7690),(7708,7718)))}
def meas(p):
    H,w,f,iv=rd(p);z=float(H.get('Z',0));a=w/(1+z);o={'SpT':H.get('SUBCLASS'),'snr':H.get('SNRR'),'rv':z*299792}
    for k,(c,h,ct) in ID.items():o[k],o['e'+k]=ew(a,f,iv,c,h,ct)
    return o,a,f/np.interp(6700,a,f)
if __name__=='__main__':
    J=pd.read_csv('jobs.csv').drop_duplicates('o')
    t=subprocess.run(['curl','-sSL','-m','45','-A','research-script','-G','https://vizier.cfa.harvard.edu/viz-bin/asu-tsv','-d','-source=J/AJ/158/54/table1','-d','-out=**','-d','-out.add=_RAJ,_DEJ','-d','-out.max=2000'],capture_output=True,text=True).stdout
    L=[l.split('\t') for l in t.split('\n') if l.strip() and l[0]!='#'];h=[c.strip() for c in L[0]];TT=pd.DataFrame(L[3:],columns=h);rr=pd.to_numeric(TT[h[0]]).values;dd=pd.to_numeric(TT[h[1]]).values
    P=pd.concat([pd.read_pickle('Taurus.pkl'),pd.read_pickle('Pleiades.pkl')]);P['o']=pd.to_numeric(P.ObsID);P=P.drop_duplicates('o').set_index('o')
    R=[]
    for k,o in J.values:
        try:m,a,f=meas(f'sp/{o}.gz')
        except Exception as e:continue
        x,y=float(P.loc[o].RAJ2000),float(P.loc[o].DEJ2000)
        if k=='Taurus':k='Taurus member' if np.hypot((rr-x)*np.cos(np.radians(y)),dd-y).min()*3600<3 else 'Taurus field'
        R.append(dict(k=k,o=o,**m));np.save(f'sp/{o}.npy',np.array([a,f]))
    d=pd.DataFrame(R);d.to_csv('cmp.csv',index=False);d=d[d.snr>8];print(d.groupby('k')[['snr','Ha','Li','eLi','NaI','KI','rv']].agg(['median','std']).round(2).T.unstack().to_string());print(d.groupby('k').size())
    print(d[d.k=='Taurus member'][['o','SpT','snr','Ha','Li','eLi','NaI']].round(2).to_string(index=False))
    m,_,_=meas('sp/lam.bin');print('B',{k:(v if isinstance(v,str) else round(float(v),2)) for k,v in m.items()})
