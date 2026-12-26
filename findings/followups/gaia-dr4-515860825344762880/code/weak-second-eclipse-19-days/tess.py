"""TESS difference photometry of the target (e/s) near each predicted eclipse; the variable neighbour 14 arcsec away is fitted too."""
import numpy as np,json
from tesspix import scene,img
RA,DE=41.29915662,64.94388198;P,T0=19.2342207,2458652.0326-2457000
PS={18:(.62,-.054,-.18),19:(.70,-.036,-.21),58:(.66,-.10,-.10),59:(.68,.01,-.12),85:(.72,-.04,-.04),86:(.60,0,0)}
def one(s,shift=(0,0),two=True):
    t,F,X,Y,R,i0,G=scene('t',s,RA,DE);yy,xx=np.mgrid[:15,:15];sg,dx,dy=PS[s];w=np.hypot(xx-X[i0]-shift[0],yy-Y[i0]-shift[1])<3.2;D=np.hypot(X-X[i0],Y-Y[i0]);sep=np.hypot((np.array(G['ra'])-RA)*np.cos(np.radians(DE)),np.array(G['dec'])-DE)*3600;nb=[j for j in range(len(R)) if 13<sep[j]<16 and R[j]>3];o=[]
    ref=None;bg=np.median(F,(1,2))
    for n in range(int((t[0]-T0)/P)-1,int((t[-1]-T0)/P)+2):
        c=T0+n*P;k=(abs(t-c)<3.)&(bg<np.percentile(bg,92));u=t[k]-c
        if (abs(u)<.35).sum()<.5*.7/np.median(np.diff(t)) or (abs(u)>.6).sum()<50:continue
        Z=F[k][:,w];out=abs(u)>.6;med=np.median(Z[out],0);full=np.median(F[k][out],0);gy,gx=np.gradient(full)
        cols=[img(X[i0]+dx+shift[0],Y[i0]+dy+shift[1],sg)]+([img(X[j]+dx,Y[j]+dy,sg) for j in nb[:1]] if two else [])+[np.ones((15,15)),(xx-7)/7.,(yy-7)/7.,gx,gy]
        W=1/np.sqrt(np.maximum(med,1)+20);M=np.stack([a[w] for a in cols],1)*W[:,None];C=np.linalg.lstsq(M,((Z-med)*W).T,rcond=None)[0];b=np.floor(u*8)
        for q in np.unique(b):
            g=b==q
            if g.sum()>=.5*.125/np.median(np.diff(t)):o.append((s,n,u[g].mean(),np.median(C[0][g]),1.25*np.std(C[0][g])/g.sum()**.5,g.sum()))
    return o,[(round(float(sep[j]),1),round(float(R[j]),1),round(float(D[j]),2)) for j in nb]
if __name__=='__main__':
    A=[]
    for s in PS:
        o,nb=one(s);A+=o;print(s,'neighbour',nb,'eclipses',sorted(set(a[1] for a in o)))
    A=np.array(A);np.savetxt('tess_dips.csv',A,'%.5g',',',header='sector,n,days,flux_eps,err,images',comments='')
    for n in np.unique(A[:,1]):
        q=A[A[:,1]==n];print(int(n),'odd' if n%2 else 'even',' '.join(f'{a:.2f}:{b:.0f}' for a,b in q[abs(q[:,2])<1.6][:,2:4]))
