"""Second implementation of the DR2 tests on raw CSV strings, using integers."""
import csv
from decimal import Decimal
from io import StringIO


def units(s):
    # Each unit is 0.005. One channel therefore has numerical width 1280.
    q = Decimal(s)*100
    assert q == int(q)
    return 2*int(q)


def check(data):
    count = floor = flux = full = capped = added = 0
    for row in csv.DictReader(StringIO(data.decode('utf8'))):
        r, e, s, n, u, w = [units(row[k]) for k in
                             ('rms', 'S_err', 'S_bf', 'snr', 'W_20', 'W_50')]
        count += 1
        floor += 5*(e+1) < 32*(r-1)
        flux += ((r-1)**2*(u-1) <= (e+1)**2*1280 and
                 (r+1)**2*(u+1) >= (e-1)**2*1280)
        # Numerical S/N squared = S^2 * smoothing / (r^2 * W50^2).
        a = ((n-1)*(r-1)*(w-1))**2
        b = ((n+1)*(r+1)*(w+1))**2
        low, high = ((s-1)*40000)**2, ((s+1)*40000)**2
        full += a*1280 <= high*(w-1) and b*1280 >= low*(w+1)
        capped += a*2560 <= high*min(w-1,80000) and b*2560 >= low*min(w+1,80000)
        added += n <= 2000 and (s*200)**2 > 100*r**2*1280*w
    assert (count, floor, flux, full, capped, added) == (156411,116851,156411,0,156411,29082)
    print('Exact DR2 tests passed')
