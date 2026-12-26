"""Eclipses of two round, edge-darkened stars on an oval orbit. The long axis may turn with a steady rate."""
import numpy as np
N=80;_x=(np.arange(N)+.5)/N;_r=np.sqrt(1-(1-_x)**2)   # rings, denser at the edge
_e=np.sqrt(1-(1-np.arange(N+1)/N)**2);_a=np.diff(_e**2)
def lost(z,rs,ro,u1,u2):
    """light lost by a star of radius rs behind a disc of radius ro at sky distance z (share of the star's light)"""
    m=np.sqrt(1-_r**2);I=1-u1*(1-m)-u2*(1-m)**2;w=I*_a;w=w/w.sum();r=_r*rs;z=np.maximum(z,1e-9)[:,None]
    c=(z**2+r**2-ro**2)/(2*z*r);return (np.arccos(np.clip(c,-1,1))/np.pi)@w
def kep(M,e):
    M=(M+np.pi)%(2*np.pi)-np.pi;E=M+e*np.sin(M)
    for _ in range(8):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
def conj(e,w,i,second):
    """true anomaly at smallest sky distance, near the conjunction; w belongs to star 1"""
    # w is that of star 1 (the brighter one, as used for velocities); star 2 is in front of it when f+w=pi/2
    f=np.pi/2-w+(np.pi if second else 0);h=1e-4
    g=lambda f:((1-e*e)/(1+e*np.cos(f)))**2*(1-(np.sin(f+w)*np.sin(i))**2)
    for _ in range(6):
        a,b,c=g(f-h),g(f),g(f+h);f=f-np.clip((c-a)/2/h/((c-2*b+a)/h**2),-.1,.1)
    return f
def Mof(f,e):
    E=2*np.arctan2(np.sqrt(1-e)*np.sin(f/2),np.sqrt(1+e)*np.cos(f/2));return E-e*np.sin(E)
def sky(M,e,w,i):
    E=kep(M,e);f=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2));r=1-e*np.cos(E);return r*np.sqrt(np.maximum(1-(np.sin(f+w)*np.sin(i))**2,0))
def gap(e,w,i):   # main -> next second eclipse, share of the anomalistic period
    return ((Mof(conj(e,w,i,1),e)-Mof(conj(e,w,i,0),e))/(2*np.pi))%1
