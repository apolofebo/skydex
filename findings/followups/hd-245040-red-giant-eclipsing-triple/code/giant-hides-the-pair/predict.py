"""Prediction for sectors 43 and 45, from the entry's 168 times only. Written before the new light was measured."""
import numpy as np,json,os
def entry(d='e'):
    g={'__file__':os.path.abspath(d+'/check.py'),'__name__':'x'};src=open(d+'/check.py').read();exec(src[:src.index('oc, half')].replace("print(","(lambda *a:None)("),g);return g
g=entry();t,s,n,sec,giant=[g[k] for k in('t','s','n','sec','giant')]
def model(cols,cf):
    X=np.column_stack([np.ones(len(t)),n,sec,*cols])/s[:,None];p=np.linalg.lstsq(X,t/s,rcond=None)[0];C=np.linalg.inv(X.T@X)
    def f(T,kind=0):
        N=np.round((np.asarray(T)-p[0])/p[1]);A=np.column_stack([np.ones(len(N)),N,kind*np.ones(len(N)),*cf(N,np.asarray(T))]);return A@p,np.sqrt(np.einsum('ij,jk,ik->i',A,C,A)),N
    return f,p
steady,pl=model([],lambda N,T:[]);quad,_=model([(n/1000)**2],lambda N,T:[(N/1000)**2]);orbit,po=model([-giant(t)],lambda N,T:[-giant(T)])
if __name__=='__main__':
    T=np.array([2480.,2493.,2531.,2544.]);r={'days':T.tolist()}
    for k,f in(('quad',quad),('orbit',orbit)):v,e,_=f(T);r[k]=((v-steady(T)[0])*1440).round(2).tolist();r[k+'_err']=(e*1440).round(2).tolist()
    json.dump(r,open('frozen.json','w'));print(r)
