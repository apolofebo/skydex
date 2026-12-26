"""Predictions from the orbits excluding the December 10 visit."""
from nodip import *
def crossing():
    grid = np.arange(-300,301) / 1440
    out=[]
    ix=7
    for j,w in enumerate(pd.read_csv('excluded.csv').iloc[:6,1:6].values):
        def proj(dt):
            dates=t[ix]+dt
            return np.linalg.norm(orbit(w,dates,G[ix:ix+1],d[ix:ix+1]),axis=1)*AU*d[ix]/MAS
        near=proj(grid)
        i=near.argmin()
        q=pd.read_csv('light.csv').query("visit=='ifoo02' and radius==9")
        z=proj(q.mjd.to_numpy()-a.mjd[ix])
        out.append([j,w[0],near[300],a.mjd[ix]+grid[i],near[i],*z])
    return pd.DataFrame(out,columns='branch period_day at_0341_km near_mjd_utc near_km exp1 exp2 exp3 exp4 exp5'.split())
if __name__=='__main__':
    q=crossing()
    print(q.round(3).to_string(index=False))
    q.to_csv('passage.csv',index=False,float_format='%.12g')
