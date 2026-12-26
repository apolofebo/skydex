"""outward (k=+1) waves: planet-driven candidates in rings 6,5,4,alpha,beta (A'Hearn et al. 2022, Table 4: m=2,7-13 and 11-18; Mankovich et al. 2025), Hahn's eta m=17, and outliers from the smooth trend in all rings"""
from waves import *          # brings pick, W, I0, INF, T, ES
import sys
print('######## planet'); RAT=.47; out=[]
def cl(e,r,k,ms):
    """remove leakage of the gamma ring (one complex factor per ring, family and data set, from all waves m>=5)"""
    A=[(m,pick(e,r,m,k),pick(e,6,m,k),pick(e,7,m,k)) for m in range(1,61)]; A=[a for a in A if a[1] and a[2] and a[3]]; mm=np.array([a[0] for a in A]); z=np.array([a[1][0] for a in A]); s=np.array([a[1][1] for a in A])*INF[e][0]; g=np.array([a[2][0] for a in A]); 
    u=(mm>=5); c=0; w=1/s**2
    for _ in range(6): c=(w[u]*np.conj(g[u])*z[u]).sum()/(w[u]*abs(g[u])**2).sum(); d=abs(z-c*g); sc=1.5*np.median(d[u]); w=1/(s**2+sc**2+d**2)
    y=z-c*g; o={}
    for m in ms:
        i=np.flatnonzero(mm==m)[0]; nb=(abs(mm-m)<=6)&(mm!=m)&(mm>=5); f=np.median(abs(y[nb]))/1.1774; o[m]=(y[i],max(f,s[i]),s[i])
    return o,c
for r in (0,1,2,3,4):
    ms=[2]+list(range(7,19)); C={e:cl(e,r,1,ms) for e in ES}
    print('ring',RN[r],'leak of gamma',{e:round(float(abs(C[e][1])),4) for e in ES})
    for m in ms:
        a=[C[e][0][m] for e in ES]; row=[100*abs(x[0])/I0[r] for x in a]; sn=[abs(x[0])/x[1] for x in a]; v=C['v1'][0][m]; lim=(abs(v[0])+2*v[1])/I0[r]
        # coherence of all epochs for a constant speed near any resonance: chi2 of best speed is not useful (free speed): report size only; expected chance of the largest S/N
        out.append((RN[r],m,row[0],100*v[1]/I0[r],sn[0],row[3],sn[3],row[4],sn[4],100*lim,lim/RAT*W[r])); print('  m=%2d v1 %.2f%% (%.1f times neighbours), v2 %.2f%% (%.1f), F140M %.2f%% (%.1f); 95%% limit %.2f%% of the light = %.3f km in width'%(m,row[0],sn[0],row[3],sn[3],row[4],sn[4],100*lim,lim/RAT*W[r]))
x=np.array([[o[4],o[6],o[8]] for o in out]); n=len(x); print('largest over %d ring-m cells: v1 %.1f, v2 %.1f, F140M %.1f; Rayleigh expects %.1f'%(n,*x.max(0),np.sqrt(2*np.log(n)))); print('joint S/N (root sum) top:',sorted([(round(float(np.sqrt((a**2).sum())),1),o[0],o[1]) for a,o in zip(x,out)])[::-1][:5])
with open(X+'planet_limits.csv','w') as f: f.write('ring,m,v1_percent,v1_noise_percent,v1_SN,v2_percent,v2_SN,f140_percent,f140_SN,limit95_percent,limit95_width_km\n'); f.writelines(','.join(str(round(v,4)) if not isinstance(v,(str,int)) else str(v) for v in o)+'\n' for o in out)
# Hahn eta m=17
r=5; t0=2446797.0; pub=1232.0416; EPO={'v1':2460708.568074,'f150':2460708.568074,'f162':2460955.765057,'v2':2460955.765057,'f140':2461321.6055}
tot=[]
for e in ES:
    o,c=cl(e,5,1,[16,17,18]); y,f,s=o[17]; w0=17*ND[r]+KP[r]; te=EPO[e]
    # pick phases: angle of z at the epoch of the reduction; prediction for wave max at longitude 20.7 + pub*(t-t0)
    p=np.degrees(-np.angle(y)); 
    for lab,te in (('',EPO[e]),): q=wr(p-17*(20.7+pub*(te-t0)))
    raw=pick(e,5,17,1); print('eta m=17 k=+1 %s: raw %.2f%%, gamma leak %.3f, cleaned %.2f +- %.2f%% (S/N %.1f), size expected for 0.311 km: about %.1f%%; phase against the published wave %+.0f +- %.0f'%(e,100*abs(raw[0])/I0[r],abs(c),100*abs(y)/I0[r],100*f/I0[r],abs(y)/f,100*.47*.311/2.23,q,np.degrees(f/abs(y)))); tot.append((y/I0[r],f/I0[r],q))
# upper limit combined, projected on any phase
w=np.array([1/f**2 for _,f,_ in tot]); a2=np.sqrt(max((w*np.array([abs(y)**2 for y,_,_ in tot])).sum()/w.sum()-2/w.mean(),0)); print('   projected on published phase (percent):',[round(float(100*abs(y)*np.cos(np.radians(q))),2) for y,_,q in tot],'+-',[round(float(100*f),2) for _,f,_ in tot])
# outliers from the smooth trend
print('outward waves standing out of the trend (size over running median of 8 neighbours; robust scatter)')
for r in (5,6,7,9):
    for k in (1,-1):
        for e in ('v1',):
            mm=np.array([m for m in range(3,79) if m+k>0]); L_=[]
            z={ee:np.array([abs(pick(ee,r,int(m),k)[0])/I0[r]*100 if pick(ee,r,int(m),k) else np.nan for m in mm]) for ee in ('v1','v2','f140')}; R={}
            for ee in z: med=np.array([np.nanmedian(z[ee][(abs(mm-m)<=5)&(mm!=m)]) for m in mm]); R[ee]=z[ee]/med
            i=np.argsort(-R['v1'])[:5]; n=len(mm); print(RN[r],'k=%+d'%k,', '.join('m=%d v1 %.2f%% %.1fx, v2 %.1fx, F140M %.1fx'%(mm[a],z['v1'][a],R['v1'][a],R['v2'][a],R['f140'][a]) for a in i),'| Rayleigh largest of %d expected %.1fx (99%% %.1fx)'%(n,np.sqrt(np.log2(n)),np.sqrt(np.log2(n/.01))))
