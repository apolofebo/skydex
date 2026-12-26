"""For which repeat times would an eclipse identical to that of 2017/18 have been missed by every measurement?

    python3 repeat.py <folder with the tables>

1. The smooth loss curve of analyze.py is the template (stored as optical depth; each colour has its own factor).
2. The known eclipse is divided out of all measurements.
3. For every day T from 1890 to 2027 two cases are compared: "constant star" and "eclipse with its deepest point on day T".
   The normal level of every telescope and filter may shift a little in both cases (column level_err).
4. Every night has a score: how much worse (in chi-square) the eclipse fits than the constant star. One night counts for
   at most 16 (4 sigma), so no single night can decide. Day T is excluded if the scores add up to more than 25 (5 sigma).
5. A period is excluded if at least one repeat, before or after January 2018, falls on an excluded day.
Test: fake eclipses are put into the real data at three dates. They must not be excluded, and must be found again.
Adds its results to results.json. Needs numpy, pandas and scipy.
"""
import json, sys
import numpy as np, pandas as pd
from scipy.ndimage import minimum_filter1d
from analyze import DEEPEST, YEAR, curve, day, fading_points, read

T0 = round(DEEPEST)
DAYS = np.arange(11368, 61772)                          # 1 January 1890 to 1 January 2028
PHASE = np.arange(-60, 801)                             # days from the deepest point covered by the template
LIMIT, CAP = 25, 16


def template(folder):
    """optical depth in orange light for each day from the deepest point"""
    a, g, _ = read(folder)
    loss = curve(*fading_points(a, g))(DEEPEST + PHASE) / 100
    loss[(PHASE < -36) | (PHASE > 700)] = 0
    return -np.log(1 - loss.clip(0))


class Data:
    def __init__(self, folder, tau):
        d = pd.read_csv(f'{folder}/all_measurements.csv').sort_values('mjd')
        self.t, self.f, self.e = d.mjd.values, d.brightness.values.copy(), d.brightness_err.values.copy()
        self.factor, self.share, self.wide = d.depth_factor.values, d.visible_share.values, d.date_err_days.values
        code, _ = pd.factorize(d.source + d.band)
        self.member = np.eye(code.max() + 1)[code]                                      # which telescope and filter
        self.level = pd.Series(d.level_err.values).groupby(code).first().values
        self.night = np.r_[0, np.flatnonzero(np.diff(np.floor(self.t))) + 1]            # first row of every night
        known = self.model(np.array([DEEPEST]), tau)[0]
        self.e = np.hypot(self.e, .1 * (1 - known)) / known                             # 10% for the shape of the template
        self.f = self.f / known

    def model(self, T, tau):
        """brightness (normal = 1) of an eclipse deepest on the days T: one row per day, one column per measurement"""
        out = np.zeros((len(T), len(self.t)))
        for w in np.unique(self.wide):                  # date not exactly known: smallest loss within the possible dates
            j = self.wide == w
            curve_w = minimum_filter1d(tau, 2 * int(np.ceil(w)) + 1, mode='constant') if w else tau
            out[:, j] = np.interp(self.t[j] - T[:, None], PHASE, curve_w, left=0, right=0)
        return 1 - self.share * (1 - np.exp(-self.factor * out))

    def residuals(self, model):
        """chi-square of every measurement after the best small shift of each normal level, and the price of the shifts"""
        w = 1 / self.e ** 2
        shift = (w * model * (self.f - model)) @ self.member / ((w * model ** 2) @ self.member + 1 / self.level ** 2)
        return w * (self.f - model * (1 + shift @ self.member.T)) ** 2, ((shift / self.level) ** 2).sum(1)

    def score(self, days, tau):
        """evidence against an eclipse on each day (capped per night), and the plain chi-square difference"""
        flat, price0 = self.residuals(np.ones((1, len(self.t))))
        capped, plain = [], []
        for T in np.array_split(days, len(days) // 400 + 1):
            chi, price = self.residuals(self.model(T, tau))
            nights = np.add.reduceat(chi - flat, self.night, axis=1)
            capped.append(np.minimum(nights, CAP).sum(1) + price - price0)
            plain.append(nights.sum(1) + price - price0)
        return np.concatenate(capped), np.concatenate(plain)


def periods(excluded, longest):
    """periods from half a year on, in days, and whether each is excluded"""
    P = np.arange(.5 * YEAR, longest * YEAR, .5)
    hit = np.zeros(len(P), bool)
    for k in range(-int((T0 - DAYS[0]) / P[0]) - 1, int((DAYS[-1] - T0) / P[0]) + 2):
        i = np.round(T0 + k * P).astype(int) - DAYS[0]
        ok = (i >= 0) & (i < len(DAYS)) & (k != 0)
        hit[ok] |= excluded[i[ok]]
    return P, hit


def summary(excluded):
    P, hit = periods(excluded, 100)
    share = lambda lo, hi: 100 * hit[(P >= lo * YEAR) & (P < hi * YEAR)].mean()
    return dict(shortest_allowed_years=P[~hit][0] / YEAR,
                excluded_pct_up_to_years={n: share(.5, n) for n in (9, 30, 100)}, excluded_pct_9_to_30_years=share(9, 30))


def main(folder):
    tau = template(folder)
    data = Data(folder, tau)
    score, _ = data.score(DAYS, tau)
    excluded = score > LIMIT
    R = dict(measurements=len(data.t), nights=len(data.night), first=day(data.t[0]), last=day(data.t[-1]), identical=summary(excluded))

    year = 1858.88 + DAYS / YEAR
    R['excluded_dates_pct'] = {f'{a} to {b - 1}': 100 * excluded[(year >= a) & (year < b)].mean()
                               for a, b in ((1890, 1950), (1950, 2000), (2000, 2010), (2010, 2018), (2018, 2027))}
    R['excluded_dates_pct']['12 Sep 1894 to 5 Oct 1996'] = 100 * excluded[(DAYS >= 13083) & (DAYS <= 50361)].mean()
    i = j = T0 - DAYS[0]
    while excluded[i - 1]: i -= 1
    while excluded[j + 1]: j += 1
    R['no_gap'] = [day(DAYS[i]), day(DAYS[j])]
    R['next_possible_deepest_date'] = day(DAYS[j] + 1)
    R['next_possible_start'] = day(DAYS[j] + 1 - 34)

    half = -np.log(1 - .5 * (1 - np.exp(-tau)))
    R['half_as_deep'] = summary(data.score(DAYS, half)[0] > LIMIT)

    # test with fake eclipses
    R['fake_eclipses'] = []
    real = data.f.copy()
    for T in (55480, 57300, 59880):                     # October 2010, October 2015, October 2022
        data.f = real * data.model(np.array([T]), tau)[0]
        near = np.arange(T - 200, T + 201)
        capped, plain = data.score(near, tau)
        R['fake_eclipses'].append(dict(put_at=day(T), excluded_without_it=bool(excluded[T - DAYS[0]]), excluded_with_it=bool(capped[200] > LIMIT),
                                       found_at=day(near[plain.argmin()]), chi2_better_than_constant=-plain.min()))
    data.f = real

    clean = lambda x: ({str(k): clean(v) for k, v in x.items()} if isinstance(x, dict) else [clean(v) for v in x] if isinstance(x, list)
                       else round(float(x), 2) if isinstance(x, (float, np.floating)) else x)
    R = clean(R)
    try:
        everything = json.load(open(f'{folder}/results.json'))
    except (OSError, ValueError):
        everything = {}
    everything['repeat'] = R
    json.dump(everything, open(f'{folder}/results.json', 'w'), indent=1)
    print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
