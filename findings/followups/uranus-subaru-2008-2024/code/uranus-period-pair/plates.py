"""Subaru response maps and relative longitude from the two orbit fits."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,pandas as pd
import os
os.chdir(Path(__file__).resolve().parent)
out=Path('../../assets/uranus-period-pair')
S=2;navy='#07111e';muted='#a3b6cc';line='#324861';white='#f5f8ff';amber='#ffbd69';ice='#66e3ee'
def new():
 global im,d
 im=Image.new('RGB',(S*800,S*800),navy);d=ImageDraw.Draw(im)
def txt(x,y,s,n=22,c=white,b=False,a='lm'):
 font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n*S)
 assert d.textlength(s,font)<S*(800 if a!='lm' else 800-x),s
 d.text((x*S,y*S),s,fill=c,font=font,anchor=a)
def ln(x,y,u,v,c=line,w=1):d.line((x*S,y*S,u*S,v*S),fill=c,width=w*S)
def circle(x,y,r,fill=None,edge=None,w=1):d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill,outline=edge,width=w*S)
def tile(x,arr,colour):
 lo=np.nanmedian(arr);hi=np.nanmax(arr)
 v=np.clip((np.nan_to_num(arr,nan=lo)-lo)/(hi-lo),-.15,1)
 palette=np.array([[6,13,27],[16,33,57],colour,[255,251,232]])
 rgb=np.stack([np.interp(v,[-.15,0,.55,1],ch) for ch in palette.T],-1)
 rgb[np.isnan(arr)]=[3,9,19]
 pic=Image.fromarray(rgb[::-1].astype('uint8')).resize((348*S,252*S),Image.Resampling.BICUBIC,box=(0,len(v)*.138,len(v),len(v)*.862))
 im.paste(pic,(x*S,153*S))
 for a in [0,90,180,270]:d.arc(((x+124)*S,229*S,(x+224)*S,329*S),a+28,a+62,white,width=2*S)
def done():return im.resize((800,800),Image.Resampling.LANCZOS)
t=pd.read_csv('sources/response_grids.csv')
a=t[(t.utc_date=='2007-10-17')&(t.motion=='MOVING')].iloc[:,4:].values
b=pd.read_csv('u1/stack_grids.csv').query('date=="2008-09-02"').iloc[:,2:].values
r=pd.read_csv('run_0.5_series.csv')
deg=r.core-r.core.iloc[0];years=r.yr
frames=[]
for j in np.linspace(0,len(r)-1,12).round().astype(int):
 new()
 txt(38,38,'URANUS    /    SUBARU RESPONSE MAPS',18,ice,True)
 txt(36,90,'Two paths, nearly the same period',36,white,True)
 tile(38,a,[237,139,54]);tile(414,b,[15,166,205])
 for x,n,l,c in [(38,'u24112b  ·  candidate','17 Oct 2007',amber),(414,'S/2023 U 1','02 Sep 2008',ice)]:
  txt(x,436,n,23,c,True)
  txt(x,471,l,19,muted)
 ln(38,508,762,508)
 x,y,R=166,655,98
 circle(x,y,R,None,line,3)
 for t in np.deg2rad(np.arange(0,360,15)):
  ln(x+(R-8)*np.sin(t),y-(R-8)*np.cos(t),x+R*np.sin(t),y-R*np.cos(t),muted,1)
 val=deg.iloc[j]
 theta=np.deg2rad(val)
 xx,yy=x+R*np.sin(theta),y-R*np.cos(theta)
 circle(x,y-R,8,ice)
 circle(xx,yy,12,amber,navy,2)
 txt(x,y-14,f'{val:,.0f}°',36,white,True,'mm')
 txt(x,y+26,'drift',19,muted,False,'mm')
 txt(319,567,'MODEL   /   RELATIVE LONGITUDE',18,ice,True)
 txt(317,628,f'+{years.iloc[j]:,.0f} years',40,white,True)
 txt(317,683,'One full turn takes about',24,muted)
 txt(317,722,'11,800 years in this orbit fit.',24,white,True)
 frames.append(done())
frames[0].save(out/'phase.webp',save_all=True,append_images=frames[1:],quality=77,method=6,duration=[950]+[440]*10+[1400],loop=0)
new()
txt(40,42,'ORBIT TEST    /    URANUS',19,ice,True)
txt(38,97,'How far do the two orbits drift?',39,white,True)
txt(40,157,'Change in relative mean longitude',23,muted)
xm=lambda t:434+t*315/20000
ym=lambda y:406-y*202/620
for y in [-360,0,360]:
 ln(117,ym(y),752,ym(y),line,2)
 txt(100,ym(y),f'{y:+d}°' if y else '0°',20,muted,False,'rm')
for yr in [-20000,-10000,0,10000,20000]:
 ln(xm(yr),196,xm(yr),616,line)
 txt(xm(yr),643,f'{yr//1000:+d}k' if yr else '2008',20,muted,False,'mm')
for tag in ['0.5','-0.5']:
 r=pd.read_csv('run_'+tag+'_series.csv')
 xy=list(zip(S*xm(r.yr),S*ym(r.core-r.core.iloc[0])))
 d.line(xy,fill=ice,width=4*S)
 v=np.flatnonzero(abs(r.core-r.core.iloc[0])>=360)[0]
 circle(*np.array(xy[v])/S,8,amber)
circle(xm(0),ym(0),6,white)
txt(40,712,'One turn in either direction',26,amber,True)
txt(40,755,'Massless model  ·  20,000 years each way from 2008',23,muted)
done().save(out/'drift.webp',quality=92,method=6)
