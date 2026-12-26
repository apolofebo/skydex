import numpy as np
for s in(11,38,65):
    z=np.load(f's{s}.npz');t=z['t'];f=z['psf'];bg=z['bg'];n=1/12 if s>11 else 1/24;b=np.floor(t/n);print(s,t.min(),t.max(),np.median(np.diff(t))*86400,'sd',1.48*np.median(abs(np.diff(f)))/1.41)
    for u in np.unique(b):
        m=b==u;v=np.median(f[m])
        if v<.88 and bg[m].mean()<np.quantile(bg,.95):print('   %.3f %.3f n%d bg%.0f'%(t[m].mean(),v,m.sum(),bg[m].mean()))
    print('  predicted pri',[round(1602.22+k*22.1945,2) for k in range(80) if t.min()<1602.22+k*22.1945<t.max()],'sec',[round(1614.10+k*22.1945,2) for k in range(-1,80) if t.min()<1614.10+k*22.1945<t.max()])
