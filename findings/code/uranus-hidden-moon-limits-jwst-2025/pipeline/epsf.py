"""empirical PSF (4x oversampled) from the bright moons; tracks from the joint orbit fits"""
import sys,numpy as np,os,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *; from orbfit import orbit
import concurrent.futures as cf
O=os.path.expanduser('work/out/'); OV=4; HW=26
def fits(ch='sw'): return {1:pickle.load(open(O+'orb_%s_v1.pkl'%ch,'rb')),2:pickle.load(open(O+'orb_%s_v2.pkl'%ch,'rb'))}
def visit(j): return 1 if j<11 else 2
def setup(ch,j,F=None):
    F=F or fits(ch); q=F[visit(j)]; m=meta(ch,j); o=Obs(m); cam=Cam(ch,q['pa'],q['scale']); T=dtimes(m); co=np.load(H+'res/%s_%02d_s.npz'%(ch,j))['co'][:,:2].reshape(-1,9,2)
    return q,m,o,cam,T,co
def moontrack(q,o,cam,T,co,j,name):
    te=(o.emit(T.ravel())-q['epoch'])*86400; rv=orbit(q['orb'][name],te); xi,eta=o.proj(rv); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); return x-co[...,0].ravel(),y-co[...,1].ravel()
BR=['Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind']
def acc(j):
    ch='sw'; c0=640; q,m,o,cam,T,co=setup(ch,j); r=np.load(H+'res/%s_%02d.npy'%(ch,j),mmap_mode='r'); pred=np.load(H+'res/%s_%02d_s.npz'%(ch,j))['pred']
    n=2*HW*OV+1; num=np.zeros((n,n)); den=np.zeros((n,n)); tr={a:moontrack(q,o,cam,T,co,j,a) for a in q['use']}
    X,Y=np.meshgrid(np.arange(-HW,HW+1),np.arange(-HW,HW+1))
    # rough flux from core gaussian
    for a in BR:
        x,y=tr[a]; fl=[]
        for it in (0,1):
            for k in range(len(x)):
                ix,iy=int(round(x[k])),int(round(y[k])); xs=X+ix-x[k]; ys=Y+iy-y[k]; b=r[k][iy-HW-c0:iy+HW+1-c0,ix-HW-c0:ix+HW+1-c0]; v=pred[iy-HW-c0:iy+HW+1-c0,ix-HW-c0:ix+HW+1-c0]
                if b.shape!=X.shape: continue
                R=np.hypot(xs,ys)
                if it==0: g=np.exp(-R**2/2/.87**2)*(R<2.5); fl.append((b*g).sum()/(g*g).sum()); continue
                f=F0; ok=np.isfinite(v)&(b!=0)
                for c in tr:
                    if c!=a: ok&=np.hypot(X+ix-tr[c][0][k],Y+iy-tr[c][1][k])>(12 if c in BR else 6)
                pr=np.exp(-R**2/2/.87**2); ok&=np.abs(b/f-pr)<np.where(R<4,0.35,np.where(R<9,0.06,0.02))+4*v/f
                u=(xs*OV+HW*OV); w=(ys*OV+HW*OV); iu=np.rint(u).astype(int); iw=np.rint(w).astype(int); ok&=(iu>=0)&(iw>=0)&(iu<n)&(iw<n); wt=(f/np.where(np.isfinite(v),v,1e9))**2
                np.add.at(num,(iw[ok],iu[ok]),(b/f*wt)[ok]); np.add.at(den,(iw[ok],iu[ok]),wt[ok])
            if it==0: F0=np.median(fl)
    return num,den
if __name__=='__main__':
    with cf.ProcessPoolExecutor(4) as ex: Z=list(ex.map(acc,range(1,17)))
    num=sum(z[0] for z in Z); den=sum(z[1] for z in Z)
    from scipy.ndimage import gaussian_filter
    s=0.9; sm=gaussian_filter(num,s)/np.maximum(gaussian_filter(den,s),1e-9); X,Y=np.meshgrid(np.arange(-HW*OV,HW*OV+1),np.arange(-HW*OV,HW*OV+1)); R=np.hypot(X,Y)/OV
    wide=gaussian_filter(num,2.5)/np.maximum(gaussian_filter(den,2.5),1e-9); t=np.clip((R-4)/3,0,1); P=sm*(1-t)+wide*t; bg=np.median(P[(R>22)&(R<26)]); P=(P-bg*0)*(R<HW-0.5)
    c=HW*OV; print('peak',P[c,c],'bg',bg,'total flux/peak (r<3,6,12,24 px)',[round(float(P[R<z].sum()/OV**2/P[c,c]),3) for z in (3,6,12,24)]); print('profile',[round(float(P[(R>z-.15)&(R<z+.15)].mean()/P[c,c]),4) for z in (0,.5,1,1.5,2,3,4,5,6,8,10,15,20)])
    np.save(O+'epsf_sw.npy',P/P[c,c])
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,a=plt.subplots(1,2,figsize=(14,7)); a[0].imshow(np.log10(np.clip(P/P[c,c],1e-4,1)),origin='lower',cmap='inferno'); a[1].imshow((P/P[c,c])[c-24:c+25,c-24:c+25],origin='lower'); plt.savefig(O+'epsf_sw.png',dpi=55)
