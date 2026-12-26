"""Nearby comparison stars (Gaia DR3, 2MASS, AllWISE) for infrared_pair_test.py. Run from the folder above sed/."""
import urllib.request,urllib.parse
def viz(src,cols,out,extra={}):
    u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?'+urllib.parse.urlencode({'-source':src,'-c':'290.2725801 +28.7742107','-c.rm':60,'-out':cols,'-out.max':200000,**extra})
    t=urllib.request.urlopen(u,timeout=400).read().decode(); open(out,'w').write(t); print(out,t.count('\n'),flush=True)
viz('I/355/gaiadr3','Source,RA_ICRS,DE_ICRS,Plx,e_Plx,Gmag,BPmag,RPmag,RUWE,pmRA,pmDE','sed/gaia.tsv',{'Gmag':'12.5..15','RPlx':'>15','RUWE':'<1.2'})
viz('II/246/out','RAJ2000,DEJ2000,Jmag,Hmag,Kmag,e_Jmag,e_Hmag,e_Kmag,Qflg','sed/tm.tsv',{'Kmag':'<14.5','Qflg':'AAA'})
viz('II/328/allwise','RAJ2000,DEJ2000,W1mag,W2mag,e_W1mag,e_W2mag','sed/wise.tsv',{'W1mag':'<14.5'})
