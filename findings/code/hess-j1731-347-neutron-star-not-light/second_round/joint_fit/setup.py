from gfit import *; import pickle,os
LD='work/final/'
def loss(sd,im,tag,nloss=1500):
    f=LD+f'loss_{tag}.pkl'
    if os.path.exists(f):
        le=pickle.load(open(f,'rb')); assert le.keys==sd.keys,(le.keys,sd.keys); return le
    rng=np.random.default_rng(5); Q=im.Q[rng.permutation(len(im.Q))[:nloss//2]]; n=nloss-len(Q); J=Q[rng.integers(len(Q),size=n)]+rng.normal(size=(n,9))*np.array([.3,.2,.6,.6,.6,.6,.015,.05,.03]); Q=np.clip(np.vstack([Q,J]),LO,HI); Q=Q[rng.permutation(len(Q))]; le=LossEmu(Q,sd.keys); print('loss emulator',tag,'largest error',le.err.round(4),flush=True); pickle.dump(le,open(f,'wb')); return le
def load(sp=None,tag='main',**k):
    im=ImgLike(); sd=Spectra(sp or xmm(),**k); return im,sd,loss(sd,im,tag)
