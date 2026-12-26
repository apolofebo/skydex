"""Render the saved integrations. Both panels are simulations."""
import numpy as np,pandas as pd
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
out=here.parent.parent/'assets'/here.name
out.mkdir(exist_ok=True,parents=True)
tab=pd.read_csv(here/'nominal_0.5.csv')
ph=pd.read_csv(here/'angle.csv')
S=3
bg='#061322';white='#f0f5fa';silver='#acc0d4';teal='#53ead7';amber='#ffbb67';line='#273e55'
def font(sz,b=''):
    return ImageFont.truetype('DejaVuSans'+b+'.ttf',sz*S)
def canvas():
    global im,d
    im=Image.new('RGB',(S*512,S*512),bg)
    d=ImageDraw.Draw(im)
def tx(x,y,s,size,fill=white,b='',anchor='lm'):
    d.text((round(x*S),round(y*S)),s,font=font(size,b),fill=fill,anchor=anchor)
def ln(p,q,color,width=1):
    d.line(tuple(round(v*S) for v in [*p,*q]),color,width=round(S*width))
def dot(p,r,c):
    x,y=p
    d.ellipse([(round((x-r)*S),round((y-r)*S)),(round((x+r)*S),round((y+r)*S))],c)
def xy(a,r):
    return 256+r*np.sin(np.deg2rad(a)),260-r*np.cos(np.deg2rad(a))
def arc(start,end,r,c,width):
    d.arc([(S*(256-r),S*(260-r)),(S*(256+r),S*(260+r))],start-90,end-90,c,width=int(width*S))
def mix(a,b,f):
    return tuple(round(i*(1-f)+j*f) for i,j in zip(bytes.fromhex(a[1:]),bytes.fromhex(b[1:])))
def save():
    return im.resize((512,512),Image.Resampling.LANCZOS)
def rings():
    canvas()
    tx(256,26,'2003 SS422   /   NEPTUNE',15,silver,'-Bold','mm')
    for a in range(0,360,3):
        ln(xy(a,177 if a%15==0 else 182),xy(a,186),silver if a%15==0 else line,1.2)
    for a in [0,90,180,270]:
        tx(*xy(a,204),str(a)+'°',15,silver,'','mm')
    for sol,col,r in [('MPC',teal,166),('JPL',amber,130)]:
        a=ph[sol+'_min'].min()
        b=ph[sol+'_max'].max()
        arc(0,359.99,r,line,2)
        arc(a,b,r+5,mix(bg,col,.31),12)
        arc(a,b,r+1,col,3)
        for z in (a,b):
            ln(xy(z,r-7),xy(z,r+6),col,2)
    tx(256,219,'16 : 1',43,white,'-Bold','mm')
    tx(256,260,'Resonant angle',17,white,'','mm')
    tx(256,287,'SIMULATION',13,silver,'-Bold','mm')
    tx(38,484,'MPC',16,teal,'-Bold')
    tx(478,484,'JPL',16,amber,'-Bold','rm')
    frames=[]
    baseline=im.copy()
    for t in np.arange(-40000,40001,4000):
        im.paste(baseline)
        for sol,r,col in [('MPC',166,teal),('JPL',130,amber)]:
            q=ph.set_index('yr')[sol+'_first'].loc[t-12000:t].values
            for j,v in enumerate(q[:-1]):
                dot(xy(v,r),2+.52*j,mix(bg,col,.5+.08*j))
            dot(xy(q[-1],r),11,bg)
            dot(xy(q[-1],r),8.5,col)
            dot(xy(q[-1],r),4.5,white)
            ln(xy(q[-1],r-12),xy(q[-1],r-26),col,2)
        tx(256,484,'Epoch 2026' if t==0 else f'{t:+,} years',16,white,'-Bold','mm')
        frames.append(save())
    for quality in [85,75,62,46]:
        path=out/'angle.webp'
        frames[0].save(path,save_all=True,append_images=frames[1:],duration=[600]+[210]*(len(frames)-2)+[800],loop=0,method=5,quality=quality)
        if path.stat().st_size<149000:break
    print(path.stat().st_size)
def comparison():
    canvas()
    tx(24,34,'How long does the angle stay bounded?',20,white,'-Bold')
    tx(24,66,'Time to the first 360° span in each direction',16,silver)
    for x,c,key in [(37,teal,'MPC orbit'),(182,amber,'JPL orbit')]:
        ln((x-10,103),(x+11,103),c,6)
        tx(x+20,103,key,15,c,'-Bold')
    tx(481,103,'Million years',14,silver,'','rm')
    for n in [-5,-2.5,0,2.5,5]:
        x=322+n*31.6
        ln((x,155),(x,435),line if n else silver,1.5)
        tx(x,140,'Now' if n==0 else f'{n:+g}',14,silver,'','mm')
    for i,name in enumerate(['2003 SS422','2002 GB32','2000 CR105','2015 DM319','Alicanto']):
        y=180+56*i
        tx(24,y-5,name,16,white,'-Bold')
        for j,(key,c) in enumerate([('MPC',teal),('JPL',amber)]):
            pair=tab.loc[tab.label==name+' '+key].sort_values('dt')
            tx(24,y+15,f'{pair.N.iloc[0]} : 1',13,silver)
            for r in pair.itertuples():
                xx=322+31.6*(np.sign(r.dt)*5 if pd.isna(r.first_full_turn_yr) else r.first_full_turn_yr/1e6)
                yy=y+j*15-7
                ln((322,yy),(xx,yy),c,6)
                if not pd.isna(r.first_full_turn_yr):dot((xx,yy),4.7,c)
    tx(24,458,'Dots mark a full span. Bars reaching the edges',15,silver)
    tx(24,482,'lasted the entire five million years on that side.',15,silver)
    save().save(out/'comparison.webp',quality=92,method=6)
if __name__=='__main__':
    comparison()
    rings()
