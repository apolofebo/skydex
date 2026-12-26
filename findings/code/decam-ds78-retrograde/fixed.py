from pixels import *
import json


def calc(r, im, t):
    axis = np.arange(-10, 11) * 1.8
    A = np.array([(a, b) for a in axis for b in axis if np.hypot(a, b) > 3.5])
    A = np.vstack([[0, 0], A])
    uv = project(r, A) + im.shape[0] // 2
    a, _ = scores(im, uv, t, np.zeros_like(im))
    return (a - np.nanmedian(a[1:])) / mad(a[1:])
