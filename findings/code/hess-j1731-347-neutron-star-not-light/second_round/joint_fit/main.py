# main.py ATM NAME[:seed] ... : posterior runs -> results.jsonl, chains/
import sys; from cfg import *
def run(name,j,n=6000,burn=1500,seed=1,net=None,quiet=False,save=True,x0=None):
    t=time.time(); rng=np.random.default_rng(seed); p=j.ref(rng,net,x0=x0) if j.us else j.init(64,rng); p=p[:64]
    ch=j.sample(p,n,burn,rng); lp=j.sm.get_log_prob(discard=burn,flat=True); tau=j.sm.get_autocorr_time(tol=0,discard=burn); b=ch[lp.argmax()]; pt=j.lp(b[None],parts=True)
    o=summary(ch); h=len(ch)//2; o.update(name=name,half=[round(float(np.median(ch[:h,i])),3) for i in (1,2,4)]+[round(float(np.median(ch[h:,i])),3) for i in (1,2,4)],neff=int(len(ch)/max(tau[1],tau[2],tau[4])),best=[round(float(v),3) for v in b],chi_cal=round(float(pt['chi'][0]),1),chi_counts=round(float(pt['c0'][0]),1),img=round(float(pt['img'][0]*XSC),1),nbin=j.sd.N,lpmax=round(float(lp.max()),2),t=round(time.time()-t))
    if not quiet: print(show(name,o),'| chi2 %.1f/%d (counts only %.1f) img %.1f neff %d halves %s t %d'%(o['chi_cal'],o['nbin'],o['chi_counts'],o['img'],o['neff'],o['half'],o['t']),flush=True); open('results.jsonl','a').write(json.dumps(o)+'\n')
    if save: np.savez_compressed(f'chains/{name}.npz',ch=ch[::20].astype(np.float32),lp=lp[::20])
    return o,ch,lp
if __name__=='__main__':
    import warnings; warnings.filterwarnings('ignore'); at=dict(c='carbatm',n='nsx')[sys.argv[1]]; suf=os.environ.get('SUF','')
    for key in sys.argv[2:]:
        nm,sd=(key.split(':')+['1'])[:2]
        try: run(f'{sys.argv[1]}_{nm}'+(f'_s{sd}' if sd!='1' else '')+suf,joint(nm,at),seed=int(sd))
        except Exception as ex: import traceback; traceback.print_exc()
