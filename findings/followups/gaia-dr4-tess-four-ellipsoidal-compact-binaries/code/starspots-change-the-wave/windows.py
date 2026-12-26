"""Does the half-orbit wave hold still? Fit it in consecutive stretches of about 5 orbits (3.3 d), each sector. Run after get.py, get2.py, audit.py."""
import numpy as np,json
O=json.load(open('results.json'));Pb,T0=O['orbit']['P'],O['orbit']['T0_BTJD'];out=[]
for s in(23,50):
    z=np.load(f's{s}.npz');t,f,bg=z['t'],z['ap1_6'],z['bg'];k=bg<np.quantile(bg,.93);seg=np.cumsum(np.r_[0,np.diff(t)>.3])
    for u in np.unique(seg):
        w=np.where(seg==u)[0];k[w]&=(t[w]>t[w[0]]+.25)&(t[w]<t[w[-1]]-.1)
    t,f,seg=t[k],f[k]/np.median(f[k]),seg[k]
    for u in np.unique(seg):
        w=seg==u;L=np.ptp(t[w]);n=max(1,round(L/3.3))
        for i in range(n):
            q=w&(t>=t[w].min()+i*L/n)&(t<=t[w].min()+(i+1)*L/n)
            if np.ptp(t[q])<2:continue
            x,y=t[q],f[q];h=2*np.pi*(x-T0)/Pb;A=np.c_[np.ones(q.sum()),x-x.mean(),(x-x.mean())**2,np.cos(h),np.sin(h),np.cos(2*h),np.sin(2*h),np.cos(3*h),np.sin(3*h)];g=np.ones(len(x),bool)
            for _ in range(4):p=np.linalg.lstsq(A[g],y[g],rcond=None)[0];r=y-A@p;g=abs(r)<4*1.4826*np.median(abs(r[g]))
            out.append((s,round(float(x.mean()),2),*np.round(1e3*np.array([np.hypot(p[3],p[4]),(np.degrees(np.arctan2(p[4],p[3]))%360)*1e-3,p[5],p[6],np.hypot(p[7],p[8]),np.std(r[g])]),2 if 0 else 3)))
np.savetxt('windows.csv',np.array(out),'%.3f',',',header='sector,btjd,A1_ppt,phase1_deg,cos2_ppt,sin2_ppt,A3_ppt,rms_ppt',comments='')
print(open('windows.csv').read())
