"""Find public-domain / CC0 pictures on Wikimedia Commons for a doc.py video (slow on purpose: the API rate-limits).

    python commons.py search --queries q.json --out DIR     q.json: {"key": "search words", ...}
        -> DIR/index.json + a 400 px preview of up to --n candidates per key (key_0.jpg, key_1.jpg ...)
    python commons.py fetch --picks p.json --out DIR --index DIR/index.json     p.json: {"name.jpg": "key_1", ...}
        -> 1920 px files + DIR/credits.json
"""
import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from app.utils import system_certs  # noqa: E402

system_certs.install()
UA = {"User-Agent": "InfraObscuraDocBuilder/1.0 (one-off; low volume)"}
API = "https://commons.wikimedia.org/w/api.php?"


def get(url: str, tries: int = 7) -> bytes:
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as e:
            if k == tries - 1:
                raise
            wait = 12 * (k + 1)
            if getattr(e, "code", 0) == 429:  # rate limited: honour Retry-After, else back off for a minute or more
                wait = max(int(e.headers.get("Retry-After") or 0), 60 * (k + 1))
            print("  retry", type(e).__name__, str(e)[:60], f"wait {wait}s", flush=True)
            time.sleep(wait)


def search(a):
    qs = json.loads(a.queries.read_text(encoding="utf-8"))
    idx_f = a.out / "index.json"
    idx = json.loads(idx_f.read_text(encoding="utf-8")) if idx_f.exists() else {}
    for key, q in qs.items():
        if f"{key}_0" in idx:
            continue
        p = {"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": 20,
             "gsrsearch": q + " filetype:bitmap", "prop": "imageinfo", "iiprop": "url|size|extmetadata",
             "iiurlwidth": 400, "iiextmetadatafilter": "LicenseShortName|DateTimeOriginal|Artist|ImageDescription"}
        for k in range(4):
            r = json.loads(get(API + urllib.parse.urlencode(p)))
            if "error" not in r:
                break
            time.sleep(15)
        pages = sorted(r.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 99))
        n = 0
        for pg in pages:
            ii = pg["imageinfo"][0]
            m = {k: v.get("value", "") for k, v in ii.get("extmetadata", {}).items()}
            lic = m.get("LicenseShortName", "")
            if not (lic.lower().startswith(("public domain", "pd", "cc0")) or "no restrictions" in lic.lower()):
                continue
            if ii["width"] < 500:
                continue
            try:
                (a.out / f"{key}_{n}.jpg").write_bytes(get(ii["thumburl"]))
            except Exception:
                continue
            idx[f"{key}_{n}"] = {"title": pg["title"], "license": lic, "url": ii["url"], "page": ii["descriptionurl"],
                                 "w": ii["width"], "h": ii["height"], "thumb": ii["thumburl"], "meta": m}
            n += 1
            time.sleep(1)
            if n == a.n:
                break
        print(key, n, flush=True)
        idx_f.write_text(json.dumps(idx, indent=1, ensure_ascii=False), encoding="utf-8")
        time.sleep(6)


def fetch(a):
    idx = json.loads(a.index.read_text(encoding="utf-8"))
    cf = a.out / "credits.json"
    cred = json.loads(cf.read_text(encoding="utf-8")) if cf.exists() else {}
    for name, key in json.loads(a.picks.read_text(encoding="utf-8")).items():
        e = idx[key]
        if not (a.out / name).exists():
            # Commons serves fixed thumbnail widths; 1920 is one of them. Small originals come as they are.
            url = re.sub(r"/(lossy-page1-)?\d+px-", r"/\g<1>1920px-", e["thumb"]) if e["w"] > 1920 else e["url"]
            (a.out / name).write_bytes(get(url.split("?")[0]))
            time.sleep(5)
        cred[name] = {k: e[k] for k in ("title", "license", "page")}
        cf.write_text(json.dumps(cred, indent=1, ensure_ascii=False), encoding="utf-8")
        print(name, e["title"], flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["search", "fetch"])
    ap.add_argument("--queries", type=Path)
    ap.add_argument("--picks", type=Path)
    ap.add_argument("--index", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--n", type=int, default=5)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    {"search": search, "fetch": fetch}[a.cmd](a)
