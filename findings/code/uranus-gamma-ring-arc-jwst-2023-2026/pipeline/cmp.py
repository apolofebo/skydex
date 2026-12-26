import csv,numpy as np
RN=['6','5','4','alpha','beta','eta','gamma','delta','lambda','epsilon']; RNi={r:i for i,r in enumerate(RN)}
import sys; sys.path.insert(0,'work/wC'); 
from wf import ND,KP,RA
EP1,EP2,EP3=2460708.568074,2460955.765057,2461321.6055
wr=lambda x:(np.asarray(x)+180)%360-180
S=list(csv.DictReader(l for l in open('work/wN/findings/code/uranus-ring-waves-jwst-2025/waves.csv') if l[0]!='#'))
def load(t):
    d=np.load('work/x/amp_%s.npz'%t); return d
def pick(d,r,m,w): q=np.flatnonzero((d['r']==r)&(d['m']==m)); return q[np.argmin(abs(d['w'][q]-w))]
if __name__=='__main__':
    D={t:load(t) for t in ('f140','f162','f150')}
    st={t:[] for t in D}
    for s in S:
        r=RNi[s['ring']]; m=int(s['m']); k=int(s['family_k']); mm=max(m,1); w0=m*ND[r]+k*KP[r]; j=m+k
        line='%-7s m=%2d k=%+d'%(s['ring'],m,k); 
        o2=float(s['two_visit_speed']) if s['two_visit_speed'] else None; eo=float(s['two_visit_speed_err'] or 0)
        p1,p2=float(s['visit1_phase_deg']),float(s['visit2_phase_deg']); e1,e2=float(s['visit1_phase_err']),float(s['visit2_phase_err'])
        for t,(pref,eref,T0,T1) in dict(f140=(p2,e2,EP2,EP3),f162=(p2,e2,EP2,EP2),f150=(p1,e1,EP1,EP1)).items():
            d=D[t]; q=pick(d,r,m,w0); A=np.hypot(d['a'][q],d['b'][q]); ph=np.degrees(np.arctan2(d['b'][q],d['a'][q])); sn=A/d['e'][q]
            dt=T1-T0
            if dt and o2 is None: line+=' | %s SN %5.1f      '%(t,sn); continue
            wv=(o2*mm if dt else 0); pred=pref+wv*dt; ep=np.hypot(eref,eo*mm*dt); res=wr(ph-pred); et=np.hypot(ep,57.3/sn)
            line+=' | %s SN %5.1f %+6.0f+-%3.0f'%(t,sn,res,et); st[t].append((r,m,k,sn,res,et))
        print(line)
    for t in st:
        x=np.array(st[t],float)
        for lo in (3,5,8):
            q=x[:,3]>lo; z=np.exp(1j*np.radians(x[q,4])); good=q&(x[:,5]<45); print(t,'SN>',lo,q.sum(),'mean cos %.2f'%z.real.mean(),'| err<45:',good.sum(),'mean cos %.2f'%np.cos(np.radians(x[good,4])).mean(),'median |res| %.0f, median err %.0f, chi %.2f'%(np.median(abs(x[good,4])),np.median(x[good,5]),np.sqrt(np.mean((x[good,4]/x[good,5])**2))))
