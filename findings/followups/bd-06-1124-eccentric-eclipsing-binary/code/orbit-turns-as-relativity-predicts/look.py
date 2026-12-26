"""Which eclipses are covered; quality of each; plot."""
import numpy as np,matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as p
P,T0=6.516486,4028.2809;fig,ax=p.subplots(6,1,figsize=(16,20));j=0
for s in(5,32,98,110):
    z=np.load(f's{s}.npz');t=z['t'];bg=z['bg'];f=z['ap2.3'];fp=z['psf'];print(s,len(t),'cadence s',round(np.median(np.diff(t))*86400),'noise ap',1.05*np.median(abs(np.diff(f))),'psf',1.05*np.median(abs(np.diff(fp))))
    for nm,ph in(('pri',0),('sec',.461)):
        for n in np.arange(np.floor((t[0]-T0)/P)-1,(t[-1]-T0)/P+1):
            c=T0+P*(n+ph);m=abs(t-c)<.3
            if t[0]<c<t[-1]:print('  ',nm,int(n),round(c,2),'points',m.sum(),'of',round(.6/np.median(np.diff(t))),'min',round(f[m].min(),4) if m.any() else '','bg max',round(bg[m].max()) if m.any() else '')
    for a in([0] if s!=98 else[0,1,2]):
        m=(t>t[0]+a*26)&(t<t[0]+a*26+27)
        if j<6 and m.sum()>10:ax[j].plot(t[m],f[m],'k.',ms=2);ax[j].plot(t[m],fp[m]-.05,'r.',ms=1);ax[j].set_ylim(.7,1.05);ax[j].set_title(str(s));j+=1
p.tight_layout();p.savefig('look.png',dpi=55)
