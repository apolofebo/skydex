"""pairs of visits: real map, chance level from pairs that cannot be the same body (radii differ), completeness; alpha and beta limits"""
from kP import *; import json
rng=np.random.default_rng(5); M={}
for v in (1,2):
    s,e=maps(v); m=mask(v); mad,sd=scat(s,m); 
    if '-star' in sys.argv and v==2: pass
    sg=np.maximum(gaussian_filter1d(mad,2),1.); z=np.where(m,-9,s/sg[:,None]); M[v]=(z,e.mean(1)*sg/(1 if v==1 else RU),m,sg)
def pairZ(f1,e1,f2,e2): w1,w2=1/e1**2,1/e2**2; F=(f1*w1+f2*w2)/(w1+w2); Q=F**2*(w1+w2)-(f1-F)**2*w1-(f2-F)**2*w2; return np.sqrt(np.maximum(np.where(F>0,Q,0),0)),F
def top(z,n=60): return np.argsort(-z,axis=1)[:,:n]
def loc(z):
    """local maxima along longitude and radius only"""
    mx=maximum_filter(z,size=(3,7),mode=('nearest','wrap')); return np.where((z==mx)&(z>2.5),z,-9)
Z1,Z2=loc(M[1][0]),loc(M[2][0]); T1,T2=top(Z1),top(Z2)
def best(i,k,x1=None,x2=None):
    a=T1[i]; b=T2[k]; z1=Z1[i,a]; z2=Z2[k,b]; g1=z1>3; g2=z2>3
    if x1 is not None: g1&=~x1(LG[a]); 
    if x2 is not None: g2&=~x2(LG[b])
    a,b=a[g1],b[g2]
    if len(a)==0 or len(b)==0: return (0,0,0,0)
    q,F=pairZ(Z1[i,a][:,None]*M[1][1][i],M[1][1][i],Z2[k,b][None]*M[2][1][k],M[2][1][k]); y=np.unravel_index(np.argmax(q),q.shape); return q[y],LG[a[y[0]]],LG[b[y[1]]],F[y]
lead1=lambda l:dang(l,208.4)<2.2; lead2=lambda l:dang(l,247.8)<1.5
if __name__=='__main__':
    rows=[]; 
    for i in range(len(AG)):
        b=(0,)
        for k in range(max(0,i-2),min(len(AG),i+3)):
            q=best(i,k); b=max(b,q+(AG[k],)) if len(b)>1 else q+(AG[k],)
        rows.append((AG[i],)+tuple(b))
    R=np.array(rows); o=np.argsort(-R[:,1])[:25]; print('REAL pairs (radii within 100 km, both above 3): '); [print('  a %d Zc %.2f lon %.1f / %.1f F %.1f a2 %d'%tuple(R[k])) for k in o]
    null=[]   # whole-zone maxima for shifted radii
    for s in list(range(-120,-9,3))+list(range(10,121,3)):
        mx=0
        for i in range(0,len(AG)):
            for d in (-2,0,2):
                k=i+s+d
                if 0<=k<len(AG):
                    in1=46950<=AG[i]<=47700; in2=46950<=AG[k]<=47700; mx=max(mx,best(i,k,lead1 if in1 else None,lead2 if in2 else None)[0])
        n=len(AG)-abs(s); null.append((s,mx,n/len(AG)))
    null=np.array(null); x=np.sort(null[:,1]); print('NULL whole-zone maximum of Zc (radius shifts of 0.5 to 6 thousand km), %d shifts: median %.2f 90%% %.2f 95%% %.2f 99%% %.2f max %.2f'%(len(x),*np.percentile(x,[50,90,95,99]),x.max()))
    # reversed-orbit version: scatter-normalised reversed maps
    W={}
    for v in (1,2): s,e=maps(v,o='r'); mad,sd=scat(s,np.zeros_like(s,bool)); sg=np.maximum(gaussian_filter1d(mad,1),1.); W[v]=s/np.maximum(sg,mad)[:,None]
    print('largest single-visit Z on reversed orbits:',[round(float(W[v].max()),2) for v in (1,2)])
    for o_ in ('m30','m20','p20','p30'):
        y=[]
        for v in (1,2): s,e=maps(v,o=o_); mad,sd=scat(s,mask(v)); sg=np.maximum(np.maximum(gaussian_filter1d(mad,1),mad),1.); z=np.where(mask(v),0,s/sg[:,None]); q=np.unravel_index(z.argmax(),z.shape); y+=[round(float(z.max()),2),int(AG[q[0]]),round(float(LG[q[1]]),1)]
        print('wrong speed',o_,'largest Z visit 1, 2:',y)
    np.savez(KD+'pairs.npz',R=R,null=null,e1=M[1][1],e2=M[2][1],AG=AG,sg1=M[1][3],sg2=M[2][3])
