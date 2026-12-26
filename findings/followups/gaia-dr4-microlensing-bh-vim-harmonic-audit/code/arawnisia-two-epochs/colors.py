"""An empirical color test, with repeated fixed Gaia-band brightness."""
from analyze import *
cat=pd.read_csv('stars.csv')
z=pd.read_csv(D/'frames.csv')
roles=pd.read_csv(D/'roles.csv')
out=[]
for f in z.itertuples():
 if not f.key.startswith('B'):continue
 fac,t,rot=fitdata(f)
 d=np.load(f.image+'.npz')
 ct,bt,rt=fac.solve(t,fix=0,verbose=True)
 for j in roles[(roles.key==f.key)&(roles.role=='holdout')].star:
  a=d['stamps'][d['ii']==j][0].astype(float)
  c,b,r=fac.solve(a,fix=0,neighbors=False,verbose=True)
  factor=.11*10**(.4*(cat.phot_g_mean_mag[j]-cat.phot_g_mean_mag[0]))
  source=(a-b[2])*np.exp(-(fac.r*fac.scale/2.5)**8)
  extra=shift(source,(fac.dp+ct-c)[::-1],order=3)*factor
  measured=fac.solve(t+extra)[0]
  expected=b[0]*factor/(bt[0]+b[0]*factor)
  out.append([f.key,j,cat.bp_rp[j],factor,b[0],bt[0],expected,measured,fac.solve(t+.75*extra)[0]])
res=pd.DataFrame(out,columns=['key','star','bp_rp','factor','star_amp','primary_amp','expected','recovered','recovered75'])
res.to_csv(D/'colors.csv',index=False,float_format='%.10g')
print(res.groupby('key')[['expected','recovered','recovered75']].agg(['min','median','max']))
