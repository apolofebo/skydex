"""Render real, registered sky pixels and the exploratory response maps; no simulated sources."""
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
from functools import lru_cache
import os
os.chdir(Path(__file__).resolve().parent)
dst=Path('../../assets/dy92-decam-2014') if Path('../../assets/dy92-decam-2014').is_dir() else Path('art')
dst.mkdir(exist_ok=True)
S=2
navy='#071423';cream='#F0F8FA';silver='#A6BDD3';sky='#60F2DE';gold='#FFBB72';grid='#29425A'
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
def paint(a,x,y,size,lo,hi,colors):
 levels=np.linspace(lo,hi,len(colors))
 rgb=np.stack([np.interp(a,levels,c) for c in np.array(colors).T],axis=-1)
 b=Image.fromarray(rgb.astype('uint8')).resize((size*S,size*S),Image.Resampling.BICUBIC)
 im.paste(b,(x*S,y*S))
def brackets(x,y,r,c=sky):
 for j in [-1,1]:
  line(x+r*j,y,x+(r+10)*j,y,c,2)
  line(x,y+r*j,x,y+(r+10)*j,c,2)
pal=[[4,13,32],[25,45,69],[68,91,116],[132,157,182],[204,220,231],[255,253,253]]
signed=[[248,125,68],[186,91,55],[108,58,48],[32,38,56],[14,25,44],[27,55,74],[37,125,143],[74,226,209],[216,255,237]]
mp=[[5,15,33],[15,30,53],[31,57,83],[37,100,125],[44,163,165],[109,232,205],[255,251,191]]
p=pd.read_csv('stamps_2024.csv')
def frame(i):
 blank()
 text(34,33,'2026 DY92    /    DECam',19,sky,1)
 text(686,33,['18 MAR 2024','19 MAR 2024'][i],21,cream,1,'rm')
 text(32,79,'A point of light moves 81″ in a day',34,cream,1)
 for j in range(2):
  x=35+331*j
  text(x+159,128,['March 18 position','March 19 position'][j],20,sky if i==j else silver,1,'mm')
  s=p['data_f'+str(i+1)+'_p'+str(j+1)].values.reshape(61,61)
  paint(gaussian_filter(s,1.35),x,151,317,-.32,1.12,pal)
  brackets(x+158.5,309.5,27,sky if i==j else silver)
  if j==0:
   line(x+15,448,x+54.5,448,cream,3); text(x+64,448,'2″',18,cream,1)
  z=p['diff_f'+str(i+1)+'_p'+str(j+1)].values.reshape(61,61)
  paint(z[11:50,11:50],x,485,154,-6.3,6.3,signed)
  color=sky if i==j else gold
  text(x+172,518,'Difference',18,silver)
  text(x+172,556,'Brighter' if i==j else 'Fainter',23,color,1)
  text(x+172,593,('+' if i==j else '−')+['6.07','6.58'][j],26,color,1)
 text(360,678,'Below, the difference between nights in local noise units',19,cream,0,'mm')
 return tile()
frames=[frame(i) for i in range(2)]
frames[0].save(dst/'blink.webp',save_all=True,append_images=frames[1:],duration=1450,loop=0,quality=90,method=6)
blank()
text(34,33,'2026 DY92    /    DECam',19,sky,1)
text(686,33,'1–5 MAR 2014',20,cream,1,'rm')
text(32,83,'A faint signal across 17 images',34,cream,1)
text(34,126,'Matched-filter response along the predicted path',21,silver)
a=pd.read_csv('maps_2014.csv').values.reshape(41,41,-1)
a=np.clip(a,-3,3)
for x,y,w,select,name in [(34,164,404,slice(None),'All 17'),(474,164,191,slice(0,None,2),'Odd  •  9'),(474,377,191,slice(1,None,2),'Even  •  8')]:
 b=a[:,:,select].mean(2)
 paint(b,x,y,w,-.45,1.95,mp)
 brackets(x+w/2,y+w/2,21 if w>200 else 10,cream)
 text(x+14,y+22,name,18,cream,1)
 if w>200:
  line(x+18,y+w-24,x+18+w/5.125,y+w-24,cream,3)
  text(x+30+w/5.125,y+w-24,'1″',18,cream,1)
text(34,608,'All 17 exposures are positive at the center.',23,cream,1)
text(34,646,'None of 1,894 complete offset paths equals the clipped mean.',19,silver)
text(34,678,'With no clipping, 39 paths score higher.',19,silver)
tile().save(dst/'stack.webp',quality=93,method=6)
