"""Fetches the light curves from the public archives and writes asassn.csv, asas3.csv, gaia_dr4.csv, bochum.csv and the tables of the comparison stars into the current folder.
Usage: python3 fetch_light.py   (needs numpy, pandas, astropy; a dozen requests, some seconds apart)"""
import io, json, time, urllib.parse, urllib.request, numpy as np, pandas as pd, astropy.units as u
from astropy.coordinates import EarthLocation, SkyCoord; from astropy.table import Table; from astropy.time import Time
RA, DE, CRA, CDE = 277.532721, -12.668930, 277.515320, -12.711390      # the star; the steady star 2.7 arcmin away (Gaia DR3 4152927298691199616)
def get(url, data=None):
    time.sleep(4); return urllib.request.urlopen(urllib.request.Request(url, data=data, headers={'User-Agent': 'archive-client/1.0'}), timeout=240).read()
def asassn(ra, de, out):
    """ASAS-SN Sky Patrol V3: good images (quality mask 0x617), one median for each camera and night"""
    B = 'https://asassn-v3.ifa.hawaii.edu/v3/stars/'; i = json.loads(get(f'{B}cone?ra={ra}&dec={de}&r=3&limit=5'))['rows'][0]['star_id']; d = pd.read_csv(io.BytesIO(get(f'{B}{i}/lc?format=csv&aperture=all')), comment='#'); d = d[(d.quality & 0x617) == 0]; d['mjd_sun'] = d.bjd - 2400000.5
    n = d.assign(k=np.floor(d.mjd_sun)).groupby(['band', 'camera', 'k']).agg(mjd_sun=('mjd_sun', 'mean'), mag=('mag', 'median'), images=('mag', 'size')).reset_index().drop(columns='k').sort_values('mjd_sun'); n.round(dict(mjd_sun=4, mag=4)).to_csv(out, index=False); print(out, len(n))
def asas3(ra, de, out):
    """ASAS-3, V band, grades A and B, smallest aperture; one field number for each data set of the server"""
    h, d = ra / 15, abs(de); m = (h - int(h)) * 60; name = f"{int(h):02d}{int(m):02d}{int(m % 1 * 60):02d}{'-' if de < 0 else '+'}{int(d):02d}{(d - int(d)) * 60:04.1f}"; A, k = [], 0
    for l in get('http://www.astrouw.edu.pl/cgi-asas/asas_cgi_get_data?' + name + ',asas3').decode().splitlines():
        k += l.startswith('#dataset'); p = l.split()
        if len(p) >= 13 and l[0] not in '#<' and p[11] in 'AB' and float(p[2]) < 25: A.append((f'V{k}', round(float(p[0]) + 49999.5, 5), float(p[2]), float(p[6])))
    A = pd.DataFrame(A, columns=['field', 'mjd_sun', 'mag', 'err']); A.groupby('field').filter(lambda x: len(x) >= 20).sort_values('mjd_sun').to_csv(out, index=False); print(out, len(A))
def gaia(source, out, bands):
    t = Table.read(io.BytesIO(get(f'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID={source}&RELEASE=Gaia+DR4&FORMAT=votable&DATA_STRUCTURE=DATAMODEL_GAIA'))); R = []
    for b in bands: x, m = (np.ma.filled(np.ma.asarray(t[f'{b}_{c}'], float), np.nan) for c in ('obs_time', 'mag')); R += sorted((b, round(a + 55197.0, 4), round(q, 4)) for a, q in zip(x, m) if np.isfinite(a + q))
    pd.DataFrame(R, columns=['band', 'mjd_sun', 'mag']).to_csv(out, index=False); print(out, len(R))
def velocities(source, out):
    t = Table.read(io.BytesIO(get(f'https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&ID={source}&RELEASE=Gaia+DR4&FORMAT=votable&DATA_STRUCTURE=DATAMODEL_GAIA')))
    pd.DataFrame(sorted((round(a + 55197.0, 4), round(v, 2), round(e, 2), int(s)) for a, v, e, s in zip(*(np.asarray(t[k], float) for k in ('obs_time_rv', 'radial_velocity', 'radial_velocity_error', 'outlier_status')))), columns=['mjd_sun', 'velocity_kms', 'error_kms', 'gaia_outlier_status']).to_csv(out, index=False); print(out, len(t))
def bochum(out):
    """Bochum Galactic Disk Survey, GAVO data centre; star and neighbour are separate sources there"""
    R, site, c = [], EarthLocation.from_geodetic(-70.19, -24.6, 2800), SkyCoord(RA * u.deg, DE * u.deg)
    for b in 'ri':
        q = f"select ra, dec, mjds, mags from bgds2.lc_{b} where 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{RA},{DE},0.0035))"; T = pd.read_csv(io.BytesIO(get('https://dc.g-vo.org/tap/sync', urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=q)).encode())))
        for r in T.itertuples():
            s = np.hypot((r.ra - RA) * np.cos(np.radians(DE)), r.dec - DE) * 3600; who = 'star' if s < 1.5 else 'neighbour' if abs(s - 9.4) < 1.5 else None
            if who: x = Time(json.loads(r.mjds), format='mjd', scale='utc', location=site); x = (x.tdb + x.light_travel_time(c)).mjd; R += [(b, who, round(a, 4), round(m, 4)) for a, m in zip(x, json.loads(r.mags)) if m == m]
    pd.DataFrame(R, columns=['band', 'object', 'mjd_sun', 'mag']).to_csv(out, index=False); print(out, len(R))
if __name__ == '__main__':
    asassn(RA, DE, 'asassn.csv'); asassn(CRA, CDE, 'asassn_comparison.csv'); asas3(RA, DE, 'asas3.csv'); asas3(CRA, CDE, 'asas3_comparison.csv'); gaia(4152927814080345728, 'gaia_dr4.csv', ('bp', 'g', 'rp')); gaia(4152927818397899392, 'gaia_dr4_neighbour.csv', ('g',)); velocities(4152927814080345728, 'gaia_dr4_velocity.csv'); bochum('bochum.csv')
