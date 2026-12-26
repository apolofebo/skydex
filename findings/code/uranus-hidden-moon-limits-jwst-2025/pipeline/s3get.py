import urllib.request,sys,time,os,concurrent.futures as cf
B='https://stpubdata.s3.us-east-1.amazonaws.com/'
def rng(k,a,b,to=90):
    err=None
    for i in range(6):
        try:
            r=urllib.request.urlopen(urllib.request.Request(B+k,headers={'Range':'bytes=%d-%d'%(a,b)}),timeout=to).read()
            if len(r)==b-a+1: return r
            err=IOError('short read %d of %d'%(len(r),b-a+1))
        except Exception as e: err=e
        time.sleep(1+i)
    raise err
def size(k):
    r=urllib.request.urlopen(urllib.request.Request(B+k,method='HEAD'),timeout=60); return int(r.headers['Content-Length'])
def get(k,out,n=12,chunk=8*2**20):
    S=size(k)
    if os.path.exists(out) and os.path.getsize(out)==S: return S
    with open(out+'.part','wb') as f: f.truncate(S)
    fd=os.open(out+'.part',os.O_WRONLY)
    def one(a):
        b=min(a+chunk,S)-1; os.pwrite(fd,rng(k,a,b),a)
    with cf.ThreadPoolExecutor(n) as ex: list(ex.map(one,range(0,S,chunk)))
    os.close(fd); os.rename(out+'.part',out); return S
if __name__=='__main__':
    t=time.time()
    for k in sys.argv[2:]:
        S=get(k,os.path.join(sys.argv[1],os.path.basename(k))); print(os.path.basename(k),'%.0f MB %.0f s'%(S/1e6,time.time()-t),flush=True)
