"""Does the 50.5-minute clock keep time? Phase per year and quadratic term; amplitude per year; expected shrinking by gravitational waves. K from the brightness boost."""
import numpy as np,json
from test import *
D=data();P={};O={}
b=[]
for k in D:
    t,y,e=D[k]
    for a in np.arange(2456900,2461000,365.25):
        m=(t>=a)&(t<a+365.25)
        if m.sum()<12:continue
        x,C,n=fit(t[m],y[m],e[m],(F2,));A=np.hypot(*x);b.append((t[m].mean(),np.arctan2(x[1],x[0])/2/np.pi/F2*1440,C[1,1]**.5/A/2/np.pi/F2*1440,A,C[0,0]**.5,k))
b_=np.array([[float(v) for v in r[:5]] for r in b]);t=(b_[:,0]-2458500)/365.25;w=1/b_[:,2]
for d in(1,2):
    A=np.stack([t**i for i in range(d+1)],1);x=np.linalg.lstsq(A*w[:,None],b_[:,1]*w,rcond=None)[0];C=np.linalg.inv((A*w[:,None]).T@(A*w[:,None]));print('order',d,x.round(4),'+-',(C.diagonal()**.5).round(4),'chi2 %.1f'%(((b_[:,1]-A@x)*w)**2).sum(),len(t));O[f'order{d}']=[x.tolist(),(C.diagonal()**.5).tolist(),float((((b_[:,1]-A@x)*w)**2).sum()),len(t)]
q,eq=x[2],C[2,2]**.5   # minutes per yr^2: O-C = .5 Pdot/P t^2
pd=2*q/525960;epd=2*eq/525960;print('Pdot/P per yr %.2e +- %.2e'%(pd,epd),'-> growth time > %.1e yr (95%%)'%(1/(abs(pd)+1.96*epd)));O['pdot_over_p_per_yr']=[pd,epd]
Mc=lambda a,b:(a*b)**.6/(a+b)**.2
for a,m in((.47,.6),(.47,1.)):
    pg=96/5*np.pi**(8/3)*(6.674e-8*1.989e33*Mc(a,m)/2.99792e10**3)**(5/3)*(.070137728*86400)**(-5/3)*2**(8/3)/2**(8/3);pdg=-pg*2**(8/3)/(.070137728*86400)*(.070137728*86400)**0*np.pi**0
    Pd=-192*np.pi/5*(2*np.pi*6.674e-8*1.989e33*Mc(a,m)/2.99792e10**3/(.070137728*86400))**(5/3);print('GW Pdot/P /yr',a,m,'%.1e'%(Pd/(.070137728*86400)*3.156e7),'merger Myr',round(3/8*(.070137728*86400)/abs(Pd)/3.156e13,1));O[f'gw_{m}']=[Pd/(.070137728*86400)*3.156e7,3/8*(.070137728*86400)/abs(Pd)/3.156e13]
v=(b_[:,3]/b_[:,4]);wA=b_[:,4]**-2;mA=(b_[:,3]*wA).sum()/wA.sum();print('amplitude %.2f chi2 %.1f of %d'%(mA,(((b_[:,3]-mA)/b_[:,4])**2).sum(),len(t)));O['amp']=[mA,float((((b_[:,3]-mA)/b_[:,4])**2).sum()),len(t)];O['years']=[[float(x) for x in r[:5]]+[r[5]] for r in b]
json.dump(O,open('drift.json','w'),indent=1)
