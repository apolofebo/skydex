import sys,numpy as np,os,pickle
sys.path.insert(0,os.path.expanduser('work/code')); from pass2 import *
def refit(j,EPo,fo,EPn,h=3,c0=640):
    """fluxes in units of the new ePSF: residual + model that was subtracted (old ePSF, old fluxes), fitted with the new ePSF; median of per-group values also returned"""
    r=np.load(H+'res2/%02d.npy'%j,mmap_mode='r'); pred=np.load(H+'res2/%02d_s.npz'%j)['pred']; q,m,o,cam,T,co=setup('sw',j); out={}
    for a in SM:
        x,y=moontrack(q,o,cam,T,co,j,a); num=den=0.
        for k in range(len(x)):
            ix,iy=int(round(x[k])),int(round(y[k])); s=(slice(iy-h-c0,iy+h+1-c0),slice(ix-h-c0,ix+h+1-c0)); b=np.array(r[k][s]); v=pred[s]
            if b.shape!=(2*h+1,)*2: continue
            po=stampP(EPo,x[k]-ix,y[k]-iy,h); pn=stampP(EPn,x[k]-ix,y[k]-iy,h); f0=fo[(j,a)]; e=np.sqrt(v**2+(0.05*f0*po)**2); w=(b!=0)&np.isfinite(e)&(np.abs(b)<5*e); d=b+f0*po; num+=np.sum((pn*d/e**2)[w]); den+=np.sum((pn*pn/e**2)[w])
        out[(j,a)]=float(num/max(den,1e-12))
    return out
if __name__=='__main__':
    js=range(1,17); dc={}
    for v in (1,2): dc.update(pickle.load(open(O+'decomp_v%d.pkl'%v,'rb'))['fx'])
    fo={(j,a):dc.get((j,a),0.) for j in js for a in SM}; EPo=np.load(O+'epsf_sw.npy'); EPn=np.load(O+'epsf_sw2.npy'); fx={}
    for j in js: fx.update(refit(j,EPo,fo,EPn))
    # faint moons: one flux per visit (ring noise makes single-exposure values unreliable)
    for a in ('Ophelia','Perdita','Cordelia','U28','Cupid','Mab'):
        for J in (range(1,11),range(11,17)):
            m=np.median([fx[(j,a)] for j in J]); print(a,J[0],np.round([fx[(j,a)] for j in J],1),'->',round(m,2)); 
            for j in J: fx[(j,a)]=m
    for a in SM[:8]: print('%-10s'%a,np.round([fx[(j,a)] for j in js],0))
    pickle.dump(fx,open(O+'flux_p1.pkl','wb'))
