"""Render actual image measurements without repositioning peaks."""
from pathlib import Path
import pandas as pd,numpy as np
from PIL import Image,ImageDraw,ImageFont
out=Path('../../assets/ecos09-earlier-seasons') if Path.cwd().name=='ecos09-earlier-seasons' else Path('fig')
out.mkdir(exist_ok=True,parents=True)
S=3
K='#0b1021';D='#b9c6db';B='#3a4767';T='#6af5db';G='#ffbf70';W='#fcf9ff'
def new():
 global canvas,p
 canvas=Image.new('RGB',(512*S,512*S),K);p=ImageDraw.Draw(canvas)
def label(x,y,s,size=14,fill=W,b=True,anchor='lm'):
 f=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',round(S*size))
 p.text((x*S,y*S),str(s),font=f,fill=fill,anchor=anchor)
def line(x,y,x2,y2,c=B,w=1):p.line((x*S,y*S,x2*S,y2*S),fill=c,width=round(w*S))
def end():return canvas.resize((512,512),Image.Resampling.LANCZOS)
tab=pd.read_csv('maps.csv')
def data(k):return tab[k].values.reshape(97,97)[::-1,::-1]/500
def color(k):
 if k=='hsc':
  v=np.stack([data('subaru_'+b)for b in 'zrg'],axis=-1)
  rgb=18+np.arcsinh((v+1.4)/2.5)*83
 else:
  v=np.clip((data(k)+1.55)/6.7,0,1)
  colors=np.array([[6,9,22],[17,19,47],[37,30,85],[65,48,121],[68,92,156],[58,150,181],[110,219,211],[207,252,213],[255,253,220]])
  rgb=np.stack([np.interp(v,np.linspace(0,1,len(c)),c) for c in colors.T],axis=-1)
 return Image.fromarray(np.clip(rgb,0,255).astype('uint8'))
def panel(k,x,y,width):
 canvas.paste(color(k).resize((width*S,width*S),Image.Resampling.BICUBIC),(x*S,y*S))
def marker(x,y,inner,outer,c):
 for sign in [-1,1]:
  line(x+sign*inner,y,x+sign*outer,y,c,1.8)
  line(x,y+sign*inner,x,y+sign*outer,c,1.8)
def blink():
 images=[]
 for key,title in [('past','2015–2022'),('winter','Jan–Feb 2024'),('combined','Combined')]:
  new()
  panel(key,0,0,512)
  marker(256,256,39,60,G)
  p.text((256*S,422*S),title,font=ImageFont.truetype('DejaVuSans-Bold.ttf',19*S),fill=W,anchor='mm',stroke_width=2*S,stroke_fill=K)
  images.append(end())
 images[0].save(out/'moving.webp',save_all=True,append_images=images[1:],quality=90,duration=[1600,1600,2200],loop=0)
def chart():
 new();label(22,25,'ECOS09    /    JAN–FEB 2024',14,T);label(490,25,'45 exposures',14,D,anchor='rm')
 label(22,62,'What stays fixed in the sky?',25)
 for k,x,title in [('hsc',22,'Subaru reference'),('projected',268,'DECam residual')]:
  label(x+111,99,title,15,D,anchor='mm')
  panel(k,x,117,222);marker(x+111,228,16,23,T)
  if k=='hsc':
   d=pd.read_csv('tracks.csv');d=d[d.date=='2024-01-07']
   xx=x+111+d.east.mean()*222/12.125;yy=228+d.north.mean()*222/12.125
   p.ellipse([(xx-21)*S,(yy-21)*S,(xx+21)*S,(yy+21)*S],outline=G,width=2*S)
  line(x+9,330,x+46,330,W,2);label(x+27,317,'2″',11,W,anchor='mm')
 label(22,367,'Signal after subtracting the stationary sky',16,W)
 d=pd.read_csv('differences.csv');d=d[(d.group=='all')&(d['mode']=='residual')].set_index('path')
 for i,(key,txt,c) in enumerate([('alt','Candidate',T),('nom','Original',G)]):
  y=405+32*i
  label(22,y,txt,14,c)
  line(128,y,418,y,B,2)
  v=d.loc[key,'score'];line(128,y,128+v*58,y,c,7)
  label(486,y,f'{v:+.2f}',16,c,anchor='rm')
 label(22,478,'Scores use the scatter on 308 shifted tracks.',14,D,False)
 end().save(out/'fixed.webp',quality=94)
if __name__=='__main__':blink();chart()
