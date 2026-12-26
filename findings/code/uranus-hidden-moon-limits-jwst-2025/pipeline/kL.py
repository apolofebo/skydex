"""final limits: predicted alpha and beta moonlets, and the whole zone. needs fakes_v1/2.npy"""
from kF import *; import csv
FV={v:np.load(KD+'fakes_v%d.npy'%v) for v in (1,2)}; REC={}
for v in (1,2):
    R=FV[v]; r=(R[:,5]-R[:,6])/R[:,4]; REC[v]={nm:(float(r[R[:,1]==i].mean()),float(r[R[:,1]==i].std()/np.sqrt((R[:,1]==i).sum())),int((R[:,1]==i).sum())) for i,nm in enumerate(('alpha','beta','zone'))}; b=R[:,8]; r0=(R[:,8]-R[:,6])/R[:,4]; print('visit',v,'recovered:',REC[v],'before cleaning',[round(float(r0[R[:,1]==i].mean()),3) for i in range(3)],'e=0 / e<=0.001: %.3f / %.3f'%(r[(R[:,9]==0)&(R[:,1]<2)].mean(),r[(R[:,9]>0)&(R[:,1]<2)].mean()))
    k=R[:,1]==2; q=np.polyfit(R[k,2]-47000,r[k],1); print('   zone: scatter %.3f; by radius'%r[k].std(),' '.join('%d-%d %.2f'%(lo,hi,r[k&(R[:,2]>=lo)&(R[:,2]<hi)].mean()) for lo,hi in ((41000,43500),(43500,46500),(46500,49000),(49000,50300),(50300,52300),(52300,54600)) if (k&(R[:,2]>=lo)&(R[:,2]<hi)).any()))
out={'recovery':REC}
S={v:maps(v) for v in (1,2)}
def body(name,a0,rng_nom,rng_e,pred):
    res={}
    for lab,(lo,hi) in (('nominal radius range, circular',rng_nom),('with eccentricity up to 0.001',rng_e)):
        A=[i for i in range(len(AG)) if lo<=AG[i]<=hi]; T={}
        for v in (1,2):
            s,e=S[v]; rc=REC[v][name][0]*(1 if v==1 else RU); x=s[A]; f=x*e[A]/rc; sc=1.4826*np.median(np.abs(x-np.median(x))); sg=max(sc,x.std(),1.)*e[A].mean()/rc; y=np.unravel_index(x.argmax(),x.shape); res[lab,v]=dict(formal_error=float(e[A].mean()/rc),empirical_error=float(sg),highest_flux=float(f.max()),highest_sn=float(x.max()/max(sc,x.std(),1.)),lon=float(LG[y[1]]),a=int(AG[A[y[0]]]),lowest_sn=float(x.min()/max(sc,x.std(),1.))); T[v]=(f,sg)
        F=np.arange(.5,25,.02); t=np.array([min((np.clip((q-T[1][0][i].max())/T[1][1],0,None)**2+np.clip((q-T[2][0][max(0,i-1):i+2].max())/T[2][1],0,None)**2) for i in range(len(A))) for q in F]); ul=float(F[t<4.23].max()); ul99=float(F[t<7.29].max()); one=[float((T[v][0].max()+1.645*T[v][1])) for v in (1,2)]
        r=4.5*np.sqrt(ul/22.1); res[lab]=dict(UL95_DN_visit1scale=ul,UL99=ul99,rel_S2025U1=ul/22.1,nJy=70*ul/22.1,radius95_km=r,radius99_km=4.5*np.sqrt(ul99/22.1),single_visit_UL95=one)
        print('\n%s, %s (radii %s)'%(name,lab,[int(AG[i]) for i in A])); [print('  visit',v,{k:round(w,2) for k,w in res[lab,v].items()}) for v in (1,2)]; print('  both:',{k:(np.round(w,2).tolist()) for k,w in res[lab].items()})
        for nm,m,mm,mp in pred:
            o=[]
            for q in (m-mm,m,m+mp):
                rp=(q*1e14/(4/3*np.pi*1000))**(1/3)/1e3; fp=22.1*(rp/4.5)**2; o.append((q,rp,fp,q*1e14/(4/3*np.pi*(r*1e3)**3)/1e3,0.07*ul/fp,min((fp-T[1][0].max())/T[1][1],99),min((fp-T[2][0].max())/T[2][1],99)))
            print('  %s mass %s e14 kg: radius at 1 g/cm3 %s km, flux %s DN, density needed to hide %s g/cm3, reflectivity needed to hide (S/2025 U1 = 0.07) %s, sigma above the highest point V1 %s V2 %s'%(nm,'/'.join('%.1f'%x[0] for x in o),'/'.join('%.2f'%x[1] for x in o),'/'.join('%.1f'%x[2] for x in o),'/'.join('%.1f'%x[3] for x in o),'/'.join('%.3f'%x[4] for x in o),'/'.join('%.1f'%x[5] for x in o),'/'.join('%.1f'%x[6] for x in o))); res[lab,nm]=o
    return {str(k):w for k,w in res.items()}
out['alpha']=body('alpha',44825,(44800,44850),(44750,44900),[('ingress',3,2,4),('egress',1.0,.6,18)]); out['beta']=body('beta',45738,(45700,45750),(45700,45800),[('ingress',.5,.2,.3),('egress',.7,.2,.4)])
# whole zone: 90 percent found, threshold Zc 7.0 with both visits above 3
TH=7.0; rg=np.random.default_rng(3); n1,n2=rg.normal(size=(2,20000)); rows=[]
def comp(F,s1,s2):
    f1,f2=F+s1*n1,F+s2*n2; q,_=pairZ(f1,s1,f2,s2); return ((q>TH)&(f1>3*s1)&(f2>3*s2)).mean()
def solve(p,s1,s2):
    lo,hi=0.,40*max(s1,s2)
    for _ in range(28):
        m=(lo+hi)/2
        if comp(m,s1,s2)<p: lo=m
        else: hi=m
    return hi
for i,a in enumerate(AG):
    s1=M[1][1][i]/REC[1]['zone'][0]; s2=M[2][1][i]/REC[2]['zone'][0]; f5,f9=solve(.5,s1,s2),solve(.9,s1,s2); rows.append((int(a),s1,s2,f5,f9,f9/22.1,4.5*np.sqrt(f5/22.1),4.5*np.sqrt(f9/22.1)))
L=np.array(rows); w=csv.writer(open(KD+'limits.csv','w')); w.writerow('distance_km,sigma_visit1_DN,sigma_visit2_DN_on_visit1_scale,flux50_DN,flux90_DN,flux90_relative_to_S2025U1,radius50_km,radius90_km'.split(',')); [w.writerow([x[0]]+['%.3f'%q for q in x[1:]]) for x in rows]
print('\nradius90 km:',' '.join('%d:%.2f'%(x[0],x[7]) for x in rows[::5]))
for lo,hi in ((41000,43500),(43500,44500),(44550,44900),(45500,45850),(46000,46800),(47000,48000),(48050,49400),(49500,50200),(50300,52300),(52400,53400),(53500,54500)): k=(L[:,0]>=lo)&(L[:,0]<=hi); print('%d-%d: 90%% radius %.2f to %.2f km'%(lo,hi,L[k,7].min(),L[k,7].max()))
out['threshold']=TH; json.dump(out,open(KD+'limits.json','w'),indent=1,default=float)
# fakes: were they above threshold as predicted (exact fluxes, own local scatter)?
R1,R2=FV[1],FV[2]; s1=np.interp(R1[:,2],AG,M[1][1]); s2=np.interp(R1[:,2],AG,M[2][1]); g=pairZ(R1[:,5],s1,R2[:,5]/RU,s2)[0]; hit=(g>TH)&(R1[:,5]>3*s1)&(R2[:,5]/RU>3*s2); pr=np.array([comp(f*.5*(REC[1]['zone'][0]+REC[2]['zone'][0]),a,b) for f,a,b in zip(R1[:,4],s1,s2)]); 
for i,nm in enumerate(('alpha','beta','zone')): k=R1[:,1]==i; print('fakes',nm,'above threshold in both visits together: %d of %d, predicted %.1f'%(hit[k].sum(),k.sum(),pr[k].sum()))
