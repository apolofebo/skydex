"""Step 2. Download SDSS DR20 galaxy and quasar redshifts from SkyServer, in slices of right ascension, into sdss/."""
import subprocess,concurrent.futures as cf,os,time
os.makedirs('sdss',exist_ok=True)
def f(k):
    a,b=k*3.0,(k+1)*3.0
    q=f"select specObjID,ra,dec,z,zErr,zWarning,class,subClass,plate,mjd,fiberID,snMedian from SpecObj where ra>={a} and ra<{b} and class<>'STAR' and z>0.003"
    for t in range(4):
        subprocess.run(['curl','-s','-m','90','-G','https://skyserver.sdss.org/dr20/SkyServerWS/SearchTools/SqlSearch','--data-urlencode','cmd='+q,'--data-urlencode','format=csv','-o',f'sdss/{k}.csv'])
        n=open(f'sdss/{k}.csv').read(60)
        if n.startswith('#Table1\nspec') or n.startswith('#Table1\r\nspec'): return k,'ok'
        time.sleep(3)
    return k,n
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(f,range(120)):
        if r[1]!='ok': print(r)
