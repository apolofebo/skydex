"""wave amplitudes in the other-date data sets alone (normal matrices from wI/projg.py)"""
import sys; sys.path.insert(0,'work/wI'); from comb import *
from scipy.linalg import cho_solve
def go(tag,sets,scale=1.):
    ns=6*len(sets); M=np.zeros((2*n+ns,2*n+ns)); h=np.zeros(2*n+ns); c2=dof=0
    for q,(st,parts,kap) in enumerate(sets): A=loadsum(st,parts.split('+')); o=2*n+6*q; addN(M,A,kap,o); addh(h,A,kap,o); c2+=float(A['c2']); dof+=float(A['dof'])
    D0=np.diag(M).copy(); L=fac(M,scale,ns); u=cho_solve((L,True),h); s2=(c2-u@h)/dof; Li=solve_triangular(L,np.eye(len(h)),lower=True,overwrite_b=True,check_finite=False); var=np.einsum('ij,ij->j',Li,Li)
    a,b=u[:n],u[n:2*n]; e=np.sqrt((var[:n]+var[n:2*n])/2*max(s2,1)); np.savez('work/x/amp_%s.npz'%tag,r=[l[0] for l in Lm],m=[l[1] for l in Lm],w=[l[2] for l in Lm],a=a,b=b,e=e,sg=SG,s2=s2); print(tag,'chi2/dof %.3f -> %.3f'%(c2/dof,s2),'waves over 5 sigma',(np.hypot(a,b)/e>5).sum(),flush=True)
T=sys.argv[1]
if T=='f140': go('f140',[('f140','a+b',.155)])
if T=='f162': go('f162',[('f162','a+b',.17)])
if T=='f150': go('f150',[('f150','a',.355),('f115','a',.25)])
