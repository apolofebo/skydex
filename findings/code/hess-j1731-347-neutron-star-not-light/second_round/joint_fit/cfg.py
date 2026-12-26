from setup import *
im=None; _S={}
def pn14(emin,emax=5.,wing=True): return star('0722190201','pn','r20',emin,emax,wing)
def spec_for(kind):
    """kind -> (Spectra, loss tag)"""
    if kind in _S: return _S[kind]
    if kind=='main': r=Spectra(xmm(),xpn=True),'main'
    elif kind=='oldpn': r=Spectra(xmm(wing=False)),'main'
    elif kind=='d15': r=Spectra(xmm()+[pn14(1.5)],xpn=True),'sw'
    elif kind=='d10': r=Spectra(xmm()+[pn14(1.0)],xpn=True),'sw'
    elif kind=='e12': r=Spectra(xmm(emin=1.2),xpn=True),'main'
    elif kind=='e07': r=Spectra(xmm(emin=.7),xpn=True),'mainw'
    elif kind in('p0','p1','p2'): r=Spectra(xmm(tag='a',emin=.4,emax=8.,wing=kind!='p0'),xpn=kind=='p2',cs=0.,bkerr=0.),'a50w'
    _S[kind]=r; return r
CF=dict(a=('main','nh',{}),b=('main','star',{}),aflat=('main','flat',{}),aold=('oldpn','nh',{}),bold=('oldpn','star',{}),
 c0=('p0','plx',dict(sheet=(.88,50.),useimg=False,Mmin=.3)),c1=('p1','plx',dict(sheet=(.88,50.),useimg=False,Mmin=.3)),c2=('p2','plx',dict(sheet=(.88,50.),useimg=False,Mmin=.3)),
 c3=('p0','plx',dict(Mmin=.3)),c4=('p1','plx',dict(Mmin=.3)),c5=('p2','plx',dict(Mmin=.3)),
 d15=('d15','nh',{}),d10=('d10','nh',{}),e=('main','nh',dict(Rp=(12.2,.8))),eb=('main','star',dict(Rp=(12.2,.8))),
 a1=('main','nh',dict(sinf=.01)),b1=('main','star',dict(sinf=.01)),r12=('e12','nh',{}),r07=('e07','nh',{}))
def joint(name,at):
    global im
    if im is None: im=ImgLike()
    kind,Dp,k=CF[name]; sd,tag=spec_for(kind); le=None if 'sheet' in k else loss(sd,im,tag); return Joint(sd,im,le,atmo=at,Dp=Dp,**k)
