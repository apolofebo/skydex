"""second-pass clean-up: residual moving light of the five large moons and the sky after a high-pass, static remainder, residual PSF light in the frames of the bright small moons (already subtracted upstream)"""
import sys,numpy as np,os,time,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from decomp3 import *; from pass2 import SM
def run4(js,niter=3,rin=70.,r=None,D2='res2',tag=2,verbose=True,fixm=True):
    t0=time.time(); tr,ex=tracks(js); F=fits('sw'); r=np.concatenate([np.load(H+D2+'/%02d.npy'%j) for j in js]) if r is None else r; n=r.shape[1]; E=len(js); fx=pickle.load(open(O+'flux_p%d.pkl'%tag,'rb'))
    pred=np.array([np.load(H+D2+'/%02d_s.npz'%j)['pred'] for j in js]); w=np.where(np.isfinite(pred),1/pred**2,0).astype('f4'); Y,X=np.mgrid[:n,:n]
    for k in BIG:
        x,y=tr[k][0]-c0,tr[k][1]-c0; R=RMASK[k]
        for q in range(len(r)):
            if -R<x[q]<n+R and -R<y[q]<n+R: r[q][(X-x[q])**2+(Y-y[q])**2<R*R]=0
    h=int(3*SIGHP); ker=np.exp(-np.arange(-h,h+1)**2/(2*SIGHP**2)).astype('f4')
    for g in range(E):
        s=r[g*90:(g+1)*90]; b=np.abs(s)*np.sqrt(w[g])>8; near=np.zeros_like(b)
        for k in BIG:
            x,y=tr[k][0][g*90:(g+1)*90]-c0,tr[k][1][g*90:(g+1)*90]-c0
            for q in range(90):
                if -80<x[q]<n+80 and -80<y[q]<n+80: near[q]|=(X-x[q])**2+(Y-y[q])**2<(80 if k!='Ariel' else 120)**2
        s[b&~near]=0
    hp(r,w,ex,ker)
    r3=np.zeros((len(r)//3,n,n),'f4'); bin3(r,r3); sel=np.arange(1,len(r),3); ex3=ex[sel]; w3=w*3; S=np.zeros((E,n,n),'f4')
    C=[Comp(k,*tr[k],n) for k in list(BIG)+['sky']]; bx=np.array([tr[k][0][sel]-c0 for k in BIG]); by=np.array([tr[k][1][sel]-c0 for k in BIG]); br=np.array([dict(Miranda=50.,Ariel=75.,Umbriel=50.,Titania=60.,Oberon=60.)[k] for k in BIG])
    for it in range(niter):
        for c in C:
            x,y=c.x[sel],c.y[sel]; num,den=acc3(r3,w3,ex3,c.M,x,y,c.gx0,c.gy0,c.ov,(7.,5.,4.5,4.5)[it],rin if c.name!='sky' else 0.,4,bx,by,br,C.index(c)); num,den=num.sum(0),den.sum(0); s=0.5
            d2=gaussian_filter(den,s); dM=gaussian_filter(num,s)/np.maximum(d2,1e-9); dM[d2<(1e-3)]=0
            # shrink: keep only light that is significant against its own error (protects faint moons moving with or near these frames)
            c.M+=dM.astype('f4'); c.den=den; addmodel(r3,dM.astype('f4'),x,y,c.gx0,c.gy0,c.ov,-1.0)
        dS=clipmeanE(r3,w3,ex3,E,4.5,np.zeros_like(S)); S+=dS
        for q in range(len(r3)): r3[q]-=np.where(r3[q]!=0,dS[ex3[q]],0)
        if verbose: print('iter',it,'%.0f s'%(time.time()-t0),'residual/noise %.3f'%(1.4826*np.median(np.abs(r3[:,60:-60:7,60:-60:7]*np.sqrt(w3[ex3][:,60:-60:7,60:-60:7])))),{c.name:round(float(np.percentile(np.abs(c.M),99)),2) for c in C},flush=True)
    del r3
    for c in C: addmodel(r,c.M,c.x,c.y,c.gx0,c.gy0,c.ov,-1.0)
    for q in range(len(r)): r[q]-=np.where(r[q]!=0,S[ex[q]],0)
    if fixm:
        for nme in ('Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca'):
            X=[];Y_=[];A=[]
            for g,j in enumerate(js):
                q,m,o,cam,T,co=setup('sw',j,F); x,y=moontrack(q,o,cam,T,co,j,nme); X.append(x-c0); Y_.append(y-c0); A.append(np.full(x.size,fx[(j,nme)]))
            M=fix(r,w,ex,np.concatenate(X),np.concatenate(Y_),np.concatenate(A),h=30,it=1); print(nme,'%.4f'%np.abs(M).max(),end='; ')
    dS=clipmeanE(r,w,ex,E,4.5,np.zeros_like(S))
    for q in range(len(r)): r[q]-=np.where(r[q]!=0,dS[ex[q]],0)
    print('done %.0f s'%(time.time()-t0),flush=True); return r,ex,pred,C,tr,fx,S+dS
if __name__=='__main__':
    v,tag=int(sys.argv[1]),int(sys.argv[2]); js=list(range(1,11)) if v==1 else list(range(11,17)); r,ex,pred,C,tr,fx,S=run4(js,tag=tag); os.makedirs(H+'clean2',exist_ok=True)
    for g,j in enumerate(js): np.save(H+'clean2/%02d.npy'%j,r[g*90:(g+1)*90])
    pickle.dump(dict(tr=tr,fx=fx,S=S,M={c.name:(c.M,c.gx0,c.gy0,c.ov) for c in C}),open(O+'decomp4_v%d.pkl'%v,'wb'))
