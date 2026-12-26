"""Render actual archive pixels and clearly labelled injection comparisons."""
from analyze import D,fitdata,np,pd
from PIL import Image
from matplotlib.figure import Figure
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Arc
from scipy.ndimage import map_coordinates
bg='#071320'
white='#f3f8ff'
muted='#a0b5cf'
cyan='#67efde'
amber='#ffbd70'
steel='#a4baff'
cm=LinearSegmentedColormap.from_list('ink',[bg,'#122746','#234879','#476793','#8d9ecd','#ffe1ac','#fffef8'])
out=D.parents[1]/'assets'/D.name
out.mkdir(exist_ok=True,parents=True)
frames=pd.read_csv(D/'frames.csv')
def canvas():
    return Figure(figsize=(6,6),dpi=170,facecolor=bg)
def finish(fig,size):
    c=FigureCanvasAgg(fig)
    c.draw()
    return Image.fromarray(np.array(c.buffer_rgba())[:,:,:3]).resize((size,size),Image.Resampling.LANCZOS)
def title(fig,x,y,s,color=white,sz=11,weight='normal',ha='left'):
    fig.text(x,y,s,color=color,size=sz,weight=weight,ha=ha,va='center')
def view(key,fake):
    f=next(i for i in frames.itertuples() if i.key==key)
    fac,t,rot=fitdata(f)
    c,b,_=fac.solve(t,fix=0,verbose=True)
    # One brightness scale per survey. Synthetic light is added to the sky-subtracted target.
    pix=(t-b[2])/b[0]
    if fake:pix=pix+(.11/.89)*fac.full(c+fac.dp)
    n=460
    y,x=np.mgrid[-4:4:complex(0,n),-4:4:complex(0,n)]
    xy=np.linalg.solve(rot, np.array([-x.ravel(),y.ravel()]))+c[:,None]+f.n//2
    sky=map_coordinates(pix,xy[::-1],order=3).reshape((n,n))
    fig=canvas()
    ax=fig.add_axes([.05,.125,.90,.74])
    ax.imshow(np.arcsinh(13*sky),extent=(-4,4,-4,4),origin='lower',cmap=cm,
              interpolation='bilinear',vmin=-.12,vmax=np.arcsinh(13))
    ax.set(xlim=(-4,4),ylim=(-3.29,3.29))
    ax.set_xticks([]);ax.set_yticks([])
    for spine in ax.spines.values():spine.set_color('#28425f')
    east,north=rot@fac.dp
    for theta in [0,90,180,270]:
        ax.add_patch(Arc((-east,north),.95,.95,theta1=theta-18,theta2=theta+18,lw=1.3,color=amber))
    ax.plot([-east,-east,2.5],[north-.65,-1.54,-1.54],color=amber,lw=1)
    ax.text(2.5,-1.86,f'{np.hypot(east,north):.2f}″ predicted',ha='center',color=amber,size=11,weight='bold')
    ax.plot([-3.48,-2.48],[-2.82,-2.82],color=white,lw=2)
    ax.text(-2.31,-2.82,'1″',va='center',color=white,size=11)
    ax.text(-3.53,2.72,'N ↑   E ←',color=muted,size=11,va='center')
    ax.text(2.53,2.6,'Known star',color=muted,ha='center',size=11)
    ax.plot([2.60,2.60],[2.38,2.08],color=muted,lw=1)
    title(fig,.052,.944,'ARAWNISIA',cyan,11,'bold')
    title(fig,.052,.897,'SDSS   /   20 Sep 2003   /   i' if key=='Bi' else 'UKIRT   /   19 Aug 2011   /   J',white,11,'bold')
    title(fig,.95,.919,'+11% SIMULATION' if fake else 'OBSERVED',amber if fake else cyan,12,'bold','right')
    title(fig,.05,.077,'Added star at the predicted offset' if fake else 'Looking for the moving neighbour',white,15,'bold')
    title(fig,.05,.032,'Same pixels and stretch within each observed / simulated pair.',muted,9.6)
    return finish(fig,512)
seq=[view(k,v) for k in ['Bi','UKJ'] for v in [False,True]]
seq[0].save(out/'blink.webp',save_all=True,append_images=seq[1:],duration=[2400,1850]*2,loop=0,quality=90,method=6)
fig=canvas()
title(fig,.055,.942,'ARAWNISIA    /    SEVEN BANDS',cyan,10.2,'bold')
title(fig,.055,.866,'Would we see an 11% star?',white,18,'bold')
title(fig,.055,.795,'◆  Target',white,10.5,'bold')
title(fig,.288,.795,'●  No extra star',steel,10.5,'bold')
title(fig,.621,.795,'●  11% injected',amber,10.5,'bold')
ax=fig.add_axes([.175,.203,.778,.535],facecolor=bg)
res=pd.read_csv(D/'results.csv').set_index('key')
inj=pd.read_csv(D/'injections.csv')
keys=['Bg','Br','Bi','Bz','UKJ','UKH','UKK']
yy=[7,6,5,4,2.65,1.65,.65]
for i,(key,y) in enumerate(zip(keys,yy)):
    group=inj[inj.key==key]
    ax.axhline(y,lw=.8,color='#16283e')
    for name,col,off in [('null',steel,.11),('fake11',amber,-.11)]:
        x=100*group[name].values
        a,b,c=np.quantile(x,[.05,.5,.95])
        ax.plot([a,c],[y+off]*2,color=col,lw=5,solid_capstyle='round',alpha=.9)
        ax.plot(b,y+off,'o',color=col,mec=bg,ms=7,mew=.95)
    ax.plot(100*res.loc[key,'fraction'],y,'D',color=white,mec=bg,mew=.9,ms=8)
ax.axhline(3.32,lw=1,color='#41526c')
ax.set_xlim(-5,19);ax.set_ylim(0,7.78)
ax.set_yticks(yy,['SDSS   g','r','i','z','UKIRT   J','H','K'],color=white)
ax.set_xticks([-4,0,4,8,12,16])
ax.tick_params(length=0,labelsize=10.5,pad=5,colors=white)
ax.set_axisbelow(True)
ax.grid(axis='x',color='#263b54',lw=.8)
for s in ax.spines.values():s.set_visible(False)
title(fig,.5,.121,'Fitted share of the pair’s light (%)',white,11,'bold','center')
title(fig,.055,.066,'Bars span the middle 90% of the comparison stars.',muted,10)
title(fig,.055,.03,'Dots mark medians. Negative fits reflect noise and model error.',muted,9.5)
finish(fig,880).save(out/'controls.webp',quality=89,method=6)
