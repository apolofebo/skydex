"""Science panels derived from the registered DECam stacks and control statistics."""
import numpy as np,pandas as pd
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path('../../assets/ecos09-decam-season')if Path.cwd().name=='ecos09-decam-season'else Path('fig')
out.mkdir(exist_ok=True,parents=True)
S=3;M='#07121e';W='#f4f9ff';T='#63e9d8';G='#ffc477';D='#aac2d6';C='#335270';B='#528fbd'
def new():
 global a,p
 a=Image.new('RGB',(512*S,512*S),M);p=ImageDraw.Draw(a)
def text(x,y,t,size=14,co=W,b=False,an='lm'):
 p.text((S*x,S*y),str(t),anchor=an,fill=co,font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',int(size*S)))
def line(x,y,x2,y2,col=C,w=1):
 p.line((S*x,S*y,S*x2,S*y2),fill=col,width=round(w*S))
def dot(x,y,r,c):
 p.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
def finish():return a.resize((512,512),Image.Resampling.LANCZOS)
def blink():
 rows=pd.read_csv('maps.csv')
 panels=[]
 for key,desc,n,t in [('search','Orbit search',73,'Nov 2025 – Mar 2026'),('early','Earlier check',93,'Jan – Mar 2025'),('late','Later check',26,'Mar – Jun 2026'),('all','Together',192,'Jan 2025 – Jun 2026')]:
  new()
  text(22,25,'CTIO    /    DECam',14,T,True);text(490,25,'ECOS09    •    12″ field',14,D,True,'rm')
  text(22,60,desc,25,W,True);text(490,60,f'{n} exposures',17,G,True,'rm')
  z=rows[key].values.reshape(97,97)[::-1,::-1]
  u=(z-np.median(z))
  v=np.clip((u+1.75)/7.5,0,1)
  colors=np.array([[4,11,23],[9,25,45],[17,47,77],[36,93,130],[73,157,182],[156,228,221],[248,252,213],[255,255,247]])
  pix=np.stack([np.interp(v,np.linspace(0,1,len(c)),c) for c in colors.T],axis=2)
  a.paste(Image.fromarray(pix.astype('uint8')).resize((384*S,384*S),Image.Resampling.BICUBIC),(64*S,84*S))
  for i in (-1,1):
   line(256+i*31,276,256+i*44,276,G,2)
   line(256,276+i*31,256,276+i*44,G,2)
  line(77,450,140,450,W,2);text(108,436,'2″',14,W,True,'mm')
  text(22,490,t,14,D,True);text(490,490,'Motion-aligned signal',14,T,False,'rm')
  panels.append(finish())
 panels[0].save(out/'sky.webp',save_all=True,append_images=panels[1:],duration=[1600,1600,1600,2400],loop=0,quality=90)
def chart():
 new();text(22,25,'ECOS09    /    DECam',14,T,True);text(490,25,'56 NIGHTS',14,D,True,'rm')
 text(22,63,'A second look at the orbit',26,W,True)
 text(22,98,'Signal relative to the scatter on shifted tracks',14,D)
 t=pd.read_csv('checks.csv')
 for j,(label,k,n) in enumerate([('Orbit search','search',73),('Earlier check','early',93),('Later check','late',26),('Together','all',192)]):
  y=145+j*37
  text(22,y,label,13,W,True)
  line(143,y,444,y,C,1);line(178,y-14,178,y+14,C,1)
  for mode,co,off in [('norm',G,6),('base',T,-6)]:
   r=t[(t['sample']==k)&(t['mode']==mode)].iloc[0]
   pos=178+39*r.score
   line(178,y+off,pos,y+off,co,4);dot(pos,y+off,4,co);text(490,y+off,f'{r.score:+.2f}',11,co,True,'rm')
 text(178,120,'0',12,D,False,'mm');text(373,120,'5',12,D,False,'mm')
 dot(28,285,4,T);text(40,285,'Candidate path',13,T,True);dot(244,285,4,G);text(256,285,'Original prediction',13,G,True)
 line(22,307,490,307)
 text(22,334,'How often did a random path score higher?',16,W,True)
 z=pd.read_csv('nightmax.csv').maximum.values
 bins=np.arange(.4,5.81,.1);count,_=np.histogram(z,bins)
 for i,v in enumerate(count):
  if v:
   x=28+(bins[i]-.4)*81
   line(x,449,x,449-81*v/count.max(),B,6)
 for i in range(1,6):
  x=28+(i-.4)*81;text(x,463,i,12,D,False,'mm')
 x=28+(t.loc[(t['sample']=='search')&(t['mode']=='base'),'score'].iloc[0]-.4)*81
 line(x,359,x,449,T,2)
 text(x-7,366,'4.97',13,T,True,'rm')
 text(22,489,'4 of 10,000 searches with a new shift each night',14,W,True)
 finish().save(out/'controls.webp',quality=92)
if __name__=='__main__':blink();chart()
