"""Shared helpers: polite SEC client (fair-access: <=5 req/s, generic UA, local cache)."""
import os, time, json, threading, urllib.request, urllib.error, gzip
UA = os.environ.get("SEC_UA", "AcademicResearch FactLineage research-contact@example.org")
CACHE = os.environ.get("SEC_CACHE", os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".sec_cache"))
MIN_INTERVAL = 0.2  # 5 requests/second, well under SEC's 10 req/s limit
_lock = threading.Lock(); _last = [0.0]

def _throttle():
    with _lock:
        wait = _last[0] + MIN_INTERVAL - time.time()
        if wait > 0: time.sleep(wait)
        _last[0] = time.time()

def fetch(url, cache_key=None, retries=4):
    """GET with on-disk cache. Returns bytes or None for 404."""
    path = None
    if cache_key:
        path = os.path.join(CACHE, cache_key)
        if os.path.exists(path):
            with open(path, "rb") as f: return f.read()
        if os.path.exists(path + ".404"): return None
    for i in range(retries):
        _throttle()
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
                if r.headers.get("Content-Encoding") == "gzip": data = gzip.decompress(data)
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                if path:
                    os.makedirs(os.path.dirname(path), exist_ok=True); open(path + ".404", "w").close()
                return None
            if e.code in (429, 403, 500, 502, 503) and i < retries - 1:
                time.sleep(5 * (i + 1)); continue
            raise
        except Exception:
            if i < retries - 1: time.sleep(3 * (i + 1)); continue
            raise
    if path:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f: f.write(data)
    return data

def fetch_json(url, cache_key=None):
    b = fetch(url, cache_key); return None if b is None else json.loads(b)
