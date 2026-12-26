import numpy as np
a=np.load('cube.npy')[:,27:50,27:50]
np.savetxt('stamps.csv',a.reshape(len(a),-1),delimiter=',',fmt='%.6g')
