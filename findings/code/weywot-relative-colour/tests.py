"""Robustness of the differential colour to calibration and subtraction choices."""
import numpy as np
import pandas as pd
from scipy.ndimage import map_coordinates
from measure import ROOT,IM,META,BANDS,VISITS,AST,X,Y,bases,direction,fit_moon,analyse,colors
def read(name):
    return pd.read_csv(ROOT/(name+'.csv'))

def reference(r,par,mode='other',cube=IM):
    i=r.Index
    ix=(META.visit!=r.visit)&(META.band==r.band)
    if mode=='close':
        ix&=(~META.visit.isin(VISITS))
    elif mode=='wide':
        ix&=META.visit.isin(VISITS)
    elif mode=='same_pair':
        ix&=(META.pair==r.pair)
    return np.median([map_coordinates(cube[j],[Y+19+par[j,1]-par[i,1],X+19+par[j,0]-par[i,0]],order=3)
                      *par[i,2]/par[j,2] for j in META.index[ix]],axis=0)
def stat(ratios):
    z=np.asarray(ratios).reshape(-1,2)
    q=z[:,0]-z[:,1]
    with np.errstate(invalid='ignore',divide='ignore'):
        col=-2.5*np.log10(z[:,0]/z[:,1])
        c=-2.5*np.log10(np.mean(z[:,0])/np.mean(z[:,1]))
        byband=-2.5*np.log10(np.median(z[:,0])/np.median(z[:,1]))
    return [np.mean(q)*1000,np.mean(z[:,0])*1000,np.mean(z[:,1])*1000,c,byband,
            np.nanmedian(col) if np.isfinite(col).any() else np.nan,sum(q>0)]
NAMES='excess_per1000 F606W_per1000 F814W_per1000 color median_ratio_color median_pair_color positive_pairs'.split()
def cte(bg,counts,x,y,mjd):
    # Dolphin's 2009 HSTphot recipe, used only as a sensitivity calculation.
    lbg=.5*np.log(1+(7*bg)**2)-1
    yr=(mjd-49461.9)/365.25
    xcte=.0077*np.exp(-.5*lbg)*(1+.10*yr)*x/800
    lct=np.log(7*counts)+.921*xcte-7
    c1=max(1.-.201*lbg+.039*lbg*lct+.002*lct,.15)
    c2=.96*(yr-.0255*yr*yr)*np.exp(-.450*lct)
    ycte=2.41*np.log(np.exp(.02239*c1*y/800)*(1+c2)-c2)
    return xcte+ycte

def variants(p,base):
    rows=[['primary',*stat(base.ratio)]]
    def add(tag,y):
        rows.append([tag,*stat(y)])
    for name in VISITS:
        add('only_'+name,base[base.visit==name].ratio)
        add('omit_'+name,base[base.visit!=name].ratio)
    for k in [1,2]:
        add(f'pair_{k}',base[base.pair==k].ratio)
    for tag in ['close','wide','same_pair']:
        ratios=[]
        for r in META.iloc[:12].itertuples():
            i=r.Index
            vals=fit_moon(r,IM[i],p[i],direction(r),method='template',frame=reference(r,p,tag))
            ratios.append(vals[0])
        add(tag,ratios)
    for method in ['template','local','half']:
        for rad in [2.5,3.,3.4,4.,4.5]:
            t=analyse(p,R=rad,method=method)
            add(method+'_'+str(rad),t.ratio)
    for tag,kwargs in [('no_gradient',dict(gradient=False)),('least_squares',dict(robust=False)),
                       ('blur_0.20',dict(blur=.2)),('blur_0.35',dict(blur=.35))]:
        add(tag,analyse(p,method='template',**kwargs).ratio)
    for mix in [0.,.25,.75,1.]:
        add('F675W_weight_'+str(mix),analyse(bases(mix),mix=mix,method='template').ratio)
    for sky in ['local_halo','sky_only','half_sky']:
        corrected=[]
        for r in META.iloc[:12].itertuples():
            i=r.Index
            q=base.iloc[i]
            bg=np.median(IM[i])
            lunar=bg
            if sky=='local_halo':
                m,n=q.dx+q.a,q.dy+q.b
                dist=np.hypot(X-m,Y-n)
                lunar=np.median(IM[i][(dist>2.5)&(dist<4.5)])
            if sky=='half_sky':
                bg*=.5
                lunar*=.5
            delta=cte(lunar,q.moon,r.x+q.dx,r.y+q.dy,r.mjd)-cte(bg,q.F,r.x,r.y,r.mjd)
            corrected.append(q.ratio*10**(.4*delta))
        add('CTE_'+sky,corrected)
    return pd.DataFrame(rows,columns=['test',*NAMES])

if __name__=='__main__':
    p=bases()
    pd.DataFrame(p,columns='a b F c s'.split()).to_csv(ROOT/'centres.csv',index=False,float_format='%.12g')
    t=analyse(p,method='template')
    t.to_csv(ROOT/'photometry.csv',index=False,float_format='%.12g')
    trials=variants(p,t)
    print(trials.round(4).to_string(index=False))
    trials.to_csv(ROOT/'variants.csv',index=False,float_format='%.10g')
