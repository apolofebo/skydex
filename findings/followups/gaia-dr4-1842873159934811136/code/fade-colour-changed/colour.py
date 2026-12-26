"""Did the colour of the fades change with time? Same-depth comparison, control stars, and curves fitted per period. Run after audit.py and checks.py."""
import numpy as np,json
exec(open('checks.py').read().split("rng=")[0])
rng=np.random.default_rng(5);O={}
lk=lambda D:np.log(np.clip(D[:,1],.01,None))/np.log(np.clip(D[:,3],.01,None))
early,late=D[:,0]<2023,D[:,0]>=2024;blk=np.floor(D[:,0]*12.1746)
for a,b in((.45,.65),(.65,.85),(.45,.85)):
    w=(D[:,3]>a)&(D[:,3]<b);x,y=w&early,w&late;d=np.median(lk(D[x]))-np.median(lk(D[y]))
    B=np.unique(blk[w]);E=np.array([np.mean(D[w&(blk==u),0])<2023 for u in B]);keep=w&(early|late);ub=np.unique(blk[keep]);lab=np.array([D[keep&(blk==u),0].mean()<2023 for u in ub]);n=0;v=lk(D)
    for _ in range(4000):   # shuffle whole 30-day blocks between early and late
        p=dict(zip(ub,rng.permutation(lab)));m=np.array([p.get(q,False) for q in blk]);n+=abs(np.median(v[keep&m])-np.median(v[keep&~m]))>=abs(d)
    O[f'r{a}-{b}']=dict(early=float(np.median(lk(D[x]))),n_early=int(x.sum()),late=float(np.median(lk(D[y]))),n_late=int(y.sum()),r_early=float(np.median(D[x,3])),r_late=float(np.median(D[y,3])),g_early=float(np.median(D[x,1])),g_late=float(np.median(D[y,1])),blocks=[int(lab.sum()),int((~lab).sum())],p=(n+1)/4001)
G=np.arange(1,3.51,.02);C=np.arange(.6,2.6,.02)
per={}
for nm,w in(('2021-22',early),('2023',(D[:,0]>=2023)&(D[:,0]<2024)),('2024-25',late)):
    pk=fk(D[w]);ln=min((chi(S2,1-c*(1-S2),D[w]),float(c)) for c in C);Bk=np.unique(blk[w]);bs=[]
    for _ in range(200):bs.append(fk(np.vstack([D[w&(blk==u)] for u in rng.choice(Bk,len(Bk))]),G=np.arange(1.2,3.2,.04))[0])
    per[nm]=dict(n=int(w.sum()),k=pk[0],k_err=float(np.std(bs)),chi2_dust=pk[1],c=ln[1],chi2_line=float(ln[0]))
O['periods']=per;O['chi2_one_law']=fk(D)[1];O['chi2_three_laws']=sum(v['chi2_dust'] for v in per.values());O['chi2_three_lines']=sum(v['chi2_line'] for v in per.values())
# controls: yearly level of g and r for the stars near in brightness, against 2018-2020
src=open('audit.py').read().split('def pair')[0].replace("LC[f]=(","NN[f]=(N,z['jd'],y,g,con,pre,post,good,i0,z['col']);LC[f]=(",1).replace("LC={}","LC={};NN={}",1).replace('print(','(lambda *a:0)(')
o2=O;s_=s;ns={};exec(src,ns);NN=ns['NN'];ctl={}
i0=NN['zg'][8];col=NN['zg'][9];print('target colour',col[i0])
for f in('zg','zr'):
    N,_,y,g,con,pre,post,good,_,_=NN[f]
    for u in range(2021,2026):
        w=(np.floor(y)==u)&good&post;q=np.array([np.nanmedian(N[w,j])/np.nanmedian(N[pre&good,j]) for j in con if abs(g[j]-g[i0])<1]);ctl[f'{f}{u}']=(float(np.median(q)),*[float(v) for v in np.percentile(q,[16,84])])
O['controls_by_year']=ctl
json.dump(O,open('colour.json','w'),indent=1)
for k,v in O.items():print(k,json.dumps(v))
