"""Use the observed detector offsets on the two other visits without published positions."""
import numpy as np
import pandas as pd
from scipy.ndimage import map_coordinates
from measure import ROOT,IM,META,X,Y,direction,fit_moon
from tests import read,stat,NAMES
from inject import sample
def run():
    p=read('centres').values
    rng=np.random.default_rng(200803)
    rows=list(META.itertuples())
    out=[]
    for i0 in [0,4,8]:
        for j0 in [12,16]:
            base=[]
            for i in range(i0,i0+4):
                j=i-i0+j0
                uv=direction(rows[i])
                ix=(META.visit!=rows[i].visit)&(META.visit!=rows[j].visit)&(META.band==rows[i].band)
                def residual(k):
                    ref=np.median([map_coordinates(IM[l],[Y+19+p[l,1]-p[k,1],X+19+p[l,0]-p[k,0]],order=3)
                                   *p[k,2]/p[l,2] for l in META.index[ix]],axis=0)
                    return IM[k]-ref
                artificial=.0048*p[j,2]*sample(rows[j],p[j],uv)
                base.append([i,j,uv,residual(i),residual(j),artificial])
            def record(tag,ratios):
                out.append([rows[i0].visit,rows[j0].visit,tag,*stat(ratios),*ratios])
            record('real',[fit_moon(rows[i],r,p[i],uv)[0] for i,j,uv,r,z,a in base])
            record('injection',[fit_moon(rows[j],z+a,p[j],uv)[0] for i,j,uv,r,z,a in base])
            for n in range(64):
                record(f'draw_{n}',[fit_moon(rows[j],z+rng.poisson(7*a)/7,p[j],uv)[0] for i,j,uv,r,z,a in base])
    return pd.DataFrame(out,columns=['target','comparison','test',*NAMES,'V1','I1','V2','I2'])
if __name__=='__main__':
    z=run()
    z.to_csv(ROOT/'positions.csv',index=False,float_format='%.9g')
    print(z[z.test.isin(['real','injection'])].iloc[:,:7].round(4))
    print(z[z.test.str.startswith('draw')].groupby(['target','comparison']).color.quantile([.16,.5,.84]))
