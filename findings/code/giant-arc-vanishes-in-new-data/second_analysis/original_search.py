# Measurement 3: the original search (Zhu & Menard style lists)
from sightlines import *

sl = []
ab = []
for f, g in (("Searched_Quasars_SDSS_DR7_107.fits", "Trimmed_SDSS_DR7_107.fits"), ("Searched_Quasars_BOSS_DR12_107.fits", "Trimmed_BOSS_DR12_107.fits")):
    sl.append(fitsio.read(DATA + "zm/" + f))
    ab.append(fitsio.read(DATA + "zm/" + g, columns=["RA", "DEC", "ZQSO", "ZABS", "REW_MGII_2796", "SPEC_SNR_MEDIAN"]))
R = lambda x, k: np.ravel(np.asarray(x[k])).astype("f8")
u = [unit(R(x, "RA"), R(x, "DEC")) for x in sl]
j = near(u[1], u[0])
keep = j < 0
Q = {
    "ra": np.concatenate([R(sl[0], "RA"), R(sl[1], "RA")[keep]]),
    "dec": np.concatenate([R(sl[0], "DEC"), R(sl[1], "DEC")[keep]]),
    "z": np.concatenate([R(sl[0], "ZQSO"), R(sl[1], "ZQSO")[keep]]),
}
cls = np.concatenate([np.zeros(len(sl[0]), int), np.ones(keep.sum(), int)])
cls[np.unique(j[j >= 0])] = 2
Q["u"] = unit(Q["ra"], Q["dec"])
Q["ctrl"], Q["rm"] = ctrl(Q["ra"], Q["dec"])
print("unique searched QSOs", len(cls), "DR7 only/BOSS only/both", np.bincount(cls))
az = np.concatenate([R(a, "ZABS") for a in ab])
au = np.vstack([unit(R(a, "RA"), R(a, "DEC")) for a in ab])
iq = near(au, Q["u"])
print("absorbers", len(az), "matched to searched QSOs", (iq >= 0).sum())
k = dedupe(iq, az, 0.005) & (iq >= 0)
print("after removing repeats (same QSO,|dz|<0.005)", k.sum())
iq, az = iq[k], az[k]
aub = au[k]
S = L("sdss_qso.npz")
us = unit(S["ra"], S["dec"])
m = near(Q["u"], us)
print("searched QSOs with DR16Q match", (m >= 0).mean())
mg = np.where(m >= 0, S["mag"][m, 1], np.nan)
sn = np.where(m >= 0, S["sn"][m], np.nan)
# are the 55 members in the list?
mi = near(unit(mra, mde), Q["u"], np.radians(3 / 3600))
f = [(np.abs(az[iq == q] - z) < 0.003).any() if q >= 0 else False for q, z in zip(mi, mz)]
print("members found in the lists", np.sum(f), "of", len(mz))
for nm, s in (("g magnitude", -mg), ("DR16Q median S/N", sn)):
    q = dict(Q)
    ok = np.isfinite(s) & (np.abs(s) < 40 if nm[0] == "g" else True)
    q["S"] = np.where(ok, s, -99 if nm[0] == "g" else 0.0)
    q["use"] = (q["z"] > 0.88) & ~q["rm"]
    q["t"] = q["S"]
    build(q, iq, az, nS=14, cls=cls)
    sel, ch = chords(q)
    a = q["use"] & ~q["ctrl"]
    print("  arc box, full slice obs/exp", q["na"][a].sum(), round(q["lam"][a].sum(), 1), "control", q["na"][q["use"] & q["ctrl"]].sum())
    idx, T = summary(q, iq, az, ch, sel, "original search, by " + nm)
    for c, l in enumerate(("DR7 only", "BOSS only", "both")):
        s2 = sel[cls[sel] == c]
        print("     ", l, "QSOs with path / exp / obs", end=" ")
        pos = np.isin(iq[idx], s2).sum()
        a1 = [x[cls[sel] == c] for x in ch]
        print((np.isfinite(a1[0]) | np.isfinite(a1[2])).sum(), round((expect(q, s2, a1[0], a1[1]) + expect(q, s2, a1[2], a1[3])).sum(), 1), pos)
    print(
        "   of the in-volume absorbers, members:",
        np.sum([((np.abs(mz - z) < 0.003) & (mi == i)).any() for i, z in zip(iq[idx], az[idx])]),
        " non-members:",
        len(idx) - np.sum([((np.abs(mz - z) < 0.003) & (mi == i)).any() for i, z in zip(iq[idx], az[idx])]),
    )
    if nm[0] == "g":
        r = rotations([(q, iq, az)], T, 20, 3, lab="original search")
        print("  fraction of copies with excess >= arc", np.mean(r[:, 0] / r[:, 1] >= len(idx) / T))
