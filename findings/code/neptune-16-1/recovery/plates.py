"""Measured sky intensities. Markers indicate predictions and do not track peaks."""
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import gaussian_filter
import numpy as np,pandas as pd
from pathlib import Path
import sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('plates')
root.mkdir(exist_ok=True,parents=True)
white='#F0F4FC';muted='#A1B7CF';mint='#66E9CF';gold='#FFC670';navy='#081322';blue='#2C425B'
def card():
 im=Image.new('RGB',(840,840),navy)
 d=ImageDraw.Draw(im)
 def label(x,y,s,n,c=white,bold=False,anchor='lm'):
  ft=ImageFont.truetype('DejaVuSans'+('-Bold' if bold else '')+'.ttf',n)
  assert x+(ft.getlength(s) if anchor=='lm' else 0)<841,s
  d.text((x,y),s,fill=c,font=ft,anchor=anchor)
 return im,d,label
def render(a,size):
 x=gaussian_filter(a.to_numpy().reshape(81,81),1.25)
 pal=np.array([[6,12,27],[12,25,47],[31,61,94],[81,143,186],[182,220,241],[251,246,216]])
 stops=[-.6,-.12,.2,.55,.98,1.55]
 v=np.dstack([np.interp(x,stops,c) for c in pal.T])
 return Image.fromarray(v.astype('uint8')).resize((size,size),Image.Resampling.BICUBIC)
def ticks(d,x,y,r,c):
 for k in [-1,1]:
  d.line((x+k*r,y,x+k*(r+14),y),c,3)
  d.line((x,y+k*r,x,y+k*(r+14)),c,3)
fs=pd.read_csv('fields.csv');fixed=pd.read_csv('fixed.csv')
sequence=[]
for i,day in enumerate(['30 Oct 2024   ·   06:21','30 Oct 2024   ·   06:23','8 Nov 2024   ·   05:31']):
 im,d,t=card()
 t(34,48,'DECam    /    BLANCO 4 m     •     r BAND',22,mint,True)
 t(34,115,'2003 SS422 moves on',53,white,True)
 t(34,180,day+' UTC',30,white)
 for k,x in enumerate([34,428]):
  c=[mint,gold][k];active=k==(i==2)
  j=i*2+k
  im.paste(render(fs.iloc[:,j],378),(x,278))
  d.rectangle((x,278,x+377,655),outline=c if active else blue,width=3)
  ticks(d,x+189,467,39,c)
  t(x,246,['October position','November position'][k],25,c,True)
  z=fixed.z.iloc[j]
  t(x,700,'Signal     '+f'{z:+.1f}',29,white,True)
 d.line((34,750,806,750),blue,2)
 t(34,792,'Two fixed fields   •   598″ apart   •   N up, E left',22,muted)
 d.line((706,792,776,792),white,4)
 t(797,792,'3″',20,white,False,'mm')
 sequence.append(im)
sequence[0].save(root/'moving.webp',save_all=True,append_images=sequence[1:],duration=[1100,1100,2200],loop=0,quality=83,method=6)
cs=pd.read_csv('cutouts.csv')
m=pd.read_csv('measured.csv').set_index('key').loc[cs.columns]
im,d,t=card()
t(34,48,'DECam    /    ASTROMETRY     •     2024',22,mint,True)
t(34,113,'Five images, three nights',49,white,True)
t(34,172,'Each field follows the predicted position.',28,muted)
for j,(k,r) in enumerate(m.iterrows()):
 x=34+156*j
 im.paste(render(cs[k],148),(x,215))
 ticks(d,x+74,289,20,gold)
 t(x+74,399,['3 Oct','3 Oct','30 Oct','30 Oct','8 Nov'][j],23,white,True,'mm')
 t(x+74,437,f'{r.offset:.2f}″',23,mint,False,'mm')
d.line((34,482,806,482),blue,2)
t(34,528,'Estimated uncertainty in orbital size',32,white,True)
for j,(s,val) in enumerate([('Catalog',.17663),('+ 2 nights',.1586),('+ 3 nights',.14573)]):
 y=600+62*j;c=[muted,gold,mint][j]
 t(34,y,s,24,white)
 d.rounded_rectangle((204,y-12,204+int(2450*val),y+12),6,fill=c)
 t(672,y,f'{val:.3f} au',24,c,True)
t(34,796,'Formal 1σ estimate   •   assumed error of 0.20″ per axis per night',22,muted)
im.save(root/'precision.webp',quality=90,method=6)
