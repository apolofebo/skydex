"""Reconstruct the three predictions at the archived times. Requires DE440s."""
from forecast import *
import dynamics as dyn
def check(name,d,x,site,cols,tm):
    expected=predict(x,d[tm].to_numpy(),site)
    target=axes(d[cols[0]].values,d[cols[1]].values)[0]
    delta=norm(expected-target)*sec
    print(name,len(d),'maximum offset in arcsec',delta.max())
    assert delta.max()<.02
ps=pd.read_csv('scores.csv')
check('PS1',ps,s,'F51',['ra_both','dec_both'],'mid')
check('PTF',pd.read_csv('ptf_target.csv'),s,'I41',['pra','pde'],'mjd')
f=pd.read_csv('frozen.csv').query('used')
r=pd.read_csv('rubin.csv')
y,_,_=dyn.fit(pd.concat([r,f]),dyn.seeds()['2026EK137'],.1)
check('ZTF',pd.read_csv('nights.csv'),y,'I41',['pta','ptd'],'mjd')
