"""Offline integrity and arithmetic checks. Requires Python 3.9 or later."""
import argparse
import csv
import hashlib
import math
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
# Hash the publicly reported fields only, in the precise text form used for filing.
COLUMNS = 'object utc station ra_deg dec_deg rmsRA rmsDec rmsCorr astCat exp'.split()
POSITIONS_HASH = '5bfa0dc13e57a3099f8db59b0a3c3d6c5db343fb612a30a02cf00ba0377b6543'
TABLE_HASHES = {
    'archive-evidence.csv': 'c59c2780913592ad15179117c9e32ea53568ca3b30213551a15e8105c68fcbcc',
    'archive-controls.csv': 'fb0a369e34dcfcce1c72881f4a8ec51a2d95feed248dd2a374194c67f112016e',
}
HOSTS = {'astroarchive.noirlab.edu', 'hscla.mtk.nao.ac.jp',
         'irsa.ipac.caltech.edu', 'sbnsurveys.astro.umd.edu'}


def require(test, message):
    if not test:
        raise SystemExit('Check failed. ' + message)


def table(name):
    path = HERE / name
    # Allow either LF or CRLF when an editor has normalized line endings.
    body = path.read_bytes().replace(b'\r\n', b'\n')
    require(hashlib.sha256(body).hexdigest() == TABLE_HASHES[name],
            name + ' differs from the published copy.')
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def checked_rank(row, test):
    k = int(row[test + '_equal_or_better'])
    n = int(row[test + '_controls'])
    require(0 <= k <= n and n > 0, 'Invalid control count.')
    rank = 100 * (k + 1) / (n + 1)
    require(abs(float(row[test + '_rank_percent']) - rank) < 0.00000051,
            'Incorrect control rank.')
    return rank, n


def join_positions(files, images):
    rows = []
    for path in files:
        with path.open(encoding='utf-8-sig', newline='') as f:
            rows.extend(tuple(r[k] for k in COLUMNS)
                        for r in csv.DictReader(f) if r['source'] == 'Parallax')
    actual = Counter((r[0], r[1], r[2], r[-1]) for r in rows)
    expected = Counter((r['designation'], r['mid_utc'], r['station'], r['exposure_s'])
                       for r in images)
    require(actual == expected, 'Different set of targets, times, stations or durations.')
    text = ''.join('\t'.join(r) + '\n' for r in sorted(rows))
    require(hashlib.sha256(text.encode('ascii')).hexdigest() == POSITIONS_HASH,
            'The reported astrometry or its text formatting differs from the filed rows.')
    print('All 34 Parallax positions match the filing fields, including uncertainties.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('positions', type=Path, nargs='*', help='Optional positions CSV file(s)')
    args = parser.parse_args()
    images = table('archive-evidence.csv')
    nights = table('archive-controls.csv')
    require(len(images) == len({r['product'] for r in images}) == 34,
            'Expected 34 distinct products.')
    require(len(nights) == 13 and len({r['designation'] for r in images}) == 4,
            'Unexpected target or night count.')
    for row in images:
        url = urlsplit(row['product_url'])
        require(url.scheme == 'https' and url.netloc in HOSTS and not url.query
                and not url.fragment, 'Unexpected archive locator.')
        require(row['mid_utc'].endswith('Z'), 'UTC marker missing.')
        datetime.fromisoformat(row['mid_utc'][:-1])
        for key in ('exposure_s', 'reference_stars', 'profile_snr',
                    'star_check_arcsec', 'refit_delta_arcsec'):
            x = float(row[key])
            require(math.isfinite(x) and x > 0, 'Invalid measurement diagnostic.')
        if row['frame_review']:
            rank, _ = checked_rank(row, 'frame')
            require(row['frame_review'] == ('flag' if rank > 1 else 'pass'),
                    'Single-frame result disagrees with its controls.')
            require(bool(row['stationary_difference']) == (int(row['stationary_partners']) > 0),
                    'Stationary comparison lacks supporting pixels.')
    used = []
    for night in nights:
        members = [r for r in images if r['designation'] == night['designation']
                   and r['station'] == night['station']
                   and night['first_utc'] <= r['mid_utc'] <= night['last_utc']]
        require(len(members) == int(night['images']), 'Incorrect night membership.')
        used.extend(r['product'] for r in members)
        if night['track_controls']:
            rank, n = checked_rank(night, 'track')
        if night['stationary_review']:
            require(rank <= 1 and n >= 512 and all(float(r['forced_score']) > 0 for r in members),
                    'Night does not pass the moving-track rule.')
            flags = sum(r['frame_review'] == 'flag' for r in members)
            require(flags == int(night['individual_flags']), 'Flag total differs.')
            rank, n = checked_rank(night, 'stationary')
            scores = sorted((float(r['stationary_difference']) for r in members
                             if r['stationary_difference']), reverse=True)
            expected = 'coverage' if n < 512 else (
                'supported' if rank <= 1 and len(scores) > 1 and scores[1] > 0 else 'rank')
            require(night['stationary_review'] == expected, 'Stationary result differs.')
    require(Counter(used) == Counter(r['product'] for r in images),
            'Each exposure must belong to exactly one night.')
    print('34 distinct exposures, 13 station-nights and 4 known objects verified.')
    print(sum(float(r['profile_snr']) < 5 for r in images), 'fitted profiles below S/N 5.')
    print(sum(r['frame_review'] == 'flag' for r in images), 'individual frame flags.')
    print(sum(r['stationary_review'] == 'coverage' for r in nights),
          'nights with insufficient stationary controls.')
    files = args.positions or ([HERE / 'positions.csv'] if (HERE / 'positions.csv').is_file() else [])
    if files:
        join_positions(files, images)
    else:
        print('No positions.csv supplied. Astrometry comparison skipped.')
    print('This checks table consistency. No images were downloaded or remeasured.')


if __name__ == '__main__':
    main()
