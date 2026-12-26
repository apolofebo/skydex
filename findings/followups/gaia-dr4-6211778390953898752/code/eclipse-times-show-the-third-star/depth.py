"""Does the eclipse change depth or length? Each TESS eclipse fitted on its own with a simple two-parameter change."""
from times import *
v=np.array(json.load(open('times.json'))['par']);O={}
for i,(ty,s,c,ex,t,f,e) in enumerate(D):
    W,k,b,d=v[:4] if ty=='p' else v[4:8]
    r=least_squares(lambda x:(f-x[2]+x[0]*d*shape((t-c-x[3])/x[1],W,k,b,ex))/e,[1,1,1,v[8+i]],x_scale=[.02,.02,.001,.001]);C=np.linalg.pinv(r.jac.T@r.jac);print(ty,s,'depth x %.3f +- %.3f  length x %.3f +- %.3f'%(r.x[0],C[0,0]**.5,r.x[1],C[1,1]**.5),'depth %.3f'%(r.x[0]*d*shape(np.array([0.]),W,k,b,0)[0]));O[f'{ty}{s}']=[r.x[0],C[0,0]**.5,r.x[1],C[1,1]**.5]
json.dump(O,open('depth.json','w'),indent=1)
