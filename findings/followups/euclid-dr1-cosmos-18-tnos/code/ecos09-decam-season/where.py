from hscmodel import *
import orbit as O
from astropy.time import Time
def find():
 O.setup()
 f=pd.read_csv('hscentries.csv')
 a=pd.read_csv('shots.csv')
 f['visit']=f.FRAMEID.str.slice(4,10).astype(int);a['visit']=a.frame.str.slice(4,10).astype(int)
 w=f[['visit','FILTER','LIM_MAG','PSF_SIGMA','sep','major','minor','PA']].merge(a,on='visit')
 t1=Time((w.date+'T'+w['UT-STR']).to_numpy(dtype=str),format='isot').mjd
 t2=Time((w.date+'T'+w['UT-END']).to_numpy(dtype=str),format='isot').mjd
 assert np.all((t2-t1)*86400<2000)
 t=(t1+t2)*.5
 q=O.pred(t,'T09')
 p=estimate()
 for i,k in enumerate(['nominal','alternate']):
  d=tangent(q[i,:,0],q[i,:,1],w.CRVAL1.values,w.CRVAL2.values)
  j,r,pos=allframes(p,d)
  idx=det.frame.values[j];obs=w.visit+(pd.Series(idx).str.slice(4,10).astype(int)-161076)
  raw=['HSCA%06d%s'%(number,base[-2:])for number,base in zip(obs,idx)]
  for tag,v in zip(['ra','dec','ccd','margin','modelx','modely','frame'],[q[i,:,0],q[i,:,1],j,r,pos[:,0],pos[:,1],raw]):w[k+'_'+tag]=v
 w['mid']=t
 w['difference']=np.hypot(*((q[1]-q[0])*[3596,3600]).T)
 w['mpc']='';w['delta_seconds']=np.nan
 for row in O.arc.d.query("site=='T09'").itertuples():
  i=int(np.argmin(abs(t-row.utc)));assert abs(t[i]-row.utc)*86400<2.
  w.loc[i,'mpc']=str(row.id);w.loc[i,'delta_seconds']=(t[i]-row.utc)*86400
 w.to_csv('subaru.csv',index=False)
 print(w[w.mpc!=''][['date','EXPTIME','FILTER','mpc','delta_seconds','nominal_frame','nominal_margin','alternate_margin']].round(3).to_string(index=False))
 u=w[(w.date>'2016-05-01')&(w.date<'2024-01-01')&(w.alternate_margin>150)&(w.nominal_margin>150)]
 print(len(u),len(u.date.unique()))
 print(u[['date','FILTER','EXPTIME','PSF_SIGMA','LIM_MAG','difference','nominal_frame','alternate_frame','alternate_margin']].round(2).head(16).to_string(index=False))
if __name__=='__main__':find()
