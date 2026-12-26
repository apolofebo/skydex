#!/usr/bin/env python3
"""Rough estimate, not a fit: how far must each pair have tipped, and can the third star listed by Gaia DR4 do that? Standard library.
AN Puppis is left out: Gaia lists no third star for it, and its own model is described in the README.

Pair: two round stars of equal size, evenly bright. Third star: a fifth of the total mass (the size of Gaia's orbits gives 0.16 to 0.20
if the third star is dark). Fastest tipping = 360 degrees per turn of the pair's orbit x sin(angle between the two orbits), with
one turn = 4/3 x (total mass / third mass) x P_outer^2 / P_pair x (1 - e^2)^1.5 / cos(angle). So tipping is fastest at 45 degrees,
where sin x cos = 1/2."""
import math


def covered(x):
    return 2 / math.pi * (math.acos(x) - x * math.sqrt(1 - x * x))


def tilt(share, radius):
    """Tilt in degrees at which this share of a star is covered at mid-eclipse."""
    lo, hi = 0.0, 0.9999
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if covered(mid) > share else (lo, mid)
    return math.degrees(math.acos(2 * radius * lo))


def lost(mag):
    return 1 - 10 ** (-0.4 * mag)


# star: depth then (plates, divided by 0.86, the usual ratio of plates to Gaia), depth now (Gaia, blue), radius of each star over their
# distance (Gaia DR4 light-curve fit, or half the sine of the eclipse length), share of the light of the star that is hidden in the main
# eclipse, years the change took, pair's period, outer period, outer eccentricity
S = {"DN Cep": (0.97 / 0.86, 0.34, 0.22, 0.95, 40, 3.306, 464, 0.42), "CW Vel": (1.05 / 0.86, 2.04, 0.253, 0.91, 60, 2.361, 1255, 0.70),
     "V1216 Sco": (0.21 / 0.86, 0.44, 0.313, 0.536, 100, 3.921, 750, 0.60),
     "ASAS J065416-0751.8": (0.23 / 0.86, 0.72, 0.305, 0.70, 40, 2.448, 316, 0.18)}
for s, (a, b, r, f, years, p, q, e) in S.items():
    i, j = tilt(lost(a) / f, r), tilt(min(lost(b) / f, 0.999), r)
    t = f"{s:20s} tilt then {i:.0f}, now {j:.0f} degrees: {abs(i - j):.0f} degrees in about {years} years"
    if q:
        turn = 4 / 3 * 5 * q * q / p * (1 - e * e) ** 1.5 / 365.25
        t += f"; one turn in about {turn:.0f} years / cos(angle); at most {180 / turn * 100:.0f} degrees of tipping in a century (orbits at 45 degrees to each other)"
    print(t)
