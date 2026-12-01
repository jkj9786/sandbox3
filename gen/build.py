"""Build the whole Mission Canvas site into one folder.

    python build.py sandbox OUT   noindex everywhere, no CNAME, robots disallow, booking Refs prefixed sbx (they reach
                                  the general calendar, so sandbox clicks never count as website bookings)
    python build.py live OUT      what would be ported to pretendhome/missioncanvas.ai

Everything in the current live site is copied first (booking forwarders, install scripts, media, legacy pages), then
the rewritten pages overwrite theirs. The build stops if a photo is used twice.
"""
import collections
import html
import os
import re
import shutil
import sys

from PIL import Image

import lib
from pages import pages, INDUSTRY_CARDS
from photos import PHOTOS

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
LIVE = os.path.join(SITE, "live")
FONTS = os.path.join(SITE, "sandbox2", "fonts")
MAX_W = {"home-planning-table.jpg": 1672}


def main(mode, out):
    assert mode in ("sandbox", "live")
    if os.path.exists(out):
        shutil.rmtree(out)
    shutil.copytree(LIVE, out, ignore=shutil.ignore_patterns(".git"))
    if mode == "sandbox":
        os.remove(os.path.join(out, "CNAME"))
        lib.BOOK = lib.DOMAIN + "/book/?Ref=sbx"
    shutil.copytree(FONTS, os.path.join(out, "fonts"), dirs_exist_ok=True)
    shutil.copy(os.path.join(HERE, "site.css"), os.path.join(out, "site.css"))
    os.makedirs(os.path.join(out, "img"), exist_ok=True)
    for name, src, _ in PHOTOS.values():
        im = Image.open(src).convert("RGB")
        w = MAX_W.get(name, 1200)
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(os.path.join(out, "img", name), "JPEG", quality=82, optimize=True, progressive=True)

    built = []
    for page, body in pages():
        doc = lib.page_html(page, mode, body)
        path = os.path.join(out, page.file)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(doc)
        built.append((page, doc))

    check_photos(built)
    write_indexes(out, built, mode)
    print("%s build: %d pages, %d photos -> %s" % (mode, len(built), len(PHOTOS), out))


def check_photos(built):
    """Each photo on one page only. The one allowed repeat: an industry card on /canvases/ showing its own page's photo."""
    where = collections.defaultdict(set)
    for page, doc in built:
        for name in re.findall(r'img/([\w.-]+\.jpg)"', doc):
            where[name].add(page.path)
    own = {PHOTOS[k][0]: link for k, _, _, link in INDUSTRY_CARDS if not k.startswith("art:")}
    bad = {n: sorted(p) for n, p in where.items() if len(p) > 1 and set(p) != {"canvases/", own.get(n)}}
    unused = sorted(n for n, _, _ in PHOTOS.values() if n not in where)
    if bad:
        raise SystemExit("photo used on more than one page: %s" % bad)
    if unused:
        raise SystemExit("photo listed but never used: %s" % unused)
    for page, doc in built:
        names = re.findall(r'img/([\w.-]+\.jpg)"', doc)
        dup = [n for n, c in collections.Counter(names).items() if c > 1]
        if dup:
            raise SystemExit("photo used twice on %s: %s" % (page.path or "/", dup))


def text_of(doc):
    main_ = doc.split('<main id="main">', 1)[1].split("</main>", 1)[0]
    main_ = re.sub(r"(?s)<(script|style|svg)[^>]*>.*?</\1>", "", main_)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", main_))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", t)).strip()


def write_indexes(out, built, mode):
    pub = [p for p, _ in built if not p.noindex]
    keep = ["book", "book-andrejs", "book-jason", "book-mical"]  # forwarders the old sitemap listed; kept as they were
    urls = [lib.DOMAIN + "/" + p.path for p in pub] + [lib.DOMAIN + "/" + k for k in keep]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' % "".join(
        "  <url><loc>%s</loc></url>\n" % html.escape(u) for u in urls)
    open(os.path.join(out, "sitemap.xml"), "w").write(sm)
    groups = [("Main pages", ["", "how-it-works", "pricing", "audit/", "security", "faq", "about", "partners", "what-is-mission-canvas", "why-mission-canvas"]),
              ("Industries", [p.path for p in pub if p.path.startswith("canvases")]),
              ("Optional", ["palette", "apps/", "private-ai-for-confidential-files", "for-it-providers/clients-asking-about-ai",
                            "finish-a-stuck-ai-automation", "press", "privacy", "docs"])]
    by = {p.path: p for p in pub}
    llms = ["# Mission Canvas", "", "> Private AI for your business. Mission Canvas learns how a small or medium business works, builds AI tools "
            "around it from building blocks, and hands them over to run on the business's own computers. One job, one fixed price, never per seat. "
            "To talk to us: https://missioncanvas.ai/book/", ""]
    for h, paths in groups:
        llms += ["## " + h, ""] + ["- [%s](%s): %s" % (by[x].title.split(" | ")[0], lib.DOMAIN + "/" + x, by[x].desc) for x in paths if x in by] + [""]
    open(os.path.join(out, "llms.txt"), "w").write("\n".join(llms))
    full = ["# Mission Canvas: full text", ""]
    for p, doc in built:
        if not p.noindex:
            full += ["## %s" % p.title, "URL: %s" % (lib.DOMAIN + "/" + p.path), "", text_of(doc), ""]
    open(os.path.join(out, "llms-full.txt"), "w").write("\n".join(full))
    if mode == "sandbox":
        open(os.path.join(out, "robots.txt"), "w").write("User-agent: *\nDisallow: /\n")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
