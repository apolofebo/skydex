from orbit import *
data=pd.read_csv('positions.csv')
start=seeds()['2026EK137']
s,res,j=fit(data[data.mjd>58000],start,sig=.10,prior=False)
full,resall,jall=fit(data,start,sig=.10,prior=False)
print('Fit RMS',np.mean(norm(res)**2)**.5,np.mean(norm(resall)**2)**.5,flush=True)
print(s,full,flush=True)
assert norm(res).max()<.4
