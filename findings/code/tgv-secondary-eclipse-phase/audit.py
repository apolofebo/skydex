"""Compare two directions for phase. Python 3, standard library only.
Pass the original machine-readable table as an optional argument for offline use.
CSV goes to stdout. Summary and plot coordinates go to stderr.
Source: Kostov et al., AJ 171, 29, Table 2, doi:10.3847/1538-3881/ae1b8a.
"""
import csv
import hashlib
import itertools
import json
import sys
import urllib.request
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

URL = ("https://content.cld.iop.org/journals/1538-3881/171/1/29/"
       "revision1/ajae1b8at2_mrt.txt")
if len(sys.argv) == 2:
    raw = Path(sys.argv[1]).read_bytes()
else:
    with urllib.request.urlopen(URL, timeout=30) as response:
        raw = response.read()
if hashlib.sha256(raw).hexdigest() != "d83846c5b5730e781cfd25bee44d4cbc1673e8dfea79eba9401abbb5fec25dfb":
    sys.exit("Table changed. Check the source version and column layout before use.")


def timing(delta, period, phase):
    """Return nearest nominal time offset and its lower bound in hours."""
    cycle = round(delta / period - phase)
    # On this release the allowed change in cycle count is below half a
    # cycle. Include both neighbors to allow the nearest integer to change.
    assert (F('.0001') + abs(delta / period) * F('.00005')) / (period - F('.00005')) + F('.005') < F('.5')
    bounds = []
    for n in range(cycle - 1, cycle + 2):
        # Each variable enters linearly with the other two held fixed.
        # Hence extrema over the rounding intervals occur at corners.
        residuals = [
            delta + F('.0001') * i
            - (period + F('.00005') * j) * (n + phase + F('.005') * k)
            for i, j, k in itertools.product((-1, 1), repeat=3)
        ]
        bounds.append(max(F(0), min(residuals), -max(residuals)))
    return 24 * abs(delta - period * (cycle + phase)), 24 * min(bounds)


writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["TIC", "binary", "compatible", "listed_phase", "forward_phase",
                 "add_gap_h", "subtract_gap_h", "min_add_gap_h", "min_subtract_gap_h"])
counts = Counter()
points = []
large = 0
for line in raw.decode().splitlines()[44:]:
    tic = int(line[:9])
    for binary, offset in [('A', 0), ('B', 66)]:
        # 1-based inclusive column limits from the byte-by-byte description.
        right = int(binary == 'B')
        fields = [(29, 35), (37, 45), (47, 50), (68 + right, 76 + right)]
        values = [line[a - 1 + offset:b + offset].strip() for a, b in fields]
        if not all(values):
            counts['incomplete'] += 1
            writer.writerow([tic, binary, 'incomplete', values[2], '', '', '', '', ''])
            continue
        period, primary, phase, secondary = map(F, values)
        delta = secondary - primary
        add, lo_add = timing(delta, period, phase)
        sub, lo_sub = timing(delta, period, -phase)
        status = {(True, True): 'both', (False, True): 'subtract',
                  (True, False): 'add', (False, False): 'neither'}[lo_add == 0, lo_sub == 0]
        counts[status] += 1
        large += status == 'subtract' and lo_add > 24
        forward = (delta / period) % 1
        writer.writerow([tic, binary, status, values[2], float(forward),
                         float(add), float(sub), float(lo_add), float(lo_sub)])
        points.append([float(phase), float(forward)])
print(dict(counts), "subtract only with minimum added offset >24 h", large, file=sys.stderr)
print(json.dumps(sorted(points)), file=sys.stderr)
