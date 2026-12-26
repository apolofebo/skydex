"""written afresh: envelope of the short gamma waves in every set, in the frame turning with the ring; f24/f23 were not used when the arc was found"""
import numpy as np,pickle,sys
sys.path.insert(0,'work/wC'); from wf import ND,KP,RA
g=6; T=dict(v1=2460708.568074,f162=2460955.765057,f140=2461321.6055,f24=2460346.7,f23=2460192.45); FI=dict(f140='work/x/amp_f140.npz',f162='work/x/amp_f162.npz',f24='work/xW/amp_f24.npz',f23='work/xW/amp_f23.npz',f24a='work/xW/amp_f24f182.npz',f24b='work/xW/amp_f24f210.npz'); T.update(f24a=T['f24'],f24b=T['f24'])
F={v:pickle.load(open('work/wC/fine_v%d.pkl'%v,'rb')) for v in (1,2)}; T['v2']=2460955.765057
ph=np.arange(360.); rng=np.random.default_rng(3)
def amps(s,k,ms):
    if s in('v1','v2'): f=F[int(s[1])]; n=len(f['r']); r,m,kk,a,b,e=f['r'],f['m'],f['k'],f['u'][:n],f['u'][n:],f['e']*1.4; q=[np.flatnonzero((r==g)&(m==x)&(kk==k))[0] for x in ms]
    else:
        d=np.load(FI[s]); a,b,e=d['a'],d['b'],d['e']; q=[]
        for x in ms: c=np.flatnonzero((d['r']==g)&(d['m']==x)); q.append(c[np.argmin(abs(d['w'][c]-x*ND[g]-k*KP[g]))])
    q=np.array(q); z=a[q]-1j*b[q]          # brightness = Re[z exp(i(m lam - w t))]
    return z*np.exp(1j*np.radians((ms*ND[g]*(T[s]-T['v1']))%360)),e[q]
def env(z,ms,sm=10.):
    p=abs(np.exp(1j*np.radians(np.outer(ph,ms)))@z)**2; G=np.exp(-.5*(((ph+180)%360-180)/sm)**2); return np.fft.irfft(np.fft.rfft(p)*np.fft.rfft(G/G.sum()),360)
def lag(a,b,mx=60):
    a=np.sqrt(np.maximum(a,0));b=np.sqrt(np.maximum(b,0));a=a-a.mean();b=b-b.mean();c=np.fft.irfft(np.conj(np.fft.rfft(a))*np.fft.rfft(b),360)/360/a.std()/b.std(); d=(ph+180)%360-180; w=np.flatnonzero(abs(d)<=mx); i=w[np.argmax(c[w])]; return d[i],c[i],c
if __name__=='__main__':
    for lo,hi in ((21,60),(16,45),(21,40),(41,60)):
        ms=np.arange(lo,hi+1); print('m',lo,hi); 
        for s in ('v2','f162','f140','f24','f24a','f24b','f23'):
            o=[]; tot=[];null=[]
            for k in (1,-1):
                z1,_=amps('v1',k,ms); z,e=amps(s,k,ms); E1,E=env(z1,ms),env(z,ms); d,c,cc=lag(E1,E); dt=T[s]-T['v1']; pred=k*19.*dt/613.; cp=cc[int(round(pred))%360]; arc=(ph>=135)&(ph<255); fr=E[arc].mean()/E.mean()
                nl=[]
                for _ in range(2000): zz=abs(z)*np.exp(2j*np.pi*rng.random(len(z))); En=env(zz,ms); nl.append((lag(E1,En)[2][int(round(pred))%360],En[arc].mean()/En.mean()))
                nl=np.array(nl); o.append('k=%+d SN_rms %.1f arc power %.2f (chance %.4f) | corr at predicted lag %+.0f: %.2f (chance %.4f) | best lag %+.0f (%.2f)'%(k,np.sqrt(np.mean((abs(z)/e)**2)),fr,np.mean(nl[:,1]>=fr),pred,cp,np.mean(nl[:,0]>=cp),d,c)); tot.append(cp); null.append(nl[:,0])
            print('  %-5s'%s,' || '.join(o),'|| both: chance %.4f'%np.mean(np.sum(null,0)>=sum(tot)))
