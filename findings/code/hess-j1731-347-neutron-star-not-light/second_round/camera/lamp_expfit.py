import sys; sys.path.insert(0,'work/break_wing/code'); import fit2; from fit2 import *
def kern(v,tau): # shift each event down by exponential loss mean tau eV (5 eV bins)
    n=int(8*tau/5)+1; k=np.exp(-np.arange(n)*5./tau); k/=k.sum(); return np.convolve(v[::-1],k)[:len(v)][::-1]
def modx(p,S,kind,tau=75.):
    c=S['c']; v=S['a']+p[5]*S['b']
    if kind!='plain': v=v*(1-p[7])+p[7]*kern(v,p[8])
    v=shift(gaussian_filter1d(v,max(p[2],.3)/5),c,p[1]/1e3)
    return p[0]*v+p[3]*np.exp(p[4]*(c-1.5))+p[6]*S['si']
fit2.mod=modx
if __name__=='__main__':
    P='work/camera_test/'
    for a in sys.argv[1:]:
        t,*r=a.split(':'); S=setup(t)
        if r:
            R=load_rmf(r[0].replace('P/',P)); q=line(R,EK); s=q.sum(); S.update(a=q/s,b=line(R,1.5575)/s,si=line(R,1.7398)/s)
        for lo,hi in ((1.05,1.95),(1.2,1.7)):
            A=fit(S,'plain',lo,hi); B=fit(S,'wing',lo,hi,offfix=75.); c=S['c']; d=S['d']; x=B['x']; z=(c>1.25)&(c<1.42)
            print('%-34s %.2f-%.2f plain C=%.0f sig=%.0f | exp75 C=%.0f/%d f=%.3f sig=%.0f sh=%.1f kb=%.3f N=%d (1/sqrtN %.3f)'%(a[-34:],lo,hi,A['C'],A['x'][2],B['C'],B['n'],x[7],x[2],x[1],x[5],x[0],x[0]**-.5),flush=True)
