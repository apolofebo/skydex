from ensemble import *
rows=[]
for step in [1.,-1.,.5,-.5]:
 s=sim(np.array([block(k)[0] for k in ['extended','U1']]),dt=step,duration=20000*365.25,cad=100)
 a,e,i,l,p=elements(s)
 P=20000*365.25*360/abs(l[-1]-l[0])
 rows.append([step,*P,P[0]-P[1],np.ptp(l[:,0]-l[:,1])])
 print(rows[-1],flush=True)
pd.DataFrame(rows,columns=['step_day','extended','U1','gap_d','span_deg']).to_csv('extra.csv',index=False,float_format='%.13g')
