"""Check the signs expected from a straight JPL trajectory in each camera.
No convention for GOES groundTrack is assumed or needed.
"""

from check import D, records
from orbits import ecef, np, states


def project(pos, sat):
    # Ray from geostationary spacecraft through object to proxy lightning surface.
    # Solve (sat + alpha * (pos-sat))^2 / axes^2 = 1 for near intersection.
    R = np.array([6392.137, 6392.137, 6362.752314])
    r = sat / R
    d = (pos - sat) / R
    a = d @ d
    b = d @ r
    c = r @ r - 1
    z = sat + ((b * -1 - np.sqrt(b * b - a * c)) / a) * (pos - sat)
    return np.degrees(np.arctan2(z[2] * R[0] ** 2, np.hypot(*z[:2]) * R[2] ** 2))


def view(v, sat):
    pos = ecef(0, -75.2 if sat == "G16" else -137.2, 35786.023)
    p = ecef(*v[1:4])
    vel = np.array(v[5:8])
    return project(p + vel * 0.5, pos) - project(p - vel * 0.5, pos)


if __name__ == "__main__":
    p = next(x for x in states() if x[-1].startswith(D))
    lat, lon = np.radians(p[1:3])
    north = np.array(
        [-np.sin(lat) * np.cos(lon), -np.sin(lat) * np.sin(lon), np.cos(lat)]
    )
    print("JPL local north component", north @ p[5:8], "km/s")
    for (day, s), v in records("target").items():
        print(s, "JPL projected latitude rate", round(view(p, s), 4), "deg/s")
        for z in [v, [x for x in v if x[1] < -5.8]]:
            a = np.array(z)
            t = a[:, 0]
            y = a[:, 1]
            e = a[:, 3]
            print(
                "n, endpoints, OLS, energy-weighted linear fit (all deg/s)",
                len(z),
                np.round(
                    [
                        (y[-1] - y[0]) / (t[-1] - t[0]),
                        np.polyfit(t, y, 1)[0],
                        np.polyfit(t, y, 1, w=np.sqrt(e))[0],
                    ],
                    4,
                ),
            )
