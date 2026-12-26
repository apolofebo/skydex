"""Check of the wave formula on well-measured pairs of hot stars: TESS cutouts, simple apertures, same sine fit as for AY Mus."""
import numpy as np,requests,zipfile,io,json,os
from astropy.io import fits
# name: ra, dec, period, masses, radii (suns), temperatures: textbook values (Torres, Andersen & Gimenez 2010 and RX Her: Jeffreys 1980)
S={'AR Aur':(79.5772,33.7674,4.134696,2.48,2.29,1.781,1.816,10950,10350),'RX Her':(277.6640,12.6107,1.7785724,2.75,2.33,2.44,1.96,11100,9760),'V451 Oph':(277.3110,10.8919,2.19659,2.769,2.351,2.642,2.029,10800,9800),
 'chi2 Hya':(166.4900,-27.2878,2.267701,3.605,2.632,4.390,2.159,11750,11100),'IQ Per':(59.9358,48.1525,1.7435698,3.504,1.730,2.445,1.499,12300,7700),'V624 Her':(266.0719,14.4101,3.894977,2.277,1.876,3.031,2.210,8150,7950),'HD 23642':(56.8727,24.2883,2.46113,2.19,1.55,1.77,1.57,9750,7600),'EE Peg':(325.0078,9.1847,2.628214,2.151,1.332,2.090,1.312,8700,6450),'WW Aur':(98.1133,32.4548,2.525019,1.964,1.814,1.927,1.841,7960,7670)}
sb=lambda T:1/(np.exp(14388/(.8*T))-1)
def predict(P,M1,M2,R1,R2,T1,T2):
    a=4.2083*P**(2/3)*(M1+M2)**(1/3);r1,r2=R1/a,R2/a;b=sb(T2)/sb(T1);f1=1/(1+b*(R2/R1)**2);f2=1-f1;q=M2/M1
    band=lambda T:14388/(.8*T)/(1-np.exp(-14388/(.8*T)))/4
    e=1.12*1.086e3*(f1*q*r1**3+f2/q*r2**3);L=lambda T,R:T**4*R*R;l=L(T2,R2)/L(T1,R1)
    h=1.086e3*(2/3)*.18*(f1*r1**2*l*band(T1)+f2*r2**2/l*band(T2));return e,h,r1,r2,(2-0)
def place(n):
    x=requests.get('https://cds.unistra.fr/cgi-bin/nph-sesame/-oI/SNV?'+n.replace(' ','+'),timeout=60).text;j=[l for l in x.split('\n') if l.startswith('%J ')][0].split();return float(j[1]),float(j[2])
def cut(n,ra,de):
    f=f'k_{n.replace(" ","")}.npz'
    if os.path.exists(f):return dict(np.load(f))
    if ra==0:ra,de=place(n)
    s=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/sector',params=dict(ra=ra,dec=de),timeout=100).json()['results'];sec=[int(x['sector']) for x in s if int(x['sector'])<1000];print(n,sec,flush=True);o={}
    for k in sec[-3:-1] if len(sec)>2 else sec:
        z=requests.get('https://mast.stsci.edu/tesscut/api/v0.1/astrocut',params=dict(ra=ra,dec=de,y=25,x=25,sector=k),timeout=300);zz=zipfile.ZipFile(io.BytesIO(z.content));h=fits.open(io.BytesIO(zz.read(zz.namelist()[0])));d=h[1].data;g=d['QUALITY']==0;o[f't{k}']=d['TIME'][g]+56999.5;o[f'f{k}']=d['FLUX'][g].astype('f4')
    np.savez(f,**o);return o
def lc(t,F,R=4.5):
    y,x=np.indices(F.shape[1:]);m=np.nanmedian(F,0);r=np.hypot(x-12,y-12);b=np.nanmedian(np.where(m<np.nanpercentile(m,20),F,np.nan),axis=(1,2));f=np.nansum(np.where(r<R,F-b[:,None,None],0),axis=(1,2));return t,f/np.nanmedian(f)
def wave(t,f,P,ecl):
    g=np.isfinite(f);t,f=t[g],f[g];P0=P;lo=np.argsort(f)[:max(5,len(f)//200)]
    # date of the deeper eclipse from the data
    T=max(np.linspace(0,P,800),key=lambda c:-np.median(f[abs((t-t[0]-c+P/2)%P-P/2)<.02*P]))+t[0];h=abs((2*(t-T)/P+.5)%1-.5)/2;g=h>ecl;t,f=t[g],f[g]
    A=[];gap=np.where(np.diff(t)>1)[0];ed=np.r_[t[0]-1,(t[gap]+t[gap+1])/2,t[-1]+1]
    for a,b in zip(ed[:-1],ed[1:]):
        q=(t>a)&(t<b)
        if q.sum()<60:continue
        z=(t-t[q].mean())/(np.ptp(t[q])/2)
        for k in range(max(2,int(np.ptp(t[q])/3))+1):A.append(np.where(q,np.polynomial.legendre.Legendre.basis(k)(np.clip(z,-1,1)),0))
    w=2*np.pi*(t-T)/P;B=np.array(A+[np.cos(w),np.sin(w),np.cos(2*w),np.sin(2*w)]).T;y=-1086*(f-1);ok=B[:,:-4].any(1)
    for _ in range(8):
        b=np.linalg.lstsq(B[ok],y[ok],rcond=None)[0];r=y-B@b;s=1.4826*np.median(abs(r[ok]));ok&=abs(r)<4*s
    return b[-4:],s
if __name__=='__main__':
    out={}
    for n,(ra,de,P,*st) in S.items():
        try:
            e,h,r1,r2,_=predict(P,*st);c=cut(n,ra,de);ecl=np.arcsin(min(1,r1+r2))/2/np.pi+.008
            for k in [x[1:] for x in c if x[0]=='t']:
                v=[wave(*lc(c['t'+k],c['f'+k],R),P,ecl) for R in(3.5,5.5)];print(n,k,'r %.3f %.3f expected stretch %.2f heating %.2f net %.2f | measured'%(r1,r2,e,h,e-h),[x[0].round(2).tolist() for x in v],'noise %.2f'%v[0][1],'ratio %.2f'%(v[0][0][2]/(e-h)),flush=True);out[n+' '+k]=[e,h,v[0][0][2],v[1][0][2]]
        except Exception as x:print(n,repr(x)[:200],flush=True)
    json.dump(out,open('known.json','w'))
