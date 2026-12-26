"""Regenerate two WebP panels from the shipped arrays."""
from pathlib import Path
import numpy as np, pandas as pd
from scipy.ndimage import map_coordinates
from PIL import Image,ImageDraw,ImageFont
import sys
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('art')
out.mkdir(exist_ok=True,parents=True)
bg='#07111e'; white='#f1f6fa';ice='#79e2df';muted='#a8bed2';grid='#253d54';gold='#ffbf68'
def label(x,y,s,size=20,c=white,b=True,align='lm'):
    ft=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
    assert dr.textlength(s,font=ft)<=704
    dr.text((x,y),s,c,ft,anchor=align)
def line(x,y,u,v,col=grid,t=2):dr.line((x,y,u,v),col,t)
def dot(x,y,r,c):dr.ellipse((x-r,y-r,x+r,y+r),fill=c)
def canvas():
    global im,dr
    im=Image.new('RGB',(720,720),bg);dr=ImageDraw.Draw(im)
def image(a,lo,high):
    u=np.clip((a-lo)/(high-lo),0,1)
    bands=[[4,8,19],[12,32,61],[39,94,150],[72,180,205],[166,235,241],[255,248,219]]
    return Image.fromarray(np.uint8(np.stack([np.interp(u,np.linspace(0,1,len(bands)),ch) for ch in zip(*bands)],-1)))
p=pd.read_csv('template.csv');h=pd.read_csv('used.csv')
cube=np.loadtxt('stamps.csv',delimiter=',').reshape(len(h),23,23)
Y,X=np.mgrid[-11:12,-11:12];core=(X*X+Y*Y)<1.8**2
y,x=np.mgrid[:520,:520]-259.5
scale=520/680
frames=[]
for n,i in enumerate([0,1,3,6,8,9]):
    row=p.iloc[i];idx=h.visit==row.visit
    mat=h.loc[idx,['xx','xy','yx','yy']].mean().values.reshape(2,2)
    a=np.median(cube[idx],axis=0);b=np.median(cube[~idx],axis=0)
    resid=a-b*a[core].sum()/b[core].sum()
    u,v=np.linalg.inv(mat)@np.array([-x.ravel(),-y.ravel()])/(1000*scale)
    z=map_coordinates(resid,[11+v,11+u],order=3).reshape(x.shape)
    z[np.hypot(x,y)<84*scale]=-.045
    canvas()
    im.paste(image(z,-.045,.39),(100,106))
    label(35,33,'HUBBLE   /   WFC3 · F350LP',18,ice)
    label(686,33,'0'+str(n+1)+'   /   06',18,ice,True,'rm')
    label(35,75,'Chiminigagua’s moon',34)
    label(685,78,pd.to_datetime(row.mjd,unit='D',origin='1858-11-17').strftime('%d %b %Y'),22,muted,False,'rm')
    cx,cy=359.5,365.5
    s=84*scale
    dr.ellipse((cx-s,cy-s,cx+s,cy+s),fill=bg,outline=grid,width=2)
    line(cx-9,cy,cx+9,cy,muted);line(cx,cy-9,cx,cy+9,muted)
    a1,b1=cx-row.east*scale,cy-row.north*scale
    for j in [-1,1]:
        for k in [-1,1]:
            tx,ty=a1+j*44,b1+k*44
            line(tx,ty,tx-13*j,ty,gold,3);line(tx,ty,tx,ty-13*k,gold,3)
    label(121,131,'N ↑    E ←',16,muted)
    label(599,130,'0.10″',16,white,True,'rm')
    line(599-100*scale,150,599,150,white,3)
    label(359,652,'Moon   /   %.0f milliarcseconds from center'%row.sep,22,gold,True,'mm')
    label(359,690,'Primary light subtracted  ·  central 84 mas masked',19,muted,False,'mm')
    frames.append(im)
for q in [85,78,72,64,57,50,43,36]:
    f=out/'moon.webp'
    frames[0].save(f,save_all=True,append_images=frames[1:],duration=1360,loop=0,method=5,quality=q)
    if f.stat().st_size<147000:break
print('animation',q,f.stat().st_size)
canvas()
label(34,35,'2013 FY27    /    10 DEC 2025',18,ice)
label(32,79,'Did the disks overlap?',36)
label(34,124,'Relative brightness across five Hubble visits',21,white)
a=pd.read_csv('apertures.csv').query('method=="native" and radius==9').iloc[0]
for t in [102,100,98,96]:
    v=165+(102-t)*23
    label(94,v,str(t)+'%',17,muted,False,'rm')
    line(108,v,665,v,grid if t!=100 else '#557389',1 if t!=100 else 2)
for j,tag in enumerate(['Dec 7','Dec 10','Dec 12','Jan 3','Jan 7']):
    v=165+(102-100*a['v'+str(j+1)])*23
    u=145+j*120
    col=gold if j==1 else ice
    line(u,v,u,211,col,3)
    dot(u,v,8,col)
    label(u,331,tag,18,col,True,'mm')
    if j==1:label(u+16,v-2,'−3.15%',19,gold)
label(34,370,'Median of five exposures per visit, 9-pixel aperture',18,muted,False)
line(34,401,686,401)
label(34,438,'Predicted separation with Dec 10 left out',23)
label(34,471,'Six circular fits at 03:41 UTC  ·  bars show 16–84%',18,muted,False)
tab=pd.read_csv('uncertainty.csv')
def xp(k):return 99+float(k)*.5
for i,row in tab.iterrows():
    y0=501+i*19
    label(65,y0,chr(65+i),15,muted,True,'mm')
    line(xp(row.p16_km),y0,xp(row.p84_km),y0,'#6296a8',4)
    dot(xp(row.best_km),y0,5,white)
for k in [0,465,1000]:
    x0=xp(k);col=gold if k==465 else muted
    if k:line(x0,492,x0,610,col if k==465 else grid,2)
    label(x0,627,'465 km overlap' if k==465 else str(k)+' km',17,col,True,'mm')
label(34,660,'Dots mark best fits. Every range allows a miss.',19,white)
label(34,691,'The brightness change could also come from rotation.',18,muted,False)
im.save(out/'passage.webp',quality=90,method=6)
