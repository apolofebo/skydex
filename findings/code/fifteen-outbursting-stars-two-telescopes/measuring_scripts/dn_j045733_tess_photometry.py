# own TESS light curve with a tilted-plane sky: per frame, a plane through the time-differenced faint pixels of the 11x11 window (star pixels excluded), 3x3 aperture on the pair, same at control places
import numpy as np, sys
from astropy.time import Time
def load(s,ctrl=True):
    z=np.load(f'tess/{s}.npz'); t=z['t']; Y=z['Y'].astype(float); med=np.nanmedian(Y,0); D=Y-med; ny,nx=med.shape; x0,y0=int(z['x0']),int(z['y0']); x,y,xb,yb=z['xy']; ix,iy=int(round(x))-x0,int(round(y))-y0
    yy,xx=np.mgrid[:ny,:nx]; far=np.maximum(abs(xx-ix),abs(yy-iy))>=3; faint=med<np.nanpercentile(med,60); m=far&faint
    A=np.c_[np.ones(m.sum()),(xx[m]-ix),(yy[m]-iy)]; P=np.linalg.pinv(A); d=D[:,m]; c=d @ P.T; r=d-c @ A.T; w=abs(r)<4*1.4826*np.median(abs(r),1)[:,None]+1e-9; d2=np.where(w,d,c @ A.T); c=d2 @ P.T
    E=D-(c[:,0][:,None,None]+c[:,1][:,None,None]*(xx-ix)+c[:,2][:,None,None]*(yy-iy)); ap=lambda a,b:E[:,b-1:b+2,a-1:a+2].sum((1,2)); L=ap(ix,iy); K=[]
    for a in range(1,nx-1):
        for b in range(1,ny-1):
            if max(abs(a-ix),abs(b-iy))>=3 and (a-1)%3==0 and (b-1)%3==0: K.append((a+x0,b+y0,ap(a,b)))
    return dict(t=t,L=L,K=K,E=E,ix=ix,iy=iy,z=z,med=med,bg=z['bg'])
if __name__=='__main__':
    for s in ('s0032','s0098','s0106','s0107','s0108'):
        q=load(s); t=q['t']; b=np.floor(t*2)/2; u=np.unique(b); M=np.array([np.median(q['L'][b==k]) for k in u]); C=np.array([[np.median(k[2][b==v]) for v in u] for k in q['K']]); C-=np.median(C,1)[:,None]; M-=np.median(M); sd=1.4826*np.median(abs(C),0); B=np.array([np.median(q['bg'][b==k]) for k in u])
        print(s,'places',len(C)); print('  '+'  '.join('%.1f %+.1f(%.1f)%s'%(k,m,e,'*' if g>1.25*np.median(B) else '') for k,m,e,g in zip(u,M,sd,B)))
