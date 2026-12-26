"""Two real March 2024 exposures on a common grid and an independent archival comparison."""
import sys,os
from pathlib import Path
import pandas as pd,numpy as np
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image, ImageFont, ImageDraw
from matplotlib.colors import LinearSegmentedColormap
from matplotlib import font_manager as fm
out=Path(sys.argv[1]).resolve()
out.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parent)
q=pd.read_csv('images.csv').query('not record')
mid=q[['ra0','dec0']].values[:2].mean(0)
pred=(q[['ra0','dec0']].values[:2]-mid)*[3600*np.cos(np.deg2rad(mid[1])),3600]
def font(n,b=False):
 return ImageFont.truetype(fm.findfont(fm.FontProperties(family='DejaVu Sans',weight='bold' if b else 'normal')),n)
bg='#060e20';white='#eff6ff';mint='#74ffdf';gold='#ffd487';muted='#aec4df'
def put(d,xy,t,n,c=white,b=False,anchor='la'):
 d.text(xy,t,font=font(n,b),fill=c,anchor=anchor)
def tile(a,w,smooth=1.1):
 cm=LinearSegmentedColormap.from_list('sky',['#050819','#0d1731','#273758','#7086ad','#b7eff5','#fff5cc'])
 v=gaussian_filter(a,smooth)
 x=(v-np.nanmedian(v))/(1.4826*np.nanmedian(abs(v-np.nanmedian(v))))
 im=Image.fromarray(cm(np.clip(np.arcsinh((x+1.50)/2.5)/2.54,0,1),bytes=True)[:,:,:3])
 return im.resize((w,w),Image.Resampling.BICUBIC)
def mark(d,x,y,r,col=gold):
 for i in range(4):d.arc((x-r,y-r,x+r,y+r),i*90+21,i*90+69,fill=col,width=3)
movie=[]
for j in range(2):
    field=np.loadtxt('field%d.csv'%j,delimiter=',')
    width=748
    a=tile(field,width,1.13)
    d=ImageDraw.Draw(a)
    x,y=width/2-pred[j]*width/69.3
    mark(d,x,y,33)
    d.rounded_rectangle((19,19,296,108),15,fill=bg)
    put(d,(37,28),'2021 DR15',31,white,True)
    put(d,(38,73),['18 MAR 2024   •   VR','19 MAR 2024   •   VR'][j],19,mint,True)
    d.rounded_rectangle((18,657,300,729),12,fill=bg)
    put(d,(37,666),'CTIO   /   DECam',20,mint,True)
    put(d,(37,694),'NORTH ↑     EAST ←',19,white,True)
    d.rounded_rectangle((574,655,730,729),10,fill=bg)
    put(d,(652,679),'10 arcsec',18,white,True,'mm')
    d.line((598,704,706,704),white,4)
    inset=map_coordinates(field,np.mgrid[-23:24,-23:24]+(115-pred[j][::-1]/.30)[:,None,None],order=1)
    d.rounded_rectangle((511,19,729,237),12,fill=bg,outline=gold,width=2)
    a.paste(tile(inset,202,1.12),(519,27))
    mark(d,620,128,34)
    d.rounded_rectangle((551,211,689,246),7,fill=bg)
    put(d,(620,228),'14″ detail',18,gold,True,'mm')
    movie.append(a)
for quality in [88,80,75,68,58,50]:
    f=out/'blink.webp'
    movie[0].save(f,save_all=True,append_images=movie[1:],duration=1400,loop=0,quality=quality,method=6)
    if f.stat().st_size<149000:break
print('blink',f.stat().st_size)
im=Image.new('RGB',(1020,992),bg)
d=ImageDraw.Draw(im)
put(d,(43,31),'2021 DR15     /     CERRO TOLOLO                                      N ↑   E ←',21,mint,True)
put(d,(41,78),'Three nights on the predicted path',45,white,True)
put(d,(43,152),'DECam    •    2024 exposures centered on the orbit prediction',23,muted)
t=pd.read_csv('patches.csv')
from subtract import check
residuals=check(False)
for j,k in enumerate(q.key):
    left=43+j*317
    put(d,(left+150,219),['18 MAR   /   VR','19 MAR   /   VR','01 APR   /   i' if q.band.iloc[-1]=='i' else '01 APR   /   r'][j],23,gold,True,'mm')
    a=t[k].values.reshape(71,71)
    im.paste(tile(a,300,1.15),(left,248))
    mark(d,left+150,398,36)
    earlier=residuals[j]
    im.paste(tile(earlier,300,1.15),(left,634))
    mark(d,left+150,784,36,gold)
put(d,(43,579),'After subtracting the same sky from a different night',23,muted)
put(d,(43,949),'18.7″ fields    •    Display stretches vary by panel    •    Gold marks the prediction',19,muted)
for quality in [90,82,74,65,57]:
    f=out/'nights.webp';im.save(f,quality=quality,method=6)
    if f.stat().st_size<149000:break
print('comparison',f.stat().st_size)
