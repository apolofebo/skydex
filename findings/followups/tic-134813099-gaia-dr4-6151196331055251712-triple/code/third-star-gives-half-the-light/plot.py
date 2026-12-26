"""Plot data: velocities without the 2.93-day part, against the motion of the pair from the eclipse clock."""
from masses import *
J=lambda a,b_:[[round(float(x),1),round(float(y),2)] for x,y in zip(a,b_)]
r=v-b[1]*np.cos(2*np.pi*t/Pi)-b[2]*np.sin(2*np.pi*t/Pi)-b[0];q=np.arange(-300,1850,25.)
json.dump(dict(v=J(t,r),third=J(q,b[3]*rv(q,P,Tp,e0,w,1.)),pair=J(q,-9.96*rv(q,P,Tp,e0,w,1.))),open('plot.json','w'));print(r.std())
