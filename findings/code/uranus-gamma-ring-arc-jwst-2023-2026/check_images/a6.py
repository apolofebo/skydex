import sys,pickle; from an import *; from a3 import *; base,_=pickle.load(open(O+'a4.pkl','rb')); rng=np.random.default_rng(6); ms=np.arange(21,61)
Tm=np.real(np.exp(1j*np.outer(TH,ms))@(np.exp(-1j*np.outer(ms,np.arange(NN)*2*np.pi/NN))*(2/NN*SPL[ms])[:,None]))
def group(D,gr):
    out=[]
    for g in gr: H=sum(D[i]['H'].astype('f8')/D[i]['c2'] for i in g); b=sum(D[i]['b']/D[i]['c2'] for i in g); out.append(dict(H=H,b=b,c2=1.,t=np.mean([float(D[i]['t']) for i in g]),lev=np.median([D[i]['lev'] for i in g],0)))
    return out
def pmaps(tag,s,ring=2):
    D=load(tag,s); D=group(D,[(0,1,2,3),(4,5),(6,7,8)]) if s=='F140M' else D; X=maps(D,(20,60,150,60,200) if s!='F140M' else (5,10,25,15,30)); t=np.array([float(d['t']) for d in D]); sl=slice(ring*NN,(ring+1)*NN)
    f=np.array([Tm@x[sl] for x,_ in X]); nz=np.array([np.einsum('ij,jk,ik->i',Tm,C[sl,sl],Tm) for _,C in X]); lo=np.array([field(four(x[sl]),np.arange(1,21),TH).real for x,_ in X]); lev=np.median([d['lev'][ring] for d in D]); return t,f,nz,lo,lev
R={}
for tag,s,r in [('b','V1',2),('b','V2',2),('b','F140M',2),('b','V1',3),('b','V2',3),('b','F140M',3),('b','V1',1),('b','V2',1),('b','V1',4),('b','V2',4),('back','V1',2),('back','V2',2)]:
    t,f,nz,lo,lev=pmaps(tag,s,r); nm=NAMES[r]; rate=RT.get(nm,1118.) if tag=='b' else -1147.33
    if nm=='eps': from ext import RT as RX; rate=RX['eps']
    sh=int(round((rate*(EP[s]-EP['V1']))%360)); rl=lambda v:np.roll(v,-sh,-1)   # value at theta1 = theta_s - shift
    f,nz,lo=rl(f),rl(nz),rl(lo); P=f**2-nz; pm=P.mean(0); z=np.exp(1j*TH); q=(pm*z).sum()/pm.sum(); 
    # jackknife over exposures
    J=np.array([(np.delete(P,i,0).mean(0)*z).sum()/np.delete(P,i,0).mean(0).sum() for i in range(len(P))]); ce=np.degrees(np.std(np.angle(J/q)))*np.sqrt(len(P)-1)
    ch=[]
    A=four(np.array([x for x in f[:, ::2]]) ) if 0 else None
    fa=np.fft.fft(f,axis=1)/180
    for _ in range(1000): p=np.exp(2j*np.pi*rng.random(90)); g=field(fa[:,:90]*p,ms,TH).real; pp=(g**2).mean(0); ch.append(abs((pp*z).sum())/pp.sum())
    # rotation rate of the arc within the date
    c=np.unwrap(np.angle((P*z).sum(1))); sl,cv=np.polyfit(t,np.degrees(c),1,cov=True) if len(t)>3 else (np.polyfit(t,np.degrees(c),1),np.eye(2)*np.nan)
    long2=lo**2; hp=np.array([field(np.fft.fft(l)[:90]/180,ms,TH).real for l in long2]); cc=(hp*f).sum()/np.sqrt((hp**2).sum()*(f**2).sum())
    print('%-5s %-6s %-5s rms %.1f noise %.1f (ring level %.0f)  centroid %.0f+-%.0f R %.2f p %.3f  in 135-255 %.2f  arc drift within date %+.0f+-%.0f deg/d  corr with (long waves)^2 %+.3f'%(tag,nm,s,pm.mean()**.5 if pm.mean()>0 else 0,nz.mean()**.5,lev,np.degrees(np.angle(q))%360,ce,abs(q),np.mean(np.array(ch)>=abs(q)),pm[135:255].sum()/pm.sum(),sl[0],cv[0,0]**.5,cc),(np.sign(pm.reshape(24,15).mean(1))*abs(pm.reshape(24,15).mean(1))**.5).round(1))
    R[tag,nm,s]=dict(t=t,f=f,nz=nz,lev=lev,pm=pm)
pickle.dump(R,open(O+'a6.pkl','wb'))
# frame-rate scan: arc power-map agreement between dates against the rate used to carry the longitudes
P={s:smooth(R['b','gamma',s]['pm'],6,1) for s in SETS}; F={s:np.fft.fft(p-p.mean())/np.sqrt(((p-p.mean())**2).sum()) for s,p in P.items()}; kk=np.fft.fftfreq(360,1/360); dn=np.arange(-60,60.001,.01); tot=0; prs=(('V1','V2'),('V1','F140M'),('V2','F140M')); al=[]
for a,b in prs: dt=EP[b]-EP[a]; c=np.array([(np.exp(1j*kk*np.radians(d*dt))*np.conj(F[a])*F[b]).sum().real/360 for d in dn]); al.append(c); print(a,b,'corr at 1147.33: %.2f'%c[np.argmin(abs(dn))])
al=np.array(al); m=al.min(0); i=np.argmax(np.where(abs(dn)<.3,m,-9)); print('best near 0: dn %+.2f'%dn[i],al[:,i].round(2),'; fraction of rates within +-60 deg/d with all three pairs at least as good: %.4f'%np.mean(m>=m[i]-1e-9),' mean corr rms',al.std(1).round(2))
