"""What the slow drift does to the published 2027-2028 forecasts (DOI 10.5281/zenodo.25445862)."""
import json,numpy as np,pandas as pd
from tess import C,PI,T0
from score import shp,kep
D=pd.read_csv('tess_times.csv');rng=np.random.default_rng(5)
FC=json.load(open('zen/forecast.json'))['sectors']
for tic in(101816646,273241608):
    B=pd.read_csv(f'clock_{tic}.csv');t=B.t.values;y=B.oc.values;s=np.hypot(B.e,1.);g=C.loc[tic];cur=lambda t:shp(t,g.outer_period_d,g.t_periastron_btjd,g.eccentricity,np.radians(g.arg_periastron_deg));T=(B.src=='TESS').values*1.
    d=D[(D.tic==tic)&(D.n_entry>0)];off=(d.oc_min-d.entry).mean()
    x=json.load(open(f'wave_{tic}.json'))['x']
    def cols(t,m):
        c=[np.ones(len(t)),t/1000,cur(t)]
        if m=='bend':c.append((t/1000-2)**2)
        if m[:4]=='wave':P2=float(m[4:]);c+=[np.cos(2*np.pi*t/P2),np.sin(2*np.pi*t/P2)]
        if m=='oval':E=kep(2*np.pi*(t-x[2])/np.exp(x[0]),x[1]);c+=[np.cos(E)-x[1],np.sin(E)]
        return np.array(c).T
    for f in FC:
        if f['tic']!=str(tic):continue
        q=np.array([f['pred_bjd_tdb']-2457000]);n=np.round((q-T0[tic])/PI[tic]);pub=(q-T0[tic]-n*PI[tic])*1440;st=(f['no_third_star_bjd']-2457000-T0[tic]-n*PI[tic])*1440;o=[]
        for m in(['bend'] if tic==273241608 else ['oval','wave4958','wave4341','wave5662']):
            X=np.column_stack([cols(t,m),T]);W=1/s.values;k=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];N=np.linalg.pinv((X*W[:,None]).T@(X*W[:,None]));xq=np.column_stack([cols(q,m),[1.]]);v=(xq@k)[0]-off;o.append((m,'%.1f+-%.1f'%(v-pub[0],(xq@N@xq.T)[0,0]**.5)))
        print(tic,'S',f['sector'],'published minus steady %.1f'%(pub-st)[0],'| mine minus published (min):',o)
    if tic==273241608:
        m='bend';X=np.column_stack([cols(t,m),T]);W=1/s.values;k=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];N=np.linalg.inv((X*W[:,None]).T@(X*W[:,None]));print('all clocks: curve size %.2f+-%.2f, bend %.2f+-%.2f; period change %.2e d/d'%(k[2],N[2,2]**.5,k[3],N[3,3]**.5,2*k[3]/1440/1e6*PI[tic]))
        c=[]
        for f in np.arange(.02,1,.02):
            z=shp(t,g.outer_period_d,g.t_periastron_btjd+f*g.outer_period_d,g.eccentricity,np.radians(g.arg_periastron_deg));X=np.column_stack([np.ones(len(t)),t/1000,z,(t/1000-2)**2,T]);k=np.linalg.lstsq(X*W[:,None],y*W,rcond=None)[0];c.append((((y-X@k)*W)**2).sum())
        print('moved phases: best chi2 %.0f median %.0f'%(min(c),np.median(c)))
