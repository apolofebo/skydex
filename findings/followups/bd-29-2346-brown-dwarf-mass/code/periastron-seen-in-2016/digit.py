"""Reads the 69 velocities of CB0086 = BD+29 2346 out of the vector plot in S. Quinn's 2016 thesis (Figure 6.5, PDF page 115).
Usage: python3 digit.py thesis.pdf   (doi:10.57709/8851138)"""
import sys,re,csv,numpy as np
from pypdf import PdfReader
d=PdfReader(sys.argv[1]).pages[114]['/Resources']['/XObject']['/Im48'].get_object().get_data().decode('latin1')
paths=[];cur=[];col=None
for x in d.split('\n'):
    t=x.split()
    if not t:continue
    if t[-1]=='rg':col=tuple(t[:3])
    if t[-1]=='m' and len(t)==3:cur=[(float(t[0]),float(t[1]))]
    elif t[-1]=='l':cur.append((float(t[0]),float(t[1])))
    elif t[-1] in('S','f','h','B') and cur:paths.append((t[-1],col,np.array(cur)));cur=cur if t[-1]=='h' else []
X=[p[2] for p in paths if p[0]=='S'];F=[p[2] for p in paths if p[0]=='f']
yt=sorted({round(p[0,1],2) for p in X if len(p)==2 and abs(p[0,0]-314.645)<.01 and p[0,1]==p[1,1] and 25<p[1,0]-p[0,0]<60});
if __name__=='__main__':
    # markers at the frame are cut off, so the error bars give the place: x of the bar, middle of the bar
    ph=lambda x:(x-314.645)/(2173.32-314.645);ve=lambda y:(y-yt[0])/(yt[-1]-yt[0])*3000;rows=[]
    vb=[p for p in X if len(p)==2 and p[0,0]==p[1,0] and 5<np.ptp(p[:,1])<60 and not(min(p[:,1])<200 or max(p[:,1])>1600)]
    for f in F:
        b=[p for p in vb if f[:,0].min()-.6<=p[0,0]<=f[:,0].max()+.6 and f[:,1].min()-12<=p[:,1].mean()<=f[:,1].max()+12]
        whole=np.ptp(f[:,0])>31;x0=(f[:,0].max()+f[:,0].min())/2
        if whole:b=[p for p in b if abs(p[0,0]-x0)<.6 and abs(p[:,1].mean()-(f[:,1].max()+f[:,1].min())/2)<2]
        if not b:print('marker without bar',f[0]);continue
        p=min(b,key=lambda p:abs(p[:,1].mean()-(f[:,1].max()+f[:,1].min())/2));rows.append((round(ph(p[0,0]),5),round(ve(p[:,1].mean()),1),round(np.ptp(p[:,1])/2/(yt[-1]-yt[0])*3000,1)))
    csv.writer(open('quinn_points.csv','w'),lineterminator='\n').writerows([('phase','velocity_ms','bar_half_ms')]+rows)
    cu=np.concatenate([p for p in X if len(p)>20]);cu=cu[cu[:,0].argsort()];csv.writer(open('quinn_curve.csv','w'),lineterminator='\n').writerows([('phase','velocity_ms')]+[(round(ph(x),5),round(ve(y),1)) for x,y in cu])
    r=np.array(rows);print(len(rows),'velocities, bars',np.median(r[:,2]),'m/s; curve',len(cu),'points; velocities minus curve',(r[:,1]-np.interp(r[:,0],[ph(x) for x in cu[:,0]],[ve(y) for y in cu[:,1]])).round(0).astype(int).tolist())
