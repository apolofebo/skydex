"""ADQL query against the Gaia archive with retries; caches CSV."""
import requests,time,os
def q(a,out=None,n=8):
    if out and os.path.exists(out):return open(out).read()
    for i in range(n):
        try:
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=a),timeout=170)
            if r.ok and '<' not in r.text[:50]:
                if out:open(out,'w').write(r.text)
                return r.text
            if i==0:print(r.status_code,r.text[:600].replace('\n',' '))
        except Exception as e:print(repr(e)[:100])
        time.sleep(15)
