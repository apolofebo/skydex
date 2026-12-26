"""Dates: the thesis says the Coma Berenices observations ran to UT 2016 May 4. If that is this star's last spectrum, the plot gives the periastron without Gaia."""
import json,numpy as np
from alone import *
b,s=fit(2606);last=2457512.7-2457936.875;t0=last-tt.max();print('phase zero %.1f, periastron from the thesis alone %.1f +- %.1f days from J2017.5'%(t0,t0+b.x[3],s[3]))
for n in('gaia_only','gaia_apogee'):
    d=np.genfromtxt(f'../../../../code/bd-29-2346-brown-dwarf-mass/draws_{n}.csv',delimiter=',',skip_header=1);print(n,'periastron',np.percentile(d[:,2],[2.5,16,50,84,97.5]).round(1),'e',np.percentile(d[:,1],[2.5,16,50,84,97.5]).round(3))
g=np.genfromtxt('../../../../code/bd-29-2346-brown-dwarf-mass/draws_joint.csv',delimiter=',',skip_header=1);print('entry joint: share with e below 0.823',np.mean(g[:,1]<.823))
J=json.load(open('joint.json'))['dark'];print(J['mass_light'],J['mass_fixed_host'],'sigma to 70.2: %.1f'%((70.2-J['mass_light'][2])/((J['mass_light'][3]-J['mass_light'][1])/2)))
