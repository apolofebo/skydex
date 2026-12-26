"""Download and verify each public CCD, then repeat both prediction tests."""
from psf import *
import hashlib,os,requests
from types import SimpleNamespace
cache=Path(sys.argv[1]).resolve()
cache.mkdir(exist_ok=True,parents=True)
os.chdir(Path(__file__).resolve().parent)
rng=np.random.default_rng(8808912)
theta=rng.uniform(-np.pi,np.pi,16384)
d=np.sqrt(rng.uniform(5**2,58**2,len(theta)))
offset=np.vstack(([0.,0.],np.c_[np.cos(theta)*d,np.sin(theta)*d]))
for r in pd.read_csv('inputs.csv').itertuples():
    f=cache/(r.k+'.fits')
    if not f.exists():
        rep=requests.get(r.url,timeout=150)
        rep.raise_for_status()
        assert rep.content.startswith(b'SIMPLE')
        f.write_bytes(rep.content)
    with fits.open(f) as h:
        im=h[1].data
        assert h[1].name==r.ext
        assert hashlib.sha256(im.astype('<f4').tobytes()).hexdigest()==r.sha256
        w=WCS(h[1].header)
        sky=np.array([r.ra0,r.dec0])
        xy=w.all_world2pix([sky],0)[0]
        v,tpl,ct,sc=prof(im,w,SimpleNamespace(nm=r.k,mjd=r.mjd),xy,r.fw)
        mask=~np.isfinite(im)
        for j,rd in enumerate([sky,np.array([r.ra1,r.dec1])]):
            grid=w.all_world2pix(rd+offset/[np.cos(np.radians(rd[1])),1]/3600,0)+v[:2]
            vals=np.concatenate([scores(im,g,tpl,mask)[0] for g in np.array_split(grid,16)])
            z=(vals-np.nanmedian(vals[1:]))/mad(vals[1:])
            name=r.k+('-holdout' if j else '')+'.csv'
            if Path(name).exists():
                assert np.allclose(pd.read_csv(name).score,z,equal_nan=True,atol=1.e-6)
            else:
                np.savetxt(name,z,fmt='%.7f',header='score',comments='')
            print(name,'stars',ct,'scatter',round(sc,3),'response',round(z[0],3),flush=True)
        y,x=np.mgrid[30:-31:-1,30:-31:-1]
        pos=w.all_world2pix(sky+np.c_[x.ravel(),y.ravel()]*.263/3600/[np.cos(np.radians(sky[1])),1],0)+v[:2]
        field=map_coordinates(im,pos.T[::-1],order=1).reshape(x.shape)
        np.savetxt(r.k+'-stamp.csv',(field-np.nanmedian(field))/mad(field),fmt='%.4f',delimiter=',')
