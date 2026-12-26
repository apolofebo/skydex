from binary import *
s=pd.read_csv('circular.csv')
o=np.array([0,1,2,3,4,5])
def proj(z,dates,rot):
 # circular solution in km, positive line of sight away from observer
 P,A,theta,C,phase=z
 phi=phase+(dates-epoch)*2*np.pi/P
 X=np.r_[np.cos(theta),np.sin(theta),0];Y=np.r_[-np.sin(theta)*C,np.cos(theta)*C,np.sqrt(1-C*C)]
 return A*((np.outer(np.cos(phi),X)+np.outer(np.sin(phi),Y))@base)@rot.T
def sunobs():
 from jplephem.spk import SPK
 eph=SPK.open("de440s.bsp")
 sun=eph[0,10].compute(2400000.5+t).T/AU;earth=(eph[0,3].compute(2400000.5+a.mjd.values)+eph[3,399].compute(2400000.5+a.mjd.values)).T/AU
 vs=v+earth-sun
 np.savetxt("sun.csv",vs,delimiter=",")
 return vs
def calc():
 vs=np.loadtxt("sun.csv",delimiter=',')
 rows=[]
 for i in o:
  w=s.iloc[i,1:6].values
  for k in range(len(t)):
   m=proj(w,t[[k]],M[k])[0]
   l=proj(w,t[[k]],frame(vs)[k])[0]
   rows.append([i,h.visit[k],w[0],w[1],s.mass_1e20kg.iloc[i],np.linalg.norm(m[:2]),m[2],np.linalg.norm(l[:2]),l[2]])
 tab=pd.DataFrame(rows,columns='solution visit period_days a_km mass_1e20_kg separation_km los_km solar_km solar_los_km'.split())
 return tab
if __name__=='__main__':
 sunobs()
 y=calc();print(y.query('visit=="ifoo02"').round(1).to_string(index=False)); y.to_csv('geometry.csv',index=False)
