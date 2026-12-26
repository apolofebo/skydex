"""inj1.py ID N : simulate companions at this star's own transit times and noise; how often does the hunt's mass test come out as strong as the real star?"""
import sys,json,os; ID,N=sys.argv[1],int(sys.argv[2]); sys.argv=['x','faint/src8.csv','faint/epoch8','faint/h8']; sys.path[:0]=['faint','scripts']
import hunt_lib as H,orbit,numpy as np; from floor import floor; from screen import MG as gM,MM; from concurrent.futures import ProcessPoolExecutor
REAL=next(t for t in json.load(open('faint/h8_final.json')) if t['id']==ID); D=H.ep(ID); lum=lambda m:10**(-.4*np.interp(m,MM[::-1],gM[::-1])); b=H.f(H.S[ID]['tentative_parallax_bias'])
k=max(1,REAL['rchi2'])**.5
def go(a):
    kind,seed=a; r=np.random.default_rng(seed); M=REAL['M1']*r.uniform(.75,1.15); plx=REAL['plx']*r.uniform(.85,1.4)
    if kind=='star': m2=M*r.uniform(.3,1); be=lum(m2)/(lum(m2)+lum(M))
    elif kind=='pair': h=M*r.uniform(.4,1); m2=2*h; be=2*lum(h)/(2*lum(h)+lum(M))
    else: m2=float(kind); be=0.
    P=np.exp(r.uniform(np.log(2),np.log(60))); e=r.uniform(0,.95); Tp=r.uniform(-.5,.5)*P; T=M+m2; s=(T*P*P)**(1/3)*(m2/T-be)*plx; ci=r.uniform(-1,1); w,O=r.uniform(0,2*np.pi,2); cw,sw,cO,sO=np.cos(w),np.sin(w),np.cos(O),np.sin(O)
    A=s*(cw*cO-sw*sO*ci);B=s*(cw*sO+sw*cO*ci);F=s*(-sw*cO-cw*sO*ci);G=s*(-sw*sO+cw*cO*ci); y=orbit.orbit_cols(D,P,e,Tp)@np.array([B,G,A,F])+D['f']*(plx+b)+k*D['s']*r.normal(size=len(D['t'])); d=dict(D,y=y)
    H.ep=lambda _:d
    try: x=H.s12(ID)
    except Exception as ex: return dict(kind=kind,err=repr(ex)[:80])
    return dict(kind=kind,good=bool(x.get('s1')),margin=x.get('margin',0),M3=x.get('M3',0),M1=x.get('M1',0),m2=m2,P=P,e=e,plx=plx,Mbest=x.get('Mbest',0))
if __name__=='__main__':
    K=['star','pair','0.6','1.0','1.4','2.0','8.0']; J=[(k,1000003*j+n) for j,k in enumerate(K) for n in range(N)]; R=[]
    with ProcessPoolExecutor(11) as ex: R=list(ex.map(go,J,chunksize=5))
    json.dump(R,open(f'sub/inj_{ID}.json','w')); mr,m3=REAL['margin'],REAL['M3']; print('real margin',mr,'floor',m3)
    for k in K: q=[r for r in R if r['kind']==k and 'err' not in r]; print(k,'n',len(q),'good fit',sum(r['good'] for r in q),'pass mass test',sum(r['good'] and r['margin']>1.05 for r in q),'as strong as real',sum(r['good'] and r['margin']>=mr for r in q),'floor above truth',sum(r['good'] and r['M3']>r['m2']*1.02 for r in q))
