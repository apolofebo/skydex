"""same (ring, m, speed) list fitted jointly in SW and in LW: phases, relative amplitudes, scrambled controls"""
import sys; sys.path.insert(0,'work/wB/code'); from wv import *; import csv
rng=np.random.default_rng(5); v=int(sys.argv[1]); nctl=int(sys.argv[2]); L=pickle.load(open(W+'data/list_sw_v%d.pkl'%v,'rb')); modes=L['modes']; RS,RL=sw(v),lw(v); IS,IL=light(v,'sw'),light(v,'lw'); T=span(RS)
def cov(N,sig,s2): P=np.tile(1/np.asarray(sig)**2,2); C=np.linalg.inv(N+np.diag(P)); return C@N@C*s2+0*C
sS=priors(IS,modes,0.08); uS,NS,hS,gS=solve(RS,modes,sS); s2S=(RS.c2-gS)/RS.np; eS=np.sqrt(np.diag(cov(NS,sS,s2S))).reshape(2,-1).T
sL=priors(IL,modes,0.08); uL,NL,hL,gL=solve(RL,modes,sL); s2L=(RL.c2-gL)/RL.np; eL=np.sqrt(np.diag(cov(NL,sL,s2L))).reshape(2,-1).T
print('visit',v,'modes',len(modes),'SW chi2/dof %.3f LW chi2/dof %.3f (start %.3f)'%(s2S,s2L,RL.c2/RL.np),'light SW',IS.round(0),'LW',IL.round(0))
rs=np.array([q[0] for q in modes]); fS=(uS[:,0]+1j*uS[:,1])/IS[rs]; fL=(uL[:,0]+1j*uL[:,1])/IL[rs]; dS=np.sqrt((eS**2).mean(1))/IS[rs]; dL=np.sqrt((eL**2).mean(1))/IL[rs]
dph=np.degrees(np.angle(fL/fS)); eph=np.degrees(np.sqrt((dL/np.abs(fL))**2+(dS/np.abs(fS))**2)); rat=np.abs(fL)/np.abs(fS); o=np.argsort(-np.abs(uL[:,0]+1j*uL[:,1])/np.sqrt((eL**2).mean(1)))
rows=[]
for k in o: q=modes[k]; rows.append([v,RN[q[0]],q[1],round(q[2],1),round(100*abs(fS[k]),3),round(100*dS[k],3),round(np.degrees(np.angle(fS[k])),1),round(100*abs(fL[k]),3),round(100*dL[k],3),round(np.degrees(np.angle(fL[k])),1),round(dph[k],1),round(eph[k],1),round(rat[k],2),round(abs(fL[k])/dL[k],1)])
hd=['visit','ring','m','speed_deg_per_day','SW_amp_pct','SW_err','SW_phase_deg','LW_amp_pct','LW_err','LW_phase_deg','dphase_deg','dphase_err','LW/SW','LW_SN']
csv.writer(open(W+'lw_waves_v%d.csv'%v,'w')).writerows([hd]+rows); print(' '.join('%8s'%h[:8] for h in hd)); [print(' '.join('%8s'%x for x in r)) for r in rows[:64]]
# agreement statistic: weighted phase coherence between SW and LW amplitude vectors
def stat(fL,dL,fS): w=1/dL**2; num=np.sum(w*np.real(fL*np.conj(fS))); return num/np.sqrt(np.sum(w*np.abs(fL)**2)*np.sum(w*np.abs(fS)**2)),num/np.sum(w*np.abs(fS)**2),num/np.sqrt(np.sum(w*np.abs(fS)**2))
c0=stat(fL,dL,fS); print('REAL coherence %.4f slope LW/SW %.3f signal/noise %.0f; median |dphase| %.1f deg; within 20 deg: %d/%d'%(*c0,np.median(np.abs(dph)),(np.abs(dph)<20).sum(),len(dph)))
big=np.abs(fL)/dL>8; print('waves with LW S/N>8: %d, median |dphase| %.1f, rms dphase %.1f, median LW/SW %.2f, chi2 of dphase/err %.2f'%(big.sum(),np.median(np.abs(dph[big])),np.sqrt(np.mean(dph[big]**2)),np.median(rat[big]),np.mean((dph[big]/eph[big])**2)))
# controls on the LW data with the true waves taken out and on the raw LW data
bL=resid(RL,modes,uL); out={}
def fit(md,b): sg=priors(IL,md,0.08); u,N,h,g=solve(RL,md,sg,b=b); e=np.sqrt(np.diag(cov(N,sg,s2L))).reshape(2,-1).T; r=np.array([q[0] for q in md]); return (u[:,0]+1j*u[:,1])/IL[r],np.sqrt((e**2).mean(1))/IL[r]
taken={(q[1]) for q in modes}
def far(m,o,cyc=1.2): return all(not(q[1]==m and abs(q[2]-o)*m*T/360<cyc) for q in modes)
for name,mk in (('wrong m',lambda q:(q[0],int(np.clip(q[1]+rng.choice([-7,-6,-5,-4,-3,3,4,5,6,7,8,9]),1,90)),q[2])),('wrong speed',lambda q:(q[0],q[1],q[2]+rng.choice([-1,1])*rng.uniform(1.5,5)*360/T/q[1])),('reversed',lambda q:(q[0],q[1],-q[2]+rng.uniform(-1,1)*360/T/q[1]))):
    for lab,b in (('raw',RL.b),('waves removed',bL)):
        C=[]; A=[]
        for t in range(nctl):
            md=[]; kk=[]
            for k,q in enumerate(modes):
                for tr in range(20):
                    n=mk(q)
                    if far(n[1],n[2]) and all(not(n[1]==p[1] and abs(n[2]-p[2])*n[1]*T/360<1.0) for p in md): md.append(n); kk.append(k); break
            f,d=fit(md,b); C.append(stat(f,d,fS[kk])[0]); A.append(np.median(np.abs(f)/d))
        C=np.array(C); out[(name,lab)]=C; print('CONTROL %-12s %-14s coherence mean %+.3f sd %.3f max %.3f | median amp S/N %.1f (real %.1f) | real is %.0f sd away'%(name,lab,C.mean(),C.std(),np.abs(C).max(),np.median(A),np.median(np.abs(fL)/dL),(c0[0]-C.mean())/C.std()),flush=True)
# random phases
Z=np.array([stat(fL*np.exp(2j*np.pi*rng.random(len(fL))),dL,fS)[0] for _ in range(20000)]); print('random phases: sd %.3f max %.3f'%(Z.std(),Z.max()))
pickle.dump(dict(modes=modes,fS=fS,fL=fL,dS=dS,dL=dL,ctl=out,rnd=Z,c0=c0,s2=(s2S,s2L)),open(W+'data/cmp_v%d.pkl'%v,'wb'))
