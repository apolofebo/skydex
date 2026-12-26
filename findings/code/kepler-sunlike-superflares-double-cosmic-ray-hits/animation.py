import sys; sys.path.insert(0,'.')
import numpy as np, pandas as pd, star_image_model as loc, io, warnings; warnings.filterwarnings('ignore')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
BG='#191919'; TX='#efefef'; T2='#9c9c9c'; BL='#338ced'; OR='#e76624'; GR='#383838'
plt.rcParams.update({'font.family':'DejaVu Sans','figure.facecolor':BG,'axes.facecolor':BG,'text.color':TX,'axes.labelcolor':T2,'xtick.color':T2,'ytick.color':T2,'axes.edgecolor':GR})
F=pd.read_parquet('pf_match.parquet'); want={4:('Listed as a superflare','KIC 1849398, 27 July 2010',OR),158:('A real flare','KIC 3525734, 26 July 2009',BL)}
D={}
for h,m,fl,er,cr in loc.records('./tpf/pf.bin'):
    i=int(h['id'])
    if i not in want: continue
    kp=int(F.loc[i].pair-h['cad0']+loc.PRE); q=np.r_[fl[kp-12:kp-2],fl[kp+7:kp+17]]; base=np.nanmedian(q,0); s=slice(kp-5,kp+10); X=fl[s]-base; ap=(m&2)>0; lc=np.array([np.nansum(x[ap]) for x in X])/np.nansum(base[ap])*100; print(i,h['time'][kp],X.shape,lc.round(3), 'peak',np.nanmax(X[5]).round(1)); D[i]=(X,base,ap,lc,h['time'][s])
def cm(c): return LinearSegmentedColormap.from_list('a',['#0d0d0d','#262626',c,'#ffffff'],N=128)
N=15; frames=[]; order=list(range(N))
for k in order:
    fig=plt.figure(figsize=(9.6,6.6),dpi=100)
    for r,(i,(ti,sub,c)) in enumerate(want.items()):
        X,base,ap,lc,t=D[i]; y0=.545-.455*r
        fig.text(.035,y0+.345,ti,fontsize=15,weight='bold',color=TX); fig.text(.035,y0+.312,sub,fontsize=10.5,color=T2)
        a=fig.add_axes([.035,y0,.20,.265]); a.imshow(np.nan_to_num(base),cmap='gray',origin='lower',vmin=0,vmax=np.nanmax(base)); a.set_title('the star itself',fontsize=10.5,color=T2,pad=4)
        b=fig.add_axes([.255,y0,.20,.265]); mx=np.nanmax(X[5:7])*1.0; b.imshow(np.nan_to_num(X[5:7].mean(0) if k==N-1 else X[k]),cmap=cm(c),origin='lower',vmin=0,vmax=mx); b.set_title('extra light at its peak' if k==N-1 else 'extra light',fontsize=10.5,color=T2,pad=4)
        for z in (a,b):
            z.set_xticks(np.arange(-.5,X.shape[2]),minor=True); z.set_yticks(np.arange(-.5,X.shape[1]),minor=True); z.grid(which='minor',color='#191919',lw=1.2); z.set_xticks([]); z.set_yticks([]); z.tick_params(which='both',length=0)
            for s in z.spines.values(): s.set_visible(False)
            z.set_aspect('equal')
        l=fig.add_axes([.535,y0+.015,.435,.29]); hr=(np.arange(N)-5)*.4904; l.axhline(0,color=GR,lw=1); l.plot(hr[:k+1],lc[:k+1],color=c,lw=2); l.plot(hr[:k+1],lc[:k+1],'o',color=c,ms=6,mec=BG,mew=1.2); l.plot(hr[k],lc[k],'o',color=TX,ms=8,mec=BG,mew=1.2)
        l.set_xlim(hr[0]-.2,hr[-1]+.2); l.set_ylim(min(-.2*max(lc),min(lc)*1.25),max(lc)*1.18); l.spines[['top','right']].set_visible(False); l.set_ylabel('extra light (% of star)',fontsize=9.5); l.tick_params(labelsize=9,length=0); l.grid(axis='y',color='#262626',lw=.8)
        if r==1: l.set_xlabel('hours from the first bright reading',fontsize=9.5)
        if k>=8: l.text(hr[7]+.25,max(lc)*.78,('one pixel, two readings,\nthen nothing' if r==0 else 'the whole star brightens,\nthen fades'),fontsize=11,color=TX)
    buf=io.BytesIO(); fig.savefig(buf,format='png'); plt.close(fig); frames.append(Image.open(buf).convert('RGB'))
dur=[260]*4+[700,900,900,600]+[330]*6+[2600]
frames[0].save('fig/pixels.webp',save_all=True,append_images=frames[1:],duration=dur,loop=0,quality=62,method=6); frames[-1].save('fig/pixels_last.png'); frames[6].save('fig/pixels_f6.png')
import os; print(os.path.getsize('fig/pixels.webp'))
