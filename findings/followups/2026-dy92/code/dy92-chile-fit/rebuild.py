"""In a scratch copy recreate the analysis from the frozen input lists and archive images."""

import os, sys, subprocess
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
for stem in (
    "geometry",
    "predictions",
    "camera",
    "motion",
    "broad",
    "vr",
    "fixedstar",
    "remove",
    "remove14",
    "velocity",
    "compact",
    "stacks",
    "injection",
    "trail",
    "fitting",
    "uncertainty",
    "poster",
    "replay",
):
    print(stem, flush=True)
    subprocess.run([sys.executable, "-B", stem + ".py"], check=True)
