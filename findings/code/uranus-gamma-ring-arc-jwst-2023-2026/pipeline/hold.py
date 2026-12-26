import sys; from law2 import *
kk,mm,PH,W,sn,A=data(1,60,25.); jj=mm+kk; rng=np.random.default_rng(2)
def test(par,fit,lo,hi,mod='law'):
    dw=pred(kk,jj,par[0],3.38,par[1]) if mod=='law' else (0*jj if mod=='frozen' else -S1*jj*par[1] if mod=='radius' else kk*S1*jj*par[1]); R=PH+np.radians(dw[:,None]*tt); f=np.array(fit); z0=(W[:,f]*np.exp(1j*R[:,f])).sum(1); res=np.angle(np.exp(1j*(R-np.angle(z0)[:,None]))); s=(mm>=lo)&(mm<=hi); o=[]
    for q in range(6):
        if q in fit and len(fit)==1: continue
        w=W[s,q]*np.minimum(1,abs(z0[s])/8); w=np.where(sn[s,q]>1.5,w,0); mc=(w*np.cos(res[s,q])).sum()/w.sum(); sd=np.sqrt((w**2).sum()/2)/w.sum(); good=(sn[s,q]>4); o.append('%s %.2f (%.1f sig; S/N>4: %d waves, %d within 45)'%(ep[q],mc,mc/sd,good.sum(),(abs(res[s,q][good])<np.radians(45)).sum()))
    return ' | '.join(o),res
for lo,hi in ((1,20),(21,50),(51,60)):
    print('m',lo,hi)
    for nm,par,mod in (('law 80',(80,-.05),'law'),('law 45',(45,-.05),'law'),('frozen',(0,0),'frozen'),('radius +.45',(0,.45),'radius'),('offset .55',(0,.55),'off')):
        print('  %-12s fit to 2025-26, test 2023/24 (f23,f24):'%nm,' | '.join(test(par,[2,3,4,5],lo,hi,mod)[0].split(' | ')[:2]))
    print('  law 80 from visit 1 alone:',test((80,-.05),[2],lo,hi)[0]); print('  law 80 from all but F140M, test F140M:',test((80,-.05),[0,1,2,3,4],lo,hi)[0].split(' | ')[5])
