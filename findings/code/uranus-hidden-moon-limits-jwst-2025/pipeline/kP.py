"""baseline maps -> flux and S/N with exact information fraction, neighbourhood removed, local scatter; peaks; pairs; chance level"""
import numpy as np,sys; from scipy.ndimage import maximum_filter,gaussian_filter1d
KD='work/wK/'; WD='work/wD/'; AG=np.arange(41000.,54501.,50.); NL=1800; LG=np.arange(NL)*.2; U1={1:22.1,2:25.3}; RU=U1[2]/U1[1]
def load(v,tag,o):
    N=0;D=0
    for j in (range(1,11) if v==1 else range(11,17)): d=np.load(KD+'m_%s_%02d.npz'%(tag,j)); N=N+d['N'+o].astype('f8'); D=D+d['D'+o]
    return N,D
def eff(v):
    s=np.load(WD+'s2_v%d_%s.npz'%(v,'a')); a=s['a']; f=s['De']/s['GG']; ua=np.unique(a); return np.interp(AG,ua,[f[a==q].mean() for q in ua])
_x=np.minimum(np.arange(NL),NL-np.arange(NL))*.2; _k=np.exp(-_x**2/2/(9/2.355*1.5)**2)*(_x>1.3); _k/=_k.sum(); _K=np.fft.fft(_k)
def hp(s): return s-np.real(np.fft.ifft(np.fft.fft(s,axis=1)*_K[None],axis=1))
def maps(v,tag='base',o='f',raw=False):
    N,D=load(v,tag,o); De=D*eff(v)[:,None]; s=N/np.sqrt(np.maximum(De,1e-9)); s=s if raw else hp(s); return s,1/np.sqrt(np.maximum(De,1e-9))
dang=lambda l,c:np.abs((l-c+180)%360-180)
def mask(v):
    """known moons, and (visit 2) nothing else"""
    m=np.zeros((len(AG),NL),bool); m[AG>48500]|=dang(LG,{1:352.2,2:291.1}[v])<14; m[AG>51800]|=dang(LG,{1:293.2,2:196.9}[v])<14; return m
def scat(s,m): 
    x=np.where(m,np.nan,s); return np.array([1.4826*np.nanmedian(np.abs(q-np.nanmedian(q))) for q in x]),np.array([np.nanstd(q) for q in x])
if __name__=='__main__':
    P={}
    for v in (1,2):
        for o in ('f','r'):
            s,e=maps(v,o=o); m=mask(v); mad,sd=scat(s,m); sg=np.maximum(gaussian_filter1d(np.maximum(mad,sd*0+mad),2),1.); z=np.where(m,0,s/sg[:,None]); mx=maximum_filter(z,size=(11,15),mode=('nearest','wrap')); k=np.argwhere((z==mx)&(z>4.)); k=k[np.argsort(-z[k[:,0],k[:,1]])]; print('visit',v,{'f':'forward','r':'REVERSED'}[o],'local scatter:',' '.join('%d:%.2f/%.2f'%(a,x,y) for a,x,y in list(zip(AG,mad,sd))[::10])); print('  peaks a lon Zlocal Zformal flux+-:',' | '.join('%d %.1f %.2f %.2f %.1f+-%.1f'%(AG[y],LG[x],z[y,x],s[y,x],s[y,x]*e[y,x],e[y,x]*sg[y]) for y,x in k[:30])); mn=maximum_filter(-z,size=(11,15),mode=('nearest','wrap')); kk=np.argwhere((-z==mn)&(-z>4.)); kk=kk[np.argsort(z[kk[:,0],kk[:,1]])]; print('  negative:',' | '.join('%d %.1f %.2f'%(AG[y],LG[x],z[y,x]) for y,x in kk[:15]))
            if o=='f': P[v]=[(AG[y],LG[x],z[y,x],s[y,x]*e[y,x]/(1 if v==1 else RU),e[y,x]*sg[y]/(1 if v==1 else RU)) for y,x in np.argwhere((z==mx)&(z>3.0))]
    print('matches for peaks above 4.3 (radius within 150 km, flux within 2 sigma):')
    for v in (1,2):
        for p in sorted(P[v],key=lambda q:-q[2]):
            if p[2]<4.3: break
            M=[q for q in P[3-v] if abs(q[0]-p[0])<=150 and abs(q[3]-p[3])<2*np.hypot(q[4],p[4])]; print('  V%d %d %.1f Z %.2f f %.1f+-%.1f ->'%((v,)+p),' ; '.join('%d %.1f Z %.2f f %.1f'%q[:4] for q in sorted(M,key=lambda q:-q[2])[:3]) or 'none')
