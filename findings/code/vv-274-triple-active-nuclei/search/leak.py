"""Step 7. How often the broad lines of a bright nucleus appear in a neighbouring DESI fibre, against separation."""
# how much of a bright broad-line nucleus shows up in a neighbouring DESI fibre
import numpy as np,pandas as pd
P=pd.read_pickle('P.pkl');L=np.load('links.npy')
D=[np.load(f'd{j}.npy',mmap_mode='r') for j in range(12)]
c=lambda k:np.concatenate([d[k] for d in D])
bf,bi,bs,z=c('HALPHA_BROAD_FLUX'),c('HALPHA_BROAD_FLUX_IVAR'),c('HALPHA_BROAD_SIGMA')*2.355,c('Z');ND=len(bf);sn=bf*np.sqrt(np.maximum(bi,0))
L=L[(L<ND).all(1)];ra,de=P.ra.values,P.dec.values
dx=(ra[L[:,0]]-ra[L[:,1]])*np.cos(np.radians(de[L[:,0]]))*3600;dy=(de[L[:,0]]-de[L[:,1]])*3600;sep=np.hypot(dx,dy)
i,j=L.T;sw=np.nan_to_num(bf[j])>np.nan_to_num(bf[i]);i,j=np.where(sw,j,i),np.where(sw,i,j)
m=(sep>1)&(sep<12)&(sn[i]>100)&(bs[i]>1500);i,j,sep=i[m],j[m],sep[m]
det=(np.nan_to_num(sn[j])>5);r=np.where(det,bf[j]/bf[i],0);same=det&(abs(bs[j]/bs[i]-1)<0.25)
for a,b in ((1,1.6),(1.6,2),(2,2.5),(2.5,3),(3,4),(4,5),(5,7),(7,12)):
    k=(sep>=a)&(sep<b);print(f'{a}-{b}" n={k.sum()} broad line seen in neighbour {det[k].mean():.2f}, same width {same[k].sum()}/{det[k].sum()}, median ratio {np.median(r[k&det]) if (k&det).any() else 0:.4f}')
