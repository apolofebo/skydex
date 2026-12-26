"""Evaluate fixed two-star models, including compact low-source-fraction fits."""
from analyze import *

def contrast(fac,arr,offset,fs):
    # Relative change in pixel RMS. Normalize by same target units for both fits.
    r0=fac.solve(arr,fix=0,verbose=True)[2]
    r1=fac.solve(arr,dp=offset,fix=1-fs,verbose=True)[2]
    return 1-np.linalg.norm(r1)/np.linalg.norm(r0)

def contrast_rows(f,models):
    fac,t,rot=fitdata(f)
    for b in models.itertuples():
        sep=predict(f.yr,b)
        dp=np.linalg.solve(rot,sep)
        yield [f.key,b.fs,b.branch,np.linalg.norm(sep),contrast(fac,t,dp,b.fs)]
if __name__=='__main__':
    models=pd.read_csv(D/'joint.csv')
    output=[]
    controls=[]
    cat=pd.read_csv('stars.csv')
    for f in pd.read_csv(D/'frames.csv').itertuples():
        if f.key not in ['Br','Bi']:continue
        output.extend(contrast_rows(f,models))
        p,t,dxy,dp,normal,idx,refs,rot,yr=prepare(f.image+'.npz',cat,m)
        fac,t,rot=fitdata(f)
        for j,a in zip(idx,normal):
            _,b0,_=fac.solve(a,fix=0,neighbors=False,verbose=True)
            p0=(a-b0[2])/b0[0]
            taper=p0*np.exp(-(fac.r*fac.scale/2.5)**8)
            neigh=sum(q*shift(taper,s[::-1],order=3) for s,q in zip(fac.dxy,[.17,.032]))
            for b in models.itertuples():
                dp=np.linalg.solve(rot,predict(f.yr,b))
                # Keep the brighter member at the observed star location.
                frac=min(b.fs,1-b.fs)
                orient=1 if b.fs>=.5 else -1
                extra=shift(taper, orient*dp[::-1],order=3)
                pair=(1-frac)*p0+frac*extra+neigh
                controls.append([f.key,j,b.fs,b.branch,contrast(fac,p0+neigh,dp,b.fs),contrast(fac,pair,dp,b.fs)])
        print('tested',f.key,flush=True)
    pd.DataFrame(output,columns=['key','fs','branch','sep','target']).to_csv(D/'compact.csv',index=False)
    df=pd.DataFrame(controls,columns=['key','star','fs','branch','null','pair'])
    df.to_csv(D/'compact_controls.csv',index=False)
    print(pd.read_csv(D/'compact.csv').merge(df.groupby(['key','fs','branch']).agg(lo=('pair','min'),med=('pair','median'),nmed=('null','median'),hi=('null','max')).reset_index()))
