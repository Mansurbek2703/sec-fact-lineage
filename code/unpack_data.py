"""Decompress every .csv.gz next to its archive. The pipeline steps in code/ and taxonomy/code/ read plain .csv files."""
import glob, gzip, os, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for p in glob.glob(os.path.join(ROOT, "**", "*.csv.gz"), recursive=True):
    if not os.path.exists(p[:-3]):
        with gzip.open(p, "rb") as a, open(p[:-3], "wb") as b:
            shutil.copyfileobj(a, b)
        print(os.path.relpath(p[:-3], ROOT))
