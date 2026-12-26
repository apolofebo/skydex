import sys; sys.path.insert(0,'work/absorption_map/scripts')
from sim import *
i=lambda d:np.argmin(abs(Dg-d))
for tag in sys.argv[1:]:
    CD=curves(tag)
    for r in 'AB':
        k,v,e=nh(r); e=np.hypot(e,.05*v) if r=='A' else e
        for ph in (0,1):
            L=LK(CD,k,e,ph)(v); P=np.exp(L-L.max()); fine=np.linspace(1,5,801); p=np.interp(fine,Dg,L); p=np.exp(p-p.max()); p/=p.sum(); c=np.cumsum(p); q=lambda x:fine[np.searchsorted(c,x)]
            p4=np.where(fine<=4,p,0); 
            print(tag,r,'phys ' if ph else 'shape','lnL 2.5-1.8 %.1f  2.1-1.8 %.1f  3.2-2.5 %.1f  2.5-2.0 %.1f | central68 %.2f-%.2f central95 %.2f-%.2f lower95 %.2f lower84 %.2f | P(D<2.0) %.4f'%(L[i(2.5)]-L[i(1.8)],L[i(2.1)]-L[i(1.8)],L[i(3.2)]-L[i(2.5)],L[i(2.5)]-L[i(2.0)],q(.16),q(.84),q(.025),q(.975),q(.05),q(.16),p[fine<2].sum()),flush=True)
        if r=='B': 
            j=k!=15; L=LK(CD,k[j],e[j])(v[j]); print('    B without region 15: 2.5-1.8 %.1f'%(L[i(2.5)]-L[i(1.8)]))
