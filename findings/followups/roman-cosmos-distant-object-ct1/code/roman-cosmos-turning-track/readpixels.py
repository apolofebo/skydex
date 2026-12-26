import numpy as np
import pandas as pd
from pathlib import Path
def load():
 return {int(k.stem[-2:]):np.loadtxt(k,delimiter=',',dtype=np.float32) for k in sorted(Path('stamps').glob('s*.csv'))}
if __name__=='__main__':
 z=np.load('stamps.npz')
 Path('stamps').mkdir(exist_ok=True)
 for i,a in zip(z['index'],z['image']):np.savetxt('stamps/s%02d.csv'%i,a,delimiter=',',fmt='%.9g')
