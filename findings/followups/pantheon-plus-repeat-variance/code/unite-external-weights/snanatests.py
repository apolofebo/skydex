"""Minimal synthetic regression test for the two pinned SNANA create_covariance readers.
Only vetted functions and the EXTRA_COVS configuration loop are loaded. The caller checks file hashes first.
"""

import pandas as pd, numpy as np, hashlib, ast, logging, os, gc, re, time, csv, textwrap
from pathlib import Path


def synthetic(version, reader=False):
    path = Path("input/snana_" + version + ".txt")
    digest = next(
        r["sha256"]
        for r in csv.DictReader(open("manifest.csv"))
        if r["file"] == str(path)
    )
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    s = path.read_text()
    names = {
        "get_fitopt_muopt_from_name",
        "get_covsys_from_covfile",
        "get_covsys_from_datcovfile",
        "get_contributions",
        "apply_filter",
        "get_covsys_from_covopt",
    }
    take = [
        f
        for f in ast.parse(s).body
        if isinstance(f, ast.FunctionDef) and f.name in names
    ]
    assert len(take) == len(names)
    # Only this configuration loop deals with the numeric EXTRA_COVS amplitudes.
    start = s.index("    extracovdict = {}")
    stop = s.index("    if debug_dump:", start)
    block = textwrap.dedent(s[start:stop])
    env = dict(
        np=np,
        pd=pd,
        os=os,
        logging=logging,
        gc=gc,
        re=re,
        time=time,
        f_REF=0,
        m_REF=0,
        VARNAME_MU="MU",
        SOURCE_COV_FILE="FILE",
        SOURCE_COV_MUDIF="MUDIF",
        FLAG_REDUCE_MEMORY=True,
    )
    exec(compile(ast.Module(body=take, type_ignores=[]), str(path), "exec"), env)
    if reader:
        return env
    df = pd.DataFrame(dict(CIDstr=["X_11_FIELD", "Y_12_FIELD"], MU=[30.0, 30.0]))
    out = []
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "toy.cov"
        f.write_text(
            "CID1,IDSURVEY1,CID2,IDSURVEY2,MU_COV\nX,11,Y,12,0.004\nY,12,X,11,0.004\n"
        )
        for scale in [0.0, 0.7, 1.0, 2.0]:
            env.update(
                muopt_labels={0: "DEFAULT"},
                muopt_scales={0: ("DEFAULT", 1.0)},
                extra_covs=[f"EXAMPLE {scale} {f}"],
            )
            exec(block, env)
            cov, mud, src, _ = env["get_contributions"](
                {"FITOPT000_MUOPT000": df},
                {0: ("DEFAULT", 1.0)},
                env["muopt_labels"],
                env["muopt_scales"],
                env["extracovdict"],
            )
            for multiplier in [1.0, 0.7]:
                ans = env["get_covsys_from_covopt"](
                    f"[ALL] [,,{multiplier}]", cov, mud, src, df, None
                )[1]
                out.append(
                    [
                        version,
                        scale,
                        multiplier,
                        0.004 * (scale * multiplier) ** 2,
                        ans[0, 1],
                    ]
                )
    return out


if __name__ == "__main__":
    out = pd.DataFrame(
        synthetic("jul") + synthetic("dec"),
        columns="source file_scale global_scale documented observed".split(),
    )
    print(out)
