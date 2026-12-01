"""Every photo the site uses, once each: key -> (published file name, source, alt text).

Sources: the 30 ad-library concepts (adlib/Axx-*.jpg, 960 px crops), the three new photos (new/N1-N3), the doctor and
nurse cut from the mosaic (new/N4), and two sandbox2 files (the hero and the clinic). build.py refuses a page that uses
a key twice on the site, except an industry card that shows its own page's photo.
"""
import glob
import os

S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _src(code):
    hit = glob.glob(os.path.join(S, "adlib", code + "-*.jpg")) + glob.glob(os.path.join(S, "new", code + "-*.jpg"))
    return hit[0]


PHOTOS = {
    "hero": ("home-planning-table.jpg", os.path.join(S, "sandbox2/img/hero-planning-table.jpg"),
             "Two people at a sunlit wooden table look over building plans and a small scale model beside an open laptop."),
    "A17": ("repetitive-work.jpg", _src("A17"), "A man in a work apron rests his head on his hand while reading a laptop on a workshop bench."),
    "N2": ("information-hard-to-find.jpg", _src("N2"), "An office manager holds her forehead while reading a folder, binders and paper files around her laptop."),
    "N3": ("spending-on-tools.jpg", _src("N3"), "A restaurant owner in an apron reads through invoices beside a calculator and laptop, the kitchen behind him."),
    "A20": ("tool-built-for-you.jpg", _src("A20"), "A woman with a pen and notebook talks across a table with a man, a laptop open beside her."),
    "clinic": ("healthcare-practice.jpg", os.path.join(S, "sandbox2/img/example-clinic.jpg"),
               "A doctor in a white coat reads paperwork at a wooden desk in a sunlit clinic office, a laptop open in front of her."),
    "A01": ("construction-plans.jpg", _src("A01"), "A contractor in a cap and work vest marks up plans with a pen on a job site."),
    "A04": ("office-paperwork.jpg", _src("A04"), "A woman in glasses signs and reviews a stack of papers at an office desk."),
    "A18": ("shop-counter.jpg", _src("A18"), "A smiling shop owner in an apron hands a paper bag across the counter to a customer."),
    "A25": ("discover.jpg", _src("A25"), "A business owner explains something with her hands while a man across the table listens."),
    "A16": ("imagine.jpg", _src("A16"), "Three colleagues sit around a table of papers, talking a plan through."),
    "A24": ("build.jpg", _src("A24"), "A woman points at a laptop screen while an older colleague follows along."),
    "A15": ("grow.jpg", _src("A15"), "A woman sits back from a closed laptop with her eyes shut and a relieved smile."),
    "N4": ("healthcare-team.jpg", _src("N4"), "A doctor in a white coat and a nurse in blue scrubs review a printed page together."),
    "A26": ("construction-team.jpg", _src("A26"), "Three people stand over large drawings on a table, one pointing at a detail."),
    "N1": ("architect-drawing.jpg", _src("N1"), "An architect leans over a floor plan and marks it with a pencil, material samples and a laptop beside her."),
    "A07": ("office-inventory.jpg", _src("A07"), "An owner in an apron reads a printed sheet at his desk, shelves of boxes behind him."),
    "A03": ("local-bakery.jpg", _src("A03"), "A bakery owner smiles as she types on a laptop beside trays of bread."),
    "A10": ("front-desk.jpg", _src("A10"), "A receptionist smiles while taking a phone call at a front desk."),
    "A11": ("logistics-warehouse.jpg", _src("A11"), "A man in a high-visibility vest checks a tablet among warehouse shelves."),
    "A06": ("first-call.jpg", _src("A06"), "A woman talks warmly across a table with a man, a laptop and notebook between them."),
    "A28": ("your-data.jpg", _src("A28"), "A shop owner in glasses works on her laptop in her shop, shelves of goods behind her."),
    "A22": ("palette-try.jpg", _src("A22"), "A woodworker in an apron works on a laptop at his bench, tools and timber behind him."),
    "A14": ("about-family.jpg", _src("A14"), "An older shop owner and a younger colleague laugh together over a laptop."),
    "A05": ("partners.jpg", _src("A05"), "Two men in a workshop look at a laptop together; one points at the screen."),
    "A12": ("stuck-automation.jpg", _src("A12"), "A mechanic in a cap works through paperwork at a bench in his auto repair shop."),
}
