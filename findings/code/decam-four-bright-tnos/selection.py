"""Reproduce the initial element screen on the corresponding MPCORB.DAT.gz."""

from pathlib import Path
import gzip, pandas as pd

out = []
with gzip.open("mpc.gz", "rt", errors="ignore") as f:
    for s in f:
        try:
            aa = float(s[92:103])
            e = float(s[70:79])
            if aa * (1 - e) < 21 or aa < 29:
                continue
            out.append(
                [
                    s[166:194].strip(),
                    s[:7].strip(),
                    float(s[8:13]),
                    aa,
                    e,
                    aa * (1 - e),
                    s[105:106],
                    s[123:126],
                    s[127:136].strip(),
                    s[194:].strip(),
                    s[20:25],
                    s[26:35],
                    s[37:46],
                    s[48:57],
                    s[59:68],
                ]
            )
        except:
            continue
d = pd.DataFrame(
    out, columns="name pack H a e q U opp arc last epoch M w Om inc".split()
)
w = d[(d.H > 1) & (d.H < 5.7) & (pd.to_numeric(d.opp, errors="coerce") <= 2)]
w.to_csv("screen.csv", index=False)
print(len(d), len(w))
