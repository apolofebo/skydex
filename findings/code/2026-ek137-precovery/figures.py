"""Render telescope measurements. No pixels injected."""
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
from pairs import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Circle
from PIL import Image
from io import BytesIO
cmap=LinearSegmentedColormap.from_list('frost',['#030713','#0b1830','#193f64','#327f99','#8cd8d8','#fffce4','#fff2ca'])
ink='#eaf2f9';gray='#a3b4c8';gold='#ffc176';cyan='#7fe3dd';bg='#07111f'
def data():
 first=d[d.date<'2010-03']
 # Common WCS, 79.2 arcsec, centered midway between the two nights.
 ca,cd=first.groupby('date')[['ra_both','dec_both']].mean().mean()
 u,v=np.meshgrid(np.arange(-198,199)*-.20,np.arange(-198,199)*-.20)
 arr=[];locations=[]
 for o in first.itertuples():
  q,w=stamp(o)
  x,y=w.all_world2pix(ca+u/(3600*np.cos(np.radians(cd))),cd+v/3600,0)
  im=map_coordinates(q,[y,x],order=1,cval=np.nan)
  arr.append((im-np.nanmedian(im))/(1.4826*np.nanmedian(abs(im-np.nanmedian(im)))))
  locations.append([(o.ra_both-ca)*3600*np.cos(np.radians(cd)),(o.dec_both-cd)*3600])
 print('unmasked fraction',np.mean(np.isfinite(arr),axis=(1,2)))
 np.savez_compressed('february.npz',sky=np.array(arr,dtype='f4'),positions=np.array(locations))
def blink():
 a=np.load('february.npz')
 s=a['sky'];loc=a['positions']
 frames=[]
 for j,(q,pos,title) in enumerate([(s[0],loc[0],'7 FEB 2010   /   i'),(np.nanmean(s[1:],axis=0),loc[1:].mean(0),'8 FEB 2010   /   g')]):
  fig=plt.figure(figsize=(7,7),dpi=100,facecolor=bg)
  ax=fig.add_axes([0,0,1,1]);ax.set_axis_off()
  ax.imshow(np.arcsinh(np.maximum(q+1.3,0)/2.7),origin='upper',cmap=cmap,vmin=0,vmax=2.3,interpolation='bilinear',extent=(39.7,-39.7,-39.7,39.7))
  ax.add_patch(Circle(pos,2.65,ec=gold,fc='none',lw=1.35))
  a1=dict(color=ink,fontsize=12,fontweight=500,ha='left',va='top',bbox={'fc':bg,'ec':'none','pad':5,'alpha':.86})
  ax.text(.036,.961,title,transform=ax.transAxes,**a1)
  ax.plot([-24,-34],[-34,-34],c=ink,lw=2.0);ax.text(-29,-32.9,'10″',color=ink,ha='center',fontsize=11)
  fig.canvas.draw();frames.append(Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[:,:,:3].copy()))
  plt.close(fig)
 frames[0].save('EK137-February.webp',save_all=True,append_images=frames[1:],loop=0,duration=1750,quality=93)
def summary():
 fg=(np.load('veto.npz') if Path('veto.npz').exists() else {k:np.loadtxt(k+'.csv',delimiter=',') for k in ['basic', 'wide']})['basic']
 fig=plt.figure(figsize=(13.2,8.7),dpi=120,facecolor=bg)
 def label(x,y,s,size,c=ink,wt=400):fig.text(x,y,s,fontsize=size,color=c,fontweight=wt,ha='left',va='center')
 label(.052,.939,'2026 EK137   /   PAN-STARRS 1',13,cyan,600)
 label(.052,.874,'Faint light along the predicted path of 2026 EK137',26,ink,600)
 label(.052,.818,'The forecast uses only DECam and Rubin observations from 2018 onward.',14,gray)
 for j,(tag,sl) in enumerate([('2010–2012',dates<'2013'),('2013–2014',dates>='2013'),('Combined',dates!='')]):
  ix=sl&(fg[:,0]<=3)
  a=im[ix].clip(-4,4).groupby(level=0).mean()
  arr=a.mean().where(a.count()>=.7*len(a)).values.reshape((41,41))
  ax=fig.add_axes([.052+j*.309,.376,.28,.356])
  ax.imshow(arr,origin='upper',extent=(5.125,-5.125,-5.125,5.125),cmap=cmap,interpolation='bicubic',vmin=-1.1,vmax=2.4)
  ax.add_patch(Circle((0,0),1.2,ec=gold,fc='none',lw=1.25))
  ax.set_axis_off();ax.set_title(tag+'   ·   '+str(len(a))+' nights',color=ink,fontsize=14,pad=12)
  ax.plot([-2.4,-4.4],[-4.24,-4.24],color=ink,lw=1.7);ax.text(-3.4,-3.99,'2″',ha='center',color=ink,fontsize=10)
 label(.055,.329,'Gold rings mark the forecast. Each map weights nights equally and shows cells with at least 70% coverage.',12,gray)
 ax=fig.add_axes([.06,.138,.875,.111],facecolor=bg)
 v=spat.clip(-4,4).where(fg<=3).groupby(level=0).mean()
 b=v.mean().where(v.count()>=.9*v.center.count());p=b.iloc[1:].dropna()
 ax.scatter(p,np.random.default_rng(42).uniform(-.13,.13,len(p)),s=20,c='#7aa2b7',alpha=.72,lw=0)
 ax.scatter([b.center],[0],c=gold,marker='D',s=85)
 ax.text(b.center,.28,'EK137  %.2f'%b.center,fontsize=13,ha='center',color=gold,weight=600)
 ax.text(0,.28,str(len(p))+' shifted paths',color=ink,fontsize=13,ha='center')
 ax.set_xlim(-.76,2.12);ax.set_ylim(-.26,.56)
 ax.spines[['left','right','top']].set_visible(False);ax.spines['bottom'].set_color('#436075')
 ax.set_yticks([]);ax.tick_params(colors=gray,labelsize=11)
 label(.06,.053,'Mean clipped response over 19 nights after foreground masking  ·  local scatter units',12,ink)
 fig.savefig('EK137-evidence.png',facecolor=bg);plt.close(fig)
if __name__=='__main__':
 import sys
 if '--blink' in sys.argv:data();blink()
 summary()
 Image.open('EK137-evidence.png').convert('RGB').save('stacks.webp',quality=88,method=6)
