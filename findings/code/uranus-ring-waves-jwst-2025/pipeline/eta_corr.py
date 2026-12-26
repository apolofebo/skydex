"""eta ring waves after removing the light that spills over from the gamma ring: Cressida's m=3 wave and the claimed planet-driven m=17 wave (Hahn et al. 2026)"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; EP={1:2460708.5680738916,2:2460955.765057}; J0=2446450.0; wr=lambda x:(x+180)%360-180
orb={v:pickle.load(open('work/out/orb_sw_v%d.pkl'%v,'rb'))['orb'] for v in (1,2)}; print('moons in the orbit file:',list(orb[1].keys())[:20])
def z(v,r,m,k): f=F[v]; n=len(f['r']); q=np.flatnonzero((f['r']==RN.index(r))&(f['m']==m)&(f['k']==k))[0]; return f['u'][q]-1j*f['u'][n+q],f['e'][q]     # wave = Re[z exp(i(m lam - w t))], phase of maximum p = -arg z
for v in (1,2):
    print('--- visit',v)
    for k in (-1,1):
        ms=[m for m in range(4 if k<0 else 1,41) if not (m==17 or (m==3))]; G=np.array([z(v,'gamma',m,k)[0] for m in ms]); H=np.array([z(v,'eta',m,k)[0] for m in ms]); eg=np.array([z(v,'gamma',m,k)[1] for m in ms]); eh=np.array([z(v,'eta',m,k)[1] for m in ms])
        X=np.stack([G],1); c=np.vdot(G,H)/np.vdot(G,G); r=H-c*G; sc=np.sqrt(np.mean(np.abs(r)**2)/2); hi=np.array(ms)>=8; sc2=np.sqrt(np.mean(np.abs(r[hi])**2)/2); print('k=%+d leakage eta/gamma = %.3f at %+.0f deg; scatter left in eta (one component) %.2f DN/deg (m>=8: %.2f), formal %.2f; variance explained %.2f'%(k,abs(c),np.degrees(np.angle(c)),sc,sc2,np.median(eh),1-np.sum(np.abs(r)**2)/np.sum(np.abs(H)**2)))
        if k==-1:
            for m,lab in ((3,'Cressida'),(17,'(inward m=17)')):
                a,e=z(v,'eta',m,k); g,_=z(v,'gamma',m,k); b=a-c*g; p=-np.degrees(np.angle(b)); I=F[v]['I0'][5]; ee=max(sc2,e); s='eta m=%d k=%+d raw %.2f DN/deg (%.2f%%), after removal %.2f +- %.2f DN/deg (%.2f +- %.2f%%), phase of maximum %.0f +- %.0f'%(m,k,abs(a),100*abs(a)/I,abs(b),ee,100*abs(b)/I,100*ee/I,p,np.degrees(ee/abs(b)))
                if m==3:
                    lc=np.degrees(orb[v]['Cressida'][1])%360 if 'Cressida' in orb[v] else (17.44+776.5826393*(EP[v]-J0))%360; s+=' | minus 3 x longitude of Cressida (%.2f): %+.0f deg'%(lc,wr(p-3*lc))
                print(s)
        else:
            a,e=z(v,'eta',17,k); g,_=z(v,'gamma',17,k); b=a-c*g; p=-np.degrees(np.angle(b)); I=F[v]['I0'][5]; ee=max(sc2,e); t=EP[v]-(2446796.5+.5+.000793); pub=17*(20.7+1232.0416*(EP[v]-2446797.0)); print('eta m=17 k=+1 (Hahn et al.) raw %.2f DN/deg (%.2f%%), after removal %.2f +- %.2f DN/deg (%.2f +- %.2f%%), 95%% limit about %.2f%%; phase of maximum minus published phase of the pattern %+.0f +- %.0f'%(abs(a),100*abs(a)/I,abs(b),ee,100*abs(b)/I,100*ee/I,100*(abs(b)+2*ee)/I,wr(p-pub),np.degrees(ee/abs(b))))
# size of the gamma comb in km with the brightness/width ratio found from the published modes
for v in (1,2):
    f=F[v]; n=len(f['r']); A=np.hypot(f['u'][:n],f['u'][n:])/f['I0'][6]; s=(f['r']==6)&(np.abs(f['k'])==1); kn=((f['k']==1)&(f['m']<=2))|((f['k']==-1)&(f['m']==6)); s0=s&~kn&(f['m']>=1); tot=np.sqrt((A[s0]**2).sum()/2); s1=s0&~((f['k']==-1)&(f['m']==3)); print('visit %d: gamma waves not in any published orbit model: total rms %.1f%% of the light -> rms width change %.2f km with ratio 0.47, i.e. centre line %.2f km (one edge moving)'%(v,100*tot,tot/.47*3.38,tot/.47*3.38/2),'; without m<=2 inward: %.1f%%'%(100*np.sqrt((A[s0&(f['m']>=3)]**2).sum()/2)))
