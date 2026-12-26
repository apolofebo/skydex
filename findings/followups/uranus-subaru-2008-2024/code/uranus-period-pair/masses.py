from ensemble import *
def paired(write=True,fine=False):
 rows=[]
 for step in ([0.5,-0.5] if fine else [1,-1]):
  for mass in ([1e17] if fine else [0,1e15,1e16,1e17]):
   init=np.vstack([block(k)[0] for k in ['core','U1']])
   s=sim(init,dt=step,duration=20000*365.25,cad=100,mass=mass)
   a,e,i,l,p=elements(s)
   dif=l[:,0]-l[:,1]
   near=norm(s[:,0,:3]-s[:,1,:3]).min()*149597870.7
   first=np.flatnonzero(abs(dif-dif[0])>=360)
   rows.append([step,mass,dif[-1]-dif[0],first[0]*100/365.25 if len(first) else np.nan,near])
   print(rows[-1],flush=True)
 y=pd.DataFrame(rows,columns=['step_day','hypothetical_kg_each','net_deg','first_lap_yr','min_sampled_km'])
 if write:y.to_csv('heavy.csv' if fine else 'mass.csv',index=False,float_format='%.12g')
 return y
if __name__=='__main__':paired();paired(fine=True)
