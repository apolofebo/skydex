from pathlib import Path
import numpy as np,pandas as pd
from PIL import Image, ImageFont, ImageDraw
from scipy.ndimage import map_coordinates,gaussian_filter
from readpixels import load
from orbit import *
dark='#06111c';white='#f3f7f9';silver='#aac1d4';teal='#66f8dd';orange='#ffb373';line='#284156'
S=2
out=Path(__file__).resolve().parent.parent.parent/'assets'/'roman-cosmos-turning-track' if Path.cwd().name.startswith('roman-cosmos') else Path('fig')
out.mkdir(exist_ok=True,parents=True)
def begin():
 global im,drawer
 im=Image.new('RGB',(512*S,512*S),dark);drawer=ImageDraw.Draw(im)
def txt(x,y,v,size,c=white,b=False,a='lm'):
 font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size*S)
 drawer.text((x*S,y*S),v,fill=c,font=font,anchor=a)
def ln(x,y,u,v,c=line,w=1):
 drawer.line([(x*S,y*S),(u*S,v*S)],fill=c,width=round(w*S))
def dot(x,y,r,c):
 drawer.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),c)
def finish():return im.resize((512,512),Image.Resampling.LANCZOS)
def stamps():
 z=load();af=pd.read_csv('affine.csv')
 frames=[]
 for j in range(4):
  begin();txt(19,24,'ROMAN    /    WFI    •    COSMOS',13,teal,True)
  txt(490,24,'2026',13,white,True,'rm')
  txt(18,59,'A faint point turns west',26,white,True)
  for k,(row,offset,cc) in enumerate([(j,16,teal),(4+j,262,orange)]):
   part=d[d.visit==2+k]
   r=d.iloc[row]
   txt(offset,103,['12 NOV','08 DEC'][k],16,cc,True)
   stamp=z[row]
   t=Time(r.mjd,format='mjd',scale='utc').isot
   txt(offset+234,103,t[11:19]+' UTC',13,silver,False,'rm')
   mat=af.iloc[row,1:].to_numpy(float).reshape(2,2)
   side=234;pix=side*S;scale=2.16
   yg,xg=np.indices((pix,pix));grid=np.array([(pix/2-xg-.5)*scale/pix,(pix/2-yg-.5)*scale/pix])
   xc=part.px.mean();yc=part.py.mean()
   shifted=grid+np.array([xc-r.px,yc-r.py])[:,None,None]
   uv=np.einsum('ij,jkl->ikl',np.linalg.inv(mat),shifted)
   u=uv[0]+40+r.x_psf-round(r.x_psf);v=uv[1]+40+r.y_psf-round(r.y_psf)
   med=np.nanmedian(stamp);mad=np.nanmedian(abs(stamp-med))*1.4826
   data=map_coordinates(gaussian_filter(stamp,.50),[v,u],order=3)
   norm=np.clip((data-med)/mad, -1.5,10)
   norm=(np.arcsinh(norm/2)+.69)/2.8
   bg=np.array([6,16,26]);top=np.array([248,248,240])
   pl=np.uint8(np.clip(bg+(top-bg)*norm[:,:,None],0,255))
   im.paste(Image.fromarray(pl),(offset*S,120*S))
   x=offset+side/2-(r.px-xc)*side/scale;y=120+side/2-(r.py-yc)*side/scale
   for a,b in [(32,76),(122,166),(212,256),(302,346)]:
    drawer.arc(((x-26)*S,(y-26)*S,(x+26)*S,(y+26)*S),a,b,cc,width=2*S)
   ln(offset+10,337,offset+10+.5*side/scale,337,white,2)
   txt(offset+10,324,'0.5″',12,white,True)
   txt(offset+221,338,r.band.upper(),13,white,True,'rm')
   txt(offset+117,383,['↘   Southeast','↙   Southwest'][k].replace('↘','↙') if k==0 else '↘   Southwest',17,cc,True,'mm')
   txt(offset+117,407,['20 minutes','5 minutes'][k],14,silver,False,'mm')
  ln(16,431,496,431)
  txt(18,454,'Each view holds its own patch of sky fixed.',15,white)
  txt(18,481,'N ↑    E ←      •      Calibrated exposures, interpolated',14,silver)
  frames.append(finish())
 for q in [86,75,60,48]:
  f=out/'blink.webp';frames[0].save(f,save_all=True,append_images=frames[1:],loop=0,duration=[740,590,590,950],method=6,quality=q)
  if f.stat().st_size<147000:break
 print(f.stat().st_size)
if __name__=='__main__':stamps()
def motion():
 begin()
 txt(19,24,'ROMAN    /    WFI    •    CT1',13,teal,True)
 txt(18,59,'The eastward motion flips',26,white,True)
 txt(18,92,'Both tracks start at zero. East is to the left.',15,silver)
 ox,oy,scale=284,142,441
 for i in range(-4,3):
  ln(ox+i*.1*scale,122,ox+i*.1*scale,365)
 for i in range(6):
  ln(70,oy+i*.1*scale,442,oy+i*.1*scale)
 txt(76,128,'E ←',13,silver,True);txt(438,128,'→ W',13,silver,True,'rm')
 txt(55,oy,'0″',13,silver,False,'rm');txt(55,oy+.5*scale,'0.5″',13,silver,False,'rm')
 txt(55,oy+.25*scale,'S ↓',13,silver,True,'rm')
 z,r=fit(d,0)
 for visit,c in [(2,teal),(3,orange)]:
  m=d[d.visit==visit]
  x=ox-(m.px.values-m.px.iloc[0])*scale;y=oy-(m.py.values-m.py.iloc[0])*scale
  rr=r[m.index]
  ln(x[0]-scale*rr[0,0],y[0]-scale*rr[0,1],x[-1]-scale*rr[-1,0],y[-1]-scale*rr[-1,1],c,2)
  for a,b,f in zip(x,y,m.band):
   if f=='f062':dot(a,b,5,c);dot(a,b,2.9,dark)
   else:dot(a,b,5,c)
 dot(ox,oy,7,white);dot(ox,oy,4,dark)
 txt(ox+14,oy-13,'Start',12,silver)
 txt(159,345,'12 Nov',15,teal,True);txt(355,242,'08 Dec',15,orange,True)
 dot(28,394,5,white);dot(28,394,3,dark);txt(41,394,'F062',14)
 dot(109,394,5,white);txt(122,394,'F158',14);ln(198,394,224,394,silver,2);txt(235,394,'One fitted orbit',14)
 ln(16,419,496,419)
 txt(22,447,'November',17,teal,True);txt(22,479,'December',17,orange,True)
 txt(490,447,'1.08″/h east,  1.33″/h south',17,white,False,'rm')
 txt(490,479,'0.70″/h west,  0.75″/h south',17,white,False,'rm')
 finish().save(out/'motion.webp',quality=92)
if __name__=='__main__':motion()
