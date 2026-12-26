"""missing-data iteration for a fake batch of one visit, flux of every fake (exact joint model)"""
from klib import *
v=int(sys.argv[1]); FK=fakes(); Lc=np.load(KD+'Lc_v%d.npy'%v); U=np.load(KD+'u_v%d.npz'%v); js=JS[v]; n=NM; REC=[]
for k in [int(a) for a in sys.argv[2].split(',')]:
    t=time.time(); st=[dict(np.load(KD+'p_b%d_%02d.npz'%(k,j))) for j in js]; [d.__setitem__('Bb',d['Bb'].astype('f4')) for d in st]; h0=sum(d['h'] for d in st); y0=tsol(Lc,h0.astype('f4')).astype('f8'); u=solve_triangular(Lc.T,y0.astype('f4'),lower=False,check_finite=False).astype('f8'); y=y0.copy(); L=FK[k]
    for it in range(7):
        dh=np.zeros(2*n+6); dG=np.zeros(len(L))
        for d in st:
            X=coef(d['C'],d['S'],u); M=X@d['Bb'].T
            for q in range(6): M=M+u[2*n+q]*(d['spb'][q]-d['spm'][q])
            dq=d.get('dZ',np.zeros_like(d['Zb'])); nu=(d['bn']+(dq*d['wb'])@d['Qb']-X@d['Gn']-np.einsum('q,qtk->tk',u[2*n:],d['spn']))@d['Ni']; M=M+nu@d['Qb'].T; g=~d['bad']; off=np.where(g,d['Zb']-M,0).sum(0)/np.maximum(g.sum(0),1); Zf=np.where(d['bad'],M+off,d['Zb']); Zf=Zf-Zf.mean(0); dZ=Zf-d['Zb']; d['dZ']=dZ; W=dZ*d['wb']; bq=W@d['Qb']; b=W@d['Bb']-bq@d['Ni']@d['Gn'].T; bc=b[:,CI]; bs=np.where(MZ,0,b[:,SI]); dh[:n]+=(d['C']*bc+d['S']*bs).sum(0); dh[n:2*n]+=(-d['S']*bc+d['C']*bs).sum(0)
            for q in range(6): dh[2*n+q]+=float((d['spb'][q]*W).sum()-(d['spn'][q]@d['Ni']*bq).sum())
            dG+=np.einsum('itp,tp->i',d['imb'].astype('f4'),W)-np.einsum('itk,tk->i',d['nn'],bq)
        y1=y0+tsol(Lc,dh.astype('f4')); u1=solve_triangular(Lc.T,y1.astype('f4'),lower=False,check_finite=False).astype('f8'); ch=np.abs(u1-u).max(); u,y=u1,y1
        if ch<3e-3: break
    for j,d in zip(js,st): np.savez(KD+'em_b%d_%02d.npz'%(k,j),Pb=d['Pb'],dZ=d['dZ'].astype('f4'))
    np.savez(KD+'uf_b%d_v%d.npz'%(k,v),u=u); QT=np.concatenate([sum(d['QG'].astype('f8') for d in st),sum(d['GX'] for d in st)],1); Y=tsol(Lc,QT.T.astype('f4')).astype('f8'); GG=sum(d['GG'] for d in st); De=GG-(Y**2).sum(0); GDk=sum(d['GDk'] for d in st); GDc=sum(d['GDc'] for d in st); f1=(GDk+dG-Y.T@y)/De; fr=(GDk-Y.T@y0)/De; f0=(GDc-Y.T@U['y1'])/De
    for i,p in enumerate(L): REC.append((k,('alpha','beta','zone').index(p['kind']),p['a'],p['l%d'%v],p['f']*U1[v]/U1[1],f1[i],f0[i],De[i]**-.5,fr[i],np.hypot(p['h'],p['k'])))
    print('batch',k,'iterations',it+1,'change %.4f'%ch,'%.0f s'%(time.time()-t),flush=True)
R=np.array(REC); np.save(KD+'fakes_v%d.npy'%v,R); r=(R[:,5]-R[:,6])/R[:,4]
for i,nm in enumerate(('alpha','beta','zone')): k=R[:,1]==i; print('visit',v,nm,k.sum(),'recovered (mean, scatter, error) %.3f %.3f %.3f'%(r[k].mean(),r[k].std(),r[k].std()/k.sum()**.5),'before cleaning %.3f'%(((R[k,8]-R[k,6])/R[k,4]).mean()),'1 sigma %.2f'%R[k,7].mean(),'pull rms of recovered-in %.2f'%((R[k,5]-R[k,4]*r[k].mean())/R[k,7]).std())
