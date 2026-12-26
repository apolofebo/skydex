"""Cuts the pixels around a place out of the public TESS full-frame cubes on MAST. vfv = AT 2026vfv, ymf = AT 2026ymf.
Input: sec_NAME.json = answer of mast.stsci.edu/tesscut/api/v0.1/sector?ra=..&dec=..&radius=0
Usage: python3 sectors106_107_tess_pixels.py DIR NAME RA DEC SECTOR HALF_WIDTH_PX   (writes DIR/cut/NAME_sSSSS.npz)"""
import sys,os,json,time,urllib.request,warnings; import numpy as np; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from concurrent.futures import ThreadPoolExecutor
D,name,ra,de,s,H=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]); UA={'User-Agent':'archive-client/1.0'}
def rng(u,a,b):
    for k in range(5):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={**UA,'Range':'bytes=%d-%d'%(a,b-1)}),timeout=120).read()
            if len(r)==b-a: return r
            e='short'
        except Exception as x: e=x
        time.sleep(2)
    raise RuntimeError(repr(e)[:200])
def hdr(b,p):
    e=p
    while True:
        blk=b[e:e+2880].decode('ascii'); e+=2880
        if any(blk[i:i+80].rstrip()=='END' for i in range(0,2880,80)): break
    return fits.Header.fromstring(b[p:e].decode('ascii')),e
q=json.load(open(f'{D}/sec_{name}.json'))['results']; r=[x for x in q if int(x['sector'])==s][0]; cam,ccd=int(r['camera']),int(r['ccd'])
u=f'https://stpubdata.s3.amazonaws.com/tess/public/mast/tess-s{s:04d}-{cam}-{ccd}-cube.fits'; t0=time.time()
b=rng(u,0,2880*30); h0,p=hdr(b,0); h1,p=hdr(b,p); n2,nt,nc,nr=[h1['NAXIS%d'%i] for i in (1,2,3,4)]; off=p; sz=4*n2*nt*nc*nr; e=off+(sz+2879)//2880*2880
b=rng(u,e,e+2880*60); h2,p2=hdr(b,0); tb=rng(u,e,e+p2+(h2['NAXIS1']*h2['NAXIS2']+h2.get('PCOUNT',0)+2879)//2880*2880)
import io; T=fits.HDUList([fits.PrimaryHDU(),]); T=fits.open(io.BytesIO(fits.PrimaryHDU().header.tostring().encode()+tb))[1].data; cols=T.columns.names
i=nt//2; hh=fits.Header()
while True:
    ok=T['WCSAXES'][i]==2 if 'WCSAXES' in cols else True
    if ok and np.isfinite(T['CRVAL1'][i]): break
    i+=1
for c in cols:
    if c.startswith(('CTYPE','CRVAL','CRPIX','CD1','CD2','CUNIT','CDELT','A_','B_','AP_','BP_','WCSAXES','RADESYS','EQUINOX','NAXIS1','NAXIS2')):
        v=T[c][i]; v=v.item() if hasattr(v,'item') else v; hh[c]=v if not isinstance(v,str) else v.strip()
w=WCS(hh); x,y=[float(v) for v in w.all_world2pix(ra,de,0)]; X,Y=int(round(x)),int(round(y))
c0,c1=max(0,X-H),min(nc,X+H+1); r0,r1=max(0,Y-H),min(nr,Y+H+1)
def row(k): o=off+4*n2*nt*(k*nc+c0); return np.frombuffer(rng(u,o,o+4*n2*nt*(c1-c0)),'>f4').reshape(c1-c0,nt,n2)[:,:,0].astype('f4')
with ThreadPoolExecutor(6) as ex: A=np.array(list(ex.map(row,range(r0,r1))))
F=np.transpose(A,(2,0,1)); ts,te=np.array(T['TSTART'],float),np.array(T['TSTOP'],float); bc=np.array(T['BARYCORR'],float) if 'BARYCORR' in cols else np.zeros(nt)
np.savez(f'{D}/cut/{name}_s{s:04d}.npz',F=F,t=(ts+te)/2,q=np.array(T['DQUALITY']),bc=bc,c0=c0,r0=r0,x=x-c0,y=y-r0,cam=cam,ccd=ccd,wcs=hh.tostring())
print(name,'S%d'%s,cam,ccd,'cube n2,nt',n2,nt,'pixel',round(x,2),round(y,2),'shape',F.shape,'time %.2f..%.2f'%(np.nanmin(ts[ts>0]),np.nanmax(te)),'%.0f s'%(time.time()-t0),flush=True)
