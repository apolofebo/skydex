"""refined pattern speeds: visit 1 to visit 2 (247 d) and 1986 to 2025 (39 yr)"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; EP={1:2460708.5680738916,2:2460955.765057}; J0=2446450.0; dt=EP[2]-EP[1]; wr=lambda x:(x+180)%360-180; INF={'gamma':1.4,'epsilon':4.,'eta':1.2}
def get(v,r,m,k): f=F[v]; n=len(f['r']); q=np.flatnonzero((f['r']==RN.index(r))&(f['m']==m)&(f['k']==k))[0]; a,b=f['u'][q],f['u'][n+q]; A=np.hypot(a,b); return np.degrees(np.arctan2(b,a)),np.degrees(f['e'][q]/A)*INF.get(r,1),A,f['e'][q]
print('ring m type | published speed | speed from the two Webb visits | difference | alias spacing')
T=[('gamma',0,1,1145.576845,.000352,None),('gamma',1,1,2292.904186,.001054,(25.852,2.169,0)),('gamma',2,1,1720.117977,.001217,(26.843,2.762,0)),('gamma',3,-1,765.399832,.001152,(54.989,2.254,180)),('gamma',6,-1,956.418293,.000037,None),('delta',2,-1,562.516205,.000258,(170.383,.666,180)),('delta',23,-1,1074.522858,.000075,None),('epsilon',24,1,1074.522858,.000075,None),('epsilon',14,-1,956.418293,.000037,None)]
for r,m,k,O0,sO,ph in T:
    a,b=get(1,r,m,k),get(2,r,m,k); mm=max(m,1); sg=(1 if m else 1)
    d=wr(b[0]-a[0]-mm*O0*dt); O1=O0+d/mm/dt      # wave = R cos(m lam - w t - p): p grows by w dt (m=0: w = O0)
    e=np.hypot(a[1],b[1])/mm/dt; print('%-8s m=%2d k=%+d | %.6f +- %.6f | %.5f +- %.5f | %+.5f (%.1f sigma) | %.3f'%(r,m,k,O0,sO,O1,e,O1-O0,(O1-O0)/np.hypot(e,sO),360/mm/dt))
# 39-year link with the rule: inner-type waves brightest at the largest radius, outer-type at the smallest radius
print('39-year link')
for r,m,k,O0,sO,ph in T:
    if ph is None: continue
    d0,sd,off=ph; a=get(1,r,m,k); t=EP[1]-J0; d=wr(a[0]-m*(O0*t+d0)-off); print('%-8s m=%d k=%+d: observed minus predicted wave phase in Feb 2025 %+.1f deg, prediction error %.0f deg -> speed %.6f +- %.6f'%(r,m,k,d,m*np.hypot(sd,sO*t),O0+d/m/t,np.hypot(sd,a[1]/m)/t))
print('moons: longitude at the visit epochs from the waves (deg)')
M=dict(Cordelia=(70.00,1074.522858),Ophelia=(298.08,956.418293)); orb={v:pickle.load(open('work/out/orb_sw_v%d.pkl'%v,'rb'))['orb'] for v in (1,2)}
for nme,r,m,k,off in (('Cordelia','delta',23,-1,180),('Cordelia','epsilon',24,1,180),('Ophelia','gamma',6,-1,0),('Ophelia','epsilon',14,-1,180)):
    l0,n0=M[nme]; o=[]
    for v in (1,2):
        a=get(v,r,m,k); ext=(l0+n0*(EP[v]-J0))%360; img=np.degrees(orb[v][nme][1])%360; lw=(a[0]-off)/m; cand=lw+360/m*np.arange(m); c=cand[np.argmin(np.abs(wr(cand-img)))]%360; o.append('V%d: wave %.2f+-%.2f, image of the moon %.2f, 1986 orbit carried forward %.2f'%(v,c,a[1]/m,img,ext)); 
        if v==1: n1=n0+wr(c-ext)/(EP[1]-J0)
    print('%-9s %-8s m=%d '%(nme,r,m),' | '.join(o),'-> mean motion since 1986 %.6f'%n1)
