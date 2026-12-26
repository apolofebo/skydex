"""centroids of known moons per integration; saves out/cent_<ch>.npz: rows exposure,integration,moon index,mjd,x,y,flux,sig"""
import sys,numpy as np,os
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares
import concurrent.futures as cf
NAMES=list(IDS)
def coadd(r,c0,xs,ys,h=6):
    X,Y=np.meshgrid(np.arange(-h,h+1.),np.arange(-h,h+1.)); return sum(map_coordinates(r[k],[Y+ys[k]-c0,X+xs[k]-c0],order=1,mode='constant') for k in range(len(xs)))/len(xs)
def gfit(st,s0):
    h=st.shape[0]//2; X,Y=np.meshgrid(np.arange(-h,h+1.),np.arange(-h,h+1.)); m=np.hypot(X,Y)<4.5
    def f(p): return (p[0]*np.exp(-((X-p[1])**2+(Y-p[2])**2)/(2*p[3]**2))+p[4]-st)[m]
    s=least_squares(f,[st[h-2:h+3,h-2:h+3].max(),0,0,s0,np.median(st)],loss='soft_l1',f_scale=2.0,bounds=([-1e5,-4,-4,0.5,-1e3],[1e5,4,4,2.5,1e3])); return s.x
def one(a):
    ch,j=a; c0=640 if ch=='sw' else C0LW; m=meta(ch,j); o=Obs(m); cam=Cam(ch,m['PA_APER']); r=np.load(H+'res/%s_%02d.npy'%(ch,j)); ni=r.shape[0]//9; r=r.reshape(ni,9,*r.shape[1:])
    x0,y0=(1018.0,1020.0) if ch=='sw' else (0,0); T=dtimes(m); out=[]
    off={}
    # find offsets of each moon from ura115 by a wide search on the exposure co-add
    for n in NAMES:
        st=0
        P=[]
        for i in range(ni):
            xi,eta=o.proj(o.moon(n,T[i])); x,y=cam.sky2pix(xi,eta,x0,y0); P.append((x,y)); st=st+coadd(r[i],c0,x,y,14)
        off[n]=(P,st/ni)
    # global shift from bright isolated moons
    for i in range(ni):
        for q,n in enumerate(NAMES):
            x,y=off[n][0][i]; dx,dy=0,0
            if i==0 or True:
                g=off[n][1]; g=g.copy(); h=14; sm=np.array(g); 
                from scipy.ndimage import gaussian_filter
                b=gaussian_filter(sm,1.0); X,Y=np.meshgrid(np.arange(-h,h+1),np.arange(-h,h+1)); b=np.where(np.hypot(X,Y)<11,b,-99); k=np.unravel_index(np.argmax(b),b.shape); dx,dy=k[1]-h,k[0]-h
            for it in range(3):
                p=gfit(coadd(r[i],c0,x+dx,y+dy),0.9); dx+=p[1]; dy+=p[2]
            out.append((j,i,q,T[i].mean(),x.mean()+dx,y.mean()+dy,p[0],p[3],dx,dy))
    return np.array(out)
if __name__=='__main__':
    ch=sys.argv[1]; js=[int(x) for x in sys.argv[2:]]
    with cf.ProcessPoolExecutor(3) as ex: R=np.concatenate(list(ex.map(one,[(ch,j) for j in js])))
    np.save(os.path.expanduser('work/out/cent_%s.npy'%ch),R)
    for j in js:
        print('exp',j)
        for q,n in enumerate(NAMES):
            s=R[(R[:,0]==j)&(R[:,2]==q)]; print('  %-10s dx %.2f+-%.3f dy %.2f+-%.3f flux %.0f sig %.2f'%(n,np.median(s[:,8]),s[:,8].std(),np.median(s[:,9]),s[:,9].std(),np.median(s[:,6]),np.median(s[:,7])))
