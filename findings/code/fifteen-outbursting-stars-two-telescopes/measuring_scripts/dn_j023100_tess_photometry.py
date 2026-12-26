# place again, with flux, x-shift and y-shift of every star brighter than RP 16.6 near the box as free terms (their plus-minus pattern sat in the first fit); superhump image; light curve with these terms
import sys
from dn_j023100_tess_position import *
print('=================== pos2')
def nuis(s,dt,ep,b,far=5.5):
    ra,de,m=gaia(ep); x,y=s.w.all_world2pix(ra,de,0); k=(np.hypot(x-s.x,y-s.y)<far+1.5)&(m<16.6); L=[]; yy,xx=np.mgrid[:s.ny,:s.nx]
    for a,c in zip(x[k]+dt[0],y[k]+dt[1]):
        L+=[s.psf(a,c)[b],(s.psf(a+.1,c)-s.psf(a-.1,c))[b]*5,(s.psf(a,c+.1)-s.psf(a,c-.1))[b]*5]
    L+=[np.ones(b.sum()),(xx-s.x)[b],(yy-s.y)[b]]; return np.array(L).T,k.sum()
def fit2(s,D,dt,ep,h=4.6,x0=None):
    yy,xx=np.mgrid[:s.ny,:s.nx]; x=s.x+dt[0]; y=s.y+dt[1]; b=(abs(xx-x)<h)&(abs(yy-y)<h); N,_=nuis(s,dt,ep,b); d=D[b]; Q,_=np.linalg.qr(N); d=d-Q @ (Q.T @ d)
    def f(p): a=s.psf(p[0],p[1])[b]; a=a-Q @ (Q.T @ a); F=(a @ d)/(a @ a); r=d-F*a; return r @ r,F
    g=min(((f((x+i,y+j))[0],x+i,y+j) for i in np.arange(-1,1.01,.25) for j in np.arange(-1,1.01,.25))); o=minimize(lambda p:f(p)[0],g[1:],method='Nelder-Mead',options=dict(xatol=1e-3,fatol=1e-6)); c,F=f(o.x); return o.x,F,c/(b.sum()-N.shape[1]-3),(d @ d-c)/(c/(b.sum()-N.shape[1]-3))
CAND={'blue-red point source':(37.751918,-79.222232),'small galaxy':(37.747514,-79.222038),'CatWISE J023100.07':(37.7502986,-79.2223111),'LS10 3.96"':(37.745376,-79.221635)}
A=[]
for sec in (94,13,68):
    s=Sec(sec); F=s.F-s.sky[:,None,None]; t=s.t; g=np.zeros(len(t),bool)
    for a,b in qt[sec]: g|=(t>a)&(t<b)
    ref=np.median(F[g],0); ep=(np.median(t)+2457000-2457389.0)/365.25; dt,c2,n=tie(s,ref,ep,11 if sec==94 else 7); qq=t[g]; Fg=F[g]
    for nm,a,b in sp[sec]:
        if nm=='after': continue
        k=(t>a)&(t<b); D=np.median(F[k],0)-ref; p,fx,c,dc=fit2(s,D,dt,ep); T=[]
        for u in np.arange(qq[0],qq[-1],min(b-a,.7)):
            m=(qq>u)&(qq<u+b-a)
            if m.sum()>=.5*k.sum(): T.append(fit2(s,np.median(Fg[m],0)-ref+fx*s.psf(*p),dt,ep)[0]-p)
        T=np.array(T); q=p-dt; ra,de=[float(v) for v in s.w.all_pix2world(q[0],q[1],0)]; E=(ra-RA)*3600*np.cos(np.radians(DE)); N=(de-DE)*3600; er=np.sqrt((T**2).mean(0))*20.5
        print('S%d %-7s flux %.2f place %.5f %.5f (E %+.2f N %+.2f) wander of a put-in star %.2f %.2f arcsec (%d) dchi2 %.0f'%(sec,nm,fx,ra,de,E,N,*er,len(T),dc)); A.append((sec,nm,E,N,np.hypot(*er)/2**.5))
    if sec==94:
        # superhump image: amplitude per pixel at the two periods, phase fixed from the summed light
        yy,xx=np.mgrid[:s.ny,:s.nx]; b=(abs(xx-s.x)<4.6)&(abs(yy-s.y)<4.6)
        k=(t>3862.4)&(t<3867.8); T=t[k]; Y=F[k]; u=np.floor(T/.1).astype(int)
        ph=np.where(T<3864.6,(T-3864.6)*24/2.389,(T-3864.6)*24/2.328); from scipy.ndimage import uniform_filter1d
        Y=Y-uniform_filter1d(Y,int(2.345*18*1),axis=0,mode='nearest'); C=np.column_stack([np.cos(2*np.pi*ph),np.sin(2*np.pi*ph)]); X=np.linalg.lstsq(C,Y.reshape(len(T),-1),rcond=None)[0].reshape(2,s.ny,s.nx)
        sm=X[:,int(round(s.y))-0,int(round(s.x))]; w=sm/np.hypot(*sm); I=w[0]*X[0]+w[1]*X[1]; J=-w[1]*X[0]+w[0]*X[1]
        print('superhump image (in phase)'); cy,cx=int(round(s.y)),int(round(s.x)); print(np.array2string(I[cy-4:cy+5,cx-4:cx+5],precision=2,suppress_small=True,floatmode='fixed')); print('scatter of the image 90 degrees off: %.3f'%J.std())
        p,fx,c,dc=fit2(s,I,dt,ep); q=p-dt; ra,de=[float(v) for v in s.w.all_pix2world(q[0],q[1],0)]; T=[]
        for i,j in ((5,5),(-5,5),(5,-5),(-5,-5),(0,7),(7,0),(-7,0),(0,-7)): 
            Z=np.roll(np.roll(J,i,1),j,0)+fx*s.psf(*p); T.append(fit2(s,Z,dt,ep)[0]-p)
        print('superhump light: amplitude %.2f place E %+.2f N %+.2f, wander %s arcsec, dchi2 %.0f'%(fx,(ra-RA)*3600*np.cos(np.radians(DE)),(de-DE)*3600,(np.sqrt(np.mean(np.array(T)**2,0))*20.5).round(2),dc))
        # light curve with the terms
        b2=(abs(xx-s.x)<4.6)&(abs(yy-s.y)<4.6); N,nb=nuis(s,dt,ep,b2); 
        for nm,(r,d) in list(CAND.items())[:1]:
            x,y=s.w.all_world2pix(r,d,0); M=np.column_stack([s.psf(x+dt[0],y+dt[1])[b2],N]); Dm=(F-ref)[:,b2]; Z=np.linalg.lstsq(M,Dm.T,rcond=None)[0]; np.savez(W+'/lc94b.npz',t=t,f=Z[0],sky=s.sky,tc=s.tc)
        print('stars with free shift:',nb)
A=[a for a in A if a[0]!=94 or a[1] in('top1','top2','top3','top4')]; w=np.array([1/(a[4]**2+1.) for a in A]); E=np.array([a[2] for a in A]); N=np.array([a[3] for a in A]); me,mn=(w*E).sum()/w.sum(),(w*N).sum()/w.sum()
print('weighted mean E %+.2f N %+.2f; scatter E %.2f N %.2f; place %.5f %.5f'%(me,mn,E.std(ddof=1),N.std(ddof=1),RA+me/3600/np.cos(np.radians(DE)),DE+mn/3600))
for n,(r,d) in CAND.items(): e=(r-RA)*3600*np.cos(np.radians(DE)); q=(d-DE)*3600; print(n,'E %+.2f N %+.2f, distance from the mean %.2f arcsec'%(e,q,np.hypot(e-me,q-mn)))
