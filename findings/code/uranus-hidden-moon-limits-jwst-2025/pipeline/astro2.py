"""longitude offsets of the known moons from ura115 by path sums over a whole visit, then centroids starting there"""
import sys,numpy as np,os
sys.path.insert(0,os.path.expanduser('work/code')); from geom import *; from astro1 import coadd,gfit,NAMES
import concurrent.futures as cf
CEN={1:(1018.026,1019.094),2:(1018.841,1020.718),3:(1019.451,1019.916),4:(1018.71,1018.295),5:(1017.292,1017.5),6:(1018.113,1019.111),7:(1018.911,1020.73),8:(1019.527,1019.925),9:(1018.677,1018.318),10:(1017.275,1017.505),11:(1016.746,1016.221),12:(1017.165,1017.843),13:(1018.57,1016.479),14:(1017.554,1014.963),15:(1015.897,1014.632),16:(1016.305,1016.319)}
def rot(r,d): c,s=np.cos(np.radians(d)),np.sin(np.radians(d)); x,y,z=E1@r,E2@r,N@r; return np.multiply.outer(E1,x*c-y*s)+np.multiply.outer(E2,x*s+y*c)+np.multiply.outer(N,z)
def track(o,cam,n,T,dl,cen):
    xi,eta=o.proj(rot(o.moon(n,T),dl)); return cam.sky2pix(xi,eta,*cen)
from scipy.ndimage import map_coordinates,gaussian_filter
def scan(a):
    ch,j,DL=a; m=meta(ch,j); o=Obs(m); cam=Cam(ch,m['ROLL_REF']+0.34481904); r=np.load(H+'res/%s_%02d.npy'%(ch,j),mmap_mode='r'); ni=r.shape[0]//9; T=dtimes(m); c0=640; out=np.zeros((len(NAMES),len(DL)))
    for i in range(0,ni,2):
        g=gaussian_filter(np.clip(r[9*i+4],-50,50),0.9)
        for q,n in enumerate(NAMES):
            for u,dl in enumerate(DL):
                x,y=track(o,cam,n,T[i,4:5],dl,CEN[j]); out[q,u]+=map_coordinates(g,[[y[0]-c0],[x[0]-c0]],order=1)[0]
    return out
def one(a):
    ch,j,off=a; c0=640; m=meta(ch,j); o=Obs(m); cam=Cam(ch,m['ROLL_REF']+0.34481904); r=np.load(H+'res/%s_%02d.npy'%(ch,j)); ni=r.shape[0]//9; r=r.reshape(ni,9,*r.shape[1:]); T=dtimes(m); out=[]
    for i in range(ni):
        for q,n in enumerate(NAMES):
            x,y=track(o,cam,n,T[i],off[q],CEN[j]); dx=dy=0
            for it in range(3):
                p=gfit(coadd(r[i],c0,x+dx,y+dy),0.9); dx+=np.clip(p[1],-1.5,1.5); dy+=np.clip(p[2],-1.5,1.5)
            out.append((j,i,q,T[i].mean(),x.mean()+dx,y.mean()+dy,p[0],p[3],dx,dy))
    return np.array(out)
if __name__=='__main__':
    ch='sw'; DL=np.arange(-4,4.01,0.15); A=[]
    with cf.ProcessPoolExecutor(4) as ex:
        for v,js in ((1,range(1,11)),(2,range(11,17))):
            s=sum(ex.map(scan,[(ch,j,DL) for j in js])); b=DL[np.argmax(s,1)]; print('visit',v,{n:round(float(x),2) for n,x in zip(NAMES,b)}); A+=[(ch,j,b) for j in js]
        R=np.concatenate(list(ex.map(one,A)))
    np.save(os.path.expanduser('work/out/cent_sw.npy'),R)
    for v,js in ((1,range(1,11)),(2,range(11,17))):
        for q,n in enumerate(NAMES):
            s=R[np.isin(R[:,0],js)&(R[:,2]==q)]; print(v,'%-10s d %.2f %.2f +- %.2f %.2f flux %.1f +- %.1f'%(n,np.median(s[:,8]),np.median(s[:,9]),s[:,8].std(),s[:,9].std(),np.median(s[:,6]),1.4826*np.median(abs(s[:,6]-np.median(s[:,6])))))
