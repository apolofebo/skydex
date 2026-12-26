import numpy as np,pandas as pd
SN=260;PRE=70
DT=np.dtype([('h','<f8',12),('s','<f4',(6,SN))])
def load(f):
    n=__import__('os').path.getsize(f)//DT.itemsize
    e=np.memmap(f,dtype=DT,mode='r',shape=(n,));d=pd.DataFrame(np.array(e['h']),columns=['tic','sector','cad','t','sign','snr','w','ed','sd','rv','crowd','med']);return d,e
