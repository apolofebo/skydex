import numpy as np
NS=64; PRE=24
EV=np.dtype([('kic','<i4'),('quarter','<i2'),('channel','<i2'),('sign','<i2'),('npts','<i2'),('cad0','<i4'),('cadpk','<i4'),('pair','<i4'),('t0','<f8'),('sigma','<f4'),('med','<f4'),('peak','<f4'),('ed','<f4'),('dur','<f4'),('seglen','<i4'),('res','<f4',(NS,)),('raw','<f4',(NS,)),('sap','<f4',(NS,)),('bkg','<f4',(NS,)),('c1','<f4',(NS,)),('c2','<f4',(NS,)),('q','<i4',(NS,))])
QT=np.dtype([('kic','<i4'),('quarter','<i2'),('channel','<i2'),('nsearch','<i4'),('sigma','<f4'),('med','<f4'),('rvar','<f4'),('crowd','<f4'),('flfrc','<f4'),('cdpp3','<f4'),('cdpp6','<f4'),('np','<i2'),('nm','<i2'),('skew','<f4')])
def ev(f): return np.fromfile(f,dtype=EV)
def qt(f): return np.fromfile(f,dtype=QT)
