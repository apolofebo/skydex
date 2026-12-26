"""Gaia DR4 line widths of close binaries against the width expected for a star locked to its orbit."""
from gq import q
t=q('''select o.source_id,o.period,o.semi_amplitude_primary,o.eccentricity,o.significance,g.ra,g.dec,g.parallax,g.phot_g_mean_mag,g.bp_rp,g.vbroad,g.vbroad_error,g.ruwe,g.grvs_mag,a.radius_flame,a.mass_flame,a.teff_gspphot
from gaiadr4.nss_two_body_orbit as o join gaiadr4.gaia_source as g on g.source_id=o.source_id left join gaiadr4.ap_xp as a on a.source_id=o.source_id
where o.solution_type='SB1' and o.period between 0.3 and 2.6 and o.semi_amplitude_primary>40 and g.vbroad is not null and g.parallax>1''','pop.csv')
import pandas as pd,numpy as np
d=pd.read_csv('pop.csv');d['vs']=50.6*d.radius_flame/d.period;d['MG']=d.phot_g_mean_mag+5*np.log10(d.parallax/100);d['x']=d.vbroad/d.vs
c=d[(d.radius_flame<1.3)&(d.MG>4)&(d.vs>25)&(d.vbroad_error<.15*d.vbroad)];x=float(d.x[d.source_id==3719202126535830912].iloc[0])
print(len(c),'small close binaries; width / expected:',c.x.quantile([.05,.16,.5,.84,.95]).round(2).tolist(),'target',round(x,2),'share at or above',round((c.x>=x).mean(),2))
