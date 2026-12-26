"""Visualize the measured images, no source intensities added."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
import numpy as np,pandas as pd
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter

dets=pd.read_csv('complete.csv')
def tone(z):
 z=z.astype(float);mask=~np.isfinite(z);z[mask]=np.nanmedian(z);z=gaussian_filter(z,.65);z-=np.nanmedian(z);z[mask]=-1.e8
 u=1.4826*np.nanmedian(abs(z)); t=np.arcsinh(np.maximum(z/u+1.5,0)/3)/np.arcsinh(18/3)
 q=np.array([[3,8,17],[10,25,49],[33,73,110],[69,153,175],[168,225,216],[255,246,209]])
 arr=np.stack([np.interp(t,np.linspace(0,1,len(q)),y) for y in q.T],axis=-1)
 return Image.fromarray(np.uint8(arr))
def font(n,bold=False):
 return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)
def ring(draw,x,y,r):
 for a in range(0,360,90):
  for width,color in [(5,'#1c2533'),(3,'#ffcf78')]:
   draw.arc((x-r,y-r,x+r,y+r),a+15,a+75,fill=color,width=width)
frames=[]
b=dets[dets.date.str.startswith('2018-02-1')]
for r in b.itertuples():
 img=np.loadtxt('field'+r.date[-2:]+'.csv',delimiter=',')
 p=tone(img).resize((780,780),Image.Resampling.BICUBIC)
 x=390-(r.pred_ra-b.pred_ra.mean())*np.cos(np.deg2rad(b.pred_dec.mean()))*3600*780/94.5
 y=390-(r.pred_dec-b.pred_dec.mean())*3600*780/94.5
 d=ImageDraw.Draw(p); ring(d,x,y,27)
 d.text((390,718),r.date[-2:]+' Feb 2018    /    DECam '+r.band,font=font(23,True),fill='#eff5f9',anchor='ma',stroke_width=3,stroke_fill='#0b1422')
 frames.append(p)
frames[0].save('first.webp',save_all=True,append_images=frames[1:],duration=[1500,1500],loop=0,quality=77,method=6)
