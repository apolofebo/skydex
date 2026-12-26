"""fine radial cut (10 km) through the two best pairs outside the known spot"""
from kD import *; import kE
AFX=np.r_[np.arange(47060.,47261.,10.),np.arange(47760.,48041.,10.)]; kE.AF=AFX
for j in [int(a) for a in sys.argv[1:]]:
    e=Exp(j); T=stamptab(e.EP); N,D=kE.fmap(e,np.load(KD+'res_%02d.npz'%j)['r'].astype('f4'),T); np.savez(KD+'cut_%02d.npz'%j,N=N,D=D,AF=AFX)
