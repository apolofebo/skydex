# ASAS-SN V3 light curve of the G 15.4 star (aperture 12 arcsec: both stars). Night means of excess flux over each camera+field level; runs of bright nights; the mirror image (faint runs) = false-alarm control.
import csv,numpy as np
from astropy.time import Time
R=[r for r in csv.DictReader(l for l in open('data/lc_94386199.csv') if l[0]!='#')]
R=[r for r in R if r['flux'] and (int(r['quality'])&0x617)==0 and float(r['flux_err'])>0 and float(r['flux_err'])<0.5]
t=np.array([float(r['bjd']) for r in R]); f=np.array([float(r['flux']) for r in R]); e=np.array([float(r['flux_err']) for r in R]); b=np.array([r['band'] for r in R]); k=np.array([r['camera']+r['field'] for r in R])
y=np.zeros(len(t))
for u in np.unique(k):
    j=np.where(k==u)[0]; j=j[np.argsort(t[j])]
    for i in j:
        w=j[(abs(t[j]-t[i])<200)]; y[i]=f[i]-np.median(f[w])
    s=1.4826*np.median(abs(y[j])); m=np.median(e[j]); e[j]*=max(1,s/m); print(u,len(j),'level %.3f mJy  scatter %.3f  mean err %.3f'%(np.median(f[j]),s,m))
n=np.floor(t-0.3); N=[]
for d in np.unique(n):
    j=n==d; w=1/e[j]**2; m=np.sum(w*y[j])/w.sum(); med=np.median(y[j]); N.append((np.average(t[j],weights=w),m,w.sum()**-.5,med,j.sum(),(b[j]=='V').mean()))
N=np.array(N); np.savetxt('asas_nights.csv',N,delimiter=',',header='bjd,excess_mJy,err,median_excess,n,frac_V',comments='',fmt='%.5f')
sn=N[:,1]/N[:,2]; core=abs(sn)<5; sc=1.4826*np.median(abs(sn-np.median(sn))); print('nights',len(N),'span',N[0,0],N[-1,0],'robust scatter of S/N',sc,'median night err',np.median(N[:,2]))
def runs(sig,name,thr=5):
    s=sig*sn/sc; g=(s>thr)&(sig*N[:,3]>0.0)&(sig*N[:,1]>0.25); i=np.where(g)[0]; out=[]
    for x in i:
        if out and N[x,0]-N[out[-1][-1],0]<=6: out[-1].append(x)
        else: out.append([x])
    print(name,len(out),'runs from',len(i),'nights')
    for o in out:
        a,z=o[0],o[-1]; lo=N[a-1,0] if a else np.nan; hi=N[z+1,0] if z+1<len(N) else np.nan; p=max(o,key=lambda q:sig*N[q,1])
        print('  %s to %s  n=%2d span %.1f d (<%.1f)  last quiet %.1f d before, next quiet %.1f d after  peak %+.2f mJy = %.2f mag on %s S/N %.0f %s'%(Time(N[a,0],format='jd').iso[:10],Time(N[z,0],format='jd').iso[:10],len(o),N[z,0]-N[a,0],hi-lo,N[a,0]-lo,hi-N[z,0],N[p,1],16.4-2.5*np.log10(abs(N[p,1])*1000/1000),Time(N[p,0],format='jd').iso[:10],s[p],'V' if N[p,5]>.5 else 'g'))
    return out
if __name__=='__main__':
    o=runs(1,'BRIGHT'); runs(-1,'FAINT (control)'); runs(1,'BRIGHT 4 sigma',4); runs(-1,'FAINT 4 sigma',4)
