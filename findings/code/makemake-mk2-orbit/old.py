from gather import *

files = ["icoh03" + x + "q" for x in ["dc", "di", "dl", "do", "dq", "ds"]] + [
    "icoh04" + x + "q" for x in ["mg", "mh", "mj", "mk", "mm", "mn"]
]


def raw(f, j, k):
    u = f"https://s3.amazonaws.com/stpubdata/hst/public/{f[:4]}/{f}/{f}_flc.fits"
    r = requests.get(u, headers={"Range": f"bytes={j}-{k - 1}"}, timeout=60)
    r.raise_for_status()
    assert len(r.content) == k - j
    return r.content


def retrieve(f):
    out = p / (f + ".npz")
    if out.exists():
        return
    for attempt in range(3):
        try:
            content = raw(f, 0, 85000)
            h = fits.open(BytesIO(content))
            t = h[1].header
            start = h[1].fileinfo()["datLoc"]
            w = t["NAXIS1"]
            ylo = 840
            yhi = 1210
            data = raw(f, start + 4 * w * ylo, start + 4 * w * yhi)
            im = (
                np.frombuffer(data, dtype=">f4")
                .reshape(-1, w)[:, 1800:2300]
                .astype("f4")
            )
            from scipy.ndimage import gaussian_filter

            y, x = np.unravel_index(gaussian_filter(im, 3).argmax(), im.shape)
            J = np.array([[t["CD1_1"], t["CD1_2"]], [t["CD2_1"], t["CD2_2"]]]) * 3600
            print(f, x, y, im[y, x], J.ravel().round(6), flush=True)
            np.savez(
                out,
                im=im,
                x=x,
                y=y,
                J=J,
                mjd=(h[0].header["EXPSTART"] + h[0].header["EXPEND"]) / 2,
                md5=hashlib.md5(data).hexdigest(),
            )
            break
        except Exception as e:
            print(e, flush=True)


if __name__ == "__main__":
    with cf.ThreadPoolExecutor(3) as ex:
        list(ex.map(retrieve, files))
