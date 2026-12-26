"""Temperature of the lit side, from its share of the light in each band (black bodies), against simple heating."""
import numpy as np,json
q=json.load(open('phys_main.json'))['q'];k2=q['k'][2]**2;T1=31100
B=lambda l,T:1/(np.exp(1.43878e7/l/T)-1)
O={}
for b,l in(('Ag',474),('Ar',637),('AG',622),('AT',790)):
    T=np.linspace(5000,31000,2601);r=[np.interp(a/k2,B(l,T)/B(l,T1),T) for a in q[b][1:4]];O[b]=r;print(b,'share',q[b][2],'temperature',np.round(r,-2))
print('heating: whole lit side',round(T1*q['r1'][2]**.5*(2/3)**.25),'point under the star',round(T1*q['r1'][2]**.5));O['expected']=[T1*q['r1'][2]**.5*(2/3)**.25,T1*q['r1'][2]**.5]
for m in(.05,.06,.07,.095):
    P=.0466468378*86400;K=(2*np.pi*6.674e-8/P)**(1/3)*m*1.989e33*np.sin(np.radians(q['inc'][2]))/((.47+m)*1.989e33)**(2/3)/1e5;O[f'K_{m}']=K;print(m,'K1 %.0f km/s'%K)
json.dump(O,open('day.json','w'))
