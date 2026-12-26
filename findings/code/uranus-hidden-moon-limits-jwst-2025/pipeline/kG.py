"""alpha and beta limits at the exact radii; recovery of the fakes in the same filtered maps; blind check of fake batch 0 over the whole zone"""
import sys; sys.path.insert(0,'work/wK'); sys.argv=sys.argv[:1]
from kF import *; from klib import fakes
AF=np.array([44770.,44790,44813,44825,44836,44847,44865,44885,45690,45710,45734,45738,45746,45765,45785]); FK=fakes(); J={1:range(1,11),2:range(11,17)}
def effA(v,A): s=np.load(WD+'s2_v%d_%s.npz'%(v,'a')); a=s['a']; f=s['De']/s['GG']; ua=np.unique(a); return np.interp(A,ua,[f[a==q].mean() for q in ua])
S={}
for v in (1,2):
    q=[np.load(KD+'fine_%02d.npz'%j) for j in J[v]]; De=sum(x['D'].astype('f8') for x in q)*effA(v,AF)[:,None]; e=1/np.sqrt(De)
    for t in ('base','b0','b1','b2'): S[v,t]=(hp(sum(x['N'+t].astype('f8') for x in q)*e),e)
def wmax(x,a,l,da,dl): i=np.abs(AF-a)<=da; k=dang(LG,l)<=dl; return x[np.ix_(i,k)].max()
REC={}
for v in (1,2):
    for kind,a0 in (('alpha',44825.),('beta',45738.)):
        R=[]
        for b in range(3):
            d=(S[v,'b%d'%b][0]-S[v,'base'][0])*S[v,'base'][1]
            for p in FK[b]:
                if p['kind']==kind: f=p['f']*U1[v]/U1[1]; R.append((np.hypot(p['h'],p['k'])>0,f,wmax(d,a0,p['l%d'%v],1,.21)/f,wmax(d,a0,p['l%d'%v],50,.41)/f,wmax(S[v,'b%d'%b][0]*S[v,'base'][1],a0,p['l%d'%v],50,.41)))
        R=np.array(R,float); z=R[:,0]==0; REC[v,kind]=R[:,2].mean(); print('visit',v,kind,'recovered in the filtered map at the exact place: circular %.3f, e up to 0.001 %.3f, all %.3f +- %.3f (scatter %.3f); best within the search window: %.3f'%(R[z,2].mean(),R[~z,2].mean(),R[:,2].mean(),R[:,2].std()/len(R)**.5,R[:,2].std(),R[:,3].mean()))
out={'recovery':{'%d %s'%k:float(w) for k,w in REC.items()}}
def body(kind,A,lab,pred):
    ix=[int(np.where(AF==a)[0][0]) for a in A]; T={}; o={}
    for v in (1,2):
        s,e=S[v,'base']; c=REC[v,kind]*(1 if v==1 else RU); x=s[ix]; er=e[ix].mean()/c; f=x*e[ix]/c; mad=1.4826*np.median(np.abs(x-np.median(x))); g=max(mad,x.std(),1.); y=np.unravel_index(x.argmax(),x.shape); T[v]=(f,er*g); pk=maximum_filter(x,size=(9,9),mode=('nearest','wrap')); n=np.sort(np.unique(x[(x==pk)]))[::-1][:4]
        o['visit%d'%v]=dict(formal_error=er,scatter_in_units_of_formal=float(max(mad,x.std())),error_used=er*g,highest_flux=float(f.max()),highest_sn=float(x.max()/g),at_lon=float(LG[y[1]]),at_a=float(A[y[0]]),next_sn=(n[1:]/g).round(2).tolist(),lowest_sn=float(x.min()/g),UL95_alone=float(f.max()+1.645*er*g),share_of_longitudes_above_3=float((x.max(0)>3*g).mean()))
    F=np.arange(.5,25,.01); t=np.array([min(np.clip((q-T[1][0][i].max())/T[1][1],0,None)**2+np.clip((q-T[2][0][max(0,i-1):i+2].max())/T[2][1],0,None)**2 for i in range(len(ix))) for q in F]); ul,ul99=float(F[t<4.23].max()),float(F[t<7.29].max()); r=4.5*np.sqrt(ul/22.1); o.update(UL95=ul,UL99=ul99,rel=ul/22.1,nJy=70*ul/22.1,radius95=r,radius99=4.5*np.sqrt(ul99/22.1)); 
    # best pair
    bq=max((lambda q,F_:(q.max(),)+tuple(LG[list(np.unravel_index(q.argmax(),q.shape))])+(F_.ravel()[q.argmax()],A[i]))(*pairZ(T[1][0][i][:,None],T[1][1],T[2][0][k][None],T[2][1])) for i in range(len(ix)) for k in range(max(0,i-1),min(len(ix),i+2))); o['best_pair']=[float(q) for q in bq]
    print('\n###',kind,lab,A); [print('  ',k,w if not isinstance(w,dict) else {a:(round(b,2) if isinstance(b,float) else b) for a,b in w.items()}) for k,w in o.items()]
    for nm,m,mm,mp in pred:
        for tagm,q in (('low',m-mm),('best',m),('high',m+mp)):
            rp=(q*1e14/(4/3*np.pi*1000))**(1/3)/1e3; fp=22.1*(rp/4.5)**2; print('   %s %s %.1fe14 kg: %.2f km and %.1f DN at 1 g/cm3; hides only if denser than %.1f g/cm3 or (at 1 g/cm3) reflecting under %.3f; expected flux above highest point: V1 %.1f, V2 %.1f sigma'%(nm,tagm,q,rp,fp,q*1e14/(4/3*np.pi*(r*1e3)**3)/1e3,.07*ul/fp,(fp-T[1][0].max())/T[1][1],(fp-T[2][0].max())/T[2][1]))
    return o
AP=[('ingress',3,2,4),('egress',1.0,.6,18)]; BP=[('ingress',.5,.2,.3),('egress',.7,.2,.4)]
out['alpha']=body('alpha',[44813.,44825.,44836.,44847.],'predicted radii, circular',AP); out['alpha_e']=body('alpha',list(AF[:8]),'radius +-45 km (e to 0.001)',AP); out['beta']=body('beta',[45734.,45738.,45746.],'predicted radii, circular',BP); out['beta_e']=body('beta',list(AF[8:]),'radius +-45 km (e to 0.001)',BP); json.dump(out,open(KD+'moonlets.json','w'),indent=1,default=float)
np.savez(KD+'moonlet_curves.npz',LG=LG,AF=AF,rec=json.dumps(out['recovery']),**{'flux_v%d'%v:S[v,'base'][0]*S[v,'base'][1]/np.array([REC[v,'alpha' if a<45000 else 'beta'] for a in AF])[:,None] for v in (1,2)},**{'err_v%d'%v:S[v,'base'][1] for v in (1,2)})
# blind check, batch 0
B={}
for v in (1,2): s,e=maps(v,'b0'); z=np.where(M[v][2],-9,s/M[v][3][:,None]); B[v]=z
import kF; kF.Z1,kF.Z2=loc(B[1]),loc(B[2]); kF.T1,kF.T2=top(kF.Z1,200),top(kF.Z2,200); found=[];tot=0;exp=0; FK0=FK[0]; rg=np.random.default_rng(1); n1,n2=rg.normal(size=(2,20000))
for p in FK0:
    i=int(np.argmin(abs(AG-p['a']))); s1,s2=M[1][1][i]/.925,M[2][1][i]/.92; f1,f2=p['f']+s1*n1,p['f']+s2*n2; q,_=pairZ(f1,s1,f2,s2); exp+=((q>7)&(f1>3*s1)&(f2>3*s2)).mean()
    a=[(kF.Z1[k,x],k,x) for k in range(max(0,i-2),min(len(AG),i+3)) for x in np.where(dang(LG,p['l1'])<.7)[0]]; b=[(kF.Z2[k,x],k,x) for k in range(max(0,i-2),min(len(AG),i+3)) for x in np.where(dang(LG,p['l2'])<.7)[0]]; a,b=max(a),max(b); q,F=pairZ(a[0]*M[1][1][a[1]],M[1][1][a[1]],b[0]*M[2][1][b[1]],M[2][1][b[1]]); tot+=bool(q>7 and a[0]>3 and b[0]>3)
print('\nblind maps with fake batch 0: %d of %d fakes above the threshold (Zc 7.0), predicted %.1f'%(tot,len(FK0),exp))
