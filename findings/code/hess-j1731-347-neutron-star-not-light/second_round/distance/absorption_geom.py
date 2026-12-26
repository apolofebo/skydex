import json, numpy as np
from matplotlib.path import Path
N='work/absorption_map/'
d=json.load(open(N+'data/fig_vec.json'))
def tan(ra,dec,r0=263.0,d0=-34.75):
    a,b,a0,b0=map(np.radians,(ra,dec,r0,d0)); c=np.sin(b0)*np.sin(b)+np.cos(b0)*np.cos(b)*np.cos(a-a0)
    return np.degrees(np.cos(b)*np.sin(a-a0)/c)*60, np.degrees((np.cos(b0)*np.sin(b)-np.sin(b0)*np.cos(b)*np.cos(a-a0))/c)*60
Vx={262.6:(417.118,418.521),262.8:(331.857,332.52),263.0:(246.599,246.522),263.2:(161.34,160.522),263.4:(76.079,74.521)}
Hc={-34.4:(8.98,8.98,[(451,8.98)]),-34.6:[(461.5,113.245),(399.7,113.0),(289.4,112.8),(234.3,112.8),(68.8,113.2)],-34.8:[(461.5,217.474),(399.4,217.2),(289.4,217.0),(234.3,217.0),(69.3,217.4)],-35.0:[(461.5,321.705),(399.0,321.4),(289.3,321.2),(234.4,321.2),(69.7,321.6)]}
P=[];S=[]
for ra,(xb,xt) in Vx.items():
    for dec in (-34.6,-34.8,-35.0):
        xy=np.array(sorted(Hc[dec])); x=(xb+xt)/2
        for _ in range(4): y=np.interp(x,xy[:,0],xy[:,1]); x=xt+(xb-xt)*(y-8.964)/(381.519-8.964)
        P.append((x,y)); S.append(tan(ra,dec))
P=np.array(P);S=np.array(S); M=np.c_[P,np.ones(len(P))]; C,_,_,_=np.linalg.lstsq(M,S,rcond=None)
resid=np.abs(M@C-S).max()
def pdf2tan(p): p=np.asarray(p,float); return np.c_[p,np.ones(len(p))]@C
lab=[(173,18),]
polys={}
cent={0:(161.7,69.6),21:(228.5,88),19:(311,99.7),18:(173.5,114.7),20:(250,128.8),17:(138.8,143.9),7:(215.9,153.8),8:(278.4,163.2),3:(170,178),14:(315.6,175.3),9:(241.5,190.8),16:(125.2,195.2),15:(359.7,201),4:(174.6,210.4),5:(205.7,235.6),6:(262.2,237.4),13:(302.9,233.2),2:(406.7,263.6),12:(156.9,269.1),11:(301.4,291.4),10:(219.7,296.8),1:(125.2,298.3)}
for s in d['segs']:
    pa=Path(s); ins=[k for k,c in cent.items() if pa.contains_point(c)]
    assert len(ins)==1,(ins,s[:3]); polys[ins[0]]=pdf2tan(s)
def label(ra,dec):
    x,y=tan(np.asarray(ra,float),np.asarray(dec,float)); q=np.c_[x,y]; L=np.full(len(q),-1)
    for k in sorted(polys): L[Path(polys[k]).contains_points(q)&(L<0)]=k
    return L
def area(k): p=polys[k]; x,y=p[:,0],p[:,1]; return abs(np.dot(x,np.roll(y,1))-np.dot(y,np.roll(x,1)))/2
txt=open(N+'lit/1708.04110/30983_corr.tex').read().split('Region specific parameters')[1].split('end{tabular}')[0]
import re
TAB={}
for l in txt.splitlines():
    q=[z.strip().rstrip('\\') for z in l.split('&')]
    if len(q)==5 and q[0].isdigit():
        m=re.match(r'([\d.]+)\((\d+)\)',q[2]); dec=len(m[1].split('.')[1]); TAB[int(q[0])]=(float(q[1]),float(m[1]),int(m[2])*10**-dec,q[3],q[4])
if __name__=='__main__':
    print('max WCS residual arcmin',resid)
    for k in sorted(polys): print(k,'area poly',round(area(k),1),'table',TAB[k][0],'NH',TAB[k][1:3],'centre',polys[k].mean(0).round(1))
