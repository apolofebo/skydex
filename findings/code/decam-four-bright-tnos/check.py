"""Run all table checks in separate processes, independently of the invoking directory."""

import subprocess, sys, os
from pathlib import Path

root = Path(__file__).resolve().parent
os.environ["OPENBLAS_NUM_THREADS"] = "1"
for command in [
    "replay.py",
    "starts.py",
    "ht28/replay.py",
    "ht28/forecast.py",
    "off/control.py --tables",
]:
    script, *args = command.split()
    print(command, flush=True)
    p = root / script
    subprocess.run([sys.executable, "-B", p.name, *args], cwd=p.parent, check=True)
