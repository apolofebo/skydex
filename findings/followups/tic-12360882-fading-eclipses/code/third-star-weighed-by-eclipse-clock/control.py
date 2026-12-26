"""Controls: (1) no third star; (2) Gaia's orbit with its clock shifted; (3) other periods without any Gaia input."""
from nbody import *
R=json.load(open('solutions.json'))
def one(a):
    kind,val,x,f=a;x=np.array(x)
    if kind=='shift':
        gp=[(i,(v+val*340.408 if i==11 else v),e) for i,v,e in GP];x[11]=TP+val*340.408;c,y,_=fit(x,f,True,gp,60)
    else:x[7]=val;gp=[(7,val,.005*val)];c,y,_=fit(x,f,True,gp,60)
    return kind,val,c,y.tolist()
if __name__=='__main__':
    O={};A=np.c_[ev.cycle.values,se==0,se==1].astype(float);w=1/ee;co=np.linalg.lstsq(A*w[:,None],te*w,rcond=None)[0];O['no_third_times']=float((((te-A@co)/ee)**2).sum());u=LT@np.ones(15);m=(u@(LT@ti))/(u@u);O['no_third_tilt']=float(((LT@(ti-m))**2).sum());print(O)
    seen=[];T=[]
    for c,f,x in R:
        k=(f,round(mutual(np.array(x))/15),round(x[4]>90))
        if k not in seen:seen.append(k);T.append((x,f))
        if len(T)==10:break
    J_=[('shift',v,x,f) for v in(0,.125,.25,.375,.5,.625,.75,.875) for x,f in T]+[('period',v,x,f) for v in(150,200,250,300,340,380,450,550,700) for x,f in T]
    with Pool(14) as q:Q=q.map(one,J_,chunksize=1)
    for k in('shift','period'):O[k]={str(v):min(c for a,b,c,_ in Q if a==k and b==v) for v in sorted({b for a,b,_,_ in Q if a==k})};print(k,{a:round(b,1) for a,b in O[k].items()})
    O['detail']=[(a,b,c,d) for a,b,c,d in Q if c<min(z[2] for z in Q if z[0]==a and z[1]==b)+1e-6]
    json.dump(O,open('control.json','w'),indent=1)
