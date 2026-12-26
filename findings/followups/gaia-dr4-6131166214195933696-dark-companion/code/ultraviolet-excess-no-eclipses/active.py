"""X-ray-active stars of the same colour and luminosity (eRASS1 coronal catalogue, Freund et al. 2024) in the GALEX catalogue: how bright does activity alone make them in the far ultraviolet? python3 active.py"""
import requests,numpy as np,json,os,time
from concurrent.futures import ThreadPoolExecutor
U='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv'
def tsv(q,t=200):
    for k in range(4):
        try:
            r=requests.get(U+'?'+q,timeout=t)
            if r.ok and '#' in r.text:break
        except requests.RequestException:pass
        time.sleep(3*(k+1))
    else:raise RuntimeError(q[:80])
    L=[l.split('\t') for l in r.text.splitlines() if l and l[0]!='#'];return [dict(zip(L[0],[c.strip() for c in x])) for x in L[3:]] if L else []
TG,TC,TP,TX=11.832,.7376,2.814,7.83e-14
if not os.path.exists('xray.json'):
    X=tsv('-source=J/A%2BA/684/A121/like_ctp&-out.max=20000&BP-RP=0.64..0.84&Gmag=8.5..13.8&CtpRank=1&-out=ERO,CtpId,RAJ2000,DEJ2000,FX,Gmag,BP-RP,plx,p-ij,SName,SOType,FlagOpt');json.dump(X,open('xray.json','w'))
X=json.load(open('xray.json'));print('X-ray stars in the colour range',len(X))
S=[]
for x in X:
    try:G,c,p,f=float(x['Gmag']),float(x['BP-RP']),float(x['plx']),float(x['FX'])
    except ValueError:continue
    if p<=0 or x['FlagOpt']=='1' or float(x['p-ij'])<.5:continue
    M=G+5*np.log10(p/100);act=np.log10(f/TX)+.4*(G-TG)
    if abs(M-(TG+5*np.log10(TP/100)))<.7 and act>-.3 and abs(c-TC)<.08:S.append(dict(id=x['CtpId'],ra=float(x['RAJ2000']),de=float(x['DEJ2000']),G=G,c=c,plx=p,act=act,name=x['SName'],type=x['SOType']))
print('similar and at least half as X-ray active',len(S))
NS=len(S);S=[S[i] for i in np.random.default_rng(0).permutation(NS)[:700]];print('random sample taken',len(S))
def gal(s):
    r=tsv(f"-source=II/335/galex_ais&-c={s['ra']}{s['de']:+}&-c.rs=5&-out.max=5&-out=RAJ2000,DEJ2000,FUVmag,e_FUVmag,NUVmag,e_NUVmag",60);return s,r
if not os.path.exists('active.json'):
    with ThreadPoolExecutor(6) as e:R=list(e.map(gal,S))
    json.dump(R,open('active.json','w'))
R=json.load(open('active.json'));T=[];nf=0
for s,r in R:
    r=[q for q in r if q.get('NUVmag')]
    if not r:continue
    q=r[0];fx=1;   # this catalogue holds only fields observed in both ultraviolet bands
    nm=float(q['NUVmag'])
    if q['FUVmag']:T.append((s['c'],s['act'],float(q['FUVmag'])-s['G'],float(q['FUVmag'])-nm,s['G'],s['id'],s['name'],s['type']))
    elif fx>0:nf+=1
print('with a GALEX match',sum(bool(r) for _,r in R),'FUV detected',len(T),'observed in FUV but not detected',nf)
A=np.array([t[:5] for t in T]);t0=19.0-TG;print('target FUV-G',t0,'FUV-NUV',19.0-16.4)
for lo,hi in((-.3,-.1),(-.1,.2),(.2,2)):
    w=(A[:,1]>lo)&(A[:,1]<=hi);print('activity',lo,hi,'n',w.sum(),'FUV-G percentiles',np.round(np.percentile(A[w,2],[1,5,25,50,75]),2),'as blue or bluer than target',int((A[w,2]<=t0).sum()))
for t in sorted(T,key=lambda t:t[2])[:25]:print([round(v,2) if isinstance(v,float) else v for v in t])
json.dump(dict(stars=T,n_not_detected=nf,n_similar=NS,n_sampled=len(S)),open('active_out.json','w'))
