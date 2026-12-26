"""Compare time-stamped Skydex sky-neighbor flags at their own epochs."""
from forecast import np,pd,eng,z,hi,planets

def generate():
    from astropy.time import Time
    from jplephem.spk import SPK
    data=pd.DataFrame([
        ['cfht-2025-nm669-20p87yr-148au-extreme-tno-precovery',60915.1605656,348.6145158,-8.0167226],
        ['decam-dtn0007',58727.10750,349.0820171,-5.7364337],
        ['decam-dtn0008',58727.10750,348.9836418,-6.0342087],
        ['decam-dtn0009',58727.10750,349.7125989,-6.0306590],
    ],columns=['skydex_id','mjd','ra','dec'])
    eph=SPK.open('de440s.bsp')
    t=Time(data.mjd.values,format='mjd',scale='utc').tdb.jd
    data['dt']=t-2400000.5-57744
    data[['x','y','z']]=(eph[0,3].compute(t)+eph[3,399].compute(t)).T/149597870.7
    data.to_csv('flags.csv',index=False)

def check(write=False):
    data=pd.read_csv('flags.csv')
    a,d=np.radians(data[['ra','dec']].values.T)
    ref=np.stack([np.cos(a)*np.cos(d),np.sin(a)*np.cos(d),np.sin(d)],axis=-1)
    for r in pd.read_csv('catalog.csv').itertuples():
        s=np.array([r.x,r.y,r.z,r.vx,r.vy,r.vz])
        out=np.zeros_like(ref)
        eng(s,z['step'],z['lo'],hi,planets,z['gm'],len(data),np.ascontiguousarray(data.dt),
            np.ascontiguousarray(data[['x','y','z']]),out)
        data[r.name]=np.degrees(np.arccos((out*ref).sum(1)))
    table=data.drop(columns=['x','y','z','dt'])
    if write:table.to_csv('separations.csv',index=False,float_format='%.12g')
    print(table.round(3).to_string(index=False))
    return table

if __name__=='__main__':
    generate()
    check(True)
