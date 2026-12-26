"""Evaluate the constant xi of Prager et al. (2017), eq. B7 of arXiv:1612.04395v1, two ways, and simulate the field it describes.

xi = integral over x = 0..inf, mu = -1..1 of 1 - exp(-(1 + 3 mu^2) / (2 x^2))
The simulation never uses the integral. Needs numpy. Runs in under a minute."""
import math
import numpy as np

closed = math.sqrt(2 * math.pi) * (1 + math.log(2 + math.sqrt(3)) / (2 * math.sqrt(3)))

# Quadrature with x = tan(t)
mu, wmu = np.polynomial.legendre.leggauss(80)
t, wt = np.polynomial.legendre.leggauss(400)
t, wt = (t + 1) * math.pi / 4, wt * math.pi / 4
x = np.tan(t)
f = -np.expm1(-(1 + 3 * mu[:, None] ** 2) / (2 * x ** 2)) / np.cos(t) ** 2
quad = float(wmu @ f @ wt)

# Poisson field of stars, G = m = sigma = n = 1: line-of-sight jerk is v_z / r^3 - 3 z (r.v) / r^5
rng = np.random.default_rng(20261224)
R, N = 7.0, 20000
jerk = np.empty(N)
for i in range(N):
    k = rng.poisson(4 / 3 * math.pi * R ** 3)
    d = rng.normal(size=(k, 3))
    d /= np.linalg.norm(d, axis=1, keepdims=True)
    r = R * rng.random(k) ** (1 / 3)
    v = rng.normal(size=(k, 3))
    jerk[i] = ((v[:, 2] - 3 * d[:, 2] * (d * v).sum(1)) / r ** 3).sum()
def scale(s):
    a, b = np.percentile(s, [25, 75])
    return (b - a) / 2 * 3 / (2 * math.pi)      # Cauchy scale a0 = (2 pi / 3) xi
boot = [scale(rng.choice(jerk, N)) for _ in range(400)]
print(f"closed form {closed:.6f}, quadrature {quad:.6f}, printed 3.04")
print(f"simulation  {scale(jerk):.3f} +/- {np.std(boot):.3f}")
print(f"printed value too low by {100 * (1 - 3.04 / closed):.1f} per cent")
