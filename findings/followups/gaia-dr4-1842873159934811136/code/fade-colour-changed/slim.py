"""Write the fluxes that audit.py uses as text: stars with 15.3 < G < 19.9, one row per image. Run after run.py. load(band) reads them back."""
import numpy as np
def load(b):
    f=f'flux_{b}.csv';L=open(f).read().splitlines();g,col,sep=(np.array(L[i].split(',')[6:],float) for i in(0,1,2));A=np.array([l.split(',') for l in L[4:]],float)
    i0=int(np.argmin(sep));F=A[:,6:];one=lambda c:np.where(np.arange(len(g))==i0,A[:,c][:,None],0.)
    return dict(year=A[:,0],jd=A[:,1],i0=i0,g=g,col=col,sep=sep,F=F,E=one(2),FX=one(3),FY=one(4))
if __name__=='__main__':
    for b in('zg','zr','zi'):
        z=dict(np.load(f'g1842_{b}.npz'));i0=int(z['i0']);w=(z['g']>15.3)&(z['g']<19.9);w[i0]=True;s=lambda v:','.join('%.6g'%x for x in v)
        R=[n+',,,,,,'+s(z[k][w]) for n,k in(('Gaia G','g'),('BP-RP','col'),('distance from target (arcsec)','sep'))]
        R.append('year,jd,target_error,target_x_offset_x_flux,target_y_offset_x_flux,spare,'+','.join(f'flux{j}' for j in range(w.sum())))
        for i in range(len(z['year'])):R.append('%.6f,%.5f,'%(z['year'][i],z['jd'][i])+s([z['E'][i,i0],z['FX'][i,i0],z['FY'][i,i0],0])+','+s(z['F'][i,w]))
        open(f'flux_{b}.csv','w').write('\n'.join(R)+'\n')
