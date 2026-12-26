"""Render osculating orbits and measured observing dates. No image data or generated sources."""
from pathlib import Path
import os,math
import numpy as np,pandas as pd
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
os.chdir(Path(__file__).resolve().parent)
dst=Path('../../assets/four-older-tno-tracks')
if not dst.is_dir():dst=Path('art')
dst.mkdir(exist_ok=True)
orb=pd.read_csv('catalog.csv')
q=pd.read_csv('observations.csv')
fig=pd.read_csv('fit.csv').query("errors=='base'").set_index('name')
S=2
navy='#071423';cream='#F0F8FA';silver='#A6BDD3';sky='#60F2DE';gold='#FFBB72';grid='#203348'
colors=['#8DBDFF','#F59BC8',sky,gold]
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
def rgb(c,opacity):
 return tuple(int(c[i:i+2],16) for i in (1,3,5))+(opacity,)
def path(obj,years):
 # Ecliptic view rotated for framing. Sky distances in au.
 w,O,i=np.radians([obj.peri,obj.node-76,obj.i])
 c,s=np.cos,np.sin
 P=np.array([c(w)*c(O)-s(w)*s(O)*c(i),c(w)*s(O)+s(w)*c(O)*c(i)])
 Q=np.array([-s(w)*c(O)-c(w)*s(O)*c(i),-s(w)*s(O)+c(w)*c(O)*c(i)])
 M=np.deg2rad(obj.M0+obj.n*years*365.25)
 E=M.copy()
 for _ in range(12):E-=(E-obj.e*s(E)-M)/(1-obj.e*c(E))
 return obj.a*((c(E)-obj.e)[:,None]*P+np.sqrt(1-obj.e**2)*s(E)[:,None]*Q)
curves=[path(obj,np.linspace(0,360/obj.n/365.25,801)) for obj in orb.itertuples()]
lo=np.vstack(curves).min(0);hi=np.vstack(curves).max(0)
scale=min((np.array([629,434])/(hi-lo)))
def trans(x):return (x-(hi+lo)/2)*[scale,-scale]+[360,365]
def stroke(x,c,w=1):
 d.line([tuple(t*S) for t in trans(x)],fill=c,width=w*S,joint='curve')
def setup():
 blank()
 text(32,36,'ORBIT MODELS   /   ECLIPTIC VIEW',17,silver,1)
 text(32,87,'Four paths beyond Neptune',38,cream,1)
 cx,cy=trans(np.zeros(2))
 for k in [15,30,45,60,75]:
  for a in np.arange(0,360,4):
   t=np.deg2rad(np.linspace(a,a+2.5,6));p=k*np.c_[np.cos(t),np.sin(t)]
   if (trans(p)[:,1]<128).any() or (trans(p)[:,1]>598).any():continue
   stroke(p,'#405A73' if k==30 else '#192C40')
 for p,c in zip(curves,colors):stroke(p,rgb(c,166),2)
 for r,alpha in [(24,19),(17,26),(12,41),(8,80)]:
  dot(cx,cy,r,(255,185,87,alpha))
 dot(cx,cy,6,'#FFF4BA');text(cx,cy+25,'Sun',17,cream,1,'mm')
 text(cx,cy+scale*30-13,'30 au',16,silver,0,'mm')
 line(35,563,35+scale*20,563,silver,3)
 text(35,541,'20 au',18,silver,1)
 line(33,608,687,608)
 for j,(row,c) in enumerate(zip(orb.itertuples(),colors)):
  x=104+j*170
  text(x,640,row.name,21,c,1,'mm')
  text(x,678,f'{row.a:.2f} au',20,silver,0,'mm')
 return im.copy()
base=setup()
def frame(t):
 global im,d
 im=base.copy();d=ImageDraw.Draw(im,'RGBA')
 text(685,36,'YEAR   '+str(2017+t),19,cream,1,'rm')
 for row,c in zip(orb.itertuples(),colors):
  p=path(row,np.linspace(t-18,t,19));x,y=trans(p[-1])
  for j in range(18):stroke(p[j:j+2],rgb(c,14+13*j),4)
  for r,alpha in [(22,15),(16,26),(12,38)]:dot(x,y,r,rgb(c,alpha))
  dot(x,y,8,navy);dot(x,y,6,c);dot(x,y,2,cream)
 return tile()
frames=[frame(t) for t in range(0,451,25)]
for quality in [78,69,58,48,38]:
 frames[0].save(dst/'paths.webp',save_all=True,append_images=frames[1:],duration=[750]+[265]*(len(frames)-2)+[850],loop=0,quality=quality,method=5,minimize_size=True)
 if (dst/'paths.webp').stat().st_size<147000:break
blank()
text(34,38,'SUBARU   /   MINOR PLANET CENTER',18,silver,1)
text(32,87,'Three longer arcs and a control',34,cream,1)
dot(42,138,6,gold);text(59,138,'Earlier night',19,gold,1)
dot(261,138,6,sky);text(279,138,'Subaru night in Table S5',19,sky,1)
def xval(y):return 44+(y-2004)*38.9
for yr in range(2004,2021,2):
 x=xval(yr);line(x,196,x,542,grid)
 text(x,177,str(yr),16,silver,0,'mm')
for k,name in enumerate(['FMG1505','FMG1503','FMG1463','FMG1540']):
 a=q[q.name==name]
 col=fig.loc[name]
 y=222+k*88
 text(44,y,name+('   /   known link' if k==3 else ''),21,cream,1)
 text(676,y,f'{col.years0:.2f} → {col.years1:.2f} years',20,cream,1,'rm')
 x=xval(2000+(a.mjd.to_numpy()-51544)/365.25)
 i=a.source.eq('ITF').to_numpy()
 line(x.min(),y+31,x.max(),y+31,'#53687B',2)
 line(x[~i].min(),y+31,x.max(),y+31,sky,3)
 for xx,early in zip(x,i):dot(xx,y+31,6 if early else 4,gold if early else sky)
line(33,560,687,560)
text(34,596,'FMG1505   /   20 SEPTEMBER 2027',17,gold,1)
foot=pd.read_csv('predictions.csv').query("name=='FMG1505' and day=='2027-09-20' and shared==0.1").iloc[0]
text(34,642,f'{foot.major0:.1f}″ → {foot.major1:.2f}″',31,cream,1)
text(311,634,'Estimated position uncertainty',19,cream)
text(311,665,'along the longer axis',19,silver)
text(34,697,'Assumes 0.10″ of extra uncertainty shared within each night.',18,silver)
tile().save(dst/'nights.webp',quality=94,method=6)
