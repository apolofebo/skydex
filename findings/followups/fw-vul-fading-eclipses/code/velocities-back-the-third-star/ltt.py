"""Light travel time of Gaia's 589-day orbit at the three TESS visits, for the direction that the velocities choose (+) and the other one."""
import numpy as np
from vel import *
C=.00577552
def delay(t,sg=1):E=kep(2*np.pi*(t-T3)/P3,E3);f=2*np.arctan2(np.sqrt(1+E3)*np.sin(E/2),np.sqrt(1-E3)*np.cos(E/2));return sg*A3/PLX*np.sin(I3)*(1-E3**2)/(1+E3*np.cos(f))*np.sin(f+W3)*C*1440
if __name__=='__main__':
    t=np.array([1697,2433,2783])+56999.5-57936.375;print('delay in minutes, + :',delay(t).round(2),' - :',delay(t,-1).round(2));h=.5;print('check: slope of the delay gives the velocity',((delay(t+h)-delay(t-h))/2/h/1440*299792).round(2),(K3*out(t)).round(2))
