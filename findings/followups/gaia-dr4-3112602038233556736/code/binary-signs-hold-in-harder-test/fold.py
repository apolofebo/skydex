"""What is left at the orbital period once the main signal (and its overtone) is removed: 10 bins, with the best binary model."""
from test import *
D=data();R=small(D,F1);X=[];Y=[];S=[]
for k in D:
    t,y,e=D[k];x,C,n=fit(t,y,e,(F2,F1,3*F1,2*F2));A=[np.cos(2*np.pi*F2*(t-T0)),np.sin(2*np.pi*F2*(t-T0))];r=y-x[0]*A[0]-x[1]*A[1];r-=np.median(r);sd=1.4826*np.median(abs(r));k_=abs(r)<4*sd;X.append((((t-T0)*F1)%1)[k_]);Y.append(r[k_]);S.append(np.full(k_.sum(),r[k_].std()))
X,Y,S=map(np.concatenate,(X,Y,S));b=np.floor(X*10);o=[[round((i+.5)/10,2),round(float((Y/S**2)[b==i].sum()/(S**-2)[b==i].sum()),2)] for i in range(10)];er=[float((S**-2)[b==i].sum()**-.5) for i in range(10)]
m=min(PR,key=lambda v:abs(v['inc']-50)+30*abs(v['M1']*v['q']-.8)+abs(v['T']-32000)/1e3+50*abs(v['M1']-.47))['r'];p=np.linspace(0,1,51);l=[[round(float(a),2),round(float(m[0]*np.cos(2*np.pi*a)+m[1]*np.sin(2*np.pi*a)+m[3]*np.cos(6*np.pi*a)),3)] for a in p]
print(o,np.round(er,2),m);json.dump(dict(points=o,err=er,line=l),open('fold.json','w'))
