"""Render an orbit illustration and error checks from numeric data only."""
import numpy as np,pandas as pd
from PIL import Image,ImageFont,ImageDraw
from datetime import datetime,timedelta
from pathlib import Path
out=Path('../../assets/ecos09-subaru-2016') if Path.cwd().name=='ecos09-subaru-2016' else Path('fig')
out.mkdir(exist_ok=True,parents=True)
bg='#07121f';fg='#f6f9fa';dim='#b1c3d0';line='#284155';early='#ffb571';late='#62edd5';gray='#4a738c'
S=3
def start():
 global f,g
 f=Image.new('RGB',(512*S,512*S),bg);g=ImageDraw.Draw(f)
def text(x,y,s,n,color=fg,b=False,align='lm'):
 font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n*S)
 g.text((x*S,y*S),s,anchor=align,font=font,fill=color)
def ln(x,y,X,Y,c=line,w=1):
 g.line((x*S,y*S,X*S,Y*S),c,width=round(w*S))
def dot(x,y,r,c,inner=None):
 g.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),c)
 if inner:dot(x,y,r-1.5,inner)
def finish():return f.resize((512,512),Image.Resampling.LANCZOS)
def orbit():
 a=pd.read_csv('curve.csv');obs=pd.read_csv('positions.csv')
 frames=[]
 for n in [0,*np.linspace(30,650,22).astype(int)]:
  start();text(22,26,'H364715   /   ECOS09',14,late,True)
  text(490,26,'CANDIDATE LINK',13,dim,True,'rm')
  text(20,65,'A possible 8.74-year arc',29,fg,True)
  text(22,98,'Sky path predicted from Earth',15,dim)
  date=datetime(1858,11,17)+timedelta(days=float(a.tdb[n]))
  text(490,98,date.strftime('%b %Y'),15,fg,True,'rm')
  x=42+(a.ra-139.25)*40.5;y=126+(4.3-a.dec)*62
  for z in range(140,151,2):
   u=42+(z-139.25)*40.5;ln(u,120,u,319);text(u,335,str(z)+'°',12,dim,False,'mm')
  for z in [2,3,4]:
   u=126+(4.3-z)*62;ln(42,u,490,u);text(35,u,str(z)+'°',12,dim,False,'rm')
  for j in range(1,len(x)):
   ln(x[j-1],y[j-1],x[j],y[j],late if j<=n else gray,1.65)
  dot(x.iloc[0],y.iloc[0],5,early);dot(x.iloc[-1],y.iloc[-1],5,late)
  text(89,133,'Subaru',14,early,True);text(457,310,'Euclid',14,late,True,'rm')
  dot(x[n],y[n],9,fg,bg);dot(x[n],y[n],4,fg)
  text(22,363,'Horizontal RA    •    Vertical Dec    •    Unequal scales',13,dim)
  ln(22,383,490,383);ln(255,398,255,489)
  for p,q,t,m,c in [(22,'04 & 07 MAR 2016','9 positions','Subaru   /   HSC',early),(275,'22–27 NOV 2024','22 positions','Euclid   /   VIS',late)]:
   text(p,409,q,13,c,True);text(p,442,t,23,fg,True);text(p,473,m,15,dim)
  frames.append(finish())
 for qual in [75,62,45]:
  fp=out/'path.webp';frames[0].save(fp,save_all=True,append_images=frames[1:],duration=[650]+[165]*(len(frames)-2)+[1250],loop=0,minimize_size=True,quality=qual,method=5)
  if fp.stat().st_size<150000:break
 print(fp.stat().st_size,flush=True)
def controls():
 start();text(22,26,'SUBARU   /   2016',14,early,True)
 text(490,26,'WITHHELD NIGHTS',13,dim,True,'rm')
 text(20,66,'Can one night predict the other?',24,fg,True)
 text(22,99,'Each fit uses Euclid plus the opposite Subaru night.',15,dim)
 s=pd.read_csv('resid.csv').iloc[:9]
 for x,label,i,j,k,c in [(22,'04 March',0,5,'omit_Mar04',early),(274,'07 March',5,9,'omit_Mar07',late)]:
  text(x,138,label,17,c,True);text(x+213,138,'Error',13,dim,False,'rm')
  for idx,h in enumerate(range(i,j)):
   y=168+22*idx;u=s.iloc[h];val=np.hypot(u[k+'_E'],u[k+'_N'])
   ln(x,y,x+137,y,line,2);ln(x,y,x+val*328,y,c,2);dot(x+val*328,y,3.7,c)
   text(x+213,y,'%.3f″'%val,14,fg,False,'rm')
  text(x,285,['Next ITF row 83.05″','Next ITF row 50.52″'][int(i>0)],15,dim)
 ln(22,310,490,310)
 text(22,340,'162 possible associations',20,fg,True)
 q=pd.read_csv('alternatives.csv')
 for row in q.itertuples():
  x=44+np.log10(row.scaled/.7)*176
  y=393+np.random.default_rng(572+row.Index).uniform(-15,15)
  if row.Index>1:dot(x,y,2.3,gray)
  else:
   y=390;dot(x,y,5.0,late if row.Index==0 else early)
   text(x,366,'0.89' if row.Index==0 else '2.90',14,late if row.Index==0 else early,True,'mm')
 for v in [1,3,10,30,100]:
  x=44+np.log10(v/.7)*176
  ln(x,416,x,422,dim);text(x,436,str(v),13,dim,False,'mm')
 text(22,465,'Square root of reduced χ²',15,fg)
 text(22,490,'Lower is better    •    Log scale    •    Vertical jitter',13,dim)
 finish().save(out/'tests.webp',quality=94)
if __name__=='__main__':controls();orbit()
