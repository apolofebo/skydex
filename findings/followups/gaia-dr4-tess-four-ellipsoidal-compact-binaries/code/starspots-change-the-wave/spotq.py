"""Control stars: strongly spotted, fast-rotating K dwarfs (Gaia DR3 rotation table), no Gaia binary flag, on the single-star sequence. Velocity scatter used where Gaia has it."""
from gq import q
import pandas as pd,numpy as np
t=q('''select r.source_id,r.best_rotation_period,r.max_activity_index_g,g.ra,g.dec,g.parallax,g.phot_g_mean_mag as gmag,g.bp_rp,g.ruwe,g.rv_amplitude_robust,g.radial_velocity_error,g.vbroad
from gaiadr3.vari_rotation_modulation as r join gaiadr3.gaia_source as g on g.source_id=r.source_id
where r.best_rotation_period between 0.3 and 3 and g.phot_g_mean_mag<13.6 and g.bp_rp between 0.95 and 1.4 and g.parallax>3 and g.ruwe<1.3 and r.max_activity_index_g>0.045 and g.non_single_star=0''','spot_raw.csv')
d=pd.read_csv('spot_raw.csv',dtype={'source_id':str});d['MG']=d.gmag+5*np.log10(d.parallax/100);print(len(d))
d=d[(d.MG>5+2.9*(d.bp_rp-.85)-.3)&~(d.radial_velocity_error>4)];print(len(d));d=d.sort_values('gmag').head(110);print(d[['bp_rp','MG','gmag']].describe());d.to_csv('spot2.csv',index=False)
