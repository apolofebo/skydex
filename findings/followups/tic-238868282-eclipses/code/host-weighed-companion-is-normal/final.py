"""Mass and radius of the companion, against theory (BHAC15), and the velocity checks."""
import numpy as np,pandas as pd,json,requests
import joint as J
rng=np.random.default_rng(5);G=6.674e-11;MS=1.98841e30;RS=6.957e8;pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).round(5).tolist();O={}
H=pd.read_csv('host_spec.csv');c=pd.read_csv('chain_host.csv',comment=None);c.columns=[x.strip('# ') for x in c.columns]
h=H.sample(len(c),replace=True,random_state=1).reset_index(drop=True);w=np.exp(-.5*((c.lnrho.values-np.log(h.M/h.R**3).values)/.05)**2);i=rng.choice(len(c),8000,p=w/w.sum());c=c.iloc[i].reset_index(drop=True);h=h.iloc[i].reset_index(drop=True)
def mass(K,e,inc,M1,P=J.P0):
    f=P*86400*(K*1e3)**3*(1-e*e)**1.5/(2*np.pi*G*MS)/np.sin(np.radians(inc))**3;m=.15*np.ones_like(f)
    for _ in range(30):m=(f*(M1+m)**2)**(1/3)
    return m
M2=mass(c.K.values,c.e.values,c.incl.values,h.M.values);R2=c.k.values*h.R.values*1.0;O.update(M1=pc(h.M),R1=pc(h.R),M2=pc(M2),R2=pc(R2),logg2=pc(c.logg2),e=pc(c.e),K=pc(c.K),k=pc(c.k),incl=pc(c.incl))
O['parent_inputs_M2']=float(mass(np.array([12.346]),np.array([.1815]),88.3,1.046)[0])
t=requests.get('http://perso.ens-lyon.fr/isabelle.baraffe/BHAC15dir/BHAC15_iso.2mass',timeout=60).text.split('\n');s=[j for j,x in enumerate(t) if 't (Gyr)' in x and '10.0000' in x][0];T=[]
for x in t[s+1:]:
    v=x.split()
    if v and v[0].startswith('!') and 'Gyr' in x:break
    try:T.append([float(a) for a in v[:5]])
    except ValueError:pass
T=np.array([r for r in T if len(r)==5]);Rm=np.interp(M2,T[:,0],T[:,4]);O['R_model_at_M2']=pc(Rm);O['ratio']=pc(R2/Rm);O['model_mass_for_R2']=pc(np.interp(R2,T[:,4],T[:,0]));O['p_ratio_above_1']=float((R2>=Rm).mean())
K_need=np.interp(O['R2'][2],T[:,4],T[:,0]);O['K_for_model']=float(np.interp(K_need,mass(np.linspace(5,20,300),np.full(300,.15),88.3,O['M1'][2]),np.linspace(5,20,300)))
# velocity checks: other clocks, reused velocities in random order
f=pd.read_csv('chain_free.csv');f.columns=[x.strip('# ') for x in f.columns];F=f[J.NM].values;O['galah_pred']=pc([J.rv(p,np.array([266.20]))[0] for p in F])
from scipy.optimize import least_squares
def fitv(P,t0,v,ve):
    b=None
    for es in((.2,.2),(-.2,.2),(.2,-.2),(-.2,-.2)):
        g=lambda q:np.r_[(v-J.rv([t0,P-J.P0,0,0,0,q[2],q[3],q[0],q[1]],J.tr))/ve,1e3*max(0,q[2]**2+q[3]**2-.6)]
        r=least_squares(g,[12,21.5,*es],bounds=([0,-50,-.77,-.77],[60,90,.77,.77]));
        if b is None or r.cost<b.cost:b=r
    return 2*b.cost,b.x
z=fitv(J.P0,0,J.v,J.ve);O['chi_clock']=z[0];O['chi_const']=float((((J.v-np.average(J.v,weights=1/J.ve**2))/J.ve)**2).sum());O['n_rv']=len(J.v)
O['shifted']={round(s,3):round(fitv(J.P0,s*J.P0,J.v,J.ve)[0],1) for s in(.125,.25,.375,.5,.625,.75,.875)};sh=[]
for _ in range(300):q=rng.permutation(len(J.v));sh.append(fitv(J.P0,0,J.v[q],J.ve[q])[0])
O['shuffled_min']=min(sh);O['shuffled_median']=float(np.median(sh));O['P_third']=round(fitv(J.P0/3,0,J.v,J.ve)[0],1);O['P_double']=round(fitv(J.P0*2,0,J.v,J.ve)[0],1)
# where the companion's own eclipse should be
e=c.e.values;wv=np.radians(c.w.values);mm=lambda nu:(lambda E:E-e*np.sin(E))(2*np.arctan2((1-e)**.5*np.sin(nu/2),(1+e)**.5*np.cos(nu/2)));O['second_phase']=pc(((mm(-np.pi/2-wv)-mm(np.pi/2-wv))/2/np.pi)%1)
for k,v in O.items():print(k,v)
json.dump(O,open('final.json','w'),indent=1,default=float)
