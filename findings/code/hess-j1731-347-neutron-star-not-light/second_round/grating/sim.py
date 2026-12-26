from ana import *
# fake data: Poisson from truth model + background (background region expectation = observed counts of the region), same spectra, same fit
rng=np.random.default_rng(1); OB=('0722190201','0673930101'); H=hfor('w70'); A=[spec(o,i,d) for o in OB for i in INS for d in(1,2)]; g=groups(A)
R={k:rows(A,k,H) for k in('M','P')}
N=400
for tr in('M','P'):
    out=[]
    for n in range(N):
        D=[]
        F=R[tr].copy()
        F[:,1]=rng.poisson(R[tr][:,1]); F[:,5]=rng.poisson(R[tr][:,5]); F[:,0]=rng.poisson(R[tr][:,3]+R[tr][:,1]*R[tr][:,2]); F[:,4]=rng.poisson(R[tr][:,7]+R[tr][:,5]*R[tr][:,6])
        r=[]
        for k in('M','P'):
            Q=F.copy(); Q[:,3]=R[k][:,3]; Q[:,7]=R[k][:,7]; r.append(fitS(Q,g))
        out.append([r[0][0],r[0][3],r[1][0],r[1][3],r[0][4]-r[1][4]])
    o=np.array(out); print('truth',tr,'S/M mean %.3f sd %.3f | S/P mean %.3f sd %.3f | lnL(P)-lnL(M) mean %.2f sd %.2f; P(other model off >3 sigma) %.3f; frac dlnL>+0.57: %.3f'%(o[:,0].mean(),o[:,0].std(),o[:,2].mean(),o[:,2].std(),o[:,4].mean(),o[:,4].std(),(np.abs(o[:,3 if tr=='M' else 1])>3).mean(),(o[:,4]>.57).mean()),flush=True)
    print('   P(formal verdict by rule)=%.3f'%(((np.abs(o[:,1])<2)&(np.abs(o[:,3])>3)).mean() if tr=='M' else ((np.abs(o[:,3])<2)&(np.abs(o[:,1])>3)).mean()),flush=True)
