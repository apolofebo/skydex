"""Independent date-matched scan of Skydex header coordinates. Supply a findings directory."""
from forecast import np,pd,eng,z,hi,planets
from pathlib import Path
def scan(root):
    import yaml,sys
    from jplephem.spk import SPK
    from astropy.time import Time
    rows=[]
    for f in sorted(Path(root).glob('*.md')):
        if f.stem=='four-older-tno-tracks':continue
        try:
            c=yaml.load(f.read_text().split('---',2)[1],Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader))['coords']
            t,a,b=map(float,[c['epoch_mjd'],c['ra_deg'],c['dec_deg']])
            if np.isfinite(a+b+t) and z['lo']*z['step']+3<t-57744<hi*z['step']-3:
                rows.append([f.stem,t,a,b])
        except (TypeError,KeyError,IndexError,ValueError,yaml.YAMLError):continue
    data=pd.DataFrame(rows,columns=['skydex_id','mjd','ra','dec'])
    eph=SPK.open('de440s.bsp')
    t=Time(data.mjd.values,format='mjd',scale='utc').tdb.jd
    data['dt']=t-2457744.5
    data[['x','y','z']]=(eph[0,3].compute(t)+eph[3,399].compute(t)).T/149597870.7
    a,d=np.radians(data[['ra','dec']].values.T)
    ref=np.stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)],axis=-1)
    rows=[]
    for r in pd.read_csv('catalog.csv').itertuples():
        s=np.array([r.x,r.y,r.z,r.vx,r.vy,r.vz])
        out=np.zeros_like(ref)
        eng(s,z['step'],z['lo'],hi,planets,z['gm'],len(data),np.ascontiguousarray(data.dt),
            np.ascontiguousarray(data[['x','y','z']]),out)
        data['separation_deg']=np.degrees(np.arccos(np.clip((out*ref).sum(1),-1,1)))
        subset=data.nsmallest(6,'separation_deg').copy()
        subset['name']=r.name
        subset['searched']=len(data)
        rows.append(subset)
    result=pd.concat(rows)[['name','skydex_id','mjd','ra','dec','separation_deg','searched']]
    print(result.to_string(index=False))
    result.to_csv('anchors.csv',index=False,float_format='%.12g')
if __name__=='__main__':
    import sys
    scan(sys.argv[1])
