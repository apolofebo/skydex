"""Start and end of the fades in each TESS sector, odd against even cycles, and how much one cycle resembles the next."""
import numpy as np,json
C=json.load(open('clock.json'));P,t0=C['P'],C['t0'];O=[];J=json.load(open('phase.json'))
for s in(6,33,44,45,71,72):
    z=np.load(f'l{s}.npz');t=z['t'];i=[n.endswith('899456') for n in z['near']].index(True);bg=z['bg'];ok=bg<np.median(bg)*1.6+20;y=z['q'][i];x=(t-t.mean())/13
    b=np.floor(t/.0834);u=np.unique(b[ok]);T=np.array([t[ok&(b==k)].mean() for k in u]);Y=np.array([np.median(y[ok&(b==k)]) for k in u]);hi=np.array([np.percentile(Y[abs(T-c)<2.4],93) for c in T]);lo=np.percentile(Y,5);f=(Y-lo)/(hi-lo)
    # shift of the zero so that no fade is cut
    ph=((T-t0)/P);g=np.arange(-.75,.75,.05);W=lambda a:(a+.5)%1-.5
    pr=np.array([np.median(f[abs(W(ph-c))<.035]) for c in g]);c=[q for q in J['tess'] if q[0]==s][0][2]
    G=np.arange(-.5,.5,.01);p=np.array([np.median(f[abs(W(ph-c-a))<.04]) for a in G]);low=p<.5;L=G[low];st,en=c+L.min(),c+L.max()
    n=np.floor(ph-c+.5).astype(int);fr=ph-c-n;M={}
    for k in np.unique(n):
        m=n==k
        if m.sum()>14:o=fr[m].argsort();M[k]=np.interp(np.arange(-.45,.451,.05),fr[m][o],f[m][o])
    ks=sorted(M);r1=[np.corrcoef(M[k],M[k+1])[0,1] for k in ks if k+1 in M];r2=[np.corrcoef(M[k],M[k+2])[0,1] for k in ks if k+2 in M]
    fade=[M[k].min() for k in ks];O.append([s,st,en,float(np.mean(low)),float(np.median(r1)),float(np.median(r2)),len(ks),int(sum(v<.5 for v in fade))])
    print('S%d fade from %.2f to %.2f, time below half %.0f%%, likeness next cycle %.2f, second next %.2f; cycles %d, with a fade below half %d'%tuple([s,st,en,100*O[-1][3]]+O[-1][4:]))
json.dump(O,open('edges.json','w'))
q=np.array([a[2] for a in J['tess']]);print('scatter of the six TESS phases',q.std(ddof=1))
for a in J['tess']:
    m=[z for z in J['ztf'] if abs(z[0]-a[1])<60 and z[2]<.1]
    print(a[0],round(a[2],3),[(round(z[0]),round(z[1],3),round(z[2],3)) for z in m])
# would a random walk of this size keep Gaia and ZTF in step?
R=json.load(open('clock.json'))['rows'];print([(r[0],round(r[2],3),round(r[3],3)) for r in R],C['P'],C['eP'])
