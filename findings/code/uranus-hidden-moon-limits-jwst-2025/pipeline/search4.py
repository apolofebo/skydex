"""blind search, second pass; per-visit maps with local noise normalisation; candidate lists"""
import sys; import os
sys.path.insert(0,os.path.expanduser('work/wA/code')); from search2 import *; from scipy.ndimage import uniform_filter
def load(js,d='F2'): return np.concatenate([np.load(H+d+'/%02d.npy'%j) for j in js]),np.concatenate([np.load(H+d+'/D%02d.npy'%j) for j in js])
def lnorm(N,D,AA,dL,dmin=0.25,wa=1500.,wl=12.):
    """S/N with a local robust scatter: median |z| in a box of +-wa km and +-wl deg (at least the global one per radius when smaller than 1/1.0 of it)"""
    z=N/np.sqrt(np.maximum(D,1e-9)); med=np.median(D,1,keepdims=True); bad=D<dmin*med; z[bad]=np.nan; na=max(1,int(wa/(AA[1]-AA[0]))); nl=int(np.radians(wl)/dL); from numpy.lib.stride_tricks import sliding_window_view
    # block medians on a coarse grid, then interpolate
    sa,sl=max(1,na//2),nl//2; ia=np.arange(0,len(AA),sa); il=np.arange(0,z.shape[1],sl); S=np.full((len(ia),len(il)),np.nan); M=S.copy(); zz=np.concatenate([z[:,-nl:],z,z[:,:nl]],1)
    for a,i in enumerate(ia):
        b=zz[max(0,i-na):i+na+1]
        for l,k in enumerate(il): v=b[:,k:k+2*nl+1:2]; v=v[np.isfinite(v)]; 
        # (loop kept simple below)
    for a,i in enumerate(ia):
        b=zz[max(0,i-na):i+na+1:2]
        for l,k in enumerate(il):
            v=b[:,k:k+2*nl+1:3]; v=v[np.isfinite(v)]
            if v.size>50: M[a,l]=np.median(v); S[a,l]=1.4826*np.median(np.abs(v-M[a,l]))
    from scipy.ndimage import map_coordinates
    S=np.where(np.isfinite(S),S,np.nanmedian(S)); M=np.nan_to_num(M); A,L=np.meshgrid(np.arange(len(AA))/sa,np.arange(z.shape[1])/sl,indexing='ij'); Sg=map_coordinates(np.concatenate([S,S[:,:1]],1),[np.minimum(A,len(ia)-1),L],order=1,mode='nearest'); Mg=map_coordinates(np.concatenate([M,M[:,:1]],1),[np.minimum(A,len(ia)-1),L],order=1,mode='nearest')
    return np.nan_to_num((z-Mg)/Sg,nan=-9),Sg
if __name__=='__main__':
    v=int(sys.argv[1]); js=list(range(1,11)) if v==1 else list(range(11,17)); t=time.time(); AA=np.arange(27000,140001,75.); dL=np.radians(0.1); F,D0=load(js)
    N,D,g=maps(js,AA,dL,F=F,D=D0); print('summed %.0f s'%(time.time()-t)); Z,s,m=norm(N,D); ZL,SL=lnorm(N,D,AA,dL); np.savez(O+'map4_v%d.npz'%v,AA=AA,dL=dL,N=N,D=D,Z=Z.astype('f4'),ZL=ZL.astype('f4'),SL=SL.astype('f4'),s=s)
    for a in (28000,30000,35000,40000,45000,48000,50000,51000,53000,56000,60000,70000,80000,90000,100000,120000,135000): i=np.argmin(abs(AA-a)); print(a,'scatter of N/sqrt(D) %.2f'%s[i],'5-sigma flux (peak DN/group) %.2f'%(5*s[i]/np.sqrt(np.median(D[i]))))
    for k,p in enumerate(peaks(np.minimum(Z,ZL),N,D,AA,dL,thr=4.6)): print('%2d S/N %6.1f  a %6.0f  lon %6.1f  flux %.2f   nearest %s %+.0f'%((k+1,)+p))
    print('done %.0f s'%(time.time()-t))
