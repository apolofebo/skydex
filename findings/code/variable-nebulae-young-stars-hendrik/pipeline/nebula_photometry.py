"""Alle VVV/VVVX-Epochen (Ks) einer Nebelflaeche, Bildschaerfe angeglichen, Kontrollflaechen. vlc.py id name_im_jsonl"""
import sys,json,os; from vv import *; from vlauf import N,PX
from PIL import Image,ImageDraw
def lc(j,q,nm=60,flt='Ks',r=None):
    c=np.cos(np.radians(j['dec'])); p=prod(j['ra'],j['dec'],flt); p=p[p.obs_collection.isin(['VVV','VVVX'])&(p.s_resolution<1.15)]
    if len(p)>nm: p=p.assign(y=np.round((p.t_min-51544.5)/365.25)); k=int(np.ceil(nm/p.y.nunique())); p=pd.concat([g.iloc[np.unique(np.linspace(0,len(g)-1,min(k,len(g))).astype(int))] for _,g in p.groupby('y')])
    with T(8) as e: C=list(e.map(lambda i:cut(i,j['ra'],j['dec'],N*PX*.72),p.dp_id))
    S=[];Y=[];Z=[]
    for w,x in zip(p.itertuples(),C):
        if x is None: continue
        g=gitter(x[0],x[1],j['ra'],j['dec'],N,PX)
        if np.isfinite(g).mean()<.97: continue
        s=max(.05,(1.25**2-w.s_resolution**2)**.5/2.355/PX); S.append(nd.gaussian_filter(np.nan_to_num(g-np.nanmedian(g)),s)); Y.append((w.t_min-51544.5)/365.25+2000); Z.append(w.s_resolution)
    S,K,E,ns=eichen(np.array(S),sm=.3); Y=np.array(Y); m=np.median(S,0); R=S-m; yy,xx=np.mgrid[:N,:N]; r=r or min(8,max(2,(q['fl']/np.pi)**.5)); hp=m-nd.median_filter(m,13); st=hp>8*1.48*np.median(abs(hp)); st=nd.binary_dilation(st,iterations=2)
    def f(x,y):
        M=(np.hypot(xx-x,yy-y)*PX<r)&~st; A=(np.hypot(xx-x,yy-y)*PX>r+2)&(np.hypot(xx-x,yy-y)*PX<r+7)&~st
        return np.array([d[M].mean()-np.median(d[A]) for d in R]),m[M].mean()-np.percentile(m,15)
    v,b=f(q['x'],q['y']); rng=np.random.default_rng(1); K=[f(*rng.uniform(25,N-25,2))[0] for _ in range(40)]; K=np.array([k for k in K if np.isfinite(k).all()]); return Y,v/b,np.array(K)/b,S,m,ns,r
def saison(Y,v):
    h=np.floor(Y).astype(int); return [(int(y),round(float(1+np.median(v[h==y])),3),round(float(1.25*np.std(v[h==y])/max((h==y).sum()-1,1)**.5),3),int((h==y).sum())) for y in sorted(set(h))]
if __name__=='__main__':
    L={json.loads(l)['name']:json.loads(l) for l in open('v.jsonl')}
    for n in sys.argv[1:]:
        j=L[n]; from vsicht import gut; Q=[q for q in j['reste'] if gut(q)] or j['reste']; q=max(Q,key=lambda q:q['snr']*q['fl']**.5); Y,v,K,S,m,ns,r=lc(j,q); a=saison(Y,v); kk=np.array([[1+np.median(k[np.floor(Y)==y]) for y,*_ in a] for k in K])
        ra=j['ra']-(q['x']-N/2)*PX/3600/np.cos(np.radians(j['dec'])); de=j['dec']+(q['y']-N/2)*PX/3600
        print(n,f'{ra:.5f} {de:+.5f}','r',round(r,1),'Epochen',len(Y),'Sterne',ns,'Spanne/Kontrolle',round((max(x[1] for x in a)-min(x[1] for x in a))/np.median(np.ptp(kk,1)),1)); print('   ',' '.join(f'{y}:{f:.2f}±{e:.2f}({k})' for y,f,e,k in a),flush=True); np.savez_compressed(f"lc_{j['id']}.npz",Y=Y,v=v,S=S.astype('f4'),m=m)
