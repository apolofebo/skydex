"""orbit sums on the injected data; response and recovered significance of every fake, with the normalisation of the real search"""
import sys,os,json,time,numpy as np
sys.path.insert(0,os.path.expanduser('work/wA/code')); from search4 import *; import inj; from scipy.ndimage import map_coordinates
RO=os.path.expanduser('work/out/')
def bil(M,ia,il): 
    n=M.shape[1]; i0=int(ia); l0=int(np.floor(il)); fa,fl=ia-i0,il-l0; i1=min(i0+1,M.shape[0]-1); return (1-fa)*((1-fl)*M[i0,l0%n]+fl*M[i0,(l0+1)%n])+fa*((1-fl)*M[i1,l0%n]+fl*M[i1,(l0+1)%n])
if __name__=='__main__':
    R,v=int(sys.argv[1]),int(sys.argv[2]); js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); C=json.load(open(inj.W+'cat_%d.json'%R)); r=np.load(RO+'map4_v%d.npz'%v); A0=r['AA']; i0=np.searchsorted(A0,54000.); AA=A0[i0:]; dL=float(r['dL']); Nr,Dr,s,SL=r['N'][i0:],r['D'][i0:],r['s'][i0:],r['SL'][i0:]
    F,D0=load(js); N,D,g=maps(js,AA,dL,F=F,D=D0); np.savez(inj.W+'out/imap_%d_v%d.npz'%(R,v),N=N,D=D); print('summed %.0f s'%(time.time()-t),flush=True); nL=N.shape[1]
    z=N/np.sqrt(np.maximum(D,1e-9)); med=np.median(Dr,1,keepdims=True); z[D<0.25*med]=-9; Zg=z/s[:,None]; ZL=z/SL; Zm=np.minimum(Zg,ZL); zr=Nr/np.sqrt(np.maximum(Dr,1e-9)); zr[Dr<0.25*med]=-9; Zr=np.minimum(zr/s[:,None],zr/SL); out=[]
    for c in C:
        lam=c['lon%d'%v]; f=c['q']*inj.FU[v]; ia=(c['a']-AA[0])/75.; il=lam/dL; wa,wl=(4,12) if c['circ'] else (20,30); ii=np.arange(max(0,int(round(ia))-wa),min(len(AA),int(round(ia))+wa+1)); ll=(int(round(il))+np.arange(-wl,wl+1))%nL; sub=Zm[np.ix_(ii,ll)]; k=np.unravel_index(np.argmax(sub),sub.shape); subr=Zr[np.ix_(ii,ll)]
        dN=N[np.ix_(ii,ll)]-Nr[np.ix_(ii,ll)]; Dv=Dr[np.ix_(ii,ll)]; rp=dN/np.maximum(Dv,1e-9)/f; kr=np.unravel_index(np.argmax(rp),rp.shape)
        out.append(dict(c,v=v,f=f,resp0=float((bil(N,ia,il)-bil(Nr,ia,il))/max(bil(Dr,ia,il),1e-9)/f),resp=float(rp[kr]),Z=float(sub[k]),Zreal=float(subr[k]),Z0=float(bil(Zm,ia,il)),sig=float(max(s[min(int(round(ia)),len(s)-1)],SL[min(int(round(ia)),len(s)-1),int(round(il))%nL])/np.sqrt(max(bil(Dr,ia,il),1e-9))),cov=float(bil(Dr,ia,il)/med[min(int(round(ia)),len(s)-1),0]),da=float(AA[ii[k[0]]]-c['a']),dl=float((ll[k[1]]*0.1-np.degrees(lam)+180)%360-180)))
    json.dump(out,open(inj.W+'out/rec_%d_v%d.json'%(R,v),'w')); circ=[o for o in out if o['circ']]; nc=[o for o in out if not o['circ']]
    for nme,L in (('circular',circ),('non-circular',nc)):
        for lo,hi in ((54000,60000),(60000,70000),(70000,85000),(85000,100000),(100000,120000),(120000,140000)):
            q=[o for o in L if lo<=o['a']<hi and o['cov']>0.5]
            if q: print(nme,lo,hi,'n',len(q),'response at true orbit %.3f (sd %.3f) best cell %.3f'%(np.median([o['resp0'] for o in q]),np.std([o['resp0'] for o in q]),np.median([o['resp'] for o in q])),'sigma of flux (search units) %.3f'%np.median([o['sig'] for o in q]),'Z/expected %.2f'%np.median([o['Z']*o['sig']/o['f'] for o in q]))
    print('done %.0f s'%(time.time()-t))
