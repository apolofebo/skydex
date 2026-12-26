# white dwarf model + ultracool templates against optical and near-infrared photometry: how bright may the hidden body be, does it show?
import sys;sys.path.insert(0,'code')
import wdsed as W,numpy as np,pandas as pd
b=pd.read_csv('cat/best18b.tsv',sep='\t',comment='#',skip_blank_lines=True);b=b.iloc[2:].apply(lambda c:pd.to_numeric(c,errors='coerce') if c.name not in('Binary','Young') else c.str.strip())
b=b[(b.plx/b.e_plx>8)&(b.Binary.fillna('')=='')&(b.Young.fillna('')=='')];dm=5*np.log10(100/b.plx);M={}
MAP=dict(rp='PS1rmag',ip='PS1imag',zp='PS1zmag',yp='PS1ymag',J='Jmag',H='Hmag',K='Ksmag',W1='W1mag')
for s in np.arange(6,29):
    q=b[abs(b.Type-s)<=.7];d=dm[q.index];M[s]={k:np.nanmedian(q[c]-d) if (q[c]-d).notna().sum()>1 else np.nan for k,c in MAP.items()}
M=pd.DataFrame(M).T;M=M.interpolate(limit_direction='both');M['Y']=M.yp-.63;M['ik']=M.ip;M['zk']=M.zp;M['rk']=M.rp
EX=dict(W.EXT,ik=1.65,zk=1.25,FUV=8.,NUV=8.,Y=1.0)
AVX={'6749':.27,'6708':.25,'5621':.6}
SETS={
'6749':dict(plx=3.93,e=.13,ob=dict(gp=(18.2185,.02),rp=(18.4554,.02),ip=(18.6922,.02),zp=(18.9101,.03),yp=(18.9976,.08),uk=(18.34,.05),vk=(18.488,.05),Y=(18.473,.06),J=(18.55,.09),K=(18.245,.28))),
'6708':dict(plx=2.63,e=.085,ob=dict(uk=(17.019,.04),vk=(17.218,.04),gk=(17.444,.03),rk=(17.728,.03),ik=(18.055,.04),zk=(18.393,.06),J=(17.86,.11),K=(17.82,.14))),
'5621':dict(plx=1.746,e=.093,ob=dict(uk=(18.17,.05),vk=(18.216,.05),gp=(18.275,.02),rp=(18.635,.03),ip=(18.90,.03),zp=(19.12,.03),yp=(19.415,.06))),
}
def run(n,use=None,av=np.arange(0,.61,.05),pr=True):
    S=SETS[n];ob=S['ob'];ob={k:v for k,v in ob.items() if use is None or k in use};G=[]
    for T in np.r_[np.arange(12000,30000,500),np.arange(30000,45001,1500)]:
        for ms in np.arange(.2,1.01,.05):
            lg,mm=W.model(T,round(ms,3))
            if np.isfinite(lg):G.append((T,ms,mm))
    ks=list(ob);o=np.array([ob[k][0] for k in ks]);e=np.array([ob[k][1] for k in ks]);A=np.array([[10**(-.4*g[2][k]) for k in ks] for g in G]);ex=np.array([EX[k]/3.1 for k in ks]);P=S['plx']+np.linspace(-2.5,2.5,21)*S['e'];R={}
    for s in [None]+list(M.index):
        X=np.array([10**(-.4*M.loc[s,k]) if s is not None and k in M else 0 for k in ks]);best=(1e9,)
        mo=-2.5*np.log10(A+X)
        for a in av:
            for p in P:
                c=(((o-mo-5*np.log10(100/p)-a*ex)/e)**2).sum(1)+((p-S['plx'])/S['e'])**2;i=c.argmin()
                if c[i]<best[0]:best=(c[i],G[i][0],G[i][1],a,p,i)
        i=best[5];fr={k:round(float(X[j]/(A[i,j]+X[j])),2) for j,k in enumerate(ks) if X[j]>0};R[s]=(best,fr)
        if pr:print(n,'none' if s is None else ('M%d'%s if s<10 else 'L%d'%(s-10) if s<20 else 'T%d'%(s-20)),'chi2 %.1f'%best[0],'T %d M %.2f Av %.2f plx %.2f'%best[1:5],fr if s is None or s%2==0 else '')
    b0=R[None][0];i=b0[5];print('   residuals no companion (obs-model):',{k:round(float(o[j]+2.5*np.log10(A[i,j])-5*np.log10(100/b0[4])-b0[3]*ex[j]),3) for j,k in enumerate(ks)});return R
if __name__=='__main__':
    for n in sys.argv[1:]:run(n,av=np.arange(0,AVX[n]+.01,.03))
