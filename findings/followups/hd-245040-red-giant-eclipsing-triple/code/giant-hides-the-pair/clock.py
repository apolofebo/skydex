"""Eclipse clock of each TESS sector from my own pixel light. Template: sectors 71 and 72 only. Zero: the steady clock of the entry."""
import numpy as np,sys,json
from predict import pl,steady,orbit,quad
P,T0=pl[1],pl[0]
def lc(k,ap=1.5,bg=30):
    a=np.load(f's{k}.npz');t,F,q=a['t'],a['F'],a['q'];g=np.isfinite(t)&(q==0)&(np.nansum(F,(1,2))!=0)&(t>0);t,F=t[g],F[g];m=np.nanmedian(F,0);y,x=np.indices(m.shape)
    r=np.hypot(x-7,y-7);A=r<=ap;B=(m<np.nanpercentile(m,bg))&(r>3);b=np.nanmedian(F[:,B],1);f=np.nansum(F[:,A],1)-b*A.sum();ok=np.isfinite(f)&(b<np.median(b)+6*1.4826*np.median(abs(b-np.median(b)))+20);t,f=t[ok],f[ok];d=np.median(np.diff(t));w=max(1,round(1/144/d))
    if w>1:u,i,c=np.unique(np.floor(t/(w*d)).astype(int),return_inverse=True,return_counts=True);t,f=np.bincount(i,t)/c,np.bincount(i,f)/c;t,f=t[c>w/2],f[c>w/2]
    return t,f/np.median(f),max(d,w*d)
def trend(t,w):
    g=np.r_[0,np.cumsum(np.diff(t)>.4)];c=[]
    for k in np.unique(g):
        i=g==k;a,b=t[i].min(),t[i].max();n=max(1,round((b-a)/w))
        for j in range(n):
            q=i&(t>=a+(b-a)*j/n)&((t<a+(b-a)*(j+1)/n)|(j==n-1))
            if q.sum()>4:z=(t-t[q].mean())/w;c+=[q*1.,q*z,q*z*z]
    return np.array(c).T
H=24;h=np.arange(1,H+1)
def har(t,d):a=2*np.pi*np.outer((t-T0)/P,h);w=np.sinc(h*d/P);return np.c_[np.cos(a)*w,np.sin(a)*w]
def proj(t,w,per=P):Q,_=np.linalg.qr(trend(t,w));return lambda y:y-Q@(Q.T@y)
def template(L,w,sh):
    R,Y=[],[]
    for (t,f,d),s in zip(L,sh):p=proj(t,w);R.append(p(har(t-s,d)));Y.append(p(f))
    B,y=np.vstack(R),np.concatenate(Y);W=np.ones(len(y))
    for _ in range(8):q=np.linalg.lstsq(B*W[:,None],y*W,rcond=None)[0];r=y-B@q;W=(abs(r)<4*1.4826*np.median(abs(r)))*1.
    return q
S=np.arange(-40,40.01,.25)/1440
def turn(q,s):
    """template coefficients after a shift by s days (one column for each s)"""
    a=2*np.pi*np.outer(h,s)/P;c,z=q[:H,None],q[H:,None];return np.vstack([c*np.cos(a)-z*np.sin(a),c*np.sin(a)+z*np.cos(a)])
QS={}
def scan(l,q,w,keep=None,per=None):
    t,f,d=l
    if keep is not None:t,f=t[keep],f[keep]
    p=proj(t,w);y=p(f);M=p(har(t if per is None else (t-T0)*P/per+T0,d))@turn(q,S);W=np.ones(len(t))
    for _ in range(4):
        a=((M*W[:,None]).T@y)/((M*M).T@W);R=y[:,None]-M*a;c=(R*R).T@W;i=c.argmin();r=R[:,i];sg=1.4826*np.median(abs(r));W=(abs(r)<4*sg)*1.
    j=np.clip(i,1,len(S)-2);u=c[j-1:j+2]/sg**2;k=(u[0]+u[2]-2*u[1])/2;x=S[j]+(u[0]-u[2])/(4*k)*(S[1]-S[0]) if k>0 else S[i]
    return x*1440,(S[1]-S[0])*1440/np.sqrt(max(k,1e-9)),a[i],sg,c/sg**2,t.mean()
def run(ap=1.5,w=1.5,verb=True):
    L={k:lc(k,ap) for k in(6,43,45,71,72,98,1751)};sh=[0,0]
    for _ in range(4):q=template([L[71],L[72]],w,sh);sh=[scan(L[k],q,w)[0]/1440 for k in(71,72)]
    O={}
    for k,l in L.items():
        for half in(0,1):
            m=np.median(l[0]);keep=(l[0]<=m)==(half==0)
            if k in(1751,) and half:continue
            if k==1751:keep=None
            x,e,a,sg,c,tm=scan(l,q,w,keep);O[k,half]=(tm,x,e,a,c.min())
    # tie the zero of the template to the entry's clock in sectors 71 and 72
    z=np.mean([O[k,j][1]-(orbit([O[k,j][0]])[0]-steady([O[k,j][0]])[0])[0]*1440 for k in(71,72) for j in(0,1)])
    out=[]
    for (k,j),(tm,x,e,a,c) in O.items():
        o,qd=[((f([tm])[0]-steady([tm])[0])*1440)[0] for f in(orbit,quad)];out.append((k,j,tm,x-z,e,o,qd,a))
        if verb:print('S%d half %d t %.1f measured %.2f +- %.2f min | Gaia orbit %.2f steady change %.2f steady clock 0 | depth/template %.2f'%out[-1])
    return out,q,L
if __name__=='__main__':
    ap,w=float(sys.argv[1]),float(sys.argv[2]);print('## aperture',ap,'trend piece',w);run(ap,w)
