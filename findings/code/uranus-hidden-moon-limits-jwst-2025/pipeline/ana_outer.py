"""recovery of the fake outer moons: response and significance at the predicted pixel"""
import sys,os,json,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from geom import *; W=os.path.expanduser('work/wA/'); RO=os.path.expanduser('work/out/'); FU={1:22.1,2:25.3}
def run(v,tag,cat='ocat_1.json',fn=None):
    C=json.load(open(W+cat)); z=np.load(fn or W+'out/outer5_v%d.npz'%v); r=np.load(RO+'outer5_v%d.npz'%v); Zi,fi,Zr,fr=z['Zc'],z['fc'],r['Zc'],r['fc']; out=[]
    for c in C:
        x,y=c['x%d'%v],c['y%d'%v]; f=c['q']*FU[v]; ix,iy=int(round(x)),int(round(y)); s=(slice(max(iy-3,0),iy+4),slice(max(ix-3,0),ix+4)); b=Zi[s]; k=np.unravel_index(np.argmax(b),b.shape); df=np.where((Zi[s]>-8)&(Zr[s]>-8),fi[s]-fr[s],np.nan); 
        with np.errstate(all='ignore'): rp=np.nanmax(df)/f if np.isfinite(df).any() else np.nan
        i0,j0=int(x),int(y); u,w=x-i0,y-j0; q=lambda A:(1-w)*((1-u)*A[j0,i0]+u*A[j0,i0+1])+w*((1-u)*A[j0+1,i0]+u*A[j0+1,i0+1]); r0=(q(fi)-q(fr))/f; sg=abs(fr[s]/np.where(np.abs(Zr[s])>1e-3,Zr[s],1e-3)); sg=np.median(sg[(Zr[s]>-8)]) if (Zr[s]>-8).any() else np.nan
        out.append(dict(c,v=v,f=f,Z=float(b[k]),resp=float(rp),resp0=float(r0),sig=float(sg),Zreal=float(Zr[s].max()),masked=bool((Zi[s]<-8).all())))
    json.dump(out,open(W+'out/orec_%s_v%d.json'%(tag,v),'w')); a=np.array([o['a'] for o in out]); r0=np.array([o['resp0'] for o in out]); rp=np.array([o['resp'] for o in out]); Z=np.array([o['Z'] for o in out]); f=np.array([o['f'] for o in out]); sg=np.array([o['sig'] for o in out]); mk=np.array([o['masked'] for o in out])
    print('visit',v,tag,'fakes',len(out),'masked',mk.sum())
    for lo,hi in ((128,160),(160,200),(200,250),(250,300),(300,350),(350,400),(400,450),(450,520),(520,620)):
        m=(a>=lo*1e3)&(a<hi*1e3)&~mk; 
        if m.any(): print('  %d-%d n %d response %.3f (sd %.3f) best %.3f  sigma %.3f  found Z>5.5: %d, expected S/N>5.5: %d'%(lo,hi,m.sum(),np.nanmedian(r0[m]),1.4826*np.nanmedian(np.abs(r0[m]-np.nanmedian(r0[m]))),np.nanmedian(rp[m]),np.nanmedian(sg[m]),(Z[m]>5.5).sum(),(f[m]*np.nanmedian(rp[m])/sg[m]>5.5).sum()))
    return out
if __name__=='__main__': run(int(sys.argv[1]),sys.argv[2])
