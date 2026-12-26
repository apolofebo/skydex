"""Compares the target with the places without a source and with the places beside the bright star (first peak, minimum, second peak), and estimates what drifts of the pointing can fake.
Input: three_NAME_S.npz (sectors106_107_tess_photometry.py)"""
import numpy as np
def L(nm,s): z=np.load(f'three_{nm}_{s}.npz'); return z['t'],z['R'],z['bg'],int(z['nc']),int(z['ns']),z['drift'],z['PL']
np.set_printoptions(linewidth=220,precision=1,suppress=True)
def st(nm,s,a,b,lab):
    t,R,bg,nc,ns,dr,PL=L(nm,s); m=lambda w:np.concatenate([np.nonzero((t>w[0])&(t<w[1]))[0]]); v=np.median(R[:,:,m(b)],2)-np.median(R[:,:,m(a)],2)
    for k,l in enumerate('ABC'):
        c=v[k,1:1+nc]; sd=1.4826*np.median(abs(c-np.median(c))); print(f'{nm} S{s} {lab:22s} {l}: target {v[k,0]:6.2f}  controls median {np.median(c):5.2f} scatter {sd:4.2f} rms {c.std():4.2f} min {c.min():5.2f} max {c.max():5.2f} -> {(v[k,0]-np.median(c))/max(sd,c.std()):5.1f} sig; beside star',np.round(v[k,1+nc:],2))
Q=(4236.2,4240.0)
for b,l in (((4240.5,4241.0),'4240.5-41.0'),((4241.0,4241.5),'4241.0-41.5'),((4241.8,4243.8),'first peak'),((4245.5,4247.5),'minimum'),((4251.0,4252.2),'4251-4252'),((4258.5,4261.8),'second peak')): st('vfv',106,Q,b,l)
st('vfv',106,(4245.5,4247.5),(4241.8,4243.8),'peak1 minus minimum'); st('ymf',106,Q,(4241.8,4243.8),'at first peak of vfv')
st('ymf',106,(4250.9,4259.5),(4261.2,4261.85),'end of S106'); st('ymf',107,(4287.5,4290.6),(4266.5,4269.5),'S107 top'); st('ymf',107,(4287.5,4290.6),(4274,4276.5),'S107 4274-76')
st('vfv',107,(4284,4290.5),(4266.5,4270),'S107 4267-70'); st('vfv',105,(4226.5,4231.5),(4207.5,4212),'S105 orbit 1'); st('vfv',105,(4226.5,4231.5),(4221.5,4224.5),'S105 orbit 2'); st('vfv',104,(4195,4204),(4181,4184.5),'S104 start')
for nm in ('vfv','ymf'):
    for s in (104,105,106,107):
        t,R,bg,nc,ns,dr,PL=L(nm,s); d=np.floor(t); print(nm,s,'daily  day: A/B/C | control rms A/B/C | bg | drift px x,y')
        for k in np.unique(d):
            m=(d==k); 
            if m.sum()<8: continue
            v=np.median(R[:,:,m],2); print('  %d: %5.1f %5.1f %5.1f | %4.1f %4.1f %4.1f | %5.0f | %.3f %.3f'%(k,*v[:,0],*[1.4826*np.median(abs(q-np.median(q))) for q in v[:,1:1+nc]],np.median(bg[m]),*np.median(dr[m],0)))
z=np.load('three_vfv_106.npz'); t,dr,R=z['t'],z['drift'],z['R']
# what does a drift do to the target: slope of flux against drift in the quiet sectors, applied to S106
for sec in (105,104):
    v=np.load(f'three_vfv_{sec}.npz'); g=(v['bg']<np.percentile(v['bg'],60)+10); A=np.c_[v['drift'][g],np.ones(g.sum())]; 
    for l,j in (('A',0),('C',2)):
        c=np.linalg.lstsq(A,v['R'][j,0,g],rcond=None)[0]; p=dr@c[:2]; e=np.median(p[(t>4241.8)&(t<4243.8)])-np.median(p[(t>4236.2)&(t<4240)]); e2=np.median(p[(t>4245.5)&(t<4247.5)])-np.median(p[(t>4236.2)&(t<4240)]); print('S%d slope e/s per px %s %s -> expected false first peak in S106 %.2f e/s, at the minimum %.2f'%(sec,l,np.round(c[:2],1),e,e2))
# running check of all controls: largest 2-day bump (mean of 2 d minus means of the 2 d windows before and 4 d after)
m=lambda a,b:(t>a)&(t<b); B=np.median(R[:,:,m(4241.8,4243.8)],2)-.5*(np.median(R[:,:,m(4236.2,4240)],2)+np.median(R[:,:,m(4245.5,4247.5)],2)); 
for j,l in enumerate('ABC'): print(l,'bump over the mean of before and after: target %.2f, 20 controls max %.2f, scatter %.2f'%(B[j,0],B[j,1:21].max(),B[j,1:21].std()))
