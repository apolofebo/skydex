"""isolated outer peaks: away from the glare and spikes of the large moons and from star trails; pairs between visits"""
import sys,os,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from outer2 import *
from scipy.ndimage import maximum_filter,map_coordinates
def big(j):
    q,m,o,cam,T,co=setup('sw',j); out={}
    for k,num in BIG.items(): xi,eta=o.proj(mv(num,o.emit(np.array([o.t0])))); x,y=cam.sky2pix(xi,eta,*q['cen'][j]); out[k]=(float(x[0]),float(y[0]))
    return out
def clean_mask(v,n=2048):
    b=big(6 if v==1 else 14); Y,X=np.mgrid[:n,:n].astype('f4'); M=np.ones((n,n),bool); L=dict(Miranda=(90,200),Ariel=(170,380),Umbriel=(130,350),Titania=(190,420),Oberon=(190,520))
    for k,(x,y) in b.items():
        dx,dy=X-x,Y-y; R=np.hypot(dx,dy); r0,r1=L[k]; M&=R>r0; th=np.degrees(np.arctan2(dy,dx))
        for s in (0,30,90,150,180,-150,-90,-30): d=np.abs((th-s+180)%360-180); M&=~((R<r1)&((d<7)|(np.abs(R*np.sin(np.radians(d)))<9)&(d<90)))
    return M,b
def peaks(v,tag,thr,size=9):
    z=np.load(O+'outer5_v%d.npz'%v); Z=z['Zc' if tag=='circular' else 'Zg']; f=z['fc' if tag=='circular' else 'fg']; M,b=clean_mask(v); ok=M&(z['a']>125000)&(Z>-8); m=(np.where(ok,Z,-9)==maximum_filter(Z,size))&(Z>thr)&ok; y,x=np.nonzero(m); o=np.argsort(-Z[y,x]); y,x=y[o],x[o]; ng=((-Z==maximum_filter(np.where(Z<-8,-9,-Z),size))&(Z<-thr)&ok).sum(); return dict(Z=Z[y,x],a=z['a'][y,x],l=np.degrees(z['l'][y,x])%360,f=f[y,x],C=z['cm'][y,x],x=x,y=y,dv=z['V'][z['ig'][y,x]] if tag!='circular' else np.zeros((len(x),2)),ncell=ok.sum()/7,neg=ng)
if __name__=='__main__':
    P={}
    for v in (1,2):
        for tag,thr in (('circular',3.6),('general',5.0)):
            p=P[v,tag]=peaks(v,tag,thr); print('visit',v,tag,'peaks above %.1f: %d, negative: %d, cells %.0f'%(thr,len(p['Z']),p['neg'],p['ncell']))
            for i in range(min(9,len(p['Z']))): print('   Z %.2f flux %.2f C %.2f x %d y %d a %.0f lon %.2f dv %s'%tuple([p[k][i] for k in ('Z','f','C','x','y','a','l')]+[p['dv'][i]]))
    p,q=P[1,'circular'],P[2,'circular']; R=[]
    for i in range(len(p['Z'])):
        for k in np.where((np.abs(q['a']-p['a'][i])<900)&(q['f']/p['f'][i]>.6)&(q['f']/p['f'][i]<2))[0]: R.append((np.hypot(p['Z'][i],q['Z'][k]),p['Z'][i],q['Z'][k],p['a'][i],q['a'][k],p['l'][i],q['l'][k],p['f'][i],q['f'][k],p['x'][i],p['y'][i],q['x'][k],q['y'][k]))
    R=np.array(R); R=R[np.argsort(-R[:,0])]; print('pairs with the same distance:',len(R))
    for r in R[:14]: print('  Zc %.2f (%.2f, %.2f) a %.0f %.0f lon %.2f %.2f flux %.2f %.2f  px (%d,%d) (%d,%d)'%tuple(r))
