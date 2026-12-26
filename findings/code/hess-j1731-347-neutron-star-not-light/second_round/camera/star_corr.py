# corrected pn response files (lamp wing folded in) and the correction of predicted star counts by energy, with errors
import sys; sys.path.insert(0,'work/camera_test/sc'); from apply import *; from astropy.io import fits; import os
O='work/camera_test/rmf_wing/'
def a_of(e,a0=0.14): return a0*np.interp(e,[2.0,5.9],[1.0,0.65])
def wingrmf(src,dst,a0=0.14,E0=75.,s=0.):
    h=fits.open(src); i=[k for k,x in enumerate(h) if x.name in('MATRIX','SPECRESP MATRIX')][0]; H=h[i]; d=H.data; tl=[k for k in H.header if H.header[k]=='F_CHAN'][0][5:]; off=H.header.get('TLMIN'+tl,1); nch=len(h['EBOUNDS'].data); eb=h['EBOUNDS'].data; assert abs((eb['E_MAX']-eb['E_MIN'])[100]-0.005)<1e-4
    e=0.5*(d['ENERG_LO']+d['ENERG_HI']); k=np.arange(0,161)*5.; ex=np.exp(-k/E0); ex/=ex.sum(); F=[];N=[];M=[]
    for r in range(len(e)):
        v=np.zeros(nch); fc=np.atleast_1d(d['F_CHAN'][r]);nc=np.atleast_1d(d['N_CHAN'][r]);m=np.asarray(d['MATRIX'][r],float);p=0
        for g in range(d['N_GRP'][r]): c=int(nc[g]); v[int(fc[g])-off:int(fc[g])-off+c]+=m[p:p+c]; p+=c
        a=a_of(e[r],a0); t=v.sum(); w=(1-a)*v+a*np.convolve(v[::-1],ex)[:nch][::-1]
        if s: cum=np.r_[0,np.cumsum(w)]; ed=np.arange(nch+1)*1.; w=np.diff(np.interp(ed+s/5,ed,cum))
        if w.sum()>0: w*=t/w.sum()
        g=np.where(w>1e-7)[0]
        if len(g)==0: g=np.array([0])
        F.append(g[0]+off); N.append(g[-1]-g[0]+1); M.append(w[g[0]:g[-1]+1].astype(np.float32))
    T=fits.BinTableHDU.from_columns([fits.Column('ENERG_LO','E',unit='keV',array=d['ENERG_LO']),fits.Column('ENERG_HI','E',unit='keV',array=d['ENERG_HI']),fits.Column('N_GRP','I',array=np.ones(len(e),int)),fits.Column('F_CHAN','J',array=np.array(F)),fits.Column('N_CHAN','J',array=np.array(N)),fits.Column('MATRIX','PE()',unit='',array=np.array(M+[None],dtype=object)[:-1])],name='MATRIX')
    for q in ('TELESCOP','INSTRUME','FILTER','CHANTYPE','DETCHANS','HDUCLASS','HDUCLAS1','HDUVERS','HDUCLAS2','HDUCLAS3','RMFVERSN'):
        if q in H.header: T.header[q]=H.header[q]
    T.header['TLMIN4']=off; T.header['TLMAX4']=off+nch-1; T.header['LO_THRES']=1e-7; T.header['COMMENT']=f'wing added: {a0} of photons lose exp({E0} eV), a falls to 0.65x at 5.9 keV, shift {s} eV'
    fits.HDUList([fits.PrimaryHDU(),T,h['EBOUNDS'].copy()]).writeto(dst,overwrite=True)
for o in FF+['0722190201']:
    for t in (('a','r20','r40','an','s0') if o!='0722190201' else ('a','b','r20','s0')):
        f=f'work/red/{o}/spec/pn_{t}.rmf'
        if os.path.exists(f): wingrmf(f,O+f'{o}_pn_{t}_wing.rmf')
print('written',len(os.listdir(O)))
ED=np.array([0.7,0.8,0.95,1.05,1.2,1.35,1.5,1.75,2.0,2.5,3.0,4.0,6.0]); D=load('CCO'); s=fit([D[k] for k in D if k[2]!='pn' and k[3]=='r20'],verbose=False)
for lab,oo in (('FF',FF),('2014',['0722190201'])):
    q=Src([D[('CCO',o,'pn','r20')] for o in oo],s,ED); b0=bands(q.f,q.m0,ED)[2]; f=lambda **k: bands(q.f,[expk(m,c,**k) for m,c in zip(q.m0,q.c)],ED)[2]/b0
    c=f(a=.14,E0=75,s=0); V=[f(a=.17,E0=75)-c,f(a=.12,E0=100)-c,f(a=.22,E0=50)-c,f(a=.14,E0=75,s=4)-c,f(a=.14,E0=75,prop=True)-c]; er=np.sqrt(V[0]**2+np.maximum(abs(V[1]),abs(V[2]))**2+V[3]**2+V[4]**2)
    print(lab,'band  ',' '.join(f'{a:.2f}-{b:.2f}' for a,b in zip(ED[:-1],ED[1:]))); print(lab,'factor',' '.join(f'{x:9.3f}' for x in c)); print(lab,'error ',' '.join(f'{x:9.3f}' for x in er)); print('   parts a,E0 100,E0 50,shift 4 eV,loss~E',[np.round(v,3).tolist() for v in V])
    for nm,kw in (('none',None),('lamp',dict(a=.14,E0=75.)),('lamp,-4 eV',dict(a=.14,E0=75.,s=-4.))):
        q2=Src([D[('CCO',o,'pn','r20')] for o in oo],s,np.array([.7,.95,1.1,1.2,1.35,1.5,2.,3.,4.])); x,r,e=chi_m(q2,[m if kw is None else expk(m,c_,**kw) for m,c_ in zip(q2.m0,q2.c)]); print(f'   {nm:10s} chi2 {x:.1f}/7 '+' '.join(f'{u:.2f}±{w:.2f}' for u,w in zip(r,e)))
