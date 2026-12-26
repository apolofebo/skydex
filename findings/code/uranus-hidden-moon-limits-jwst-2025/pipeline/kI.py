import sys; sys.path.insert(0,'work/wK'); sys.argv=sys.argv[:1]
from kP import *
from klib import meanmotion,T12
s0={v:np.load(WD+'s2_v%d_a.npz'%v) for v in (1,2)}; J={1:list(range(1,11)),2:list(range(11,17))}; X=[np.load(KD+'cut_%02d.npz'%j) for j in range(1,17)]; AF=X[0]['AF']
def ef(v): s=s0[v]; f=s['De']/s['GG']; ua=np.unique(s['a']); return np.interp(AF,ua,[f[s['a']==q].mean() for q in ua])
def mp(js,v): N=sum(X[j-1]['N'].astype('f8') for j in js); D=sum(X[j-1]['D'].astype('f8') for j in js)*ef(v)[:,None]; e=1/np.sqrt(D); return hp(N*e),e
def peak(v,a0,l0,js=None,da=100):
    s,e=mp(js or J[v],v); k=dang(LG,l0)<1.6; i=np.abs(AF-a0)<=da; q=np.where(i[:,None]&k[None],s,-9); y=np.unravel_index(q.argmax(),q.shape); p=s[:,y[1]]; ok=i&(p>s[y]-.5) ; r=AF[(np.abs(AF-a0)<=da)&(p**2*np.sign(p)>s[y]**2-1)]; return AF[y[0]],LG[y[1]],s[y],s[y]*e[y]/.92,e[y]/.92,(r.min(),r.max())
for nm,q in (('eta pair',((1,47150,207.8),(2,47100,243.8))),('second eta',((1,47100,21.0),(2,47100,243.8))),('gamma-delta pair',((1,47850,166.0),(2,47950,132.0)))):
    print('\n',nm); L={}
    for v,a,l in q:
        P=peak(v,a,l); L[v]=P; print('  visit %d best a %.0f lon %.1f S/N %.2f flux %.1f+-%.1f, 1-sigma radius range %s'%((v,)+P)); n=len(J[v])//2
        for t,js in (('first half',J[v][:n]),('second half',J[v][n:]),('odd',J[v][::2]),('even',J[v][1::2])): s,e=mp(js,v); i=np.argmin(abs(AF-P[0])); k=np.argmin(dang(LG,P[1])); print('     %s: %.1f+-%.1f'%(t,s[i,k]*e[i,k]/.92,e[i,k]/.92),end='')
        print()
    a=np.arange(47000,48060,.02); n=np.degrees(meanmotion(a))*86400*T12; d=(L[2][1]-L[1][1]-n+180)%360-180; z=np.where(np.diff(np.sign(d))*(np.abs(d[1:])<90))[0]; lo=max(L[1][5][0],L[2][5][0])-15; hi=min(L[1][5][1],L[2][5][1])+15; print('  common radius range',lo,hi,'linking radii in reach:',[round(float(a[i]),1) for i in z if min(L[1][0],L[2][0])-60<a[i]<max(L[1][0],L[2][0])+60])
