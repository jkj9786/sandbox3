"""The building blocks, in one place. They change often: rename, add or drop one here and every page follows
(the pricing page, each industry's "What a build for you could include", and the healthcare page).

BLOCKS: id -> the words shown on the site. INDUSTRY: page -> the blocks that business usually starts with.
PRICING: the handful named in the pricing page's sentence, as examples ("such as ...").
"""
BLOCKS = {
    "calls": "Answering calls", "booking": "Booking appointments", "reminders": "Reminders and follow-ups",
    "invoices": "Creating and reading invoices", "documents": "Reading and filing documents", "search": "Searching your files",
    "forms": "Filling forms", "reports": "Reports", "handover": "Handover to a person", "messages": "WhatsApp and email",
    "summaries": "Call summaries", "triage": "Triage support", "intake": "Reading intake forms", "patient_flow": "Patient flow",
    "delivery": "Matching delivery tickets", "change_orders": "Change-order checks", "estimates": "Estimates", "fleet": "Fleet schedules",
    "orders": "Order tracking", "risk": "Overnight risk check", "updates": "Customer updates",
    "observations": "Observations", "notes": "Progress notes", "parents": "Parent summaries", "exercises": "Exercises",
    "tickets": "Ticketing", "checkin": "Check-in", "box_office": "Box office", "visitors": "Visitor list",
}
PRICING = ["calls", "booking", "invoices", "documents", "search", "reminders", "reports"]
INDUSTRY = {
    "healthcare": ["triage", "patient_flow", "booking", "calls", "intake", "documents", "search", "handover", "reports"],
    "construction": ["invoices", "delivery", "change_orders", "estimates", "fleet", "search", "reports"],
    "office": ["invoices", "documents", "search", "reminders", "reports", "forms"],
    "local": ["calls", "booking", "orders", "invoices", "reminders", "reports"],
    "voice": ["calls", "messages", "booking", "reminders", "handover", "summaries"],
    "logistics": ["orders", "risk", "updates", "documents", "reports"],
    "education": ["observations", "notes", "parents", "exercises", "search"],
    "events": ["tickets", "checkin", "box_office", "visitors", "reports"],
}


def labels(ids):
    return [BLOCKS[i] for i in ids]


def sentence(ids=PRICING):
    xs = [BLOCKS[i].lower() if i not in ("messages",) else BLOCKS[i] for i in ids]
    return ", ".join(xs[:-1]) + " and " + xs[-1]


# The pricing page's moving picture: three builds made of blocks, one per price level. Each tile is (block id, columns
# out of 6); a tile whose id starts with "+" is a block made for that business, shown dashed.
COMPOSITIONS = [
    ("frontdesk", "A few ready-made blocks", "Front desk",
     "The quickest and lowest-priced build. We set up blocks we've already made, in your words and on your computers.",
     "Example: a front desk that answers calls, books appointments and sends reminders.",
     [("calls", 3), ("booking", 3), ("reminders", 2), ("summaries", 2), ("handover", 2)]),
    ("office", "More blocks, connected", "Office",
     "Several blocks working together and connected to the tools and exports you already use.",
     "Example: invoices read, checked against orders, filed, and summed up in a weekly report.",
     [("invoices", 3), ("documents", 3), ("search", 2), ("forms", 2), ("reminders", 2), ("reports", 4), ("handover", 2)]),
    ("clinic", "Blocks built for you", "Clinic",
     "Shaped around your business model, with new blocks made for work no one else does quite like you.",
     "Example: a clinic's patient flow, scheduling and handovers, built around its own rules.",
     [("patient_flow", 2), ("booking", 2), ("calls", 2), ("intake", 2), ("documents", 2), ("search", 2),
      ("handover", 2), ("reminders", 2), ("reports", 2), ("+Triage rules", 3), ("+Your own handovers", 3)]),
]
