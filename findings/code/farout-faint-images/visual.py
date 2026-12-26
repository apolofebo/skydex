"""Show the two registered fields and the empirical control responses."""
from replay import *
from PIL import Image,ImageDraw,ImageFont
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import gaussian_filter
import sys
out=Path('../../assets/farout-faint-images')
out.mkdir(exist_ok=True,parents=True)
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
t=im[~im.record].reset_index(drop=True)
def save(f,name):
    for qual in [90,82,74,65,56]:
        f.save(out/name,method=6,quality=qual)
        if (out/name).stat().st_size<148000:break
    print(name,(out/name).stat().st_size)
a=Image.new('RGB',(935,1044),bg)
d=ImageDraw.Draw(a)
put(d,(40,26),'2018 VG18     /     FAROUT                                            N ↑   E ←',22,mint,True)
put(d,(38,69),'Two faint signals on Farout’s path',43,white,True)
for i,k in enumerate(t.k):
    x=40+i*435
    put(d,(x+210,161),['02 FEB 2019   /   VR','29 JAN 2024   /   i'][i],23,gold,True,'mm')
    for j,s in enumerate(['-stamp','-ps1']):
        v=np.loadtxt(k+s+'.csv',delimiter=',')
        y=[195,626][j]
        a.paste(tile(v,360,1.1),(x+30,y))
        mark(d,x+210,y+180,42,gold if not j else muted)
put(d,(467,586),'Same fields in earlier Pan-STARRS r images',24,muted,True,'mm')
put(d,(467,1015),'16″ fields   •   Circles mark predictions   •   Brightness scales differ',21,muted,False,'mm')
save(a,'fields.webp')
# Scatter in the two measured standardized responses. Highlight the thresholds, not the object.
p=read(t.k,'')
a=Image.new('RGB',(950,975),bg)
d=ImageDraw.Draw(a)
put(d,(50,31),'DECam    /    12,394 OFFSET PATHS',23,mint,True)
put(d,(48,79),'Which signals count as a match?',43,white,True)
put(d,(50,151),'Only two paths score as high on both nights.',25,muted)
def xy(x,y):return (142+(x+4)*71,720-(y+4)*46)
for v in [-4,-2,0,2,4,6]:
    d.line([xy(-4,v),xy(6,v)],'#293b54',2)
    d.line([xy(v,-4),xy(v,6)],'#293b54',2)
    put(d,(xy(v,0)[0],747),str(v),20,muted,False,'mm')
    put(d,(115,xy(0,v)[1]),str(v),20,muted,False,'mm')
put(d,(143,222),'2024 score ↑',22,white,True)
put(d,(851,783),'2019 score →',22,white,True,'ra')
for u,v in p[:,1:].T:
    if -4<=u<=6 and -4<=v<=6:
        x,y=xy(u,v)
        d.ellipse((x-1,y-1,x+1,y+1),'#6587a7')
u,v=p[:,0]
d.line([xy(u+v-6,6),xy(6,u+v-6)],mint,3)
d.line([xy(u,6),xy(u,v),xy(6,v)],gold,4)
x,y=xy(u,v)
d.ellipse((x-11,y-11,x+11,y+11),gold,bg,3)
put(d,(x-117,y-27),'Farout',22,gold,True,'mm')
put(d,(55,844),'2 paths meet both thresholds',25,gold,True)
put(d,(55,886),'321 reach the same mean score or higher',25,mint,True)
put(d,(55,933),'Axes clipped for display. Counts include all valid offsets.',20,muted)
save(a,'ranks.webp')
