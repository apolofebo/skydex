#!/usr/bin/env python3
"""Recomputes the quoted numbers from the tables in this folder and compares them with the text of the entry. Standard library only, about a minute.
1 clock  2 glow in hydrogen  3 glow in calcium  4 the line's own zero point  5 random clocks  6 dark side  7 white dwarf and companion masses
8 lines planted at rest and moving  9 controls  10 the entry's own words. Ends with an error if a quoted number does not follow from the tables. TRIALS=2000 is faster."""
import csv,math,os,random,sys
H=os.path.dirname(os.path.abspath(__file__)); ID=os.path.basename(H); rd=lambda f:list(csv.DictReader(open(os.path.join(H,f)))); TAU=2*math.pi; WIDTH=50.; fl=float
S={r['star']:r for r in rd('stars.csv')}; X=rd('exposures.csv'); CTL='J1611+4017'; ROWS9=[s for s in S if s!=CTL]; F=lambda s,k:fl(S[s][k]); SAY=[]; BAD=[]
def need(ok,what):
    if not ok: BAD.append(what); print('   *** does not hold:',what)
print('1. Clock'); old=None; run=-1
for x in X:
    s=x['star']; f,T=F(s,'ztf_cycles_per_day'),F(s,'time_of_maximum_mjd_tdb'); t=fl(x['mid_time_mjd_tdb']); run+=(old is None or old[0]!=s or t-old[1]>5); old=(s,t); lap=((t-T)*f)%1; el=math.hypot((t-T)*F(s,'error'),F(s,'error_days')*f)
    need(abs((lap-fl(x['lap'])+.5)%1-.5)<.0015 and abs(el-fl(x['lap_error']))<.0011,'lap of exposure '+x['id']); x.update(l=lap,el=el,dx=fl(x['minutes'])/1440*f,run=run)
E={s:[x for x in X if x['star']==s] for s in S}; n9=[x for s in ROWS9 for x in E[s]]; cnt={s:[sum(x['instrument']==i for x in E[s]) for i in ('SDSS','DESI')] for s in S}
for s in S: print('   %-13s one lap %.4f h, %s, spectra SDSS %d DESI %d, clock good to %.3f laps or better'%(s,24/F(s,'ztf_cycles_per_day'),s in ROWS9 and S[s]['known_before'] or 'control',*cnt[s],max(x['el'] for x in E[s])))
SAY+=['%d single spectra'%len(n9),'%d from SDSS and %d from DESI'%(sum(cnt[s][0] for s in ROWS9),sum(cnt[s][1] for s in ROWS9)),'%.1f to %.1f hours'%(min(24/F(s,'ztf_cycles_per_day') for s in ROWS9),max(24/F(s,'ztf_cycles_per_day') for s in ROWS9))]
worst=max(x['el'] for x in n9); need(worst<=.0245,'clock error below 0.025 laps')
def wave(q,z=0.):
    """weighted fit v = m - K sin(lap - z); returns K, error, m, chi-square, chi-square of one constant speed"""
    a=b=c=y=u=0; p=[(-math.sin(TAU*(l-z)),v,w) for l,v,w in q]
    for g,v,w in p: a+=w; b+=w*g; c+=w*g*g; y+=w*v; u+=w*v*g
    D=max(a*c-b*b,1e-12); m=(c*y-b*u)/D; k=(a*u-b*y)/D; x2=sum(w*(v-m-k*g)**2 for g,v,w in p); return k,math.sqrt(a/D*max(1,x2/max(1,len(q)-2))),m,x2,sum(w*(v-y/a)**2 for g,v,w in p)
def singles(s,tr):
    """speeds of single spectra in which the line is clearly seen (chi-square gain 9 or more); clock error included"""
    q=[x for x in E[s] if x[tr+'_gain_chi2'] and fl(x[tr+'_gain_chi2'])>=9 and abs(fl(x[tr+'_kms']))<400]; return q,[(x['l'],fl(x[tr+'_kms']),1/(max(8,fl(x[tr+'_error']))**2+(TAU*x['el']*math.cos(TAU*x['l'])*180)**2)) for x in q]
print('2. Heated side, single hydrogen speeds'); HY={}
for s in S:
    q,p=singles(s,'halpha'); 
    if s=='J2026+4116' or len(p)<3: continue
    k=wave(p); HY[s]=k; print('   %-13s %2d spectra: half swing %.0f +- %.0f, mean %.0f; chi-square %.1f, constant speed %.0f; joint fit of four lines %s +- %s'%(s,len(p),*k,S[s]['glow_hydrogen_joint_fit_kms'],S[s]['glow_hydrogen_error'])); need(k[4]-k[3]>25 and abs(k[0]-F(s,'glow_hydrogen_joint_fit_kms'))<20,'hydrogen of '+s)
# ---- calcium: three lines of one speed, polynomial background, strength following the lit part of the companion
STEP=10; VG=list(range(-600,601,STEP)); TOP=len(VG)-1.001; BAND=31; dot=lambda a,b:sum(p*q for p,q in zip(a,b))
def basis(v,s):
    B=[]
    for k in range(5):
        c=[(a/1300)**k*w for a,w in zip(v,s)]
        for _ in (0,1):
            for b in B: d=dot(b,c); c=[p-d*q for p,q in zip(c,b)]
        n=math.sqrt(dot(c,c)); B.append([p/n for p in c])
    return B
def clean(c,B):
    for b in B: d=dot(b,c); c=[p-d*q for p,q in zip(c,b)]
    return c
win={}
for r in rd('calcium.csv'): win.setdefault((r['id'],r['line_angstrom'],r['sigma_inst_kms']),[]).append((fl(r['velocity_kms']),fl(r['flux']),1/fl(r['error'])))
XI={x['id']:x for x in X}; ROW=[]
for (i,l,si),q in win.items():
    v,y,s=zip(*q); r=clean([a*b for a,b in zip(y,s)],basis(v,s)); k=[j for j in range(len(v)) if abs(r[j])<9]; v,y,s=[[a[j] for j in k] for a in (v,y,s)]; B=basis(v,s); r=clean([a*b for a,b in zip(y,s)],B); g=math.sqrt(max(1,dot(r,r)/(len(r)-5))); r=[a/g for a in r]; w=math.hypot(WIDTH,fl(si)); G=[clean([math.exp(-.5*((a-vc)/w)**2)*b/g for a,b in zip(v,s)],B) for vc in VG]
    ROW.append((XI[i],l,[dot(a,r) for a in G],[[dot(G[a],G[a+d]) for d in range(min(BAND,len(G)-a))]+[0]*(BAND-len(G)+a) for a in range(len(G))]))
def over(N,u,p):
    h=0
    for i in range(3):
        h+=p[i]**2*N[int(u[i]+.5)][0]
        for j in range(i): lo=min(u[i],u[j]); d=abs(u[i]-u[j]); k=int(d); z=d-k; n=N[int(lo+.5)]; h+=2*p[i]*p[j]*(n[k]*(1-z)+n[k+1]*z) if k<BAND-1 else 0
    return h
def orbit(R):
    Z={}; P=[(l,A,N,[math.sin(TAU*(x['l']+q*x['dx'])) for q in (-1/3,0,1/3)],[(1+math.cos(TAU*(x['l']+q*x['dx'])))/6 for q in (-1/3,0,1/3)]) for x,l,A,N in R]
    for K in list(range(60,341,5))+[0]+list(range(-340,-59,40)):
        for g in range(-150,151,10):
            n={};h={}
            for l,A,N,s,w in P: u=[min(max((g-K*a+600)/STEP,0),TOP) for a in s]; n[l]=n.get(l,0)+sum(b*(A[int(a)]*(1-a%1)+A[int(a)+1]*(a%1)) for a,b in zip(u,w)); h[l]=h.get(l,0)+over(N,u,w)
            Z[K,g]=sum(n[l]**2/h[l] for l in n if n[l]>0 and h[l]>0)
    up={k:v for k,v in Z.items() if k[0]>0}; m=max(up.values()); K,g=max(up,key=up.get); ok=[a for (a,_),v in up.items() if v>m-1]; return K,min(ok),max(ok),g,m,max(v for (a,_),v in Z.items() if a==0),max(v for (a,_),v in Z.items() if a<0)
print('3. Heated side, calcium (steps of 5 km/s)'); CA={}
for s in S:
    R=[r for r in ROW if r[0]['star']==s]
    if R: o=orbit(R); CA[s]=o; print('   %-13s half swing %d [%d, %d], mean %d; chi-square gain %.0f, line at rest %.0f, reversed %.0f'%((s,)+o)); need(o[4]-o[5]>25,'calcium moves in '+s)
BOTH=[s for s in ROWS9 if s in HY and s in CA]; gap=max(abs(HY[s][0]-CA[s][0]) for s in BOTH); print('   hydrogen and calcium differ by at most %.0f km/s (%d stars)'%(gap,len(BOTH))); SAY.append('differ by up to %.0f km/s'%gap)
lo=min([HY[s][0] for s in HY if s!=CTL]+[CA[s][0] for s in CA if s!=CTL]); hi=max([HY[s][0] for s in HY if s not in (CTL,'J0528-0722')]+[CA[s][0] for s in CA if s!=CTL]); SAY.append('%d to %d km/s'%(round(lo/5)*5,round(hi/5)*5))
print('4. Zero point of the lap from the lines alone, minus ZTF'); TR={s:'calcium' if s in('MGAB-V1222','J0528-0722','J2026+4116') else 'halpha' for s in ROWS9}
for s in ROWS9:
    p=singles(s,TR[s])[1]
    if len(p)<3: p=singles(s,'halpha')[1]; TR[s]='halpha'
    z=[(wave(p,k/200),k/200) for k in range(-50,51)]; z=[(a[3],b) for a,b in z if a[0]>0]; m,b=min(z); print('   %-13s %-7s %+.3f laps'%(s,TR[s],b)); need(abs(b)<=.0625,'zero point of '+s)
print('   If the true lap were twice as long (two equal waves per lap), at any phase: chi-square of the speeds, and the least mass the white dwarf would need')
def solve(A,b):
    A=[r[:]+[c] for r,c in zip(A,b)]; n=len(A)
    for i in range(n):
        p=max(range(i,n),key=lambda k:abs(A[k][i])); A[i],A[p]=A[p],A[i]
        for k in range(n):
            if k!=i: m=A[k][i]/A[i][i]; A[k]=[u-m*w for u,w in zip(A[k],A[i])]
    return [A[i][n]/A[i][i] for i in range(n)]
for s in ROWS9:
    q,p=singles(s,'calcium' if s=='J2026+4116' else 'halpha'); f,T=F(s,'ztf_cycles_per_day'),F(s,'time_of_maximum_mjd_tdb'); D=[((1,math.sin(math.pi*(fl(x['mid_time_mjd_tdb'])-T)*f),math.cos(math.pi*(fl(x['mid_time_mjd_tdb'])-T)*f)),v,w) for x,(_,v,w) in zip(q,p)]
    c=solve([[sum(w*g[i]*g[j] for g,_,w in D)+(1e-9 if i==j else 0) for j in range(3)] for i in range(3)],[sum(w*g[i]*v for g,v,w in D) for i in range(3)]); x2=sum(w*(v-dot3)**2 for g,v,w in D for dot3 in [sum(a*b for a,b in zip(c,g))]); k=math.hypot(c[1],c[2]); print('   %-13s ZTF lap %.1f, twice the lap %.1f; half swing %.0f km/s, at least %.1f suns'%(s,wave(p)[3],x2,k,1.0361e-7*k**3*2/f))
print('5. Random start of the lap in every observing run: how often speeds and strengths fit as well'); random.seed(3); TR_=int(os.environ.get('TRIALS','10000')); PC={}
for s in ROWS9:
    tr='calcium' if s=='J2026+4116' else 'halpha'; q,_=singles(s,tr); runs=sorted({x['run'] for x in E[s]}); D=[(x['l'],fl(x[tr+'_kms']),max(8,fl(x[tr+'_error']))**2,x['el'],x['run']) for x in q]
    A=[(x['l'],x['run'],fl(x['halpha_strength_A']) if fl(x['halpha_gain_chi2'])>=4 else 0.,fl(x['halpha_gain_chi2'])) for x in E[s] if x['halpha_gain_chi2']] if tr=='halpha' else []; top=max([a[2] for a in A]+[1]); A=[(l,r,a,1/((a/math.sqrt(g) if g>=4 else 1.)**2+(.2*top)**2)) for l,r,a,g in A]
    def stat(off):
        k=wave([(l+off[r],v,1/(e+(TAU*c*math.cos(TAU*(l+off[r]))*180)**2)) for l,v,e,c,r in D])
        if not(20<k[0]<450 and abs(k[2])<150): return 1e9
        x=k[3]
        if A: h=[(1+math.cos(TAU*(l+off[r])))/2 for l,r,_,_ in A]; c=sum(w*a*b for (_,_,a,w),b in zip(A,h))/max(1e-9,sum(w*b*b for (_,_,_,w),b in zip(A,h))); x+=sum(w*(a-c*b)**2 for (_,_,a,w),b in zip(A,h))
        return x
    z=stat({r:0. for r in runs}); PC[s]=sum(stat({r:random.random() for r in runs})<=z+1 for _ in range(TR_))/TR_; print('   %-13s %d runs: %.2f per cent of %d'%(s,len(runs),100*PC[s],TR_))
need(all(PC[s]<=.025 for s in ROWS9 if s!='J0528-0722') and PC['J0528-0722']<.075,'random clocks: about 2 per cent or less for eight stars, 6 per cent for J0528-0722'); SAY+=['about 2 per cent of tries or fewer, for J0528-0722 (three nights only) in %.0f per cent'%(100*PC['J0528-0722'])]; print('   mean %.1f per cent: %.1f chance matches expected among 25 stars'%(100*sum(PC.values())/9,25*sum(PC.values())/9)); need(25*sum(PC.values())/9<1,'less than one chance match'); SAY.append('less than one such match is expected')
print('6. Hydrogen glow in Angstrom, within 0.25 laps of maximum light and within 0.1 laps of minimum'); DK={}
for s in ROWS9:
    if s=='J2026+4116': continue
    o=[]
    for lit in (1,0): q=[(fl(x['halpha_strength_A']),max(1.,fl(x['halpha_gain_chi2']))) for x in E[s] if x['halpha_strength_A'] and (abs((x['l']+.5)%1-.5)<.25 if lit else abs(x['l']-.5)<.1)]; w=[(b/max(a,.3)**2) for a,b in q]; o.append(sum(a for a,b in q)/len(q) if q else None)
    print('   %-13s %s / %s'%(s,*['no spectrum' if a is None else '%.2f'%a for a in o])); 
    if None not in o and s!='MGAB-V1222': DK[s]=o[1]/o[0]
need(len(DK)==5 and max(DK.values())<.34,'five stars, a third or less'); SAY.append('Where it can be measured (five stars), hydrogen drops to a third or less')
print('7. White dwarf and companion'); random.seed(1); rad=lambda m:.10 if m<.08 else .10+(m-.08) if m<.1 else .02+m; MASS={}
AD={'MGAB-V1222':(188,20,69,20),'J1610+5613':(93,20,60,18)}
for s,(ke0,ee,k0,e0) in AD.items():
    for a in ('white_dwarf_swing_kms','white_dwarf_swing_free_strength_kms'): need(abs(F(s,a)-k0)<=e0/2,'adopted white dwarf swing of '+s)
    need(abs(ke0-(HY[s][0]+CA[s][0])/2 if s in CA else ke0-HY[s][0])<=5,'adopted glow of '+s); M=[]; P=1/F(s,'ztf_cycles_per_day')/365.25
    for _ in range(40000):
        m1=random.uniform(.3,.6); ke=random.gauss(ke0,ee); k1=random.gauss(k0,e0); f=random.random(); z=random.uniform(.9,1.25)
        if k1<=0 or ke<=0: continue
        q=k1/ke
        for _ in range(12): a=(m1*(1+q)*P*P)**(1/3)*215.03; k2=ke/max(.4,1-f*z*rad(q*m1)*(1+q)/a); q=k1/k2
        if 1.0361e-7*k2**3*P*365.25*(1+q)**2/m1<=1: M.append(q*m1)
    M.sort(); g=lambda u:M[int(u*len(M))]; MASS[s]=(g(.025),g(.5),g(.975)); print('   %-13s white dwarf %d +- %d km/s, glow %d +- %d; companion %.3f, 68 per cent %.3f to %.3f, 95 per cent %.3f to %.3f; below 0.075 suns: %.0f per cent'%(s,k0,e0,ke0,ee,g(.5),g(.16),g(.84),g(.025),g(.975),100*sum(a<.075 for a in M)/len(M)))
print('8. Planted lines: how often a line at rest reaches the star\'s own margin, and a moving one 25'); PL={}
for r in rd('planted.csv'): PL.setdefault((r['star'],r['line']),[]).append(fl(r['margin']))
for s in ROWS9: a,b=PL[s,'at rest'],PL[s,'moving']; own=F(s,'planted_test_own_margin'); c=sum(x>=own for x in a); d=sum(x>=25 for x in b)/len(b); print('   %-13s own margin %.0f; at rest %d of %d reach it (largest %.0f); moving: %.0f per cent above 25'%(s,own,c,len(a),max(a),100*d)); need(c==0 and len(a)==300 and d>.95 and own>25,'planted lines of '+s)
SAY+=['300 lines at rest','No planted line at rest imitated']
def one(s,i):
    """single speeds of one survey against one constant speed: chi-square"""
    q,p=singles(s,'calcium' if s=='J2026+4116' else 'halpha'); p=[b for a,b in zip(q,p) if a['instrument']==i]; m=sum(w*v for _,v,w in p)/max(1e-9,sum(w for *_,w in p)); return sum(w*(v-m)**2 for _,v,w in p)
al={i:[s for s in ROWS9 if one(s,i)>25] for i in ('SDSS','DESI')}; print('   one survey against a constant speed, chi-square:',', '.join('%s %s %.0f'%(s,i,one(s,i)) for i in al for s in al[i]))
need(all(s in al[i] for i in al for s in ROWS9 if fl(S[s]['margin_%s_alone'%i] or 0)>=25),'the stricter test with planted lines agrees')
for s in ('HE 1346-0632','BMAM-V446'):
    q,p=singles(s,'halpha'); k=wave([b for a,b in zip(q,p) if a['instrument']=='SDSS']); d=[v-(k[2]-k[0]*math.sin(TAU*l)) for a,(l,v,_) in zip(q,p) if a['instrument']=='DESI']; print('   %s: DESI minus the orbit from SDSS alone %s km/s'%(s,['%+.0f'%a for a in d])); need(len(d)==1 and abs(d[0])<30,'DESI confirms one speed of '+s)
SAY.append('DESI also confirms one speed each in HE 1346-0632 and BMAM-V446'); print('   motion shown by SDSS alone:',', '.join(al['SDSS']),'| by DESI alone:',', '.join(al['DESI'])); need(len(al['SDSS'])==7 and len(al['DESI'])==2 and not set(al['SDSS'])&set(al['DESI']),'seven and two'); SAY.append('SDSS alone shows the motion in seven stars, DESI alone in two;')
print('9. Controls'); o=CA[CTL]; print('   J1611+4017, published 229.5 +- 7.0: calcium %d [%d, %d], hydrogen %.0f'%(o[0],o[1],o[2],HY[CTL][0])); SAY+=['gives %d km/s in calcium against the published 230 ± 7'%o[0],'only %.0f ± %.0f in hydrogen'%(HY[CTL][0],HY[CTL][1])]
q=[(fl(r['halpha_here_kms'])-fl(r['halpha_ren_2018_kms'])) for r in rd('control_pb6914.csv')]; m=sum(q)/len(q); print('   PB 6914, six spectra: here minus Ren et al. 2018 %+.0f km/s, scatter %.0f, largest %.0f'%(m,(sum((a-m)**2 for a in q)/5)**.5,max(map(abs,q)))); SAY.append('within %d km/s'%math.ceil(max(map(abs,q))))
print('10. Text of the entry'); T=os.path.join(H,'..','..',ID+'.md'); num=lambda s,d:'%d'%round(d[s][0]) if s in d else '–'
for s in ROWS9: SAY.append('| %s | %.3f | %d / %d | %s | %s |'%(s,24/F(s,'ztf_cycles_per_day'),*cnt[s],num(s,HY),num(s,CA)))
for s,a in MASS.items(): SAY.append('%.2f to %.2f'%(a[0],a[2]))
for s,(ke0,ee,k0,e0) in AD.items(): SAY.append('%d ± %d'%(k0,e0))
hrs='%.1f to %.1f hours'%(min(24/F(s,'ztf_cycles_per_day') for s in ROWS9),max(24/F(s,'ztf_cycles_per_day') for s in ROWS9)); swing='%d to %d km/s'%(round(lo/5)*5,round(hi/5)*5); a65,b12=sum(cnt[s][0] for s in ROWS9),sum(cnt[s][1] for s in ROWS9); word={2:'two',7:'seven'}
masses='%.2f to %.2f and %.1f to %.1f suns'%tuple(x for s in AD for x in (MASS[s][0],MASS[s][2]))
CLAIM=['once every '+hrs,'SDSS (%d spectra) or DESI (%d)'%(a65,b12),'swings by '+swing,'SDSS alone shows the motion in %s stars, DESI alone in %s.'%(word[len(al['SDSS'])],word[len(al['DESI'])])]
CARD=['nine steady brightness waves, '+hrs,'"%d spectra; alone it shows the motion in %s stars"'%(a65,word[len(al['SDSS'])]),'"%d spectra; alone it shows the motion in %s stars"'%(b12,word[len(al['DESI'])]),'"'+swing+'"','"'+masses+' in two stars"']
BODY=[a for a in SAY if a not in (hrs,swing) and not (a.count(' to ')==1 and a[0]=='0')]+[masses]
if os.path.exists(T):
    raw=open(T,encoding='utf-8').read(); head,body=raw[:raw.index('## Plain-language')],raw[raw.index('## Plain-language'):]; cl=next(l for l in head.splitlines() if l.startswith('claim:')); flat=lambda s:' '.join(s.split())
    for part,name,L in ((cl,'claim',CLAIM),(flat(head[head.index('summary_rows:'):head.index('viewer_data:')]),'summary',CARD),(flat(body),'text',BODY)):
        for a in L: need(a in part,'the %s says: %s'%(name,a))
    print('   %d quoted passages compared (claim, summary rows, text)'%(len(CLAIM)+len(CARD)+len(BODY)))
else: print('   entry not found beside this folder; expected passages:'); [print('     ',a) for a in CLAIM+CARD+BODY]
if BAD: sys.exit('FAILED: %d'%len(BAD))
print('All quoted numbers follow from the tables.')
