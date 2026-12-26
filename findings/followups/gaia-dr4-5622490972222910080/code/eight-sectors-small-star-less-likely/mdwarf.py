"""How deep would the second eclipse be if the small body were a red dwarf? Black bodies through the TESS band, plus heating by the hot star."""
import numpy as np,json,os,requests
W=np.arange(5600.,11300.,10.)
os.makedirs('ck',exist_ok=True);p='ck/TESS.Red.dat'
if not os.path.exists(p):open(p,'wb').write(requests.get('https://svo2.cab.inta-csic.es/theory/fps/getdata.php?format=ascii&id=TESS/TESS.Red',timeout=60).content)
a=np.loadtxt(p);Q=np.interp(W,a[:,0],a[:,1],left=0,right=0)*W
B=lambda T:(Q*W**-5/(np.exp(1.43878e8/W/T)-1)).sum()
F=json.load(open('fit.json'));k,ar=F['q'][1][2:4];O={}
for T in(2800,3000,3200,3400):
    for Ts in(7650,8180):
        Teq=Ts/ar**.5*(2/3)**.25;hot=(T**4+.7*Teq**4)**.25;print(T,Ts,'dayside alone %.0f'%(1e6*k*k*B(T)/B(Ts)),'with heating (albedo .3) %.0f ppm'%(1e6*k*k*B(hot)/B(Ts)));O[f'{T}_{Ts}']=[1e6*k*k*B(T)/B(Ts),1e6*k*k*B(hot)/B(Ts)]
for Teq in(1700,2200):print('planet dayside',Teq,'%.0f ppm'%(1e6*k*k*B(Teq)/B(7800)));O[f'planet_{Teq}']=1e6*k*k*B(Teq)/B(7800)
json.dump(O,open('mdwarf.json','w'),indent=1)
