"""maps at the exact radii of the predicted moonlets for the clean data and the three fake batches, plus the whole-zone map of batch 0"""
from kD import *
AF=np.array([44770.,44790,44813,44825,44836,44847,44865,44885,45690,45710,45734,45738,45746,45765,45785])
def fmap(e,r,T):
    cu=np.zeros((90,351,351),'f4'); cu[:,e.z]=r*e.w[None]; W=np.zeros((1,351,351),'f4'); W[0][e.z]=e.w; x,y,tg,co=geotab(e.j,ag=AF); x=x.astype('f4'); y=y.astype('f4'); P=np.zeros((90,)+x.shape,'f4'); polar(cu,T,x,y,co,P); P1=np.zeros((1,)+x.shape,'f4'); polar(W,T**2,x,y,co.mean(0)[None],P1); P1=np.repeat(P1,90,0); n0=np.degrees(meanmotion(AF))*86400; N=np.zeros((len(AF),NL)); D=np.zeros_like(N); osum(P,tg,n0,LG,N); osum(P1,tg,n0,LG,D); return N.astype('f4'),D.astype('f4')
if __name__=='__main__':
    for j in [int(a) for a in sys.argv[1:]]:
        t=time.time(); e=Exp(j); sp,spn=specials(e); B=e.BW/np.maximum(e.w,1e-12)[:,None]; T=stamptab(e.EP); o={}
        o['Nbase'],o['D']=fmap(e,np.load(KD+'res_%02d.npz'%j)['r'].astype('f4'),T)
        for tag in ('b0','b1','b2'):
            Z=np.load(KD+'z_%s_%02d.npz'%(tag,j))['Z'].astype('f4'); c=np.load(KD+'em_%s_%02d.npz'%(tag,j)); Z[:,c['Pb']]+=c['dZ']; u=np.load(KD+'uf_%s_v%d.npz'%(tag,e.v))['u']; r=Z-model(e,u,Z@e.QW,sp,spn,B); r-=r.mean(0); o['N'+tag],_=fmap(e,r,T)
            if tag=='b0': m=domap(e,r,T,('f',)); np.savez(KD+'m_b0_%02d.npz'%j,**m)
        np.savez(KD+'fine_%02d.npz'%j,**o); print(j,'%.0f s'%(time.time()-t),flush=True)
