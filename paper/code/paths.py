"""Locate repository data files, plain or gzipped, wherever they are stored."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIRS = ["data", "taxonomy/data", "taxonomy/gold", "reports"]
OUT = os.path.join(ROOT, "results")
CACHE = os.environ.get("SEC_CACHE", os.path.join(ROOT, ".sec_cache"))
os.makedirs(OUT, exist_ok=True)

def P(name):
    for d in DIRS:
        for ext in ("", ".gz"):
            p = os.path.join(ROOT, d, name + ext)
            if os.path.exists(p):
                return p
    raise FileNotFoundError(name)
