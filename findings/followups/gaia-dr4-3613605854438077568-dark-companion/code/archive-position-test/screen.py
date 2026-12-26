"""Rank dark-companion candidates using catalogue data only.

AMRF (Shahaf et al. 2019) = (a0/plx) M1^(-1/3) P^(-2/3). For an MS primary it has a
maximum for one luminous MS companion and a larger one for an equal-mass inner MS pair.
Above BOTH, main-sequence companions of any arrangement tested here cannot explain the orbit. (A white dwarf plus a faint red dwarf still can.)

Usage: screen.py WORKDIR   pulls the DR4 orbits, screens them, writes WORKDIR/screen.json
and WORKDIR/shortlist.csv.
"""
import csv,glob,json,os,sys,numpy as np
from gaia import query,query_ids,rows
F=lambda R,k:np.array([float(r[k]) if r.get(k) not in(None,'','null') else np.nan for r in R])
# MS G-band absolute magnitude -> mass (Pecaut & Mamajek style, solar metallicity)
MG=np.array([-1.0,0.6,1.3,1.8,2.3,2.7,3.2,3.6,4.1,4.45,4.7,5.0,5.4,5.8,6.3,7.0,7.6,8.1,8.8,9.4,10.1,11.0,11.9,13.0,14.3])
MM=np.array([4.7,2.75,2.05,1.88,1.75,1.61,1.46,1.33,1.18,1.08,1.02,.98,.93,.88,.82,.73,.68,.64,.57,.5,.43,.32,.23,.16,.11])
mass=lambda g:np.interp(g,MG,MM); lumG=lambda m:10**(-.4*np.interp(m,MM[::-1],MG[::-1]))
def amrf_max(m1,pair):
    q=np.linspace(.02,2 if pair else 1,400); m2=q*m1
    L=(2*lumG(m2/2) if pair else lumG(m2))/lumG(m1); L=np.where(m2>(2 if pair else 1)*m1*1.0001,np.inf,L)
    f=L/(1+L); A=q/(1+q)**(2/3)*(1-f*(1+q)/q); return np.nanmax(np.abs(np.where(np.isfinite(A),A,0)))
def m2dark(fm,m1):
    m2=np.full_like(fm,1.); 
    for _ in range(200): m2=(fm*(m1+m2)**2)**(1/3)
    return m2
def pull(W,fmin=0.45):
    """Quality orbits with mass function > fmin, plus their gaia_source rows."""
    c="source_id,solution_type,period,period_error,eccentricity,inclination,semi_major_axis,semi_major_axis_error,parallax,parallax_error,significance,gof"
    R=[]
    for tab in ("nss_two_body_orbit","nss_two_body_orbit_supp"):
        for st in ("Orbital","AstroSpectroSB1"):
            R+=rows(query(f"SELECT {c} FROM gaiadr4.{tab} WHERE solution_type='{st}' AND parallax>0.02 AND semi_major_axis*semi_major_axis*semi_major_axis*133407.6 > {fmin}*period*period*parallax*parallax*parallax",f"{W}/s1_nss_{tab}_{st}.csv"))
    f=float
    ids=[r['source_id'] for r in R if f(r['significance'])>10 and 3*((f(r['semi_major_axis_error'])/f(r['semi_major_axis']))**2+(f(r['parallax_error'])/f(r['parallax']))**2)**.5<.5]
    query_ids("SELECT source_id,tentative_parallax_bias,ra,dec,l,b,phot_g_mean_mag,bp_rp,ag,ebpminrp FROM gaiadr4.gaia_source WHERE source_id IN ({ids})",ids,f"{W}/s1_gaia.csv")
if __name__=='__main__':
    W=sys.argv[1]; os.makedirs(W,exist_ok=True); pull(W)
    R=[]
    for f in glob.glob(W+'/s1_nss*.csv'): R+=[dict(r,supp='supp' in f) for r in csv.DictReader(open(f))]
    g={r['source_id']:r for r in csv.DictReader(open(W+'/s1_gaia.csv'))}
    R=[dict(g[r['source_id']],**r) for r in R if r['source_id'] in g]
    v={k:F(R,k) for k in 'semi_major_axis semi_major_axis_error parallax parallax_error period eccentricity significance gof tentative_parallax_bias phot_g_mean_mag bp_rp ag ebpminrp b inclination'.split()}
    plx=v['parallax']-np.nan_to_num(v['tentative_parallax_bias']); rng=np.random.default_rng(0); n=len(R)
    P=v['period']/365.25; ag=np.nan_to_num(v['ag']); 
    p_s=plx[:,None]+rng.normal(size=(n,300))*np.hypot(v['parallax_error'],.007)[:,None]; a_s=v['semi_major_axis'][:,None]+rng.normal(size=(n,300))*v['semi_major_axis_error'][:,None]
    good=p_s>.02; fm_s=np.where(good,(a_s/np.where(good,p_s,1))**3/P[:,None]**2,np.nan)
    M=v['phot_g_mean_mag']+5*np.log10(plx/100)-ag; col=v['bp_rp']-np.nan_to_num(v['ebpminrp'])
    m1=mass(M); fm=(plx>0)*(v['semi_major_axis']/plx)**3/P**2
    fm16=np.nanpercentile(fm_s,16,axis=1); fm2=np.nanpercentile(fm_s,2.3,axis=1)
    grid=np.linspace(.12,3,60); s1=np.array([amrf_max(m,0) for m in grid]); s2=np.array([amrf_max(m,1) for m in grid])
    amrf=(fm/m1)**(1/3); lo=(fm2/m1)**(1/3); lim1=np.interp(m1,grid,s1); lim2=np.interp(m1,grid,s2)
    # MS locus: expected colour at this M_G; stars far redder are giants/subgiants
    MGc=np.array([1.3,2.3,3.2,4.1,4.7,5.4,6.3,7.6,8.8,10.1,11.9,14.3]); CC=np.array([.1,.4,.6,.75,.82,.95,1.15,1.6,1.95,2.35,2.9,4])
    dcol=col-np.interp(M,MGc,CC)
    for i,r in enumerate(R): r.update(MG0=M[i],col0=col[i],dcol=dcol[i],M1=m1[i],fm=fm[i],fm16=fm16[i],amrf=amrf[i],amrf_lo=lo[i],lim1=lim1[i],lim2=lim2[i],plxc=plx[i])
    m2=m2dark(fm,m1); m2lo=m2dark(fm2,m1)
    for i,r in enumerate(R): r.update(M2=m2[i],M2lo=m2lo[i])
    json.dump(R,open(W+'/screen.json','w'),default=float)
    print('all',n,'amrf limits at M1=0.5,0.8,1.0,1.3',[(round(float(np.interp(x,grid,s1)),2),round(float(np.interp(x,grid,s2)),2)) for x in(.5,.8,1,1.3)])
    ms=(M>3.5)&(np.abs(dcol)<.35); 
    for nm,c in (('MS primary',ms),('+ amrf> single MS',ms&(amrf>lim1)),('+ 2sig > inner pair',ms&(lo>lim2)),('+ M2lo>1.4',ms&(lo>lim2)&(m2lo>1.4)),('+ fm<2 (below ESA cut)',ms&(lo>lim2)&(m2lo>1.4)&(fm<2)),('+ G>16 or plx<1',ms&(lo>lim2)&(m2lo>1.4)&(fm<2)&((v['phot_g_mean_mag']>16)|(plx<1)))): print(nm,int(c.sum()))
    S=[r for r,k in zip(R,ms&(lo>lim2)&(m2lo>1.4)) if k]; S.sort(key=lambda r:-r['M2lo'])
    with open(W+'/shortlist.csv','w') as f:
        f.write('source_id,G,period_d,ecc,plx_corr,M1,M2,M2_2sig_low\n')
        for r in S: f.write(f"{r['source_id']},{float(r['phot_g_mean_mag']):.2f},{float(r['period']):.1f},{float(r['eccentricity']):.2f},{r['plxc']:.3f},{r['M1']:.2f},{r['M2']:.2f},{r['M2lo']:.2f}\n")
    print('shortlist',len(S),'->',W+'/shortlist.csv')
