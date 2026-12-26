from rgslib import *
import lib, json      # second_analysis/lib.py: dust kernel only
def halo(hw,b1,b2,ratio,lay='three',f=1.0):
    k=lib.dustK(lay,-1,strip=hw,bkg=(b1,b2,ratio)); return lambda e: np.exp(-f*np.interp(e,lib.EM,k))
def halo20(lay='three'):
    k=lib.dustK(lay,20.); return lambda e: np.exp(-np.interp(e,lib.EM,k))
H=halo(43.5,80,144,40/55.4)
if __name__=='__main__':
    for e in (.9,1,1.1,1.4,1.6,1.9): print(e,'inside 20" circle %.3f   in slit minus bkg strips %.3f'%(halo20()(e),H(e)))
