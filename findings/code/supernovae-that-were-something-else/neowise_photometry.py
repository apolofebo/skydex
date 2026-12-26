# NEOWISE and AllWISE single exposures from IRSA: part 1 fetches, part 2 makes one mean per visit and the excess over the visits before the event
import requests,io,time,pandas as pd,numpy as np
S=requests.Session(); S.headers['User-Agent']='archive-client/1.0'
T=dict(saz=(27.2875,8.50978),wqo=(118.06292,-1.14111),gzi=(266.52017,42.27625))
for k,(ra,de) in T.items():
    for tb,cols in (('neowiser_p1bs_psd','ra,dec,mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,cc_flags,qual_frame,qi_fact,saa_sep,moon_masked,nb,na,w1rchi2,w2rchi2'),('allwise_p3as_mep','ra,dec,mjd,w1mpro_ep as w1mpro,w1sigmpro_ep as w1sigmpro,w2mpro_ep as w2mpro,w2sigmpro_ep as w2sigmpro')):
        q=f"SELECT {cols} FROM {tb} WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},0.0045))=1"
        for t in range(3):
            try:
                r=S.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=q,FORMAT='csv'),timeout=170); r.raise_for_status(); break
            except Exception as e: print(k,tb,repr(e)[:100]); time.sleep(5)
        open(f'data/{k}_{tb}.csv','w').write(r.text); print(k,tb,len(r.text.splitlines())-1,flush=True); time.sleep(1)

# part 2
import pandas as pd,numpy as np
PK=dict(saz=59819,wqo=59867,gzi=59722)   # brightest ZTF day
T=dict(saz=(27.2875,8.50978),wqo=(118.06292,-1.14111),gzi=(266.52017,42.27625))
F0=dict(w1=309540.,w2=171787.)
for k,(ra,de) in T.items():
    L=[]
    for tb in ('allwise_p3as_mep','neowiser_p1bs_psd'):
        d=pd.read_csv(f'data/{k}_{tb}.csv'); d['src']=tb[:3]; L.append(d)
    d=pd.concat(L); d['r']=np.hypot((d.ra-ra)*np.cos(np.radians(de)),d.dec-de)*3600
    n0=len(d); d=d[(d.r<3)&~((d.src=='neo')&((d.qual_frame<=0)|(d.qi_fact<=0)|(d.saa_sep<=0)))]
    d=d.sort_values('mjd'); d['v']=(d.mjd.diff()>30).cumsum(); print('==',k,n0,len(d))
    P=[]
    for v,g in d.groupby('v'):
        o=[g.mjd.median(),len(g)]
        for b in ('w1','w2'):
            q=g[g[b+'sigmpro'].notna()]; 
            if q.src.iloc[:1].eq('neo').any(): q=q[q.cc_flags.astype(str).str.zfill(4).str[0 if b=='w1' else 1].eq('0')]
            f=F0[b]*10**(-.4*q[b+'mpro']); 
            if len(f)<3: o+=[np.nan,np.nan]; continue
            m=np.median(f); s=1.4826*np.median(abs(f-m)); f=f[abs(f-m)<4*max(s,.03*m)]; o+=[f.mean(),max(f.std(ddof=1),.02*m)/np.sqrt(len(f))]
        P.append(o)
    P=pd.DataFrame(P,columns='mjd n w1 e1 w2 e2'.split()); pre=P.mjd<PK[k]-60
    for b,e in (('w1','e1'),('w2','e2')):
        B=P[b][pre]; P['d'+b]=P[b]-B.mean(); P['s'+b]=P['d'+b]/np.hypot(np.hypot(P[e],.01*B.mean()),B.std(ddof=1)/np.sqrt(pre.sum()))
        print(b,'pre-event mean %.2f scatter %.3f (%.1f%%) n=%d; mean stat err %.3f'%(B.mean(),B.std(ddof=1),100*B.std(ddof=1)/B.mean(),pre.sum(),P[e][pre].mean()))
    w=2.699-2.5*np.log10(P.w1[pre].mean()/F0['w1']*F0['w2']/P.w2[pre].mean())-2.699; print('pre-event W1-W2 (Vega) %.2f'%w)
    P['day']=P.mjd-PK[k]; print(P[['mjd','day','n','w1','e1','w2','e2','dw1','dw2','sw1','sw2']].round(2).to_string(index=False))
