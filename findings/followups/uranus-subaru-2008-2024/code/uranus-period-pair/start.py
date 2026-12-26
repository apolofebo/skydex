from moon import *
import json
t=54710.5
z=json.load(open('u1/orbit.json'))
starts={r.tracklet:state(r) for r in cat.itertuples()}
starts['S2023U1']=(z['epoch_mjd_tdb'],np.array(z['state_icrf_au_auday']))
def convert(x):
 r=x[:,:3];v=x[:,3:];h=unit(np.cross(r,v))
 a=1/(2/norm(r)-norm(v)**2/gmu)
 e=norm(np.cross(v,np.cross(r,v))/gmu-unit(r))
 i=np.degrees(np.arccos(h@unit(np.cross(u(t),u(t,1)))))
 return np.c_[a*au/1e6,e,i,np.sqrt(a**3/gmu)*2*np.pi,h]
