"""Mission Canvas site generator: shared parts. Pages call these and return HTML; build.py writes the files.

Every internal link and asset is written relative to the page, so the same build works under a sandbox sub-path
(pretendhome.github.io/sandbox3/) and at the domain root. Every booking button goes through missioncanvas.ai/book/.
"""
import html
import json
import os

DOMAIN = "https://missioncanvas.ai"
BOOK = DOMAIN + "/book/?Ref="
LOGO = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.svg"), encoding="utf-8").read()
CTA = "Book a call"
CTA_NOTE = "A conversation about your business. No technical knowledge needed."
SOCIAL = [("LinkedIn", "https://www.linkedin.com/company/mission-canvas/"), ("X", "https://x.com/missioncanvas"),
          ("YouTube", "https://www.youtube.com/@missioncanvas"), ("Instagram", "https://www.instagram.com/mission_canvas_ai/"),
          ("Bluesky", "https://bsky.app/profile/mission-canvas.bsky.social"), ("Threads", "https://www.threads.com/@mission_canvas_ai")]
NAV = [("How it works", "how-it-works"), ("Industries", "canvases/"), ("Healthcare", "canvases/healthcare"), ("Pricing", "pricing"), ("Free app", "palette"), ("About", "about")]
FOOT = [
    ("Industries", [("Healthcare", "canvases/healthcare"), ("Construction and real estate", "canvases/construction"),
                    ("Office and administration", "canvases/office"), ("Shops and local services", "canvases/local-business"),
                    ("Voice and front desk", "canvases/voice-front-desk"), ("All industries", "canvases/")]),
    ("Mission Canvas", [("How it works", "how-it-works"), ("Pricing", "pricing"), ("Your data", "security"),
                        ("Questions", "faq"), ("What is Mission Canvas", "what-is-mission-canvas"), ("Why Mission Canvas", "why-mission-canvas")]),
    ("Company", [("About", "about"), ("Partners", "partners"), ("Press", "press"), ("Privacy", "privacy")]),
    ("The free app", [("Try the free app", "palette"), ("Download the apps", "apps/"), ("Developer docs", "docs")]),
]

e = html.escape


class Page:
    """One output page. path is the site path without leading slash ("" for home, "pricing", "canvases/")."""

    def __init__(self, path, ref, title, desc, og=None, crumbs=None, ld=None, noindex=False):
        self.path, self.ref, self.title, self.desc = path, ref, title, desc
        self.og, self.crumbs, self.ld, self.noindex = og, crumbs, ld or [], noindex
        self.depth = 0 if path in ("",) else path.rstrip("/").count("/") + 1

    @property
    def file(self):
        if self.path == "":
            return "index.html"
        return self.path.rstrip("/") + "/index.html"

    def u(self, target):
        """A relative link from this page to a site path ("" = home, "pricing", "canvases/healthcare", "img/x.jpg")."""
        up = "../" * self.depth
        if target.startswith(("http", "#", "mailto:")):
            return target
        if target == "":
            return up or "./"
        base, _, frag = target.partition("#")
        if base and "." not in base.rsplit("/", 1)[-1] and not base.endswith("/"):
            base += "/"
        return up + base + ("#" + frag if frag else "")

    def book(self, ref=None):
        return BOOK + (ref or self.ref)


def btn(page, text=CTA, cls="btn btn-dark", ref=None, arrow=True):
    return '<a class="%s" href="%s">%s%s</a>' % (cls, e(page.book(ref)), e(text), " <span aria-hidden=\"true\">→</span>" if arrow else "")


def img(page, name, alt, w=None, h=None, eager=False, cls=""):
    return '<img%s src="%s" alt="%s"%s%s>' % (' class="%s"' % cls if cls else "", page.u("img/" + name), e(alt),
                                              ' width="%d" height="%d"' % (w, h) if w else "",
                                              ' fetchpriority="high"' if eager else ' loading="lazy"')


def head(page, mode):
    canon = DOMAIN + ("/" + page.path.rstrip("/") if page.path else "/")
    if page.path.endswith("/") and page.path:
        canon += "/"
    og = DOMAIN + "/og/" + (page.og or "home") + ".png"
    robots = '<meta name="robots" content="noindex">' if (mode == "sandbox" or page.noindex) else ""
    graph = [{"@type": "Organization", "@id": DOMAIN + "/#org", "name": "Mission Canvas", "url": DOMAIN + "/",
              "logo": DOMAIN + "/logo-mc.png", "sameAs": [u for _, u in SOCIAL]},
             {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "Mission Canvas", "publisher": {"@id": DOMAIN + "/#org"}}]
    if page.crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + "/" + p} for i, (n, p) in enumerate(page.crumbs)]})
    graph += page.ld
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
%s
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<meta property="og:type" content="website"><meta property="og:site_name" content="Mission Canvas">
<meta property="og:title" content="%s"><meta property="og:description" content="%s">
<meta property="og:url" content="%s"><meta property="og:image" content="%s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5efe4">
<link rel="icon" href="%s" type="image/svg+xml">
<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="%s">
<script type="application/ld+json">%s</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
""" % (robots, e(page.title), e(page.desc), canon, e(page.title), e(page.desc), canon, og, page.u("favicon.svg"),
       page.u("fonts/bricolage-grotesque-latin-wght-normal.woff2"), page.u("site.css"),
       json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False))


def header(page):
    links = "".join('<a href="%s"%s>%s</a>' % (page.u(p), ' aria-current="page"' if page.path.rstrip("/") == p.rstrip("/") else "", e(n)) for n, p in NAV)
    return """<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="%s" aria-label="Mission Canvas, home">%s</a>
    <nav aria-label="Main">%s</nav>
    %s
  </div>
</header>
<main id="main">
""" % (page.u(""), LOGO, links, btn(page, CTA, "btn btn-dark btn-small", arrow=False))


def footer(page):
    cols = "".join('<div><p class="foot-h">%s</p><ul>%s</ul></div>' % (e(h), "".join('<li><a href="%s">%s</a></li>' % (page.u(p), e(n)) for n, p in items))
                   for h, items in FOOT)
    soc = "".join('<li><a href="%s" rel="me noopener">%s</a></li>' % (u, e(n)) for n, u in SOCIAL)
    return """</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-top">
      <div class="foot-brand"><p class="foot-line">Private AI for your business, on your own computers.</p>%s<p class="foot-note">%s</p></div>
      <div class="foot-cols">%s<div><p class="foot-h">Follow</p><ul>%s</ul></div></div>
    </div>
    <p class="foot-bottom">Mission Canvas · San Francisco · Private AI. Human possibilities.</p>
  </div>
</footer>
</body>
</html>
""" % (btn(page, CTA, "btn btn-light"), e(CTA_NOTE), cols, soc)


# ── sections ─────────────────────────────────────────────────────────────────────────────────────────────────────

def hero(page, h1, tag, sub, photo=None, alt="", eyebrow=None, secondary=None, size=(1600, 900)):
    media = '<div class="hero-media">%s</div>' % img(page, photo, alt, size[0], size[1], eager=True) if photo else ""
    sec = '<a class="btn btn-ghost" href="%s">%s</a>' % (page.u(secondary[1]), e(secondary[0])) if secondary else ""
    return """<section class="hero%s" aria-labelledby="hero-h">
  %s
  <div class="wrap hero-inner">
    <div class="hero-copy">
      %s<h1 id="hero-h">%s</h1>
      %s<p class="sub">%s</p>
      <div class="actions">%s%s</div>
      <p class="note">%s</p>
    </div>
  </div>
</section>
""" % ("" if photo else " hero-plain", media, '<p class="eyebrow">%s</p>' % e(eyebrow) if eyebrow else "", e(h1),
       '<p class="tag">%s</p>' % tag if tag else "", sub, btn(page, CTA, "btn btn-light"), sec, e(CTA_NOTE))


def crumbs(page, items):
    """items: [(name, path)], last one is the current page (no link)."""
    parts = ['<a href="%s">%s</a>' % (page.u(p), e(n)) for n, p in items[:-1]] + ['<span aria-current="page">%s</span>' % e(items[-1][0])]
    return '<nav class="crumbs wrap" aria-label="Breadcrumb">%s</nav>' % ' <span aria-hidden="true">/</span> '.join(parts)


def promises():
    return """<section class="promises" aria-label="Three promises">
  <ul class="wrap promise-list">
    <li><strong>Private by design</strong><span>Your information stays under your control.</span></li>
    <li><strong>Works with what you have</strong><span>Built to run on the computers you already own.</span></li>
    <li><strong>Designed around people</strong><span>Practical AI for everyday work.</span></li>
  </ul>
</section>
"""


def section(sid, eyebrow, h2, lead="", body="", cls="section"):
    return """<section class="%s" id="%s" aria-labelledby="%s-h">
  <div class="wrap">
    <div class="intro">%s<h2 id="%s-h">%s</h2>%s</div>
    %s
  </div>
</section>
""" % (cls, sid, sid, '<p class="eyebrow">%s</p>' % e(eyebrow) if eyebrow else "", sid, e(h2),
       '<p class="lead">%s</p>' % lead if lead else "", body)


def cards(page, items, cols=4):
    """items: [(photo or None, alt, h, p, link or None)]"""
    out = []
    for photo, alt, h, p, link in items:
        title = '<a href="%s">%s</a>' % (page.u(link), e(h)) if link else e(h)
        out.append('<li class="card">%s<h3>%s</h3><p>%s</p></li>' % (img(page, photo, alt) if photo else "", title, p))
    return '<ul class="cards cols-%d">%s</ul>' % (cols, "".join(out))


def steps(items):
    return '<ol class="steps">%s</ol>' % "".join(
        '<li><span class="num" aria-hidden="true">%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(h), p) for i, (h, p) in enumerate(items))


def tiles(items, cols=3):
    """Plain text tiles: [(h, p)]"""
    return '<ul class="benefits cols-%d">%s</ul>' % (cols, "".join('<li><h3>%s</h3><p>%s</p></li>' % (e(h), p) for h, p in items))


def checks(items):
    return '<ul class="checks">%s</ul>' % "".join("<li>%s</li>" % i for i in items)


def split(page, photo, alt, inner, flip=False):
    return '<div class="split%s"><div class="split-media">%s</div><div class="split-copy">%s</div></div>' % (
        " flip" if flip else "", img(page, photo, alt), inner)


def figure(page, src, alt, cap, video=None, poster=None):
    if video:
        media = '<video controls preload="none" playsinline poster="%s"><source src="%s" type="video/mp4"></video>' % (page.u(poster), page.u(video))
    else:
        media = '<img src="%s" alt="%s" loading="lazy">' % (page.u(src), e(alt))
    return '<figure class="shot">%s<figcaption>%s</figcaption></figure>' % (media, cap)


def privacy_panel(h2="Your business. Your knowledge. Your AI.", lead=None, page=None):
    lead = lead or ("Your files stay on your computers. We build AI that works where your business already works, and you decide "
                    "what, if anything, ever leaves.")
    link = ' <a class="text-link" href="%s">How we handle your data →</a>' % page.u("security") if page and page.path != "security" else ""
    return """<section class="section privacy" aria-labelledby="privacy-h">
  <div class="wrap privacy-panel">
    <p class="eyebrow">YOUR INFORMATION STAYS WITH YOU</p>
    <h2 id="privacy-h">%s</h2>
    <p class="lead">%s%s</p>
    <p class="panel-close">Every Mission Needs a Canvas.</p>
  </div>
</section>
""" % (e(h2), lead, link)


def palette_band(page):
    return """<section class="palette-band" aria-labelledby="palette-h">
  <div class="wrap palette-row">
    <div><h2 id="palette-h">Want to try it yourself first?</h2>
    <p>Our free app runs on your own computer. Download it, point it at a folder, and see private AI work on your own files.</p></div>
    <a class="btn btn-outline" href="%s">Try the free app <span aria-hidden="true">→</span></a>
  </div>
</section>
""" % page.u("palette")


def closing(page, h2="Ready to see what's possible for your business?", eyebrow="PRIVATE AI. HUMAN POSSIBILITIES.", sub=None):
    return """<section class="closing" aria-labelledby="closing-h">
  <div class="wrap">
    <p class="eyebrow">%s</p>
    <h2 id="closing-h">%s</h2>
    %s
    %s
    <p class="note">%s</p>
  </div>
</section>
""" % (e(eyebrow), e(h2), '<p class="closing-sub">%s</p>' % sub if sub else "", btn(page, CTA, "btn btn-light"), e(CTA_NOTE))


def faq(items, sid="questions", h2="Questions."):
    body = "".join('<details><summary>%s</summary><div>%s</div></details>' % (e(q), a) for q, a in items)
    return """<section class="section" id="%s" aria-labelledby="%s-h">
  <div class="wrap narrow"><h2 id="%s-h">%s</h2><div class="faq">%s</div></div>
</section>
""" % (sid, sid, sid, e(h2), body)


def faq_ld(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


def page_html(page, mode, body):
    return head(page, mode) + header(page) + body + footer(page)
