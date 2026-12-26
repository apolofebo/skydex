"""Make two registered 94.5-arcsec fields with the same tangential projection."""
import os
from pixels import *
os.chdir(Path(__file__).resolve().parent)
d=pd.read_csv('complete.csv')
f=d[d.date.str.startswith('2018-02-1')]
ra,dec=f.pred_ra.mean(),f.pred_dec.mean();cs=np.cos(np.deg2rad(dec))
Y,X=np.mgrid[-112:113,-112:113]
for r in f.itertuples():
 with fits.open(Path('chips',r.file+'.fits')) as h:
  w=WCS(h[1].header);im=h[1].data
  xx,yy=w.all_world2pix(ra-X*.42/3600/cs,dec-Y*.42/3600,0)
  img=map_coordinates(im,[yy+r.dy,xx+r.dx],order=1)
  np.savetxt('field'+r.date[-2:]+'.csv',img-np.median(img),delimiter=',',fmt='%.2f')
