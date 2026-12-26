import numpy as np
import pandas as pd
from inject import ROOT,joined
def visits(groups,moved):
    sel=groups[groups.keep]
    rows=[]
    for (name,broad),part in sel.groupby(['visit',sel.filt=='F350LP']):
        m=moved[(moved.visit==name)&(moved.broad==broad)]
        v=m.groupby('angle').median(numeric_only=True)
        truth=v[['truth_E','truth_N']].to_numpy()
        free=v[['E','N']].to_numpy()-truth
        loc=v[['local_E','local_N']].to_numpy()-truth
        full=np.linalg.norm(free,axis=1)
        target=np.linalg.norm(loc,axis=1)
        dist=np.linalg.norm(part[['E','N']].to_numpy()-part[['E','N']].median().to_numpy(),axis=1)
        robust=np.percentile(full,68)/1.51
        err=np.hypot(robust,3.)
        rows.append([name,broad,len(part),part.mjd.mean(),part.E.median(),part.N.median(),part.ratio.median(),
                     np.median(dist),np.sum(full<20),*np.percentile(full,[50,68,90]),
                     *np.percentile(target,[50,68,90]),robust,err])
    return pd.DataFrame(rows,columns='visit broad n mjd E N ratio scatter n20 blind50 blind68 blind90 local50 local68 local90 peraxis sigma'.split())
if __name__=='__main__':
    a=visits(joined(),pd.read_csv(ROOT/'injections.csv'))
    a.to_csv(ROOT/'visits.csv',index=False,float_format='%.11g')
    print(a.round(3).to_string(index=False))
