"""nonlinear epicycle-averaged self-gravitating streamlines: r_i=a_i+Re[Z_i(lam,t) e^{i kappa t}] in the frame turning with n0.
k=+1 family wave (m): Z ~ e^{-i..}. shear: dZ/dt=-(n_i-n0) dZ/dlam + i (dk_i) Z*(-?)...
derive: xi''+kappa_i^2 xi = F; xi=Re[Z e^{-i kappa0 t}] -> dZ/dt|_part = -i dk_i Z + (i/kappa0)<F e^{i phi}>; with F_i=-sum 2 G l_j/(r_i-r_j).
<e^{i kappa t}/(d+Re[D e^{-i kappa t}])> = D/|D| * (1/q)(1-1/sqrt(1-q^2))/d , q=|D|/|d|.   linear limit: -D/(2 d^2) -> dZ/dt=-i dk Z + i (G l/kappa d^2) D  (frequency lowered: ok)
wave e^{i(m lam - w t)} with w=m n0 + kappa: Z ~ e^{i m lam}; k=-1 waves: conj -> Z ~ e^{-i m lam}."""
import numpy as np,sys
from theory import *
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 0); Sig=float(sys.argv[1]); bg=sys.argv[3] if len(sys.argv)>3 else 'none'; hi=float(sys.argv[4]) if len(sys.argv)>4 else .01
W=3.38;N=20;NL=256;M=80
x=((np.arange(N)+.5)/N-.5)*W; g=np.degrees(G*Sig*1e7*(W/N)/KAP)*DAY   # deg/day km^2: g/d^2
d=x[:,None]-x[None]; np.fill_diagonal(d,1.); off=1-np.eye(N)
lam=np.arange(NL)*2*np.pi/NL; mm=np.fft.fftfreq(NL,1/NL); mask=np.abs(mm)<=M; R=np.pi/180
adv=np.exp(-1j*np.outer(x*DN*R,mm)); dk=x*DKn*R
QM=.97
def grav(Z):
    D=Z[:,None]-Z[None]; q2=np.minimum((D.real**2+D.imag**2)/d[:,:,None]**2,QM**2); s=np.sqrt(1-q2); f=2/(s*(1+s))  # (1/q)(1/s-1)/q *2 = 2/(s(1+s)); ->1
    return 1j*g*R*((off/d**2)[:,:,None]*f*D).sum(1), (q2>=QM**2*.999).mean()
def step(Z,h):
    k1_,_=grav(Z);k2,_=grav(Z+h/2*k1_);k3,_=grav(Z+h/2*k2);k4,cl=grav(Z+h*k3); Z=Z+h/6*(k1_+2*k2+2*k3+k4); 
    F=np.fft.fft(Z,axis=1)*np.exp(-1j*np.outer(x*DN*R*h,mm))*mask; return np.fft.ifft(F,axis=1)*np.exp(-1j*dk*h)[:,None],cl
Z=np.zeros((N,NL),complex); lowset=()
def add(m,k,A,ph,grad=None):
    global Z
    xx,e,v,r=modes(m,k,Sig,W,N=N); z=v[:,0]/r; z=z/np.abs(z).max()*np.sign(z[N//2]) if grad is None else 1+grad*x/W
    s=1 if k>0 else -1; Z+=np.outer(z*A,np.exp(1j*(s*m*lam+ph)))
if bg=='eig':   # low modes as self-consistent linear eigenvectors with mid-line amplitudes of French+24 
    for m,k,A,p in ((0,1,5.51,311.7),(1,1,1.82,25.9),(2,1,.69,2*26.8),(3,-1,.58,3*55),(6,-1,.64,6*32.5)): add(m,k,A,np.radians(p))
if bg[:3]=='obs':
    fg=float(bg[3:] or 1)   # with observed width gradients
    for m,k,A,p,gr in ((0,1,5.51,311.7,-.26),(1,1,1.82,25.9,.16),(2,1,.69,2*26.8,-1.59),(3,-1,.58,3*55,1.62),(6,-1,.64,6*32.5,.4)): add(m,k,A,np.radians(p),gr*fg)
tst=[(m,k) for k in(-1,1) for m in (8,14,20,26,32,38,44,50)] if hi<.02 else [(m,k) for k in(-1,1) for m in range(4,51)]
for m,k in tst: add(m,k,hi*(1 if hi<.02 else rng.rayleigh(.8)*(10/(10+m))),rng.uniform(0,2*np.pi))
h=.25; T=int(500/h); P=[]; cl=[]
for i in range(T+1):
    if i%40==0: F=np.fft.fft(Z.mean(0))/NL; P.append([F[(m if k>0 else -m)%NL] for m,k in tst]); D=np.abs(np.diff(Z,axis=0))/(W/N); cl.append((D.max(),(D>.97).mean(),np.sqrt((np.abs(Z[-1]-Z[0])**2).mean()/2)/W))
    Z,c=step(Z,h)
P=np.array(P); t=np.arange(len(P))*40*h; cl=np.array(cl); print('Sigma',Sig,'bg',bg,'hi',hi,'max local strain start/end %.2f %.2f; frac>0.97 %.3f %.3f; rms width change %.2f %.2f'%(cl[0,0],cl[-1,0],cl[0,1],cl[-1,1],cl[0,2],cl[-1,2]))
o=[]; rr=[]
for a,(m,k) in enumerate(tst):
    ph=np.degrees(np.unwrap(np.angle(P[:,a]))); w=-np.polyfit(t,ph,1)[0]*(1); w=w if k>0 else -w   # Z=e^{-i dw t} for k=+1; conj for k=-1
    lin=f0(m,k,Sig,W,N=N); rms=np.std(ph-np.polyval(np.polyfit(t,ph,1),t)); o.append((m,k,w,lin,rms,abs(P[-1,a])/abs(P[0,a]))); 
if len(tst)<20: print('  '+' '.join('(%d,%+d) %.2f/%.2f=%.2f rms%.0f A%.2f'%(q[0],q[1],q[2],q[3],q[2]/q[3],q[4],q[5]) for q in o))
o=np.array(o)
b=[]
for S in np.arange(10,400,4.): p=np.array([f0(int(q[0]),int(q[1]),S,W,N=N) for q in o]); b.append(np.median(np.abs(o[:,2]-p)))
print('  Sigma from uniform linear law fitted to the simulated speeds: %.0f (median misfit %.3f deg/day; at true %.3f); median ratio %.2f, median phase wander %.0f deg'%(np.arange(10,400,4.)[int(np.argmin(b))],min(b),np.median(np.abs(o[:,2]-o[:,3])),np.median(o[:,2]/o[:,3]),np.median(o[:,4])),flush=True)
