from nanalysis import *
from PIL import Image,ImageFont,ImageDraw
root=Path('../../assets/ecos09-infrared')if Path.cwd().name=='ecos09-infrared' else Path('fig')
root.mkdir(exist_ok=True,parents=True)
C='#7de8df';G='#ffbf78';B='#061120';W='#f4fafe';D='#a2b7cd'
def new():
 global a,p
 a=Image.new('RGB',(1024,1024),B);p=ImageDraw.Draw(a)
def txt(x,y,t,n,c=W,b=False,anchor='lm'):
 p.text((x*2,y*2),str(t),font=ImageFont.truetype('DejaVuSans'+('-Bold' if b else '')+'.ttf',n*2),fill=c,anchor=anchor)
def ln(x,y,r,s,c='#26415b',w=1):p.line((x*2,y*2,r*2,s*2),fill=c,width=w*2)
def tile(v,x,y,width):
 z=np.nan_to_num(v).clip(0,1)
 colors=np.array([[4,10,23],[14,33,62],[36,86,123],[77,157,180],[164,234,223],[255,254,218]])
 rgb=np.stack([np.interp(z,np.linspace(0,1,6),u) for u in colors.T],axis=2)
 a.paste(Image.fromarray(rgb.astype('uint8')).resize((width*2,width*2),Image.Resampling.BICUBIC),(2*x,2*y))
def fin():return a.resize((512,512),Image.Resampling.LANCZOS)
def still():
 new();txt(24,27,'EUCLID    /    NISP     •     13 VISITS',13,C,True)
 txt(24,63,'The infrared track',30,W,True)
 s=pd.read_csv('summary.csv')
 q=pd.read_csv('ap30.csv');m=q.to_numpy()[:,2:]*1e-5;b=np.hypot(q.east,q.north)*.3>=2
 m-=np.median(m[b],axis=0)
 for j,tag in enumerate('YJH'):
  x=24+j*158
  z=np.median(m[:,[k.endswith(tag) for k in q.columns[2:]]],axis=1)
  r=np.zeros((47,47));r[23-q.north,23-q.east]=z
  tile(.14+r[14:33,14:33]/.16,x,97,146)
  txt(x,261,tag,18,W,True)
  txt(x+146,261,'%.2f ×'%s.loc[(s.radius==.3)&(s['sample']==tag),'score'].iloc[0],15,C,True,'rm')
 txt(24,294,'Signal relative to local scatter',17,W,True)
 for j,r in enumerate(s[s['sample']=='all'].itertuples()):
  y=327+j*28
  txt(24,y,'%.2f″'%r.radius,14,D);ln(92,y,421,y,'#152c44',10)
  ln(92,y,92+39*r.score,y,C if j==0 else G if j==2 else '#4f8eaf',10)
  txt(486,y,'%.2f'%r.score,15,W,True,'rm')
 txt(24,475,'Aperture radius varies. The predicted track stays fixed.',13,D)
 txt(24,495,'Each image spans 5.7″. North is up and east is left.',13,D)
 fin().save(root/'signal.webp',quality=93)
def blink():
 out=[];ids=[4880,4884,4888]
 e=epi.loc[ids];c=e.loc[4884];ctr=np.array([c.ra,c.dec]);scl=np.array([3598.8,3600.])
 g=np.linspace(3.8,-3.8,153);x,y=np.meshgrid(g,g)
 for j,i in enumerate(ids):
  f=Path('vis',str(i));v=json.load(open(f.with_suffix('.json')));im=np.load(f.with_suffix('.npy'))
  w=WCS(fits.Header.fromfile(f.with_suffix('.hdr')))
  pix=w.all_world2pix(ctr+np.c_[x.ravel(),y.ravel()]/scl,0)
  ij=(pix-[int(v['x'])-v['width'],int(v['y'])-v['width']]).T[::-1]
  r=map_coordinates(im,ij,order=1,cval=0).reshape(x.shape)
  dx,dy=(e.loc[i,['ra','dec']].to_numpy()-ctr)*scl
  new();txt(21,24,'EUCLID    /    VIS',14,C,True);txt(491,24,Time(v['vis'],format='mjd').iso[8:10]+' NOV 2024  UT',14,D,True,'rm')
  txt(21,58,'ECOS09',28,W,True);txt(490,57,Time(v['vis'],format='mjd').iso[11:16],22,G,True,'rm')
  tile(.15+np.arcsinh(gaussian_filter(r,.75)/.004)/2.6,61,82,390)
  px=256-dx*390/7.6;py=277-dy*390/7.6
  for sign in (-1,1):
   ln(px+sign*19,py,px+sign*32,py,G,2)
  ln(74,451,125,451,W,2);txt(100,440,'1″',14,W,True,'mm')
  txt(22,491,'Fixed sky   •   Predicted position in gold',14,D);txt(488,491,f'{i}',14,C,True,'rm')
  out.append(fin())
 out[0].save(root/'vis.webp',save_all=True,append_images=out[1:],duration=[850,850,1250],quality=73,loop=0)
if __name__=='__main__':still();blink()
