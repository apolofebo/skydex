"""Hold each exposure fixed while swapping centers on adjacent observing nights."""
from skytest import *
from scipy.ndimage import gaussian_filter,map_coordinates
import warnings
warnings.filterwarnings("ignore")
def stamp(r):
 z=np.load('warps/'+r.shortname+'.npz');im=z['stamp'].astype(float);m=json.loads(str(z['row']))
 w=WCS(fits.Header.fromstring(str(z['hdr'])));w.wcs.crpix-=[m['i0'],m['j0']]
 return gaussian_filter(im,2,truncate=3.5),w
def compare(r,other):
 im,w=stamp(r)
 for ra,de in [(r.ra_both,r.dec_both),(other.ra_both,other.dec_both)]:
  x,y=w.all_world2pix(ra+east/3600/np.cos(np.radians(de)),de+north/3600,0)
  vals=map_coordinates(im,[y,x],order=1,cval=np.nan)
  yield std(vals)[0] if np.isfinite(vals[1:]).sum()>=100 else np.nan
def table():
 rows=[]
 for r in d.itertuples():
  for u in d.itertuples():
   if .5<abs(r.mid-u.mid)<1.5:
    f,t=compare(r,u)
    rows.append([r.date,r.mid,r['filter'] if isinstance(r,dict) else r.filter,u.mid,3600*np.hypot((r.ra_both-u.ra_both)*np.cos(np.radians(u.dec_both)),r.dec_both-u.dec_both),f,t])
 a=pd.DataFrame(rows,columns='date mid filter other_mjd arcseconds here other'.split());print(a.round(3).to_string(index=False));a.to_csv('swaps.csv',index=False)
def epoch():
 masks=(np.load('veto.npz') if Path('veto.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['basic', 'wide']})['basic']
 rows=[]
 for label,sel in [('7-8 February 2010',dates<'2010-03'),('2010',dates<'2011'),('2010-2012',dates<'2013'),('2013-2014',dates>='2013'),('2010-2014',dates!='')]:
  f=spat.clip(-4,4).where(masks<=3)[sel].groupby(level=0).mean()
  b=f.mean().where(f.count()>=.9*f.center.count())
  m=im.clip(-4,4)[sel&(masks[:,0]<=3)].groupby(level=0).mean()
  p=m.mean().where(m.count()>=.90*len(m)).to_numpy().reshape(41,41)
  j,i=np.unravel_index(np.nanargmax(p),p.shape)
  rows.append([label,int(sum(sel&(masks[:,0]<=3))),len(m),b.center,b.iloc[1:].count(),sum(b.iloc[1:]>=b.center),b.iloc[1:].max(),(20-i)*.25,(20-j)*.25])
 a=pd.DataFrame(rows,columns='sample frames nights mean controls as_high max_control east north'.split());print(a.round(3).to_string(index=False));a.to_csv('epochs.csv',index=False)
 print('years to end of Rubin arc',(pd.read_csv('positions.csv').mjd.max()-d.mid.min())/365.25)
if __name__=='__main__':table();epoch()
