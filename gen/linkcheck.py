"""Crawl the built site over HTTP from the home page: every internal link and asset must answer 200.
Also: every URL in the OLD live sitemap and llms.txt must still exist; every booking link must pass the /book/ Ref rule."""
import re, sys, urllib.request, urllib.parse, html
BASE = sys.argv[1]            # http://127.0.0.1:8811/sandbox3/
LIVE = sys.argv[2]            # path to old live clone
seen, bad, books, todo = set(), [], set(), [BASE]
def get(u):
    try:
        with urllib.request.urlopen(u, timeout=10) as r: return r.status, r.read().decode("utf-8", "replace") if "html" in r.headers.get("Content-Type","") else ""
    except urllib.error.HTTPError as e: return e.code, ""
    except Exception as e: return 0, ""
while todo:
    u = todo.pop()
    if u in seen: continue
    seen.add(u); st, body = get(u)
    if st != 200: bad.append((u, st)); continue
    if not body or not u.startswith(BASE): continue
    for ref in re.findall(r'(?:href|src|poster)="([^"]+)"', body):
        ref = html.unescape(ref)
        if ref.startswith("https://missioncanvas.ai/book/"): books.add(ref); continue
        if ref.startswith(("http", "mailto:", "#", "data:")): continue
        a = urllib.parse.urljoin(u, ref).split("#")[0]
        if a.startswith(BASE) and a not in seen:
            # only crawl new pages and assets; legacy pages use root-absolute paths that only work on the real domain
            todo.append(a)
print("fetched", len(seen), "broken", len(bad))
for b in sorted(bad)[:40]: print("  BROKEN", b)
rx = re.compile(r"^[a-z]{1,4}[0-9a-z]{1,12}$")
for b in sorted(books):
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(b).query).get("Ref", [])
    ok = len(q) == 1 and bool(rx.match(q[0]))
    if not ok: print("  BAD REF", b)
print("booking links", len(books), "refs", sorted({urllib.parse.parse_qs(urllib.parse.urlsplit(b).query)["Ref"][0] for b in books}))
old = re.findall(r"<loc>https://missioncanvas.ai/([^<]*)</loc>", open(LIVE + "/sitemap.xml").read())
old += re.findall(r"\(https://missioncanvas.ai/([^)\s]*)\)", open(LIVE + "/llms.txt").read())
old += ["install.sh", "install.ps1", "install-cli.sh", "install-cli.ps1", "audit/booked", "favicon.svg", "logo-mc.png"]
miss = []
for p in sorted(set(old)):
    u = BASE + p
    if p and not re.search(r"\.\w+$", p) and not p.endswith("/"): u += "/"
    st, _ = get(u)
    if st != 200: miss.append((p, st))
print("old addresses checked", len(set(old)), "missing", miss)
