"""Where the dwarf pair is on a given date: CatWISE2020 position and proper motion, plus the yearly parallax."""
import numpy as np
from astropy.time import Time
from astropy.coordinates import get_body_barycentric

RA, DEC, PMRA, PMDEC, EPOCH = 74.7253446, 64.5816910, 217.7, 299.5, 2015.4   # degrees, mas/yr (RA times cos Dec), year
PARALLAX = 108.3                                                            # mas, Leggett et al. 2019
COSD = np.cos(np.radians(DEC))


def offset(year):
    """East and north offset (arcsec) from the 2015.4 position, parallax included."""
    e, n = PMRA / 1e3 * (year - EPOCH), PMDEC / 1e3 * (year - EPOCH)
    x, y, z = get_body_barycentric('earth', Time(year, format='decimalyear')).xyz.to_value('au')
    a, d = np.radians(RA), np.radians(DEC)
    e += PARALLAX / 1e3 * (x * np.sin(a) - y * np.cos(a))
    n += PARALLAX / 1e3 * (x * np.cos(a) * np.sin(d) + y * np.sin(a) * np.sin(d) - z * np.cos(d))
    return e, n


def position(year):
    e, n = offset(year)
    return RA + e / 3600 / COSD, DEC + n / 3600


def to_offset(ra, dec):
    return (ra - RA) * 3600 * COSD, (dec - DEC) * 3600


if __name__ == '__main__':
    for t in (2010.2, 2017.78, 2020.65, 2023.2, 2025.68):
        print(t, '%.5f %.5f' % position(t), 'E %.2f N %.2f' % offset(t))
