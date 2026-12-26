import sys; sys.path.insert(0,'work/break_wing/code'); from lib import *; from expfit import kern
z=np.load(W+'e0102/abs.npz'); em=.5*(z['e'][1:]+z['e'][:-1]); de=np.diff(z['e'])
a=fits.getdata('work/red/0722090101/spec/pn_r20.arf',1)
P='work/camera_test/sp/0405680201_pn_d20.rmf'
def mat(f):
    R=load_rmf(f); E=.5*(R['el']+R['eh']); k=np.where((E>.4)&(E<9))[0]; return .5*(R['cl']+R['ch']),E[k],(R['eh']-R['el'])[k],np.array([row(R,i) for i in k])
M={t:mat(W+'sp/0068940101_%s.rmf'%t) for t in ('Hs','Hd','Hb')}; M['nar']=mat(P)
B=[(.7,.8),(.8,.95),(.95,1.05),(1.05,1.2),(1.2,1.35),(1.35,1.5),(1.5,2),(2,3)]
def fold(t,n,f=0,sh=0,cut=99):
    c,E,dE,m=M[t]; s=np.interp(E,em,z[n]/de)*dE*np.interp(E,.5*(a['ENERG_LO']+a['ENERG_HI']),a['SPECRESP'])
    lo=E<cut; v=(s*lo)@m; h=(s*~lo)@m; v=v*(1-f)+f*kern(v,75.)+h; return c,np.interp(c-sh/1e3,c,v)
def r(c,x,y): n=(c>1.5)&(c<4); g=[x[(c>l)&(c<h)].sum()/y[(c>l)&(c<h)].sum() for l,h in B]; return ' '.join('%.3f'%(q*y[n].sum()/x[n].sum()) for q in g)
print('bands',B)
for n in ('bb1','bb2','bb3','pl1','pl2','pl3'):
    c,s0=fold('Hs',n); c,d0=fold('Hd',n); c,b0=fold('Hb',n)
    print(n,'claim .14 on combined ',r(c,fold('Hb',n,.14)[1],b0)); print('    combined f=.085    ',r(c,fold('Hb',n,.085)[1],b0)); print('    singles f=.135     ',r(c,fold('Hs',n,.135)[1],s0))
    print('    doubles nar+.115   ',r(c,fold('nar',n,.115)[1],d0)); print('    comb .085, E<1.84 only',r(c,fold('Hb',n,.085,0,1.84)[1],b0))
    print('    counts frac .95-1.1 / 1.5-4 %.4f'%(b0[(c>.95)&(c<1.1)].sum()/b0[(c>1.5)&(c<4)].sum()))
print('--- with the lamp-fitted shift')
for n in ('bb2','bb3','pl2','pl3'):
    c,s0=fold('Hs',n); c,d0=fold('Hd',n); c,b0=fold('Hb',n)
    s1=fold('Hs',n,.135,4.3)[1]; d1=fold('nar',n,.115,5.3)[1]
    print(n,'singles .135 +4.3eV',r(c,s1,s0)); print('    doubles nar .115 +5.3',r(c,d1,d0)); print('    comb .085 +4.1     ',r(c,fold('Hb',n,.085,4.1)[1],b0)); print('    claim .14 +1.2       ',r(c,fold('Hb',n,.14,1.2)[1],b0))
    print('    claim .14 +0 on sum  ',r(c,fold('Hb',n,.14,0)[1],b0))
print('--- star rows')
for n in ('bb2','bb3','pl2','pl3'):
    c,b0=fold('Hb',n)
    for f,sh in ((.14,0),(.105,0),(.105,4),(.105,-3)): print(n,f,sh,r(c,fold('Hb',n,f,sh)[1],b0))
