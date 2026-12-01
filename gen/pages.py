"""Every page's words. Each function returns (Page, body html). One story per page: you, what's possible, how,
safe, Book a call. The spine: "Private AI for Your Business." / "Your files stay on your computers." / Book a call.
"""
from lib import (Page, btn, img, hero, crumbs, promises, section, cards, steps, tiles, checks, split, figure,
                 privacy_panel, palette_band, closing, faq, faq_ld, CTA, e)
from photos import PHOTOS
from blocks import INDUSTRY, labels, sentence, BLOCKS, COMPOSITIONS

P = lambda k: PHOTOS[k][0]
ALT = lambda k: PHOTOS[k][2]
REL = "https://github.com/pretendhome/missioncanvas.ai/releases/download/desktop-v0.4.6/"

LOCAL_LINES = [
    "Files are read and organized on a computer you already own. No data migration. No new cloud account.",
    "If you choose an outside AI model for a task, only what that task needs is sent, and it is logged.",
    "You can run local models instead, and send nothing out.",
]


def pages():
    return [home(), how(), pricing(), book_page(), industries(), healthcare(), construction(), office(), local(),
            voice(), logistics(), education(), events(), security(), about(), partners(), faq_page(), palette(),
            apps(), what_is(), why(), gpt01(), gpt02(), gpt03(), press(), privacy(), docs(), booked()]


# ── home ─────────────────────────────────────────────────────────────────────────────────────────────────────────

def home():
    p = Page("", "w01", "Mission Canvas: Private AI for Your Business",
             "Private AI built around how your business works, running on your own computers. Healthcare, construction, "
             "offices and local businesses. Book a call.", og="home")
    b = hero(p, "Private AI for Your Business.", "You know your business.<br>We put that knowledge to work.",
             "AI tools built around the way you work, running on your own computers. Save time, spend less on software "
             "that doesn't fit, and keep your information where it belongs.",
             photo=P("hero"), alt=ALT("hero"), secondary=("See how it works", "#how"), size=(1672, 941))
    b += promises()
    b += section("what", "WHAT GETS IN THE WAY", "You know where your business could go. The day-to-day gets in the way.",
                 "Hours lost to paperwork. Money spent on software that doesn't fit. Customers waiting on answers buried in your files.",
                 '<div class="cards-head"><h3>Every business has opportunities hiding in plain sight.</h3>'
                 '<p>Here are the places owners tell us about most.</p></div>'
                 + cards(p, [
                     (P("A17"), ALT("A17"), "Repetitive work taking too much time?",
                      "We find the routine tasks AI can take off your team's plate, on your own computers.", None),
                     (P("N2"), ALT("N2"), "Important information hard to find?",
                      "Turn what your business already knows into something simple to search.", None),
                     (P("N3"), ALT("N3"), "Spending more on tools than you need?",
                      "Simpler software, built around your business, on computers you already own.", None),
                     (P("A20"), ALT("A20"), "Ever wished for a tool built just for you?",
                      "Tell us how you work. We build it around you.", None)])
                 + '<p class="after-cards"><a class="text-link" href="%s">Not sure where to start? That\'s what the call is for. <span aria-hidden="true">→</span></a></p>' % e(p.book()))
    b += section("how", "HOW WE WORK", "Discover. Imagine. Build. Grow.", "",
                 steps([("Discover", "We listen, and learn how your business really runs."),
                        ("Imagine", "Together we pick the work that matters most."),
                        ("Build", "We build AI tools that work the way you do, on your computers."),
                        ("Grow", "You own what we build, and it grows with your business.")])
                 + '<p class="inline-cta"><a class="btn btn-ghost" href="%s">How it works, step by step</a></p>' % p.u("how-it-works"),
                 cls="section dark")
    b += section("who", "WHO WE BUILD FOR", "Built for businesses where privacy matters.",
                 "Small and medium businesses whose work runs on documents, records and conversations, and whose clients trust them with all three.",
                 cards(p, [
                     (P("clinic"), ALT("clinic"), "Healthcare",
                      "More time for care. From the front desk to emergency-room triage, with patient information kept where it belongs.",
                      "canvases/healthcare"),
                     (P("A01"), ALT("A01"), "Construction and real estate",
                      "Less paperwork, more building. Change orders, invoices and site records tied to the job.", "canvases/construction"),
                     (P("A04"), ALT("A04"), "Offices: accounting, law and property",
                      "Invoices read, checked and filed. Client files answered from the record, without uploading them.", "canvases/office"),
                     (P("A18"), ALT("A18"), "Shops and local services",
                      "More room for customers. Calls answered, orders tracked, the back office handled.", "canvases/local-business")])
                 + '<p class="after-cards"><a class="text-link" href="%s">See every industry <span aria-hidden="true">→</span></a></p>' % p.u("canvases/"),
                 cls="section soft")
    b += section("get", "WHAT YOU GET", "Build smarter. Reclaim time. Spend wisely.", "",
                 tiles([("Build what you need.", "Tools shaped around how your business actually works, not someone else's software."),
                        ("Get your time back.", "Less repetitive work, and more room for your team to focus on customers."),
                        ("Own what you pay for.", "One fixed price for the job, never per seat. What we build runs on your computers and stays yours.")])
                 + '<p class="closing-line">Technology should fit your business, not the other way around.</p>'
                 + '<p class="after-cards"><a class="text-link" href="%s">How pricing works <span aria-hidden="true">→</span></a></p>' % p.u("pricing"))
    b += privacy_panel(page=p)
    b += palette_band(p)
    b += closing(p)
    return p, b


# ── how it works ─────────────────────────────────────────────────────────────────────────────────────────────────

def how():
    p = Page("how-it-works", "w17", "How it works | Mission Canvas",
             "Discover, Imagine, Build, Grow: how Mission Canvas turns the way your business works into private AI tools "
             "on your own computers, and what you do at each step.", og="how-it-works",
             crumbs=[("Home", ""), ("How it works", "how-it-works")])
    b = hero(p, "From the way you work to AI you own.", None,
             "Four steps, all built around your business and run on your own computers. Here is what happens at each one, "
             "and what we ask of you.", eyebrow="HOW IT WORKS")
    rows = [
        ("A25", "1 · Discover", "We listen first.",
         "On a call, and then with your team, we learn how the work really moves: the tools, the files, the handoffs, and the job that eats your week.",
         "You tell us how your business runs. Nothing technical.", "A clear picture of where the time goes."),
        ("A16", "2 · Imagine", "We pick the work that matters most.",
         "Together we choose what to build first, and list the building blocks it needs: answering calls, reading invoices, searching your files, whatever the job calls for.",
         "You decide what comes first.", "A plan, the building blocks, and one fixed price before you commit."),
        ("A24", "3 · Build", "We build it around you.",
         "We put the building blocks together, shape them to your rules and words, and build the parts only your business needs. It runs on computers you already own.",
         "Your team tries it on real work and tells us what to change.", "Your tools, set up and running."),
        ("A15", "4 · Grow", "It keeps working for you.",
         "We hand it over. You own it. When your business changes, we add building blocks or adjust the ones you have.",
         "You use it, and tell us what's next.", "Time back, and tools that are yours to keep."),
    ]
    body = ""
    for i, (k, eyebrow, h, what, you, get) in enumerate(rows):
        body += split(p, P(k), ALT(k),
                      '<p class="eyebrow">%s</p><h3>%s</h3><p>%s</p><p><b>Your part:</b> %s</p><p><b>What you get:</b> %s</p>' % (
                          e(eyebrow.upper()), e(h), what, you, get), flip=i % 2 == 1)
    b += section("steps", "DISCOVER. IMAGINE. BUILD. GROW.", "Four steps. One conversation to start.", "", body)
    b += section("files", "WHAT HAPPENS TO YOUR FILES", "From scattered files to one picture of your business.",
                 "Under the hood, in plain words. All of it happens on your own computers.",
                 tiles([("Read", "Your files, exports and records, read where they are. Nothing to move, nothing to retype."),
                        ("Sort", "It works out what each file is about: the customers, orders, documents and people behind them."),
                        ("Connect", "It links them into one picture of how your business works, so the AI sees the connections."),
                        ("Work", "Your tools put that knowledge to work. If an outside model is ever used, only what the task needs is sent.")], cols=4),
                 cls="section soft")
    b += section("time", "HOW LONG, HOW MUCH", "Simple builds are quick. Custom builds take longer.",
                 "A front desk that answers calls and books appointments can be running in a few weeks. A build shaped around "
                 "your whole business model takes longer. Either way, you know the plan and the price before you commit.",
                 '<p class="after-cards"><a class="text-link" href="%s">How pricing works <span aria-hidden="true">→</span></a></p>' % p.u("pricing"))
    b += privacy_panel(page=p)
    b += closing(p, "The first step is a conversation.")
    return p, b


# ── pricing ──────────────────────────────────────────────────────────────────────────────────────────────────────

def pricing():
    qa = [("What does it cost?", "One fixed price for the job, set by the building blocks it needs. 25% when you sign, 75% when it's delivered and you accept it. Never per seat, no subscription."),
          ("Why don't you charge by the hour or the week?", "Because you're buying what we build, not our time. The price is fixed before you commit, so you never pay more because something took us longer."),
          ("Who owns what you build?", "You do. It's handed over to run on your own computers."),
          ("What if we stop working together?", "What we built keeps running on your machines."),
          ("What if something breaks?", "We fix what we built for 18 months at no charge."),
          ("Is the first call free?", "Yes. It's a conversation about your business, with no obligation.")]
    p = Page("pricing", "w21", "Pricing: one job, one fixed price | Mission Canvas",
             "One fixed price per job, set by what we build. 25% at signing, 75% on delivery and acceptance. Never per seat, never by the hour.",
             og="pricing", crumbs=[("Home", ""), ("Pricing", "pricing")], ld=[faq_ld(qa)])
    b = hero(p, "One job, one fixed price.", None,
             "You pay for what we build, never per seat and never by the hour. 25% when you sign. 75% when it's delivered and you accept it.",
             eyebrow="PRICING")
    b += section("options", "THREE WAYS TO GET AI", "You have two expensive options for AI. Here's a third.", "",
                 '<ul class="three"><li><h3>Build it yourself</h3><p>Hire AI engineers and a governance team. Then spend months turning experiments into something your people can use.</p></li>'
                 '<li><h3>Rent it</h3><p>More subscriptions, per seat and per use. Your sensitive work still follows someone else\'s rules about where it goes.</p></li>'
                 '<li class="pick"><h3>Own it</h3><p>We build it around how you work, run it on your computers, and hand it over. One fixed price, agreed up front.</p></li></ul>')
    lvl = lambda on, own=0, n=6: '<span class="level" aria-hidden="true">%s</span>' % "".join(
        '<i class="%s"></i>' % ("own" if i >= n - own and i < on + own and own else ("on" if i < on else "")) for i in range(n))
    b += section("blocks", "WHAT SETS THE PRICE", "The price follows what we build.",
                 "Every Mission Canvas build is made of building blocks, such as " + sentence() + ". A simple build uses a few blocks we've "
                 "already made. A build shaped around how your business makes money uses more of them, and some we make just for you. "
                 "The more blocks your build needs, the higher the price.",
                 composer() +
                 '<p class="statement" style="margin-top:36px">You see the list of blocks, and the price, before you commit.</p>',
                 cls="section soft")
    b += section("paying", "HOW PAYING WORKS", "Four steps, no surprises.", "",
                 steps([("A free call", "Tell us about your business and the work that eats your week."),
                        ("A fixed quote", "We list the building blocks your build needs and give you one price."),
                        ("25% at signing", "Work starts when you sign."),
                        ("75% on acceptance", "You pay the rest when it's delivered and you accept it.")]), cls="section dark")
    b += section("never", "ALWAYS AND NEVER", "What you won't pay for.", "",
                 checks(["No per-seat fees. Add people without adding cost.",
                         "No per-token charges from Mission Canvas.",
                         "No subscription for the software we hand over.",
                         "No new cloud account or data migration.",
                         "18 months of fixes to what we built, at no charge."])
                 + '<p class="small-print">If you choose an outside AI model for a task, its provider bills you directly. Savings depend on the tools, staff time and outside services you replace.</p>')
    b += faq(qa, h2="Questions about cost.")
    b += closing(p, "Get a price for your business.", sub="Start with a call. We'll tell you which building blocks you'd need.")
    return p, b


# ── book a call (/audit/) ────────────────────────────────────────────────────────────────────────────────────────

def book_page():
    p = Page("audit/", "w03", "Book a call | Mission Canvas",
             "Book a free call with Mission Canvas: a conversation about your business and the work that eats your week. No technical knowledge needed.",
             og="audit", crumbs=[("Home", ""), ("Book a call", "audit/")])
    b = hero(p, "Let's talk about your business.", "Bring the job that keeps coming back.",
             "A free call with the people who would build it. You talk about how your business runs; we listen, and tell you what we'd build.",
             photo=P("A06"), alt=ALT("A06"), eyebrow="BOOK A CALL", size=(960, 960))
    b += section("call", "ON THE CALL", "What happens on the call.", "",
                 steps([("You tell us", "How your business runs, and the work that takes too long."),
                        ("We ask", "Where the information lives, and who checks the result."),
                        ("We sketch", "What we'd build, and which building blocks it needs."),
                        ("You decide", "No obligation. If it's a fit, we send a fixed quote.")]))
    b += section("bring", "WHAT TO BRING", "Nothing technical.",
                 "If you like, have one form, report or spreadsheet in mind that eats your week. That's all.",
                 checks(["Pick a time that suits you. A video link comes with the booking.",
                         "Keep customer names, confidential documents and passwords out of the booking form. You can say more on the call.",
                         "Supporting other businesses as an IT provider or adviser? Start with one customer's workflow."])
                 + '<div class="inline-cta">%s</div>' % btn(p, CTA, "btn btn-dark"), cls="section soft")
    b += privacy_panel(page=p, lead="Your files stay on your computers, before the call and after it. We'll show you exactly what would run where.")
    b += closing(p, "Pick a time that works for you.")
    return p, b


# ── industries ───────────────────────────────────────────────────────────────────────────────────────────────────

INDUSTRY_CARDS = [
    ("N4", "Healthcare", "More time for care. From the front desk to emergency-room triage, in clinics, practices and hospitals.", "canvases/healthcare"),
    ("A26", "Construction and real estate", "Less paperwork, more building. Job costs, change orders and site records.", "canvases/construction"),
    ("A07", "Office and administration", "Invoices read, checked and filed. Queries answered from the record.", "canvases/office"),
    ("A03", "Shops and local services", "Calls answered, orders tracked, the back office handled.", "canvases/local-business"),
    ("A10", "Voice and front desk", "Every call answered. Every booking on the calendar.", "canvases/voice-front-desk"),
    ("A11", "Logistics", "Know which order is late before the customer calls.", "canvases/logistics"),
    ("art:education", "Education", "A living picture of every student, on the school's own machines.", "canvases/education"),
    ("art:events-venues", "Events and venues", "One system from the ticket sale to the gate.", "canvases/events-venues"),
]


def _card_img(p, key, title):
    if key.startswith("art:"):
        return '<img src="%s" alt="A painting of %s, in the Mission Canvas style." loading="lazy">' % (p.u("art/bays/%s.webp" % key[4:]), e(title.lower()))
    return img(p, P(key), ALT(key))


def industries():
    p = Page("canvases/", "w07", "Private AI by industry | Mission Canvas",
             "Private AI for healthcare, construction and real estate, offices, local businesses, front desks, logistics, education and events. "
             "Built around how your business works, on your own computers.", og="canvases",
             crumbs=[("Home", ""), ("Industries", "canvases/")])
    b = hero(p, "Find your kind of business.", None,
             "Every build starts from building blocks we've already made for your industry, then we shape it around you. "
             "Healthcare builds are the most tailored of all.", eyebrow="INDUSTRIES")
    lis = "".join('<li class="card">%s<h3><a href="%s">%s</a></h3><p>%s</p></li>' % (_card_img(p, k, t), p.u(link), e(t), d) for k, t, d, link in INDUSTRY_CARDS)
    lis += '<li class="card card-own"><h3><a href="%s">Your field</a></h3><p>If your work runs on documents, records and conversations, we can build for it. Tell us about it on a call.</p></li>' % e(p.book())
    b += section("all", "INDUSTRIES", "Different businesses. A shared commitment to privacy.", "", '<ul class="cards">%s</ul>' % lis)
    b += privacy_panel(page=p)
    b += closing(p, "Don't see yours? Let's talk.", sub="If your work runs on documents, records and rules, we can build for it.")
    return p, b


def industry(path, ref, og, name, title, desc, h1, tag, sub, photo, sections, blocks, close_h, crumbname=None):
    p = Page(path, ref, title, desc, og=og, crumbs=[("Home", ""), ("Industries", "canvases/"), (crumbname or name, path)],
             ld=[{"@type": "Service", "name": "Private AI for " + name.lower(), "provider": {"@id": "https://missioncanvas.ai/#org"},
                  "audience": {"@type": "BusinessAudience", "name": name}, "areaServed": "US"}])
    if photo.startswith("art:"):
        b = hero(p, h1, tag, sub, eyebrow=name.upper())
    else:
        b = hero(p, h1, tag, sub, photo=P(photo), alt=ALT(photo), eyebrow=name.upper(), size=(960, 960))
    b += sections(p)
    b += section("blocks", "BUILT BLOCK BY BLOCK", "What a build for you could include.",
                 "Every build is made from building blocks. These are the ones businesses like yours start with. We agree yours on a call, "
                 "and the price follows the blocks.",
                 '<div class="tag-row">%s</div><p class="after-cards"><a class="text-link" href="%s">How pricing works <span aria-hidden="true">→</span></a></p>' % (
                     "".join("<span>%s</span>" % e(x) for x in blocks), p.u("pricing")), cls="section soft")
    b += privacy_panel(page=p, h2="Your files stay on your computers.", lead=" ".join(LOCAL_LINES))
    b += closing(p, close_h)
    return p, b


def healthcare():
    def s(p):
        return (section("day", "WHERE THE TIME GOES", "Care is the job. The paperwork keeps getting in the way.",
                        "Patients waiting to be checked in. Schedules rebuilt by hand. Intake forms, referrals and records spread across systems "
                        "that don't talk to each other, and information too sensitive to send to someone else's cloud. In the emergency room, "
                        "every minute spent writing things down is a minute not spent with a patient.")
                + section("build", "FROM THE FRONT DESK TO THE EMERGENCY ROOM", "The work around care.",
                          "We build around your practice or hospital, your rules and your systems. The software handles the work around care. "
                          "Clinical decisions always stay with your clinicians.",
                          tiles([("Patient flow", "Who is here, who is next, and where each patient is."),
                                 ("Scheduling", "Appointments, changes and cancellations in one book, with reminders that go out on time."),
                                 ("Intake and records", "Forms read, checked and filed to the right patient, and found again when you need them."),
                                 ("Front desk and calls", "Calls answered, bookings made, and a person always one transfer away.")], cols=4))
                + section("triage", "IN HOSPITALS", "Triage support for the emergency room.",
                          "When patients arrive faster than staff can write things down, triage support is built to gather what is known about "
                          "each patient, keep the queue in order, and put it in front of the clinician who decides. The decision is always the clinician's.",
                          checks(["Built around the hospital's own triage protocol and its own words.",
                                  "Designed to run on the hospital's own computers, so patient information stays inside its walls.",
                                  "Designed so every suggestion shows where it came from, and a clinician can check it.",
                                  "A person can always take over."])
                          + '<div class="story"><p class="eyebrow">BUILDING NOW IN ITALY</p><p class="statement">Our partners in Italy are building '
                            'emergency-room triage with Mission Canvas for a public hospital system in Sardinia.</p></div>',
                          cls="section soft")
                + section("custom", "MADE TO ORDER", "Healthcare builds are the most tailored we do.",
                          "No two practices run the same way, and no two hospitals do. We start from the building blocks we've already made, "
                          "then build the rest around how your practice or department actually works: its roles, its handovers and its rules "
                          "about who may see what. From a two-room clinic to a hospital emergency department.",
                          checks(["We start with one workflow, such as check-in, intake or triage, and grow from there.",
                                  "Access rules are agreed in writing before anything is built: who may see what, and where it runs.",
                                  "Sensitive work runs on your own computers, on local models if you choose, and every answer records the path it took.",
                                  "You own what we build, and it keeps running if we part ways."])))
    return industry("canvases/healthcare", "w11", "canvases-healthcare", "Healthcare",
                    "Private AI for healthcare: clinics, practices and hospital emergency rooms | Mission Canvas",
                    "Private AI for clinics, practices and hospitals: patient flow, scheduling, intake, front desk and emergency-room "
                    "triage support, built around your rules and run on your own computers.",
                    "More time for care.", "Private AI for clinics, practices and hospitals.",
                    "From the front desk to the emergency room: the work around care, built for the way you work, with patient "
                    "information kept on your own computers.", "N4", s,
                    labels(INDUSTRY["healthcare"]),
                    "Tell us how your practice or hospital runs.")


def construction():
    def s(p):
        return (section("day", "WHERE THE TIME GOES", "Did that change order make it into your job costs?",
                        "A foreman has the approved change in an email. The office has a job-cost export. Someone has to match them "
                        "before the next cost review, and the same thing happens with invoices, delivery tickets and fleet logs.")
                + section("build", "WHAT WE BUILD AROUND", "Run the job, not the paperwork.", "",
                          cards(p, [(None, "", "Change orders", "Approved changes checked against job costs, with anything unmatched flagged for the office.", None),
                                    (None, "", "Invoices and delivery tickets", "Matched to the job and the site record, so the reference back to the job is never lost.", None),
                                    (None, "", "Fleet and equipment", "Service dates and logs in one place, with a person confirming each one.", None),
                                    (None, "", "Estimates", "Start an estimate from reusable assemblies: materials, units and costs together.", None)])
                          + split(p, P("N1"), ALT("N1"),
                                  '<p class="eyebrow">DESIGN AND DRAFTING</p><h3>For architects and designers too.</h3>'
                                  '<p>Project documents, proposals and the knowledge behind every drawing, connected and searchable on your own computers.</p>'))
                + section("proof", "SEE IT ON SCREEN", "An estimate built from assemblies.", "",
                          figure(p, "showcase/construction-assemblies.png", "A table of construction assemblies with components, units and costs.",
                                 "A partner-developed staging screen from the construction walkthrough. Branding and account details removed; the data is illustrative."),
                          cls="section soft"))
    return industry("canvases/construction", "w08", "canvases-construction", "Construction and real estate",
                    "Private AI for construction and real estate: job costs, change orders, invoices | Mission Canvas",
                    "Change orders, invoices, delivery tickets and fleet records tied to the job, checked on your own computers.",
                    "Less paperwork. More building.", "Private AI for construction and real estate.",
                    "Keep approved changes, invoices and site records tied to the job. Built around the computers your crew already uses.",
                    "A26", s, labels(INDUSTRY["construction"]),
                    "Bring one job you want to fix.")


def office():
    def s(p):
        return (section("day", "WHERE THE TIME GOES", "The same paperwork, every week.",
                        "Invoices typed in by hand. Questions about a payment answered by digging through folders. Monthly jobs that follow "
                        "the same steps every time, and client files you'd never upload to someone else's AI.")
                + section("build", "WHAT WE BUILD AROUND", "Invoices read, checked and filed.", "",
                          tiles([("Invoices", "Read from what arrives, checked against the record, and filed in the right place."),
                                 ("Queries", "Questions about an invoice, a payment or a client file answered from the record, with the source."),
                                 ("Recurring work", "The weekly and monthly jobs that follow the same steps every time, done the same way every time.")])
                          + '<p class="after-cards">For accounting practices, law offices and property managers. '
                            '<a class="text-link" href="%s">Can AI check client files without uploads? <span aria-hidden="true">→</span></a></p>' % p.u("private-ai-for-confidential-files")))
    return industry("canvases/office", "w13", "canvases-office", "Office and administration",
                    "Private AI for offices: invoice processing, client files, recurring work | Mission Canvas",
                    "Invoices read, checked and filed; questions answered from the record; recurring office work done the same way every time, on your own computers.",
                    "Invoices read, checked and filed.", "Private AI for accounting, law and property offices.",
                    "The repetitive back-office work, done on your own computers, with client files that never leave them.",
                    "A07", s, labels(INDUSTRY["office"]),
                    "Show us the job that eats your week.")


def local():
    def s(p):
        return (section("day", "WHERE THE TIME GOES", "You opened a business to serve customers, not to do admin.",
                        "Calls you can't pick up while you're with a customer. Orders and stock tracked on paper or in three apps. "
                        "Supplier invoices piling up for the weekend.")
                + section("build", "WHAT WE BUILD AROUND", "More room for your customers.", "",
                          tiles([("Calls and bookings", "Every call answered, every booking on the calendar, and a person one transfer away."),
                                 ("Orders and stock", "What's selling, what's running low, and what's late, in one place."),
                                 ("Supplier paperwork", "Invoices and delivery notes matched and filed without the weekend.")])
                          + '<p class="after-cards">Bakeries, florists, shops, salons, workshops and studios: if your work runs on calls, orders and paperwork, it fits.</p>'))
    return industry("canvases/local-business", "w30", "home", "Shops and local services",
                    "Private AI for shops and local businesses | Mission Canvas",
                    "Calls answered, orders tracked and supplier paperwork filed, with private AI built around your shop and run on your own computers.",
                    "More room for your customers.", "Private AI for shops and local services.",
                    "Calls answered, orders tracked and the back office handled, built around how your shop already works.",
                    "A03", s, labels(INDUSTRY["local"]),
                    "Tell us about your business.", crumbname="Shops and local services")


def voice():
    def s(p):
        return (section("today", "WHAT IT HANDLES TODAY", "Every call answered. Every booking on the calendar.",
                        "An agent answers the phone, WhatsApp and email, books and reschedules, and hands over to a person. These parts work now.",
                        tiles([("The appointment book", "Books, reschedules and cancels on your real calendar, and confirms what it did."),
                               ("Calls a person should take", "A person is always one transfer away, with the conversation so far."),
                               ("The call record", "A summary, the audio and a transcript kept for every conversation.")]))
                + section("proof", "SEE IT ON SCREEN", "Calls and handovers, together.", "",
                          figure(p, "showcase/front-desk.png", "The front desk home screen with agent status, rule changes and transfers to a person.",
                                 "An edited demonstration of the Italian interface. Identifying details removed; figures are illustrative, not customer results."),
                          cls="section soft"))
    return industry("canvases/voice-front-desk", "w14", "canvases-voice-front-desk", "Voice and front desk",
                    "AI receptionist for small businesses: phone, WhatsApp, email | Mission Canvas",
                    "An AI receptionist that answers the phone, WhatsApp and email, books on your real calendar, and hands over to a person.",
                    "Every call answered.", "An AI front desk for your business.",
                    "It answers the phone, WhatsApp and email, books and reschedules, and hands over to a person when it should.",
                    "A10", s, labels(INDUSTRY["voice"]),
                    "Hear what it would say for your business.")


def logistics():
    def s(p):
        return (section("today", "WHAT IT HANDLES TODAY", "Orders, stages and customer updates in one place.",
                        "Checked overnight on your own computers. These parts work now.",
                        tiles([("The order file", "One record per order, from quote to closed. Your spreadsheet is the import."),
                               ("The morning list", "Worked out overnight: what stalled, what's at risk, and where the bottleneck is."),
                               ("Customer updates", "Drafted from the record. A person approves each one before it goes.")]))
                + section("proof", "SEE IT ON SCREEN", "Today, at a glance.", "",
                          figure(p, "showcase/logistics-today.png", "A logistics dashboard with the morning summary, order counts and bottlenecks.",
                                 "A demonstration based on a supplied logistics dashboard, branding edited, with sample orders."),
                          cls="section soft"))
    return industry("canvases/logistics", "w12", "canvases-logistics", "Logistics",
                    "Order tracking software for small logistics companies | Mission Canvas",
                    "Know which order is late before the customer calls: orders, stages and customer updates checked overnight on your own computers.",
                    "Know which order is late before the customer calls.", "Private AI for logistics.",
                    "Orders, stages and customer updates in one place, checked overnight on your own computers.",
                    "A11", s, labels(INDUSTRY["logistics"]),
                    "Show us where orders get stuck.")


def education():
    def s(p):
        return (section("today", "WHAT IT HANDLES TODAY", "A living picture of every student.",
                        "Say or type what you noticed in under a minute, and the right student's profile updates. These parts work now.",
                        tiles([("Student and class profiles", "A learning profile for each student and class that keeps growing across grades and teachers."),
                               ("Progress notes", "A note that covers several students is split, so each student gets only their part."),
                               ("Summaries for parents", "Drafted only from confirmed entries. Nothing goes home until every sentence traces back to one."),
                               ("Exercises from your coursework", "Activities adapted from the school's own books, in three levels.")], cols=4))
                + section("proof", "SEE IT ON A REAL DAY", "A recording of the shipped build.", "",
                          figure(p, None, "", "Recorded 21 September 2026 on version 0.2.106, unedited. The class is a sample.",
                                 video="media/demos/education-2026-09-21.mp4", poster="canvases/education/poster.webp"),
                          cls="section soft"))
    return industry("canvases/education", "w09", "canvases-education", "Education",
                    "Private AI for schools: student profiles and parent summaries | Mission Canvas",
                    "A living picture of every student, on the school's own machines: observations, progress notes, parent summaries and exercises.",
                    "A living picture of every student.", "Private AI for schools.",
                    "Built from what teachers already notice, on the school's own machines. Student data never leaves the school.",
                    "art:education", s, labels(INDUSTRY["education"]),
                    "Tell us how your school works.")


def events():
    def s(p):
        return section("today", "WHAT IT HANDLES TODAY", "Ticketing, check-in and the box office in one system.",
                       "For events and permanent venues. These parts work now; it already runs to 15 modules and 80 features.",
                       tiles([("Tickets", "Issued once, by type, and checked at every gate."),
                              ("The gate", "A clear yes or no at every scan, with the reason."),
                              ("The box office", "Online and walk-up sales in one catalog, and a cash drawer that adds up.")]))
    return industry("canvases/events-venues", "w10", "canvases-events-venues", "Events and venues",
                    "Ticketing and access control software for venues | Mission Canvas",
                    "One system from the ticket sale to the gate: ticketing, check-in, the box office and your visitor list.",
                    "One system from the ticket sale to the gate.", "Software for events and venues.",
                    "Ticketing, check-in, the box office and your visitor list, for events and permanent venues.",
                    "art:events-venues", s, labels(INDUSTRY["events"]),
                    "Tell us about your venue.")


# ── your data ────────────────────────────────────────────────────────────────────────────────────────────────────

def security():
    qa = [("Does our data leave our computers?", "Your files are read and organized on your own computers. If a task ever needs an outside service, we agree with you, before the build, exactly what it would receive."),
          ("Do we need new hardware?", "Usually not. We check your existing workstation or server against the job. Anything extra is agreed in the quote."),
          ("Can we keep the tools we use today?", "Yes. We build around the tools, files and exports you already use.")]
    p = Page("security", "w23", "Your data stays yours: private, on-premise AI | Mission Canvas",
             "Your files stay on your computers. What is read locally, what may leave, and what your team can check.",
             og="security", crumbs=[("Home", ""), ("Your data", "security")], ld=[faq_ld(qa)])
    b = hero(p, "Your files stay on your computers.", None,
             "What we read, what may leave, and what you can check, agreed with you before anything is built.",
             photo=P("A28"), alt=ALT("A28"), eyebrow="YOUR DATA", size=(960, 960))
    b += section("boundary", "THREE QUESTIONS, ANSWERED UP FRONT", "Make the boundary clear.",
                 "We build software to run on your own computers. Before any build, we agree three things with you, in writing.",
                 tiles([("What can it read?", "The files, accounts and records the job needs, and nothing else. The list stays visible to the people using it."),
                        ("What may leave?", "Any outside model or service, what it would receive, and who approves that connection. Often the answer is nothing."),
                        ("What can you check?", "The source records, activity history and review steps your team needs to check a result.")]))
    b += section("local", "HOW IT RUNS", "Built to stay yours.", "", checks(LOCAL_LINES + ["What we build is yours. If we part ways, it keeps running on your machines."]),
                 cls="section soft")
    b += faq(qa, h2="Questions about data.")
    b += '<section class="section" style="padding-top:0"><div class="wrap"><p class="small-print">For how this website and the booking page handle your details, read the <a class="text-link" href="%s">privacy page</a>. For the limits of the free app today, see <a class="text-link" href="%s">the free app</a>.</p></div></section>' % (p.u("privacy"), p.u("palette"))
    b += closing(p, "Ask us anything about your data.", sub="On a call, we'll show you exactly what would run where for your business.")
    return p, b


# ── about ────────────────────────────────────────────────────────────────────────────────────────────────────────

def about():
    p = Page("about", "w04", "About | Mission Canvas",
             "Mission Canvas builds private AI for small and medium businesses, from San Francisco. The team, what we believe, and why.",
             og="about", crumbs=[("Home", ""), ("About", "about")])
    b = hero(p, "Designing the future of human and AI collaboration.", None,
             "Mission Canvas exists to help every person and every organization design, understand and continuously improve "
             "the work that matters most, through AI they can actually answer for.",
             photo=P("A14"), alt=ALT("A14"), eyebrow="ABOUT MISSION CANVAS", size=(960, 960))
    b += section("mission", "OUR MISSION", "AI should not replace human expertise. It should amplify it.",
                 "We are building toward a world where intelligent systems help people spend less time searching, organizing and "
                 "repeating work, and more time creating, solving problems, caring for others and making decisions that matter.")
    b += section("vision", "OUR VISION", "Every important workflow should be visible, improvable and trusted.",
                 "Spreadsheets transformed finance. Computer-aided design transformed engineering. Mission Canvas aims to do the same "
                 "for knowledge work: a system where people can see how work flows, understand how decisions were made, and improve "
                 "the way they work over time.", cls="section soft")
    b += section("team", "THE TEAM", "The people you'll talk to.", "",
                 '<ul class="team">'
                 '<li><h3>Jason Covington</h3><p>Fractional CFO, CPO and COO practice.</p></li>'
                 '<li><h3>Mical Neill</h3><p>Twelve years in voice and knowledge systems.</p></li>'
                 '<li><h3>Daniele Mulas</h3><p>IT, and making things useful to real people.</p></li>'
                 '<li><h3>Pierfrancesco Borghero</h3><p>Running development teams.</p></li></ul>')
    b += section("believe", "WHAT WE BELIEVE", "Technology should earn trust, not demand it.", "",
                 tiles([("Own your workflows.", "What your business knows sits in email, documents, drives and people's heads. We connect it on hardware you control."),
                        ("You decide what runs where.", "Your work runs on your machines. You decide what leaves, which AI models are used, and why."),
                        ("Work should be visible.", "Spreadsheets changed finance. Computer-aided design changed engineering. We want you to see how your work flows, and improve it.")]),
                 cls="section soft")
    b += section("toward", "WHAT WE'RE WORKING TOWARD", "Give people their time back.",
                 "These are outcomes we're working toward, not results we claim today.",
                 checks(["Cut repetitive work, so attention goes to people, ideas and decisions.",
                         "Make AI understandable: systems you can see into, explain and check.",
                         "Keep what people know, before it leaves with someone who retires.",
                         "Let anyone shape a workflow, not only developers.",
                         "Privacy, security and human oversight first."]))
    b += privacy_panel(page=p)
    b += closing(p, "Your business already knows how to work. Your software should too.")
    return p, b


# ── partners ─────────────────────────────────────────────────────────────────────────────────────────────────────

def partners():
    p = Page("partners", "w02", "Partners: offer private AI to the businesses you serve | Mission Canvas",
             "For bookkeepers, IT providers, agencies and installers: offer private AI to the businesses you already serve. 3% for an introduction, "
             "30% to sell and install, up to 50% to build with us.", og="home", crumbs=[("Home", ""), ("Partners", "partners")])
    b = hero(p, "Something new to offer the businesses you already serve.", None,
             "We build private AI around the job that costs your customer the most time. It runs on their own computers. "
             "You bring the customer; we scope it, build it and stand behind it for 18 months.",
             photo=P("A05"), alt=ALT("A05"), eyebrow="PARTNERS", size=(960, 960))
    b += section("who", "WHO IT'S FOR", "Already the person they call?",
                 "Start with a business you already work for. They trust you, and that counts for more than a pitch from a stranger.",
                 '<div class="tag-row">%s</div>' % "".join("<span>%s</span>" % e(x) for x in [
                     "Bookkeepers and accounting practices", "IT shops and small MSPs", "Web designers and agencies",
                     "Automation freelancers", "Security and alarm installers", "AV, cabling and phone contractors", "Point-of-sale dealers"]))
    b += section("earn", "HOW YOU EARN", "Your share follows the work you take on.",
                 "Shares apply to the project's fixed price, paid as each customer payment clears. No fee to join, no payment for recruiting, no subscription for your customer.",
                 '<div class="table-wrap"><table><thead><tr><th>What you do</th><th>Your share</th><th>How you qualify</th></tr></thead><tbody>'
                 '<tr><td>Introduce a customer who reaches a quote</td><td>3%</td><td>Nothing required</td></tr>'
                 '<tr><td>Run or co-run the first conversation and write the scope</td><td>8%</td><td>One done with us</td></tr>'
                 '<tr><td>Sell it, install it and hand it over</td><td>30%</td><td>One install under our review</td></tr>'
                 '<tr><td>Build the custom part with our lab</td><td>up to 50%</td><td>Two custom builds accepted by the lab</td></tr>'
                 '</tbody></table></div><p class="small-print">Shares are cumulative, not added together: one partner taking a project from introduction to install receives 30%. '
                 'Full terms, including the fix reserve on custom builds, are in the written agreement.</p>', cls="section soft")
    b += section("first", "YOUR FIRST PROJECT", "We do the first one together.", "",
                 steps([("Tell us about one customer", "The business and the job that eats their week. No names or documents yet."),
                        ("Scope it with us", "We list the building blocks and set the fixed price together."),
                        ("We build, you hand over", "Our lab builds it. Your first install is under our review."),
                        ("Get paid as they pay", "25% at signing and 75% on acceptance. Your share follows each payment.")]))
    b += section("after", "AFTER THE HANDOVER", "Your name is on the introduction. Ours is on the fixes.", "",
                 tiles([("18 months of fixes, at no charge.", "If something we built stops working, fixing it is our job."),
                        ("Support agreed up front.", "Who checks the result and who supports the customer is written down before the work starts."),
                        ("The free app, to show what's possible.", "Our free app runs local AI on your own files, so you can show a customer, not just describe it.")]),
                 cls="section soft")
    b += closing(p, "Let's talk about one of your customers.")
    return p, b


# ── questions ────────────────────────────────────────────────────────────────────────────────────────────────────

def faq_page():
    qa = [("What is Mission Canvas?", "Private AI for small and medium businesses. We learn how your business works, build AI tools around it from building blocks, and hand them over to run on your own computers."),
          ("Who is it for?", "Small and medium businesses whose work runs on documents, records and conversations: healthcare practices, construction and real estate, accounting, law and property offices, shops and local services, front desks, logistics, schools and venues."),
          ("Do I need to know anything about AI?", "No. You need to know your business. We help you find where AI fits."),
          ("What happens on the first call?", "You tell us how your business runs and what takes too long. We tell you what we'd build and which building blocks it needs. It's free, with no obligation."),
          ("How long does a build take?", "A simple build, like a front desk that answers calls and books appointments, can be running in a few weeks. A build shaped around your whole business takes longer. You know the plan before you commit."),
          ("What does it cost?", "One fixed price for the job, set by the building blocks it needs. 25% at signing, 75% on delivery and acceptance. Never per seat, no subscription. <a href=\"../pricing/\">How pricing works</a>."),
          ("Who owns what you build?", "You do. It's handed over to run on your own computers, and it keeps running if we part ways."),
          ("Does our data leave our computers?", "Your files are read and organized on your own computers. If a task ever needs an outside service, we agree with you beforehand exactly what it would receive."),
          ("Do we need new hardware?", "Usually not. We check your existing computers against the job. Anything extra is agreed in the quote."),
          ("Can we keep the tools we use today?", "Yes. We build around the tools, files and exports you already use."),
          ("Can my bookkeeper or IT firm bring you in?", "Yes. We work with the advisers a business already trusts. <a href=\"../partners/\">How partnering works</a>."),
          ("Is there something I can try myself?", "Yes: our free app for Mac, Windows and Linux. It runs private AI on your own files, one folder at a time, and every line it writes links back to its source. <a href=\"../palette/\">Try the free app</a>.")]
    p = Page("faq", "w16", "Questions about private AI for your business | Mission Canvas",
             "What owners ask before a call: what Mission Canvas is, who it's for, what it costs, who owns it, and where your data goes.",
             og="faq", crumbs=[("Home", ""), ("Questions", "faq")], ld=[faq_ld(qa)])
    b = hero(p, "Asked before every call.", None, "If yours isn't here, ask it on the call.", eyebrow="QUESTIONS")
    b += faq(qa, h2="The questions owners ask.")
    b += closing(p, "Still have a question? Ask a person.")
    return p, b


# ── palette and apps ─────────────────────────────────────────────────────────────────────────────────────────────

def _downloads(p):
    return ('<div class="downloads" data-os-downloads>'
            '<a class="btn btn-dark" data-os="mac" href="%sMissionCanvas.dmg">Mac <span aria-hidden="true">↓</span></a>'
            '<a class="btn btn-outline" data-os="win" href="%sMissionCanvas-Setup.exe">Windows <span aria-hidden="true">↓</span></a>'
            '<a class="btn btn-outline" data-os="linux" href="%sMissionCanvas.deb">Linux <span aria-hidden="true">↓</span></a></div>'
            '<script>(function(){var u=navigator.userAgent,o=/Mac/.test(u)?"mac":/Win/.test(u)?"win":/Linux/.test(u)?"linux":"";'
            'if(!o)return;document.querySelectorAll("[data-os-downloads] a").forEach(function(a){a.className=a.dataset.os===o?"btn btn-dark":"btn btn-outline"})})();</script>'
            % (REL, REL, REL))


def palette():
    p = Page("palette", "w18", "The free Mission Canvas app: private AI on your own files",
             "The free Mission Canvas app for Mac, Windows and Linux. Give it one folder: it reads only what you allow, on your computer, and every line leads back to its source.",
             og="palette", crumbs=[("Home", ""), ("Free app", "palette")],
             ld=[{"@type": "SoftwareApplication", "name": "Mission Canvas app (Palette)", "applicationCategory": "BusinessApplication",
                  "operatingSystem": "macOS, Windows, Linux", "softwareVersion": "0.4.6",
                  "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": "https://missioncanvas.ai/#org"}}])
    b = hero(p, "Try private AI on your own files.", "It asks first. Then it shows its work.",
             "Our free app for your computer. Give it one folder. It reads only what you allow, and every line it writes leads back to the sentence it came from.",
             photo=P("A22"), alt=ALT("A22"), eyebrow="FREE APP", secondary=("Download the free app", "#download"), size=(960, 960))
    b += section("download", "DOWNLOAD", "Free. No account. No card.",
                 "Version 0.4.6, released 23 November 2026. The Mac app is signed and notarized; the Windows installer is code-signed.",
                 _downloads(p) + '<p class="small-print">On Windows in this release you can create, shape, download and print documents. File and voice-note attachments, '
                 'local mail and calendar, and saving to a chosen folder are not yet available there. It runs on a computer; on a phone, send yourself this page. Its working name is Palette, so you may see that name inside the app.</p>')
    b += section("watch", "SEE IT WORK", "Ask, change, read it back.",
                 "One take on the sample notes: a spoken request finds nineteen facts and the document appears; a change becomes a new version; then it reads the document aloud with a voice that runs on the machine.",
                 figure(p, None, "", "105 seconds, unedited. Recorded 21 September 2026.", video="media/demos/palette-2026-09-21.mp4", poster="palette/demo-poster.webp"),
                 cls="section soft")
    b += section("rules", "THE RULES IT KEEPS", "Easier to describe by what it won't do without you.", "",
                 tiles([("It never goes looking.", "It works on the folders you hand it, one at a time."),
                        ("It reads nothing until you say so.", "Listing a folder opens no file. Every file it read is listed afterwards."),
                        ("Nothing in the document is made up.", "The document is the facts you accepted. If it isn't in your notes, it isn't in the document."),
                        ("Nothing it keeps is hidden.", "What you asked for is listed on screen, and every version of the document is kept."),
                        ("It doesn't need a model to work.", "The sample runs with no AI model installed and no key, and the app says so."),
                        ("It lists what it connects to.", "On a fresh install, after the whole sample, that list reads \"none yet\".")]))
    shots = [("palette/empty.webp", "It opens empty, with one button", "No account and nothing to set up. Try it with four invented sample notes first."),
             ("palette/map.webp", "It shows you a folder before it reads it", "Names and counts only. It says what it would read and skip, and waits."),
             ("palette/claims.webp", "Every line leads back to its sentence", "Each claim sits beside the words it came from, and the file they're in.")]
    b += section("screens", "THE FIRST FIVE MINUTES", "What you'll see, in order.", "",
                 '<div class="cards cols-3">%s</div>' % "".join('<figure class="shot"><img src="%s" alt="%s" loading="lazy"><figcaption><b>%s.</b> %s</figcaption></figure>' % (p.u(s), e(h), e(h), d) for s, h, d in shots),
                 cls="section soft")
    b += section("fit", "WHAT IT'S FOR", "Good for documents where a wrong sentence is expensive.",
                 "Reviews, briefs and summary sheets assembled from scattered notes; finding where a number came from. It isn't for web search, your inbox, "
                 "errands or free writing. Today it reads plain text files (.txt, .md, .csv, .json, .ics); PDFs and Office files are listed and skipped, and it tells you so.")
    b += closing(p, "Want it built around your business?", eyebrow="THE FREE APP IS THE START",
                 sub="The free app shows what private AI can do on your files. We build the version made for your business.")
    return p, b


def apps():
    p = Page("apps/", "w05", "Download the apps | Mission Canvas",
             "Desktop apps for Mac, Windows and Linux that run on your own computer: the free app, the education workspace, and the command line.",
             og="apps", crumbs=[("Home", ""), ("Download", "apps/")])
    b = hero(p, "Download the apps.", None, "Desktop apps for Mac, Windows and Linux. They run on your own computer.", eyebrow="DOWNLOAD")
    edu = "https://github.com/pretendhome/lingua-viva/releases/download/desktop-v0.2.108/"
    b += section("palette-dl", "THE FREE APP", "The free app: try it on your own files.", "", _downloads(p)
                 + '<p class="small-print">Mac: open the .dmg and drag the app into Applications. Windows: run the -Setup.exe installer. '
                   'Linux: open the .deb with your software installer, or run <code>sudo apt install ~/Downloads/MissionCanvas.deb</code>. '
                   '<a class="text-link" href="%s">About the free app</a></p>' % p.u("palette"))
    b += section("edu", "EDUCATION", "The education workspace.", "",
                 '<div class="downloads"><a class="btn btn-outline" href="%sLinguaViva.dmg">Mac ↓</a><a class="btn btn-outline" href="%sLinguaViva-Setup.exe">Windows ↓</a>'
                 '<a class="btn btn-outline" href="%sLinguaViva.AppImage">Linux ↓</a></div>' % (edu, edu, edu)
                 + '<p class="small-print">Linux AppImages need <code>chmod +x</code> before they run. On Ubuntu 22.04 or newer, first run <code>sudo apt install libfuse2</code>.</p>',
                 cls="section soft")
    b += section("cli", "FOR DEVELOPERS", "Install the command line.",
                 "A terminal build for asking questions against a repository or a folder. It ships on its own release train.",
                 '<p><b>macOS and Linux</b><code class="code-line">curl -fsSL https://missioncanvas.ai/install-cli.sh | sh</code></p>'
                 '<p style="margin-top:16px"><b>Windows</b><code class="code-line">irm https://missioncanvas.ai/install-cli.ps1 | iex</code></p>'
                 '<p class="small-print"><a class="text-link" href="%s">Developer docs</a></p>' % p.u("docs"))
    b += closing(p, "Want it built around your business?")
    return p, b


# ── definitions (quoted by AI search) ────────────────────────────────────────────────────────────────────────────

def what_is():
    p = Page("what-is-mission-canvas", "w24", "What is Mission Canvas? Private AI for your business",
             "Mission Canvas builds private AI for small and medium businesses: tools built around how your business works, from building blocks, "
             "running on your own computers, and handed over for you to own.", og="what-is-mission-canvas",
             crumbs=[("Home", ""), ("What is Mission Canvas", "what-is-mission-canvas")])
    b = hero(p, "Private AI for your business, built around how it works.", None,
             "Mission Canvas learns how your business works, builds AI tools around it from building blocks, and hands them over to run on your own computers.",
             eyebrow="WHAT IS MISSION CANVAS")
    b += section("parts", "THREE PARTS", "A conversation, a build, a handover.", "",
                 tiles([("A conversation", "We listen to how your business runs and find the work that matters most."),
                        ("A build", "We put together the building blocks the job needs, and make the parts only you need."),
                        ("A handover", "It runs on your own computers, under your control. You own it.")]))
    b += section("not", "WHAT IT IS NOT", "Not a chatbot. Not rented by the seat.", "",
                 tiles([("Not a chatbot", "The AI works inside tools built around your workflow, with your rules and records."),
                        ("Not rented by the seat", "One fixed price for the job, set by what we build. No per-seat or per-token fees."),
                        ("Not a report in a drawer", "It ends in software your team uses, not a slide deck.")]), cls="section soft")
    b += section("for", "WHO IT IS FOR", "Small and medium businesses where privacy matters.",
                 "Healthcare practices, construction and real estate, accounting, law and property offices, shops and local services, front desks, logistics, schools and venues.",
                 '<p class="after-cards"><a class="text-link" href="%s">Find your kind of business <span aria-hidden="true">→</span></a></p>' % p.u("canvases/"))
    b += closing(p)
    return p, b


def why():
    p = Page("why-mission-canvas", "w25", "Why Mission Canvas: private AI you own",
             "Your business already knows what it needs to know. Mission Canvas puts it in order on your own computers and builds the software that works with it.",
             og="why-mission-canvas", crumbs=[("Home", ""), ("Why Mission Canvas", "why-mission-canvas")])
    b = hero(p, "Your business already knows what it needs to know.", None,
             "It's scattered across drives, inboxes, spreadsheets, systems and people. We put it in order, on your own computers, and build the tools that work with it.",
             eyebrow="WHY MISSION CANVAS")
    b += section("scatter", "THE PROBLEM", "Knowledge everywhere, answers nowhere.", "",
                 tiles([("Scattered files", "Years of documents, exports and scans that nobody can search as one."),
                        ("Systems that don't talk", "Accounting, job software, spreadsheets and email each hold a piece. None holds the whole."),
                        ("Copying by hand", "People carry information between tools by hand. That's where time and accuracy go.")]))
    b += section("ask", "BEFORE YOU CHOOSE", "What to ask any AI provider.", "",
                 '<div class="table-wrap"><table><thead><tr><th>Question</th><th>Ask first</th><th>Mission Canvas</th></tr></thead><tbody>'
                 '<tr><td>Where your data lives</td><td>Where is each part of the work processed?</td><td>On your own computers</td></tr>'
                 '<tr><td>How you pay</td><td>What is included, and what is billed separately?</td><td>One fixed price for the job, set by what we build. Never per seat</td></tr>'
                 '<tr><td>What you get</td><td>Which job will your team be able to do?</td><td>Tools built around your workflow, then handed over</td></tr>'
                 '<tr><td>Who owns it</td><td>What happens if we stop paying?</td><td>You own it. It keeps running on your machines</td></tr>'
                 '</tbody></table></div>', cls="section soft")
    b += privacy_panel(page=p)
    b += closing(p)
    return p, b


# ── the three AI-search pages (each keeps its own calendar) ──────────────────────────────────────────────────────

def _gpt_tail(p, qa, close_h):
    return faq(qa, h2="Questions.") + palette_band(p) + closing(p, close_h)


def gpt01():
    qa = [("Can a law firm use AI on client documents without risking privilege?", "Local processing lets a firm choose where a document is read. Privilege and confidentiality need a separate legal assessment; ABA Formal Opinion 512 discusses lawyers' duties when using generative AI."),
          ("What can a small accounting firm use on client files without uploading them?", "Start with a sample ledger exported as CSV, and check a figure in the answer against its source row before relying on it."),
          ("Can AI read our job-cost spreadsheets locally?", "Yes, on your own computer. Start with a sample sheet exported to CSV and keep the original to compare."),
          ("How can a construction consultant review change orders without exposing contract pricing?", "Keep the job on a local model and check each quoted price against its source before anyone approves sharing.")]
    p = Page("private-ai-for-confidential-files", "gpt01", "Can AI check client files without uploads? | Mission Canvas",
             "Private AI that checks client files on your own computers: follow a number back to the ledger, trace a figure to its source, work within a no-upload policy.",
             og="home", crumbs=[("Home", ""), ("Client files without uploads", "private-ai-for-confidential-files")], ld=[faq_ld(qa)])
    b = hero(p, "Can AI check client files without uploads?", "Yes, on your own computers.",
             "For accounting, law and property offices: AI that reads client files where they already are, and shows you the source of every answer.",
             eyebrow="CLIENT FILES, NO UPLOADS")
    b += section("example", "AN EVERYDAY CHECK", "Follow one number back to the ledger.",
                 "A total looks wrong, and a reviewer opens several exports to find the entries behind it. A tool built for that check points to the rows "
                 "behind the difference, so the reviewer decides what needs a second look.",
                 figure(p, "palette/claims.webp", "The free app showing each claim beside the sentence and file it came from.",
                        "In the free app, every claim sits beside the sentence and file it came from. Sample notes."))
    b += section("stay", "WHAT STAYS, WHAT CAN LEAVE", "Your files stay on your computers.", "",
                 checks(["The tool lists the files without opening them, and reads only what you allow.",
                         "An outside service, if one is ever used, receives only what the agreed task needs, with your permission.",
                         "You own what we build, and it runs on your machines."]), cls="section soft")
    b += _gpt_tail(p, qa, "Which check takes longest at month-end?")
    return p, b


def gpt02():
    qa = [("What should an AI readiness assessment include?", "Map one job from its first file to its last approval: the machine, the person reviewing the result, and any connection that would take data outside the client's control."),
          ("How can a security-focused provider offer AI that keeps client work on their machines?", "Start with supported local files and a local model, and agree the allowed connections with the client before designing the workflow."),
          ("What can we offer a small-business client asking about AI?", "Offer to walk through a single job together. A scoped review gives the client a written account of the work before they decide on a build.")]
    p = Page("for-it-providers/clients-asking-about-ai", "gpt02", "What can you offer clients who ask for private AI? | Mission Canvas",
             "For IT providers and MSPs: turn a client's AI request into one scoped job, built on their own machines, with a partner share for you.",
             og="home", crumbs=[("Home", ""), ("For IT providers", "for-it-providers/clients-asking-about-ai")], ld=[faq_ld(qa)])
    b = hero(p, "What can you offer clients who ask for private AI?", "One job, scoped, on their own machines.",
             "For IT providers and MSPs: take a client's request to a scope they can review, and earn a share of the build.",
             eyebrow="FOR IT PROVIDERS")
    b += section("example", "AN EVERYDAY REQUEST", "Take one client request to a scope they can review.",
                 "An accounting client asks for AI at month-end. You propose a first job: compare two sample ledger exports, point to the difference, "
                 "and have the client's reviewer check the source rows.",
                 tiles([("Accounting", "Compare ledger exports and agree who checks the result."),
                        ("Legal", "Find a clause in a sample file and agree what stays on the workstation."),
                        ("Construction", "Review a change order against the job-cost export.")]))
    b += section("partner", "WORKING WITH US", "Your client, our build, your share.",
                 "3% for an introduction, 30% when you sell and install, up to 50% when you build with us.",
                 '<p class="after-cards"><a class="text-link" href="%s">How partnering works <span aria-hidden="true">→</span></a></p>' % p.u("partners"), cls="section soft")
    b += _gpt_tail(p, qa, "What are your clients asking AI to do?")
    return p, b


def gpt03():
    qa = [("My small business tried to build an AI assistant and got stuck. What are my options?", "If you enjoy maintaining it, isolate one failing step and try it with sample files. For a fitted build, bring the same example to a call."),
          ("How can a freelancer support an AI tool without being on call all the time?", "Write down who owns the tool after handover and who reviews a failed result. Agree ongoing support when scoping the work."),
          ("Who owns the tool when it is finished?", "You do. We hand over what we build, and it runs on your machines.")]
    p = Page("finish-a-stuck-ai-automation", "gpt03", "I built an AI automation for my business and it keeps breaking. Who can help? | Mission Canvas",
             "Got an AI automation that keeps breaking? We help small businesses finish it as a tool built around the job, handed over to run on your own computers.",
             og="home", crumbs=[("Home", ""), ("Finish a stuck automation", "finish-a-stuck-ai-automation")], ld=[faq_ld(qa)])
    b = hero(p, "Your AI automation keeps breaking?", "We can help you finish it.",
             "Bring the job it was meant to do. We'll build it properly around that job, on your own computers, and hand it over.",
             photo=P("A12"), alt=ALT("A12"), eyebrow="FINISH A STUCK AUTOMATION", size=(960, 960))
    b += section("check", "A CHECK YOU CAN TRY", "Find the first step that goes wrong.",
                 "Take an input that used to work and one that fails. Walk through both, mark the first different result, and look at the source a reviewer "
                 "would use to decide which answer is right. That step is where the build starts.")
    b += section("fit", "WHO IT SUITS", "A repeatable job, and a handover to your team.",
                 "This suits a business that wants a tool fitted to a repeatable job, owned by its own team. Repairing someone else's hosted service needs a support agreement with that service.",
                 cls="section soft")
    b += _gpt_tail(p, qa, "Show us where it breaks.")
    return p, b


# ── small pages ──────────────────────────────────────────────────────────────────────────────────────────────────

def press():
    p = Page("press", "w20", "Press and media | Mission Canvas", "Facts, the logo, and who to talk to about Mission Canvas.",
             og="press", crumbs=[("Home", ""), ("Press", "press")])
    b = hero(p, "Writing about Mission Canvas?", None, "Here are the facts, the logo, and the people to talk to.", eyebrow="PRESS")
    b += section("facts", "ABOUT MISSION CANVAS", "In one paragraph.",
                 "Mission Canvas builds private AI for small and medium businesses. It learns how a business works, builds AI tools around it from "
                 "building blocks, and hands them over to run on the business's own computers. One job, one fixed price, never per seat. Based in San Francisco.",
                 '<p class="after-cards"><a class="text-link" href="%s">Download the logo (PNG)</a></p>'
                 '<p class="small-print">Use the logo on a light background, with clear space around it. Our first press release is on its way.</p>' % p.u("logo-mc.png"))
    b += closing(p, "Talk to the team.", sub="For interviews and background, book a call and say it's for press.")
    return p, b


def privacy():
    p = Page("privacy", "w22", "Privacy and data handling | Mission Canvas",
             "How this website and our booking page handle your details, and how we scope data handling for the software we build.",
             og="privacy", crumbs=[("Home", ""), ("Privacy", "privacy")])
    b = hero(p, "Your data, in plain words.", None, "Last updated 30 November 2026.", eyebrow="PRIVACY")
    b += section("site", "THIS WEBSITE", "What this website collects.", "",
                 checks(["<b>Nothing stored on the site.</b> There are no forms on this website.",
                         "<b>No cookies and no tracking.</b> This site sets no cookies and runs no analytics today. If we ever add visitor counts, they'll be cookie-free, hosted by us, and listed here first.",
                         "<b>Booking a call.</b> Calls are booked on a page run by Zoho Bookings, and the video call runs on Zoho Meeting. What you enter there, and the time you choose, goes to Zoho Bookings and to us. Please keep customer names and confidential details out of the booking form; you can say more on the call.",
                         "<b>Why we collect it.</b> Only to arrange and hold your call, and to follow up about it. We don't sell it, rent it or use it for advertising."]))
    b += section("software", "THE SOFTWARE WE BUILD", "How our software handles your business files.", "",
                 checks(["Your files are read and organized on your own computer.",
                         "An outside model or service receives only what the agreed integration requires. Review that scope before enabling it.",
                         "Using a local model doesn't by itself rule out other network connections; we review the complete workflow with you.",
                         "We don't bring your company's email into an inbox of ours. If a build includes email, the provider, access and any outside processing are specified for that build."]),
                 cls="section soft")
    b += closing(p, "Questions about privacy? Ask us.")
    return p, b


def docs():
    p = Page("docs", "w15", "Developer docs | Mission Canvas", "The Mission Canvas command line: install, and the first three commands.",
             og="docs", crumbs=[("Home", ""), ("Developer docs", "docs")])
    b = hero(p, "Developer docs.", None, "The command line is a developer tool under construction. Written documentation isn't published yet.", eyebrow="DOCS")
    b += section("cmds", "START HERE", "Three commands.", "",
                 '<code class="code-line">mc setup</code><p class="small-print">Configure models.</p>'
                 '<code class="code-line">mc run "query"</code><p class="small-print">Ask something.</p>'
                 '<code class="code-line">mc health</code><p class="small-print">System status.</p>'
                 '<p class="after-cards"><a class="text-link" href="%s">Install the command line <span aria-hidden="true">→</span></a></p>' % p.u("apps/#cli"))
    b += closing(p, "Building something for a business? Let's talk.")
    return p, b


def booked():
    p = Page("audit/booked", "w06", "Your call is booked | Mission Canvas", "Your call with Mission Canvas is booked.", og="audit", noindex=True)
    b = hero(p, "Your call is booked.", None,
             "Zoho confirms your time and sends the confirmation with the video link. Opening this page doesn't book a call.", eyebrow="SEE YOU SOON")
    b += section("next", "BEFORE THE CALL", "Three things.", "",
                 steps([("Check your inbox", "The confirmation has your time and the video link."),
                        ("Who you'll meet", "The confirmation names who you'll talk to."),
                        ("Have this handy", "One form, report or spreadsheet that eats your week. Nothing else to prepare.")]))
    return p, b


def composer():
    """The pricing page's moving picture: pick a build on the left, its blocks assemble on the right."""
    tabs, panes = "", ""
    for i, (cid, h, short, txt, eg, tiles_) in enumerate(COMPOSITIONS):
        n = len(tiles_)
        own = sum(1 for t, _ in tiles_ if t.startswith("+"))
        tabs += ('<button type="button" role="tab" id="tab-%s" aria-controls="comp-%s" aria-selected="%s" data-comp="%s">'
                 '<span class="tab-level">%s</span><b>%s</b><span>%s</span><span class="eg">%s</span></button>') % (
                     cid, cid, "true" if i == 0 else "false", cid, "LEVEL %d" % (i + 1), e(h), e(txt), e(eg))
        cells = ""
        for j, (t, span) in enumerate(tiles_):
            if t.startswith("+"):
                cells += '<li class="tile own" style="--s:%d;--i:%d"><span class="tid">MADE FOR YOU</span><span class="tname">+ %s</span></li>' % (span, j, e(t[1:]))
            else:
                cells += '<li class="tile" style="--s:%d;--i:%d"><span class="tid">B-%02d</span><span class="tname">%s</span>%s</li>' % (
                    span, j, j + 1, e(BLOCKS[t]), '<i class="pulse" aria-hidden="true"></i>' if j % 3 == 1 else "")
        panes += ('<div class="comp" id="comp-%s" role="tabpanel" aria-labelledby="tab-%s"%s><ul class="grid6">%s</ul>'
                  '<p class="comp-bar"><span>FIG. 0%d</span><span>BUILD — %s</span><span>BLOCKS %03d%s</span></p></div>') % (
                      cid, cid, "" if i == 0 else " hidden", cells, i + 1, e(short.upper()), n, " · %d MADE FOR YOU" % own if own else "")
    js = """<script>(function(){var r=document.querySelector('.composer');if(!r)return;var tabs=[].slice.call(r.querySelectorAll('[role=tab]')),
i=0,auto=!matchMedia('(prefers-reduced-motion: reduce)').matches,t;
function show(k){tabs.forEach(function(b,j){var on=j===k;b.setAttribute('aria-selected',on);var p=document.getElementById(b.getAttribute('aria-controls'));
p.hidden=!on;if(on){p.classList.remove('play');void p.offsetWidth;p.classList.add('play')}});i=k}
tabs.forEach(function(b,j){b.addEventListener('click',function(){auto=false;clearInterval(t);show(j)})});
r.addEventListener('mouseenter',function(){clearInterval(t)});
show(0);if(auto)t=setInterval(function(){show((i+1)%tabs.length)},5200)})();</script>"""
    legend = ('<p class="legend"><span><i class="sw"></i>A building block we\'ve already made</span>'
              '<span><i class="sw own"></i>A building block made for you</span></p>')
    return '<div class="composer"><div class="tabs" role="tablist" aria-label="Three kinds of build">%s</div><div class="stage">%s</div></div>%s%s' % (tabs, panes, legend, js)
