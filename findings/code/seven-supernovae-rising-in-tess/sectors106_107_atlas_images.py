"""Lists the public ATLAS images of a place (CATCH, NASA PDS Small Bodies Node) and fetches small cutouts.
Usage: python3 sectors106_107_atlas_images.py DIR NAME RA DEC DATE0 DATE1 SIZE_DEG THREADS   (AT 2026vfv: 29.28774 -35.31490; 2025-10-01 to 2026-11-14; 0.12 degrees)
Input: DIR/atlas_NAME.json = answer of catch-api.astro.umd.edu/fixed?ra=..&dec=..&radius=0.1&sources=atlas_..."""
import ssl,http.client,json,sys,time,os,threading,queue
from urllib.parse import urlencode
C=ssl.create_default_context(); D,nm,ra,de,d0,d1,size,N=sys.argv[1:9]; O=f'{D}/atlas_{nm}'; os.makedirs(O,exist_ok=True); H='sbnsurveys.astro.umd.edu'
d=sorted((v for v in json.load(open(f'{D}/atlas_{nm}.json'))['data'] if d0<=v['date']<d1),key=lambda v:v['date']); Q=queue.Queue(); [Q.put(v) for v in d]; R=[]; t0=time.time()
def work():
    c=http.client.HTTPSConnection(H,timeout=60,context=C)
    while True:
        try: v=Q.get_nowait()
        except queue.Empty: return
        p=O+'/'+v['product_id'].split(':')[-1].replace('.fits','')+'.fits'
        if os.path.exists(p): R.append((1,0,'')); continue
        u='/api/images/'+v['product_id']+'?'+urlencode(dict(ra=ra,dec=de,size=size+'deg',format='fits')); s=0
        for k in range(4):
            try: c.request('GET',u,headers={'User-Agent':'archive-client/1.0'}); r=c.getresponse(); b=r.read(); s=r.status
            except Exception as e: s=0; b=repr(e).encode(); c.close(); c=http.client.HTTPSConnection(H,timeout=60,context=C)
            if s in (0,429,502,503,504): time.sleep(4*(k+1)); continue
            break
        ok=s==200 and b[:6]==b'SIMPLE'
        if ok: open(p+'.part','wb').write(b); os.rename(p+'.part',p)
        R.append((ok,len(b),'' if ok else (s,b[:120]))); time.sleep(.1)
T=[threading.Thread(target=work) for _ in range(int(N))]; [t.start() for t in T]; [t.join() for t in T]
print(nm,d0,d1,len(d),'wanted',sum(r[0] for r in R),'ok %.1f MB %.0f s'%(sum(r[1] for r in R)/1e6,time.time()-t0),[r[2] for r in R if not r[0]][:3],flush=True)
