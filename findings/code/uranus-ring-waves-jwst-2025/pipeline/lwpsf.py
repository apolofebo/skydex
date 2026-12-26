"""LW empirical PSF (4x oversampled) from the bright moons, static scene solved with the moons taken out; iterated"""
import sys; sys.path.insert(0,'work/wB/code'); from lwcom import *
GEO=pickle.load(open(W+'data/lwgeo.pkl','rb')); HP=22
def setlw(j):
    m,o,T,co=base(j); g=GEO[visit(j)]; cam=Cam('lw',pa0(m)+g['pa_off'],g['scale']); return m,o,T,co,cam,g['cen'][j]
def track(j,a,G): m,o,T,co,cam,cen=G; x,y=cam.sky2pix(*o.proj(orbvec(j,a,o,T)),*cen); return x-co[...,0].ravel(),y-co[...,1].ravel()
def stamp(EP,fx,fy,h):
    g=np.arange(-h,h+1); X,Y=np.meshgrid(g-fx,g-fy); return map_coordinates(EP,[(Y*OV+HP*OV),(X*OV+HP*OV)],order=1,mode='constant')
def moons(j,G,EP,fl,h=16,skip=()):
    M=np.zeros((90,NN,NN),'f4')
    for a in SMO:
        if a in skip or fl.get(a,0)==0: continue
        x,y=track(j,a,G)
        for k in range(90):
            ix,iy=int(round(x[k])),int(round(y[k])); a0,b0=iy-h-C0Y,ix-h-C0X; a1,b1=a0+2*h+1,b0+2*h+1
            if a1<=0 or b1<=0 or a0>=NN or b0>=NN: continue
            s=stamp(EP,x[k]-ix,y[k]-iy,h); sa,sb=slice(max(0,a0),min(NN,a1)),slice(max(0,b0),min(NN,b1)); M[k][sa,sb]+=fl[a]*s[sa.start-a0:sa.stop-a0,sb.start-b0:sb.stop-b0]
    return M
def clean(j,G,EP,fl,D=None):
    """residual cube with moons, static scene, per-group pattern and drift taken out"""
    D=loadlw(j).reshape(-1,NN,NN) if D is None else D.copy(); M=moons(j,G,EP,fl); D-=M; S=med0(D); pred=np.sqrt(np.clip(S,5,None)/GL+RL**2); r=D-S; Sf=np.nan_to_num(S); gy,gx=np.gradient(Sf); co=G[3].reshape(-1,2); co=co-co.mean(0); r-=(co[:,0,None,None]*gx+co[:,1,None,None]*gy)
    q=r.reshape(10,9,NN,NN)
    for k in range(9): m=med0(np.ascontiguousarray(q[:,k])); q[:,k]-=np.nan_to_num(m)
    return r,S,pred,M
def fitflux(j,r,pred,G,EP,fl,h=3):
    out={}
    for a in SMO:
        x,y=track(j,a,G); num=den=0.
        for k in range(90):
            ix,iy=int(round(x[k])),int(round(y[k])); s=(slice(iy-h-C0Y,iy+h+1-C0Y),slice(ix-h-C0X,ix+h+1-C0X)); b=r[k][s]
            if b.shape!=(2*h+1,)*2 or iy-h<C0Y or ix-h<C0X: continue
            p=stamp(EP,x[k]-ix,y[k]-iy,h); v=pred[s]; e=np.sqrt(v**2+(0.05*fl.get(a,0)*p)**2); w=np.isfinite(b)&np.isfinite(e)&(np.abs(b)<5*e+0.3*fl.get(a,0)*p); num+=np.sum((p*(b+fl.get(a,0)*p)/e**2)[w]); den+=np.sum((p*p/e**2)[w])
        out[a]=num/max(den,1e-12)
    return out
if __name__=='__main__':
    n=2*HP*OV+1; X4,Y4=np.meshgrid(np.arange(n)-HP*OV,np.arange(n)-HP*OV); R4=np.hypot(X4,Y4)/OV; EP={v:np.exp(-R4**2/2/.77**2) for v in (1,2)}; FL={v:dict(Puck=1666,Portia=1097,Juliet=632,Belinda=433,Cressida=340,Desdemona=298,Rosalind=288,Bianca=161) for v in (1,2)}
    js=[1,2,3,4,5,11,12,13,14,15]; nit=int(sys.argv[1]); X,Y=np.meshgrid(np.arange(-HP,HP+1),np.arange(-HP,HP+1)); CB={j:None for j in js}
    for it in range(nit):
        t=time.time(); 
        for v in (1,2):
            num=np.zeros((n,n)); den=np.zeros((n,n)); fls=[]
            for j in js:
                if visit(j)!=v: continue
                G=setlw(j); r,S,pred,M=clean(j,G,EP[v],FL[v]); f=fitflux(j,r,pred,G,EP[v],FL[v]); fls.append(f)
                for a in BRM[:7]:
                    x,y=track(j,a,G)
                    for k in range(90):
                        ix,iy=int(round(x[k])),int(round(y[k])); a0,b0=iy-HP-C0Y,ix-HP-C0X
                        if a0<0 or b0<0 or a0+2*HP+1>NN or b0+2*HP+1>NN: continue
                        s=(slice(a0,a0+2*HP+1),slice(b0,b0+2*HP+1)); b=r[k][s]; vv=pred[s]; p=stamp(EP[v],x[k]-ix,y[k]-iy,HP); p2=np.zeros_like(p); hh=16; p2[HP-hh:HP+hh+1,HP-hh:HP+hh+1]=p[HP-hh:HP+hh+1,HP-hh:HP+hh+1]; F=FL[v][a]; d=b+F*p2; ok=np.isfinite(b)&(np.abs(b)<5*vv+(0.5 if it==0 else 0.12)*F*np.maximum(p,0.02 if it==0 else 0.004)); iu=np.rint((X+ix-x[k])*OV+HP*OV).astype(int); iw=np.rint((Y+iy-y[k])*OV+HP*OV).astype(int); ok&=(iu>=0)&(iw>=0)&(iu<n)&(iw<n); wt=f[a]**2/(vv**2+(0.02*F*p)**2)
                        np.add.at(num,(iw[ok],iu[ok]),(d/f[a]*wt)[ok]); np.add.at(den,(iw[ok],iu[ok]),wt[ok])
            g=lambda s:gaussian_filter(num,s)/np.maximum(gaussian_filter(den,s),1e-9); t1=np.clip((R4-3)/3,0,1); t2=np.clip((R4-9)/5,0,1); P=g(0.8)*(1-t1)+g(1.6)*t1*(1-t2)+g(3.0)*t1*t2; c=HP*OV; pk=P[c,c]; EP[v]=P/pk*(R4<HP-0.3); FL[v]={a:float(np.median([q[a] for q in fls])*pk) for a in SMO}
            print('it',it,'visit',v,'peak %.3f'%pk,'flux',{a:round(FL[v][a],1) for a in SMO},'enc r<2,4,8,16',[round(float(EP[v][R4<z].sum()/OV**2),3) for z in (2,4,8,16)],'%.0f s'%(time.time()-t),flush=True)
    pickle.dump(dict(EP=EP,FL=FL),open(W+'data/lwpsf.pkl','wb')); print('v1-v2 core diff',np.abs(EP[1]-EP[2])[R4<4].max())
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig,a=plt.subplots(1,3,figsize=(18,6)); a[0].imshow(np.log10(np.clip(EP[1],1e-4,1)),origin='lower',cmap='inferno'); a[1].imshow(np.log10(np.clip(EP[2],1e-4,1)),origin='lower',cmap='inferno'); a[2].imshow(EP[1]-EP[2],origin='lower',vmin=-.03,vmax=.03,cmap='RdBu'); plt.tight_layout(); plt.savefig(W+'lwpsf.png',dpi=45)
