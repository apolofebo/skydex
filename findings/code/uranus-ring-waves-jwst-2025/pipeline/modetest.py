"""test 2: do the published ring shapes (occultations 1977-2006, French et al. 2024, Tables 5, 6, 19) predict where the rings are brightest in the Webb images?
rule tested: a ring is brightest where it is widest (width = outer edge - inner edge; if only one edge or only the centre line was measured, inward-type modes move the outer edge, outward-type the inner edge)"""
import sys; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; EP={1:2460708.5680738916,2:2460955.765057}; J0=2446450.0; wr=lambda x:(x+180)%360-180; INF={'gamma':1.4,'epsilon':4.}
LM={'Cordelia':({1:352.11,2:291.05},70.00),'Ophelia':({1:293.20,2:196.91},298.08)}      # longitudes measured in the images (out/orb_sw_v*.pkl) and adopted at the 1986 epoch
W0=dict(gamma=3.38,delta=4.98,epsilon=58.57)      # mean ring width, km (Table 5: outer minus inner edge)
# ring, m, k, inner edge (A,sA,delta,sd) or None, outer edge, centre line, pattern speed, error, moon
T=[('gamma',0,1,(6.137,.138,309.462,1.178),(4.702,.128,313.066,1.574),(5.509,.076,311.695,.750),1145.576845,.000352,None),
('gamma',1,1,(1.656,.120,31.309,4.318),(1.955,.122,25.258,3.578),(1.822,.067,25.852,2.169),2292.904186,.001054,None),
('gamma',2,1,(1.099,.146,35.175,2.940),None,(.690,.079,26.843,2.762),1720.117977,.001217,None),
('gamma',3,-1,None,(.935,.129,56.867,2.520),(.577,.073,54.989,2.254),765.399832,.001152,None),
('gamma',6,-1,None,(.892,.117,28.027,1.363),(.637,.063,32.518,1.171),956.418293,.000037,'Ophelia'),
('delta',2,-1,(2.349,.105,171.686,1.527),(4.035,.105,171.248,.885),(3.169,.059,170.383,.666),562.516205,.000258,None),
('delta',23,-1,None,None,(.339,.063,6.844,.472),1074.523021,.000189,'Cordelia'),
('epsilon',24,1,(1.011,.107,2.916,.259),None,(.443,.061,2.828,.346),1074.522889,.000099,'Cordelia'),
('epsilon',14,-1,None,(.590,.130,14.904,.704),(.383,.071,14.105,.628),956.418119,.000298,'Ophelia')]
rng=np.random.default_rng(5); R=[]
def wid(I,O,C,k,mm,N=4000):
    """complex width wave: width = Re[w exp(-i(mm*lam-...))] with phase = where the width is largest"""
    g=lambda E:(E[0]+E[1]*rng.standard_normal(N))*np.exp(1j*np.radians(mm*(E[2]+E[3]*rng.standard_normal(N)))); g0=lambda E:E[0]*np.exp(1j*np.radians(mm*E[2]))
    if I is None and O is None: return (g0(C),g(C)) if k>0 else (-g0(C),-g(C))
    z=0;s=0
    if I is not None: z=z+g0(I);s=s+g(I)
    if O is not None: z=z-g0(O);s=s-g(O)
    return z,s
print('ring m | predicted width wave | measured minus predicted phase of maximum brightness, visit 1 and 2 | brightness wave / width wave')
for ring,m,k,I,O,C,Om,sO,moon in T:
    i=RN.index(ring); mm=max(m,1); z,s=wid(I,O,C,k,mm); a0=np.degrees(np.angle(z)); sa=np.degrees(np.std(np.angle(s/z))); w=abs(z); sw=np.std(np.abs(s)); out=[]
    for v in (1,2):
        f=F[v]; n=len(f['r']); q=np.flatnonzero((f['r']==i)&(f['m']==m)&(f['k']==k))[0]; a,b=f['u'][q],f['u'][n+q]; A=np.hypot(a,b); p=np.degrees(np.arctan2(b,a)); e=np.degrees(f['e'][q]*INF.get(ring,1)/A); t=EP[v]-J0
        if moon: pred=a0+mm*(LM[moon][0][v]-LM[moon][1]); sp=np.hypot(sa,mm*.1)         # locked to the moon: carried by the moon's measured longitude
        else: pred=a0+mm*Om*t; sp=np.hypot(sa,mm*sO*t)
        out.append((wr(p-pred),np.hypot(sp,e),e,100*A/f['I0'][i],sp))
    fr=[o[3]/(100*w/W0[ring]) for o in out]; R.append((ring,m,k,out,fr,w,sw,moon)); print('%-8s m=%+3d %-9s | %.2f +- %.2f km (%.0f%% of the width) | %+6.1f / %+6.1f, prediction error %.0f, Webb error %.1f/%.1f | %.1f%%/%.1f%% -> ratio %.2f/%.2f'%(ring,m if k<0 else -m,moon or 'free',w,sw,100*w/W0[ring],out[0][0],out[1][0],out[0][4],out[0][2],out[1][2],out[0][3],out[1][3],*fr))
pickle.dump(R,open(W+'modetest.pkl','wb'))
g=[(x[3][v][0],np.hypot(x[3][v][1],5)) for x in R if not (x[0]=='gamma' and x[1] in(1,3)) for v in (0,)]; d,e=np.array(g).T; print('7 modes without gamma m=-1 and m=3: phase offsets visit 1',np.round(d,1),'errors',np.round(e,1),'chi2 %.1f for %d; chance that random phases agree this well: %.1e'%(((d/e)**2).sum(),len(d),np.prod(np.minimum(1,np.maximum(np.abs(d),e)/180))))
