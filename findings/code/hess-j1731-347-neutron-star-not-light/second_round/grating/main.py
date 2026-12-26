from ana import *
OB=('0722190201','0673930101'); H=hfor('w70')
A=[spec(o,i,d) for o in OB for i in INS for d in(1,2)]
print('obs inst ord | SOFT total, bkg region counts, scale, bkg in strip, net+-err, pred M, pred P, area | NORM same')
rm=rows(A,'M',H); rp=rows(A,'P',H)
for s,m,p in zip(A,rm,rp):
    f=lambda C,B,r:'%4d %5d %.4f %6.1f %6.1f+-%.1f'%(C,B,r,B*r,C-B*r,np.sqrt(C+B*r*r))
    print(s.id[0],s.id[1][:2],s.id[2],'|',f(*m[:3]),'M %.1f P %.1f A %.1f'%(m[3],p[3],m[8]),'|',f(*m[4:7]),'M %.1f P %.1f'%(m[7],p[7]))
sel=lambda f:[s for s in A if f(s.id)]
both(A,H,lab='ALL'); both(sel(lambda q:q[0]==OB[0]),H,lab='2014'); both(sel(lambda q:q[0]==OB[1]),H,lab='2012')
both(sel(lambda q:q[1][1]=='1'),H,lab='RGS1'); both(sel(lambda q:q[1][1]=='2'),H,lab='RGS2')
both(sel(lambda q:q[2]==1),H,lab='order 1 only'); both(sel(lambda q:q[2]==2),H,lab='order 2 only')
both(A,H,soft=(.9,1.02),lab='0.90-1.02'); both(A,H,soft=(1.02,1.15),lab='1.02-1.15'); both(A,H,soft=(.8,1.15),lab='0.80-1.15'); both(A,H,soft=(.8,.9),lab='0.80-0.90'); both(A,H,soft=(1.15,1.35),lab='1.15-1.35')
both(A,H,norm=(1.35,1.6),lab='level 1.35-1.6');both(A,H,norm=(1.6,1.9),lab='level 1.6-1.9')
both(A,H,add=.3,lab='neighbour x0.3 added'); both(A,H,ks=('M','Pf'),lab='full-frame pn model')
