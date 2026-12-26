"""table of all significant ring waves in both visits -> modes.csv, and a short printed version"""
import sys,csv; sys.path.insert(0,'work/wC'); from wf import *
F={v:pickle.load(open(W+'fine_v%d.pkl'%v,'rb')) for v in (1,2)}; Q={v:pickle.load(open(W+'freq_v%d.pkl'%v,'rb')) for v in (1,2)}
EP={1:2460708.5680738916,2:2460955.765057}; dt=EP[2]-EP[1]; wr=lambda x:(x+180)%360-180; INF={'gamma':1.4,'epsilon':4.,'lambda':2.,'eta':1.2,'alpha':1.1}
MO=dict(Cordelia=1074.52320,Ophelia=956.418293,Cressida=776.5826393)
def ident(r,m,k):
    g=(m,k)
    if r=='lambda': return "light of the moon Cordelia itself, not a ring wave",None
    if r=='gamma':
        if g==(6,-1): return 'forced by Ophelia (6:5), published','Ophelia'
        if g==(0,1): return 'free mode m=0, published',None
        if g in((1,1),(2,1)): return 'free mode m=-%d, published'%m,None
        if g==(3,-1): return 'free m=3 wave of the comb; NOT the published m=3 mode (phase off by 110-155 +- 50 deg, 3-5 times weaker, speed differs)',None
        return {-1:'free, inward-type comb (m-1)n+w',1:'free, outward-type comb (m+1)n-w',0:'co-moving clump pattern',2:'second-order term',-2:'second-order term'}[k],None
    if r=='delta':
        D={(2,-1):'free mode m=2, published',(23,-1):'forced by Cordelia (23:22), published',(4,-2):'second harmonic of the m=2 mode',(6,-3):'third harmonic of the m=2 mode',(46,-2):"second harmonic of Cordelia's wave"}
        if g in D: return D[g],('Cordelia' if m==23 else None)
        for s in range(-4,5):
            if s and g==(23+2*s,-1-s): return "sideband: Cordelia's wave %+d x m=2 mode"%s,None
            if s and g==(46+2*s,-2-s): return "sideband: harmonic of Cordelia's wave %+d x m=2 mode"%s,None
        return {0:'co-moving clump pattern or leakage'}.get(k,'weak; leakage from gamma possible'),None
    if r=='epsilon':
        D={(24,1):'forced by Cordelia (24:25), published',(14,-1):'forced by Ophelia (14:13), published',(48,2):"second harmonic of Cordelia's wave",(28,-2):"second harmonic of Ophelia's wave"}
        if g in D: return D[g],{24:'Cordelia',14:'Ophelia'}.get(m)
        for s in (-1,1,-2,2):
            if g==(24+s,1-s): return "sideband: Cordelia's wave %+d x the ring's eccentric shape%s"%(s,' (or free mode)' if g==(26,-1) else ''),None
            if g==(14+s,-1-s): return "sideband: Ophelia's wave %+d x the ring's eccentric shape"%s,None
        if g in((2,0),(1,1),(3,-1)): return 'm=2 pattern moving with the ring (times the eccentric shape)',None
        if k==-1: return 'free inward-type mode (candidate)',None
        return {1:'outward-type, unexplained or free',0:'co-moving pattern'}.get(k,'second-order term'),None
    if r=='eta':
        if g==(3,-1): return 'forced by Cressida (3:2), published; blended with gamma','Cressida'
        if k==0: return 'co-moving clump pattern'+(' (not secure at m<3)' if m<3 else ''),None
        return 'leakage from the gamma ring',None
    if r in('alpha','beta'): return ('leakage from the gamma ring' if m==0 else 'weak, not secure'),None
    if m<=4: return 'not secure at low m (errors of the assumed eccentric ring shape; rings 6, 5, 4 partly blended)',None
    return {-1:'free inward-type mode',0:'co-moving clump pattern',1:'outward-type'}[k]+(' (rings 6, 5, 4 partly blended)' if r!='5' or k!=-1 else ' (new)'),None
S6=pickle.load(open(W+'sub6.pkl','rb'))
def sys2(q): return np.degrees(np.sqrt(np.mean([np.angle(z[q]/S6['z1'][q])**2 for z,e,s in S6['out'].values()])))     # phase error of a visit-2-like time coverage, from visit-1 subsets
rows=[]
def val(v,q):
    f=F[v]; n=len(f['r']); a,b=f['u'][q],f['u'][n+q]; A=np.hypot(a,b); r=RN[f['r'][q]]; e=f['e'][q]*INF.get(r,1); return A,e,np.degrees(np.arctan2(b,a)),np.degrees(e/A)
f=F[1]
for q in range(len(f['r'])):
    i,m,k=int(f['r'][q]),int(f['m'][q]),int(f['k'][q]); r=RN[i]; A1,e1,p1,s1=val(1,q); A2,e2,p2,s2=val(2,q); n1,n2=A1/e1,A2/e2; s2=np.hypot(s2,sys2(q))
    if not (n1>=8 or (n1>=5 and n2>=5)): continue
    if r in('alpha','beta') and m>0 and 100*A1/f['I0'][i]<.15: continue
    d,moon=ident(r,m,k); w0=m*ND[i]+k*KP[i]; mm=max(m,1); O0=w0/mm; Op=MO[moon] if moon else O0; o=dict(ring=r,m=m,family_k=k,identification=d,predicted_speed_deg_per_day='%.5f'%Op)
    for v,(A,e,p,s) in ((1,(A1,e1,p1,s1)),(2,(A2,e2,p2,s2))):
        z=np.flatnonzero(Q[v]['idx']==q); I=max(f['I0'][i] if v==1 else F[2]['I0'][i],50.); inf=INF.get(r,1)
        o.update({'V%d_speed'%v:'%.3f'%((w0+Q[v]['dw'][z[0]])/mm) if len(z) else '','V%d_speed_err'%v:'%.3f'%(Q[v]['edw'][z[0]]/mm*inf) if len(z) else '','V%d_amp_DN_per_deg'%v:'%.3f'%A,'V%d_amp_err'%v:'%.3f'%e,'V%d_amp_percent'%v:'%.3f'%(100*A/I),'V%d_SN'%v:'%.1f'%(A/e),'V%d_phase_deg'%v:'%.1f'%(p%360),'V%d_phase_err'%v:'%.1f'%s,'V%d_longitude_of_maximum_deg'%v:('%.2f'%(p/m%(360/m)) if m else '')})
    res=wr(p2-p1-mm*Op*dt if m else p2-p1-w0*dt); se=np.hypot(s1,s2); o['phase_advance_minus_prediction_deg']='%.1f'%res; o['phase_advance_err']='%.1f'%se
    j=m+k; o['two_visit_speed']='';o['two_visit_speed_err']='';o['implied_radius_minus_ring_centre_km']=''
    if min(n1,n2)>=4 and (moon or abs(j)<=11): o['two_visit_speed']='%.4f'%(Op+res/mm/dt); o['two_visit_speed_err']='%.4f'%(se/mm/dt)
    if min(n1,n2)>=4 and j and not moon and abs(j)<=11: o['implied_radius_minus_ring_centre_km']='%.2f'%(-res/dt/j/ND[i]/1.5*RA[i])
    rows.append(o)
rows.sort(key=lambda o:(RN.index(o['ring']),int(o['family_k']),int(o['m'])))
with open(W+'modes.csv','w',newline='') as fo:
    fo.write('# Ring waves of Uranus in Webb NIRCam F150W images. brightness wave = A cos(m*longitude - m*speed*t - phase); t in days from the epoch; longitude inertial, from the ascending node of Uranus equator on the J2000 equator.\n# V1 epoch JD %.6f (2 Feb 2025), V2 epoch JD %.6f (7 Oct 2025), light-emission time TDB. m=0: speed column is the oscillation frequency in deg/day. family_k: m*speed = m*n + k*(n - precession); -1 inward type, +1 outward type, 0 co-moving.\n# Errors are scaled up by the odd-against-even exposure test (gamma 1.4, epsilon 4, eta 1.2, lambda 2, alpha 1.1). Visit 2 covers only 0.158 d; its phase errors include the scatter found when visit 1 is cut to the same length.\n'%(EP[1],EP[2])); w=csv.DictWriter(fo,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(len(rows),'waves in the table'); from collections import Counter; print(Counter((o['ring'],int(o['family_k'])) for o in rows))
for o in rows:
    if float(o['V1_amp_percent'])>(.8 if o['ring'] in('gamma','6','5','4','eta','lambda','alpha','beta') else .25): print('%-7s m=%2s k=%+2d  pred %10s | V1 %8s+-%-5s %6s%% SN %5s ph %5s | V2 %8s+-%-5s %6s%% SN %5s ph %5s | dphi %6s+-%-4s | 2-visit %s+-%s da %s | %s'%(o['ring'],o['m'],int(o['family_k']),o['predicted_speed_deg_per_day'],o['V1_speed'],o['V1_speed_err'],o['V1_amp_percent'],o['V1_SN'],o['V1_phase_deg'],o['V2_speed'],o['V2_speed_err'],o['V2_amp_percent'],o['V2_SN'],o['V2_phase_deg'],o['phase_advance_minus_prediction_deg'],o['phase_advance_err'],o['two_visit_speed'],o['two_visit_speed_err'],o['implied_radius_minus_ring_centre_km'],o['identification']))
