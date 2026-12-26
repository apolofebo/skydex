"""Bekanntheits- und Gegenstueckpruefung fuer eine Position. Aufruf: pruef.py ra dec [ra dec ...]"""
import subprocess,sys,json,re,glob,math
from concurrent.futures import ThreadPoolExecutor
def hol(url,**p):
    a=['curl','-sL','-m','45','-G',url]
    for k,v in p.items(): a+=['--data-urlencode',f'{k.replace("__","-")}={v}']
    return subprocess.run(a,capture_output=True,text=True).stdout
def simbad(ra,de,r=30):
    q=f"SELECT TOP 8 main_id,otype,ra,dec,rvz_redshift,sp_type,DISTANCE(POINT('ICRS',ra,dec),POINT('ICRS',{ra},{de}))*3600 AS d FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r/3600}))=1 ORDER BY d"
    return hol('https://simbad.idia.ac.za/simbad/sim-tap/sync',request='doQuery',lang='adql',format='tsv',query=q).split('\n')[1:]
def viz(cat,ra,de,r,out='**'):
    t=hol('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv',**{'-source':cat,'-c':f'{ra} {de:+}','-c.rs':r,'-out.max':5,'-out.add':'_r','-out':out})
    z=[l for l in t.split('\n') if l and not l.startswith('#')]; 
    return [z[0].replace('\t',' | ')]+[l.replace('\t',' | ') for l in z[3:]] if len(z)>3 else []
KAT={'Milliquas':('VII/294',5),'ATNF Pulsare':('B/psr/psr',30),'FIRST':('VIII/92',10),'NVSS':('VIII/65/nvss',45),'LoTSS DR2':('J/A+A/659/A1/catalog',10),'TGSS':('J/A+A/598/A78/table3',30),'CIRADA VLASS1':('J/ApJS/255/30/comp',5),'Gaia DR3':('I/355/gaiadr3',4),'CatWISE':('II/365/catwise',5),'PS1':('II/349/ps1',3),'VSX':('B/vsx/vsx',10),'ROSAT':('IX/47/rassvar',60),'4XMM':('IX/69/xmm4d13s',15),'SUMSS':('VIII/81B/sumss212',30),'eRASS1':('J/A+A/682/A34/erass1-m',20)}
AUS={'Gaia DR3':'_r,Source,Gmag,BP-RP,Plx,e_Plx,pmRA,pmDE','CatWISE':'_r,Name,W1mproPM,W2mproPM','PS1':'_r,gmag,rmag,imag,zmag,rKmag,iKmag','CIRADA VLASS1':'_r,CompName,Ftot,e_Ftot,Fpeak,DQual','4XMM':'_r,4XMM,Flux8','eRASS1':'_r,IAUName,MLFlux1','LoTSS DR2':'_r,Source,SpeakTot,Speak,SumSpeak,Stot,e_Stot'}
def legacy(ra,de):
    q=f"select ra,dec,type,flux_g,flux_r,flux_z,flux_w1,flux_w2,q3c_dist(ra,dec,{ra},{de})*3600 as d from ls_dr10.tractor where q3c_radial_query(ra,dec,{ra},{de},0.0014) order by d limit 4"
    a=hol('https://datalab.noirlab.edu/tap/sync',REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q); 
    return a.split('\n')[:5] if a.startswith('ra') else [a[:80]]
def nahe_liste(ra,de):
    """Koordinaten aus den veroeffentlichten Listen (Volltext) und Census-Tabelle"""
    o=[]
    for f in glob.glob('/tmp/pap/*.txt'):
        for m in re.finditer(r'J(\d\d)(\d\d)(\d\d(?:\.\d+)?)?([+−–-])(\d\d)(\d\d)(\d\d(?:\.\d+)?)?',open(f,errors='ignore').read()):
            r=15*(int(m[1])+int(m[2])/60+float(m[3] or 30)/3600); d=(int(m[5])+int(m[6])/60+float(m[7] or 30)/3600)*(1 if m[4]=='+' else -1)
            s=math.hypot((r-ra)*math.cos(math.radians(de)),d-de)*3600
            if s<(20 if m[3] else 70): o.append(f'{f[9:-4]}: {m[0]} ({s:.0f}")')
    for f in glob.glob('/tmp/pap/*.txt'):   # Tabellen in Dezimalgrad
        for m in re.finditer(r'(?<![\d.])(\d{1,3}\.\d{2,7})[°◦,&\s]+([+−–-]?\d{1,2}\.\d{2,7})',open(f,errors='ignore').read()):
            r=float(m[1]);d=float(m[2].replace('−','-').replace('–','-'))
            if abs(d-de)<.006 and abs(r-ra)*math.cos(math.radians(de))<.006: o.append(f'{f[9:-4]}: {m[0]}')
    from astropy.table import Table
    t=Table.read('/tmp/pap/census.fits'); s=((t['RA']-ra)*math.cos(math.radians(de)))**2+(t['Dec']-de)**2; i=int(s.argmin())
    if s[i]**.5*3600<10: o.append(f"Census 2508.00976: dS={t['dS'][i]:.1f}")
    return sorted(set(o))
def alles(ra,de):
    J={'SIMBAD':lambda:simbad(ra,de),'Legacy':lambda:legacy(ra,de),'Listen':lambda:nahe_liste(ra,de)}
    for k,(c,r) in KAT.items(): J[k]=(lambda k=k,c=c,r=r:viz(c,ra,de,r,AUS.get(k,'*')))
    with ThreadPoolExecutor(6) as ex: R=dict(zip(J,ex.map(lambda f:f(),J.values())))
    return R
if __name__=='__main__':
    a=list(map(float,sys.argv[1:]))
    for ra,de in zip(a[::2],a[1::2]):
        print('=====',ra,de)
        for k,v in alles(ra,de).items():
            v=[x for x in v if x.strip()]
            print(f'[{k}]',*( [x[:260] for x in v] or ['-']),sep='\n   ' if v else ' ')
