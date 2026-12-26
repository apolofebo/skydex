"""noise power along detector rows (1/f noise) and the matching optimal point-source filter"""
import sys,os,numpy as np; sys.path.insert(0,os.path.expanduser('work/code')); from outer3 import *
def rowspec(e,ys,L=256):
    """mean power spectrum along x of e (Q,n,n), segments inside amplifiers, zeros left in (few)"""
    n=e.shape[2]; P=0;c=0; win=np.hanning(L); win/=np.sqrt((win**2).mean())
    for x0 in [a*512+b for a in range(4) for b in (0,128,256)]:
        s=e[:,ys,x0:x0+L]; s=s-s.mean(-1,keepdims=True); P=P+(np.abs(np.fft.rfft(s*win,axis=-1))**2).mean((0,1)); c+=1
    P/=c; return P
def optkernel(EP,P,h=6,hw=24,hp=8.0,L=256):
    """ePSF divided by the row noise spectrum; mild isotropic high-pass kept to stay insensitive to smooth light"""
    K=kernel(EP,h); K=hpk(K,hp) if hp else K; N=P/np.median(P[L//8:L//3]); 
    # smooth in log, cap the lowest frequencies
    from scipy.ndimage import uniform_filter1d
    N=np.exp(uniform_filter1d(np.log(N),5)); N[0]=N[1]; pad=np.zeros((2*h+1,L)); pad[:,:2*h+1]=K; k=np.fft.irfft(np.fft.rfft(pad,axis=1)*np.exp(2j*np.pi*np.fft.rfftfreq(L)*h)/N,L,axis=1); k=np.roll(k,hw,1)[:,:2*hw+1]; return k.astype('f4'),N
if __name__=='__main__':
    from scipy.signal import fftconvolve
    for j in [int(a) for a in sys.argv[1:]]:
        r=np.load(H+'oc/swf_%02d.npy'%j,mmap_mode='r')[:9].astype('f4'); S=np.load(H+'o3/sw_%02d_S.npy'%j); n=2048; s=1/np.sqrt(np.where(np.isfinite(S),1/(3*np.clip(S,8,None)/GG+2*RN1),0)+1e-12); r[np.abs(r)>5.5*s[None]]=0
        e=np.empty_like(r); wt=np.empty((3,n,n),'f4'); cinv3(r,0,S.astype('f8'),GG,RN1,e,wt); EP=np.load(O+'epsf_sw2_v%d.npy'%visit(j)); P0=kernel(EP,10); Pn=rowspec(e,slice(60,600)); 
        print(j,'power (norm.) at k:',np.round((Pn/np.median(Pn[32:85]))[[1,2,3,4,6,8,12,16,24,32,48,64,96,112,120,126,128]],2))
        def sn(K,name):
            F=np.array([fftconvolve(e[q],K[::-1,::-1],'same') for q in range(3)]); reg=F[:,100:560,100:1900]; m=1.4826*np.median(np.abs(reg)); A=max(K.shape[0],P0.shape[0]); B=max(K.shape[1],P0.shape[1]); Pp=np.zeros((A,B)); Kp=np.zeros((A,B)); c=lambda k,N:slice((N-k)//2,(N-k)//2+k); Pp[c(P0.shape[0],A),c(P0.shape[1],B)]=P0; Kp[c(K.shape[0],A),c(K.shape[1],B)]=K; R=(Kp*Pp).sum(); print('   %-34s %.4f'%(name,R/m)); return R/m
        a=sn(hpk(kernel(EP,6),6.0),'current filter'); sn(kernel(EP,6),'plain ePSF')
        for hp in (0,12,8,6):
            for hw in (12,24): K,N=optkernel(EP,Pn,hp=hp,hw=hw); b=sn(K,'row-whitened, high-pass %s, +-%d px'%(hp,hw)); 
        print('   gain over current %.3f'%(b/a))
