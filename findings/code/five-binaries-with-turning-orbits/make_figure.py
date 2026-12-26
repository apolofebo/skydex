"""python3 make_figure.py OUT.webp   (needs numpy, matplotlib, Pillow)"""
import sys,io; sys.dont_write_bytecode=True
import numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image; from turning import *
plt.rcParams.update({'font.size':15,'axes.spines.top':False,'axes.spines.right':False,'font.family':'DejaVu Sans'})
C={'ZTF':'#1f5fa8','TESS':'#d9730d','Gaia':'#5c5c5c'}; MK={'ZTF':'o','TESS':'s','Gaia':'^'}
SHORT={'g2005':'Gaia DR3 2005611…','j2009':'ZTF J200905','j1937':'ZTF J193719','j2202':'ZTF J220228','j1939':'ZTF J193906'}
fig,ax=plt.subplots(4,2,figsize=(10,14.4)); ph=[r for r in rows('eclipse_photometry.csv') if r['star']=='g2005' and r['survey']=='ZTF r']; P=float(SH['g2005']['period_d'])
for a,e,t in ((ax[0,0],'main','Main eclipse'),(ax[0,1],'second','Second eclipse')):
    c=par('g2005',e)[0]
    for lo,hi,col,l in ((2018,2019,'#1f2f4f','2018'),(2023,2025,'#e08a1e','2023-24')):
        q=[(wrap((float(r['mjd'])-TREF)/P-c)*P*24,float(r['mag_below_normal'])) for r in ph if lo<=year(float(r['mjd']))<hi]; q=[x for x in q if abs(x[0])<(2.35 if x[0]<0 and e=='second' else 4)]
        a.plot([x[0] for x in q],[x[1] for x in q],'.',ms=8,color=col,label=l)
    a.set_ylim(.56,-.05); a.set_xlim(-4,4); a.set_title(t,fontsize=16,loc='left'); a.set_xlabel('Hours, fixed clock'); a.grid(alpha=.25)
ax[0,0].set_ylabel('Magnitudes fainter'); ax[0,0].legend(frameon=False,fontsize=14,loc='lower left',handletextpad=.1,borderpad=.1)
T=rows('eclipse_times.csv'); R={r['key']:r for r in rows('results.csv')}
for a,s in zip(ax.ravel()[2:7],SH):
    z=[r for r in T if r['star']==s and r['interval_min']]; X=[((float(r['year'])),float(r['interval_min']),float(r['interval_error']),r['survey']) for r in z]
    Z=[x for x in X if x[3]=='ZTF']; w=[1/x[2]**2 for x in Z]; a0,b,_=line([x[0]-2021 for x in Z],[x[1] for x in Z],w); y0=a0+b*(2018-2021)
    xx=np.array([2016.8,2025.1]); a.plot(xx,a0+b*(xx-2021)-y0,'-',lw=1.2,color=C['ZTF'],alpha=.6); a.axhline(0,color='#999',lw=1,ls=':')
    for v in ('Gaia','ZTF','TESS'):
        q=[x for x in X if x[3]==v]; a.errorbar([x[0] for x in q],[x[1]-y0 for x in q],yerr=[x[2] for x in q],fmt=MK[v],color=C[v],ms=9 if v!='TESS' else 7,mfc=C[v] if v!='TESS' else 'white',mew=2,lw=1.5,zorder=3 if v!='TESS' else 4)
    a.set_title(SHORT[s],fontsize=16,loc='left'); a.grid(alpha=.25); a.set_xlim(2016.5,2025.3); a.set_xticks([2018,2020,2022,2024]); a.text(.97,.9,'\u2212%.0f min per year'%-float(R[s]['ZTF_rate']),transform=a.transAxes,ha='right',fontsize=14)
    a.set_ylim((-175,45) if s=='g2005' else (-95,28))
for i in (1,2,3): ax[i,0].set_ylabel('Change of gap (min)')
a=ax[3,1]; a.axis('off')
for i,(v,t) in enumerate((('ZTF','ZTF, one point per year'),('TESS','TESS, one point per sector'),('Gaia','Gaia, 2014 to 2020'))): a.plot([.05],[.82-.2*i],MK[v],color=C[v],ms=11,mfc=C[v] if v!='TESS' else 'white',mew=2,transform=a.transAxes,clip_on=False); a.text(.13,.82-.2*i,t,transform=a.transAxes,va='center')
a.plot([.01,.09],[.22,.22],color='#999',lw=1.5,ls=':',transform=a.transAxes); a.text(.13,.22,'no change',transform=a.transAxes,va='center'); a.plot([.01,.09],[.05,.05],color=C['ZTF'],lw=1.5,alpha=.7,transform=a.transAxes); a.text(.13,.05,'straight line through ZTF',transform=a.transAxes,va='center'); a.set_xlim(0,1); a.set_ylim(0,1)
fig.text(.02,.972,'One star, two dates: its eclipses move in opposite directions',fontsize=17,weight='bold'); fig.text(.02,.733,'Time from the main to the second eclipse, five stars',fontsize=17,weight='bold')
Y0=[.795,.535,.29,.045]; H=[.135,.165,.165,.165]
for i in range(4):
    for j in range(2): ax[i,j].set_position([.115+.475*j,Y0[i],.385,H[i]])
b=io.BytesIO(); fig.savefig(b,dpi=100); im=Image.open(b).convert('RGB'); im.save(sys.argv[1],'WEBP',quality=82,method=6); im.save(sys.argv[1].replace('.webp','.png')) if len(sys.argv)>2 else None
