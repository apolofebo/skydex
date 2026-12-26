"""TIC 466169044: secondary eclipse measured relative to the primary transit in the same pixels, so that crowding and the
flux scale cancel. Run: python3 audit.py"""
from tesspix import *
import json
TIC,ra,de,P,T0,D='466169044',301.406160,-61.929850,9.65419,3131.189,2.7/24
S=[13,27,67,94,101,102,103,104];PUB=54300.  # ppm, primary depth in the finding (pixel model)
M_HOST=14.6263-5*np.log10(22.598);M_T1=13.8529-5*np.log10(1.243);RATIO=10**(-.4*(M_T1-M_HOST))
print('host M_T %.2f; TRAPPIST-1-like secondary %.0f ppm'%(M_HOST,RATIO*1e6))
yy,xx=np.mgrid[:15,:15];SC={}
for s in S:
    t,F,X,Y,R,i0,g=scene(TIC,s,ra,de);r=np.hypot(xx-X[i0],yy-Y[i0]);O=np.median(F,0)
    sky=np.median(F[:,(r>3)&(O<np.percentile(O,35))],1);SC[s]=(t,F-sky[:,None,None],sky,r,X[i0],Y[i0])
def series(s,w):
    t,F,sky,r,x0,y0=SC[s];a=r<w;return t,F[:,a].sum(1),sky
def box(s,c,w,win=.45,inj=0.):
    """absolute flux drop (e/s) in a box at time c: local quadratic + sky term"""
    t,f,b=SER[s,w];p=abs((t-T0+P/2)%P-P/2);own=abs((c-T0+P/2)%P-P/2)<.02   # mask the primary transit unless it is the target
    m=(abs(t-c)<win)&(own|(p>.62*D));x,f,b=t[m]-c,f[m]-inj*(abs(t[m]-c)<D/2),b[m]
    n=(30 if np.median(np.diff(t))>.015 else 10)/1440;B=np.floor(x/n);u,i=np.unique(B,return_inverse=True)
    if len(u)<12:return None
    k=np.bincount(i);x,f,b=[np.bincount(i,z)/k for z in (x,f,b)];q=abs(x)<.42*D;o=abs(x)>.6*D
    if q.sum()*n<.7*.84*D or (x[o]<0).sum()*n<.12 or (x[o]>0).sum()*n<.12 or np.ptp(b)>60:return None
    u=q|o;x,f,b,q=x[u],f[u],b[u],q[u]*1.;A=np.stack([np.ones_like(x),x,x*x,(b-b.mean())/(np.ptp(b)+1e-9),-q],1);g=np.ones(len(x),bool)
    for _ in range(4):
        co=np.linalg.lstsq(A[g],f[g],rcond=None)[0];r=f-A@co;sd=1.4826*np.median(abs(r[g]));g=(abs(r)<4*sd)|(q>0)
    return co[4]
SER={};out=dict(host_MT=M_HOST,expected_ppm=RATIO*1e6)
def epochs(s,ph):
    t=SC[s][0];return [T0+(k+ph)*P for k in range(int(np.floor((t[0]-T0)/P))-1,int(np.ceil((t[-1]-T0)/P))+1) if t[0]<T0+(k+ph)*P<t[-1]]
for w in (1.0,1.5,2.0):
    for s in S:SER[s,w]=series(s,w)
    sc={};sd={}
    for s in S:
        v=[d for c in epochs(s,0) for d in [box(s,c,w)] if d is not None];t=SC[s][0]
        z=[d for q in np.arange(t[0]+.3,t[-1]-.3,.04) if abs((q-T0+P/2)%P-P/2)>.25 and abs((q-T0)%P-P/2)>.25 for d in [box(s,q,w)] if d is not None]
        if len(z)<20:continue
        sd[s]=np.std(z)
        if v:sc[s]=(np.mean(v),len(v))
    # flux of a 100% eclipse per sector: primary drop / published depth; one common scale (same star, same aperture) plus per-sector values shown
    def sec(ph,secs=S,f=0.):
        a=[(box(s,c,w,inj=f*sc[s][0]/PUB if s in sc else 0),s,c) for s in secs if s in sd and s in sc for c in epochs(s,ph)];a=[(d/sc[s][0]*PUB,sd[s]/sc[s][0]*PUB,s,c) for d,s,c in a if d is not None]
        if not a:return np.nan,np.nan,0,[]
        d,e=np.array([q[0] for q in a]),np.array([q[1] for q in a]);W_=e**-2;return (W_*d).sum()/W_.sum(),W_.sum()**-.5,len(a),a
    ph=np.arange(.025,.9751,.005);Z=np.array([sec(p)[:2] for p in ph]);h=sec(.5);ok=np.isfinite(Z[:,0]);snr=Z[ok,0]/Z[ok,1]
    print(f'aperture {w}: primary e/s by sector',{s:(round(v[0],1),v[1],round(sd[s],1)) for s,v in sc.items()});print('   phase 0.5: %.0f+-%.0f ppm (n=%d)'%h[:3],'events',[(a[2],round(a[3],1),round(a[0]),round(a[1])) for a in h[3]])
    rec=np.nanmean([(sec(a,f=RATIO*1e6)[0]-sec(a)[0])/(RATIO*1e6) for a in (.15,.3,.5,.7,.85)]);sg=Z[ok,1]*max(1,snr.std());ex=(RATIO*1e6-Z[ok,0])/sg;he=(RATIO*1e6-h[0])/(h[1]*max(1,snr.std()))
    print('   injected eclipse recovered %.2f; excluded at phase 0.5 by %.1f sd; share of phases excluded >3 sd %.0f%%, >2 sd %.0f%%; 3-sd limit at 0.5 %.0f ppm'%(rec,he,100*(ex>3).mean(),100*(ex>2).mean(),h[0]+3*h[1]*max(1,snr.std())))
    j=np.argmax(np.where(ok,Z[:,0],-1e9));print('   scan: coverage %.0f%%, median err %.0f, SNR sd %.2f, SNR max %.1f at %.3f; deepest %.0f+-%.0f at %.3f; phases where a %d ppm eclipse is allowed at 3 sigma: %s'%(100*ok.mean(),np.median(Z[ok,1]),snr.std(),snr.max(),ph[ok][snr.argmax()],Z[j,0],Z[j,1],ph[j],RATIO*1e6,np.round(ph[ok][(RATIO*1e6-Z[ok,0])/(Z[ok,1]*max(1,snr.std()))<3],3).tolist()))
    out[str(w)]=dict(half=h[:3],events=h[3],scan_snr_sd=snr.std(),scan_snr_max=snr.max(),median_err=np.median(Z[ok,1]),injected_recovered=rec,excl_half=he,phases_excl3=(ex>3).mean(),phases_excl2=(ex>2).mean(),lim3_half=h[0]+3*h[1]*max(1,snr.std()),primary={s:v for s,v in sc.items()})
    if w==1.0:open('phase_scan.csv','w').write('phase,depth_ppm,err_ppm\n'+'\n'.join(f'{a:.3f},{b[0]:.0f},{b[1]:.0f}' for a,b in zip(ph,Z) if np.isfinite(b[0]))+'\n')
json.dump(out,open('results.json','w'),indent=1,default=float)
