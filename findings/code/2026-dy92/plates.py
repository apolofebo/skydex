"""Draw measured points and pair diagnostics. All distances are from the fitted directions."""
from assess import *
from PIL import Image, ImageDraw, ImageFont
from math import log10
from functools import lru_cache
D=Path('../../assets/2026-dy92')
S=2
navy='#071423';cream='#F0F8FA';silver='#A6BDD3';sky='#60F2DE';gold='#FFBB72';grid='#203348'
def blank():
 global im,d
 im=Image.new('RGB',(720*S,720*S),navy);d=ImageDraw.Draw(im,'RGBA')
@lru_cache(None)
def f(size,b):
 return ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size*S)
def text(x,y,msg,size=20,color=cream,b=0,anchor='lm'):
 d.text((x*S,y*S),msg,font=f(size,b),fill=color,anchor=anchor)
def line(x,y,u,v,c=grid,w=1):
 d.line((x*S,y*S,u*S,v*S),fill=c,width=w*S)
def dot(x,y,r,c,ring=0):
 d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=None if ring else c,outline=c,width=max(1,S*ring))
def tile():
 return im.resize((720,720),Image.Resampling.LANCZOS)
def data(k,z):
 m=q.label==k
 t=q[m]
 x=-(t.ra-t.ra.iloc[0])*3600*np.cos(np.radians(t.dec.iloc[0]))
 y=(t.dec-t.dec.iloc[0])*3600
 v=o.res(fit([z]))[m]
 return np.c_[x,y,x-v[:,0],y+v[:,1]],rms(v)
tracks=[data(A,B),data(B,A)]
def frame(step):
 blank()
 text(34,37,'SUBARU   /   T09                                     2026 DY92',19,sky,1)
 text(32,87,'Could these be the same object?',34,cream,1)
 for i,(a,err) in enumerate(tracks):
  top=125+i*251
  line(33,top,686,top)
  text(33,top+30,['09 MAR 2016','05 FEB 2019'][i],20,cream,1)
  text(226,top+30,[A,B][i],19,silver)
  text(686,top+30,['4 h 15 min   ·   r band','58 min   ·   i band'][i],19,silver,0,'rm')
  x0=128 if i==0 else 75
  y0=top+209; sc=21 if i==0 else 100
  for t in range(4):
   y=top+64+t*54
   line(34,y,438,y,grid)
  for x in range(42,440,54):line(x,top+62,x,top+226,grid)
  text(477,top+95,'Prediction miss',19,silver)
  text(474,top+140,f'{err:.2f}″',42,gold,1)
  n=[5,1][i]*sc
  line(478,top+200,478+n,top+200,silver,3)
  text(492+n,top+200,['5″','1″'][i],20,silver)
  for j,(x,y,u,v) in enumerate(a):
   X,Y=x0+x*sc,y0-y*sc
   U,V=x0+u*sc,y0-v*sc
   line(X,Y,U,V,'#8C8F86',2)
   dot(U,V,6,gold,2)
   dot(X,Y,5,sky)
   if step==j+i*5:
    dot(X,Y,15,sky,2);dot(X,Y,9,'#FCFFFF')
    dot(U,V,11,gold,2)
 line(33,628,686,628)
 dot(42,657,6,sky);text(60,657,'Measured position',19,sky,1)
 dot(313,657,7,gold,2);text(333,657,'From the other night + 2026',18,gold,1)
 text(33,694,'North up, west right. Each highlight marks one observation.',18,silver)
 return tile()
frames=[frame(j) for j in range(8)]
frames[0].save(D/'motion.webp',save_all=True,append_images=frames[1:],duration=[710,600,730,600,860,710,710,1200],loop=0,quality=87,method=6)
blank()
text(34,40,'SUBARU   /   145 × 22 TRACKS',19,sky,1)
text(31,90,'One pair leads in both directions',33,cream,1)
x0=103;y0=580
def X(v):return x0+130*log10(v)
def Y(v):return y0-109*log10(v)
for i in [1,10,100,1000,10000]:
 x,y=X(i),Y(i)
 line(x,Y(10000),x,y0+4);line(x0,y,X(10000),y)
 text(x,y0+23,f'{i:,}',17,silver,0,'mm')
 text(x0-10,y,f'{i:,}',17,silver,0,'rm')
text(97,127,'↑  Error predicting 2016  (arcsec)',19,silver)
text(373,647,'Error predicting 2019  (arcsec)  →',19,silver,0,'mm')
p=pd.read_csv('crossnight.csv').sort_values('predict2019')
for j,r in enumerate(p.itertuples()):
 x,y=X(r.predict2019),Y(r.predict2016)
 if j==0:
  dot(x,y,15,sky,2);dot(x,y,6,sky)
  line(x+10,y-12,162,480,sky,2)
  text(171,470,'2026 DY92?',24,sky,1)
  text(171,501,'0.99″ and 1.91″',20,cream,1)
 elif j==1:
  dot(x,y,11,gold,2);dot(x,y,4,gold)
  text(114,366,'Next pair',19,gold,1)
  text(114,393,'14.95″ and 25.69″',18,gold)
 else:dot(x,y,2.1,(120,167,224,138))
text(360,690,'3,190 pairings in two selected fields   ·   Both axes logarithmic',18,silver,0,'mm')
tile().save(D/'pairs.webp',quality=93,method=6)
