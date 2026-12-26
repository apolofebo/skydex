"""common functions for the long-wave (F322W2, NRCBLONG) ring check: cut cubes, moon tracks from the short-wave orbits"""
import sys,os,time,pickle,numpy as np
sys.path.insert(0,os.path.expanduser('work/code')); from step2 import *; from epsf import *
from scipy.ndimage import map_coordinates,gaussian_filter
from scipy.optimize import least_squares
W=os.path.expanduser('work/wB/'); C0X,C0Y,NN=1420,1425,260; SC=0.0307/0.0629; GL,RL=1.82,9.0
SMO=['Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca','Mab','Cupid','Ophelia','Perdita','Cordelia','U28']; BRM=['Puck','Portia','Juliet','Belinda','Cressida','Desdemona','Rosalind','Bianca']
F0=fits('sw')
def loadlw(j):
    d=np.load(H+'diff/lw_%02d.npy'%j,mmap_mode='r')[:,:,C0Y:C0Y+NN,C0X:C0X+NN]; d=np.array(d,dtype='f4'); sg=np.array(np.load(H+'diff/lw_%02d_sg.npy'%j,mmap_mode='r')[:,C0Y:C0Y+NN,C0X:C0X+NN])
    for k in range(9): d[:,k][sg<k+2]=np.nan
    return d
def base(j):
    """observing geometry, group times, SW drift scaled to LW pixels"""
    m=meta('lw',j); o=Obs(m); T=dtimes(m,1555.); co=np.load(H+'res/sw_%02d_s.npz'%j)['co'][:,:2].reshape(-1,9,2)*SC; return m,o,T,co
def orbvec(j,name,o,T): q=F0[visit(j)]; return orbit(q['orb'][name],(o.emit(T.ravel())-q['epoch'])*86400)
def pa0(m): return m['ROLL_REF']+0.02319705
