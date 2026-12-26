"""Closer look at the three stars whose light centre moves toward the third star: fixed eclipse times from TESS, planted signals, velocities, masses."""
import sys
from all import *
import json
rng=np.random.default_rng(3)
def eph(T):
    if T==2232963:
        x=pd.read_csv(f'{T}/e/all_8_sector_timings.csv');x['e']=x.cycle+.5*(x.kind!='primary') if x.cycle.dtype!=float or (x.cycle%1==0).all() else x.cycle;return x.obs_BTJD.values,x.kind.eq('primary').values
    if T==326639768:x=pd.read_csv(f'{T}/e/all_9_sector_qlp_timings.csv');return x.t_mid.values,x.kind.eq('P').values
    if T==268944177:x=pd.read_csv(f'{T}/e/training_eclipses.csv');return x.t_mid_jd.values-2457000,x.kind.eq(0).values
    if T==355797947:x=pd.read_csv(f'{T}/e/spoc_and_witness_timings_355797947.csv');return x.t_mid.values,x.kind.eq('P').values
CASE={2232963:(534.99,5.0,1.057,.049),326639768:(603.93,5.56,1.535,.037),268944177:(1418.,191.8,3.555,.492),355797947:(408.13,12.39,1.370,.045)}
for T,(As,Ae,ra,er) in CASE.items():
    if not os.path.exists(f'{T}/ast.csv'):continue
    Pi=S[T][0];d,tt,dm,tg,m,o=load(T);tm,pr=eph(T);z=lambda t:(lambda E:(np.cos(E)-o[2])*np.sin(np.radians(o[3]))+np.sqrt(1-o[2]**2)*np.sin(E)*np.cos(np.radians(o[3])))(kep(2*np.pi*(t-o[1]-936.875)/o[0],o[2]))
    t0=tm[pr][0];n=np.round((tm-t0)/Pi*2)/2;A=np.c_[np.ones(len(n)),n];b=np.linalg.lstsq(A,tm-As/86400*z(tm),rcond=None)[0];res=(tm-As/86400*z(tm)-A@b)*86400
    ph=lambda t:((t-As/86400*z(t)-b[0])/b[1]+.25)%1-.25
    h=ph(tg);print('\n##',T,'P %.6f, eclipse residual rms %.0f s'%(b[1],res.std()));w=.09/Pi if 0 else .06
    e1=abs(h)<w;e2=abs(h-.5)<w;oo=~e1&~e2;base0=np.nanmedian(m[oo]);sc=1.4826*np.nanmedian(abs(m[oo]-base0));print('Gaia depth near primary',[(round(float(a*Pi*24),1),round(float(c),3)) for a,c in sorted(zip(h[e1],m[e1]-base0))],'secondary',[(round(float((a-.5)*Pi*24),1),round(float(c),3)) for a,c in sorted(zip(h[e2],m[e2]-base0))],'scatter %.4f'%sc)
    q=ph(tt);win=(abs(q)<w)|(abs(q-.5)<w);use=np.where(win&(dm-base0>2.5*sc),1-10**(-.4*np.nan_to_num(dm-base0)),0);go,k,r,p,J=test(d,tt,use,o);a=go(use)
    print('eclipses used',int(((use>0)&k).sum()),'shift %.2f+-%.2f'%a,'expected %.2f or %.2f'%(ra+1,1-ra))
    for i in np.where((use>0)&k)[0]:print('   t %.1f depth %.3f light centre offset %.2f mas, left over %.3f'%(tt[i],use[i],p[i],r[i]),'without: %.2f'%go(np.where(np.arange(len(use))==i,0,use),k&(np.arange(len(use))!=i))[0])
    sh=np.array([go(rng.permutation(use)) for _ in range(4000)]);print('depths given to random transits: spread %.2f, share as high %.4f; in standard errors: share as high %.4f'%(sh[:,0].std(),(sh[:,0]>=a[0]).mean(),(sh[:,0]/sh[:,1]>=a[0]/a[1]).mean()))
    # planted: real left-overs, shuffled among transits, plus each solution
    y0=d[:,3]-r;out={}
    for nm,c in(('entry',1-ra),('third',1+ra)):
        g=[]
        for _ in range(1000):
            D=d.copy();D[:,3]=y0+c*p*use+rng.permutation(r[k])[rng.integers(0,k.sum(),len(d))];g_,*_=test(D,tt,use,o);g.append(g_(use)[0])
        out[nm]=np.array(g);print('planted',nm,'%.2f'%c,'measured',np.percentile(g,[2.5,50,97.5]).round(2))
    print('planted entry reaches real value:',(out['entry']>=a[0]).mean(),'; planted third at or below:',(out['third']<=a[0]).mean())
    si=np.sin(np.radians({2232963:103.387,326639768:129.13,268944177:68.859,355797947:72.13}[T]));a12=As/499.005/si;mf=a12**3/(o[0]/365.25)**2
    print('pair speed %.1f km/s'%(2*np.pi*As*299792.458/o[0]/86400/np.sqrt(1-o[2]**2)),'mass function',round(mf,3));print('B, third star, pair, light third side, light entry side, third-star line speed');Ks=2*np.pi*As*299792.458/o[0]/86400/np.sqrt(1-o[2]**2)
    for B in(.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75):
        M3=mf/B**2;print(' %.2f %.2f %.2f  %.2f %.2f  %.1f'%(B,M3,M3/B-M3,B*(1+1/ra),B*(1-1/ra),Ks*(1-B)/B))
