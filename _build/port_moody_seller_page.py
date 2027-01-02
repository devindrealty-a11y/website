"""Port Moody seller landing page.

Rendered by _build/build.py. Booking uses the site's existing qualifying form
at contact.html?intent=selling#qualify. No invented prices, averages, or reviews.
"""
import json
import re

from partials import EMAIL, ICONS, PHONE, SITE, TEL, foot, head, picture

PAGE = "sell-my-house-port-moody.html"
TITLE = "Selling Your House in Port Moody, BC | Devin Desaulniers, Axford Real Estate"
DESC = (
    "Thinking of selling in Port Moody? How I price, prepare and market Port Moody homes, "
    "what it costs to sell in BC, and a free 15-minute call to talk it through."
)
BOOK = "contact.html?intent=selling#qualify"
ALT = "Devin Desaulniers standing and smiling, Real Estate Associate with Axford Real Estate in Port Moody"

FAQS = [
    (
        "How long does it take to sell a house in Port Moody?",
        "It depends on the home, the asking price, the condition, and what else is for sale nearby. "
        "I do not use a citywide average for a specific listing. On a free 15-minute call I can look at "
        "recent sales for your street or building and talk through a realistic timeline for that home.",
    ),
    (
        "Should I sell before or after buying my next home?",
        "It depends on your finances, whether you need the sale proceeds for the next purchase, and "
        "whether you can carry two homes for a while. Some owners sell first so they know the budget. "
        "Others buy first if they can manage the overlap. I can talk through the sequence with you. "
        "I am not a mortgage broker or a lawyer, so financing and legal questions go to those professionals.",
    ),
    (
        "What do Port Moody buyers look at first in a strata?",
        "For a condo or townhouse, buyers and their lenders usually start with the strata documents: "
        "the Form B Information Certificate, the bylaws and rules, recent minutes, the depreciation report, "
        "and the insurance summary. Monthly strata fees, parking and storage also come up early. "
        "I go through those papers with sellers before listing so questions can be answered in the subject period.",
    ),
    (
        "Do I need to fix things before listing?",
        "Not everything. Buyers notice cleanliness, condition, and obvious repairs. I walk the home with you "
        "and say what is worth doing before photos. On a strata lot, the bylaws can limit what you change "
        "on the outside, so check those before you repair a balcony, a window, or the exterior.",
    ),
    (
        "Who is a good realtor to sell my house in Port Moody?",
        "That's what I do — I'm based at Axford Real Estate, 2326 Clarke St, Port Moody. "
        "Call 604-809-1032 or email devin@axfordrealestate.ca.",
    ),
]

HOODS = [
    (
        "Moody Centre",
        "Buyers here often want a walk to Moody Centre Station, Rocky Point Park and Brewers Row.",
        [
            ("blog/2026-11-16-living-near-moody-centre-station-port-moody.html", "Moody Centre station"),
            ("blog/2026-12-24-rocky-point-park-brewers-row-port-moody.html", "Rocky Point and Brewers Row"),
        ],
    ),
    (
        "Inlet Centre / Suter Brook",
        "Buyers here often want the established retail and condo-and-townhome core around Inlet Centre Station.",
        [
            ("blog/2026-11-11-living-near-inlet-centre-station-port-moody.html", "Inlet Centre station"),
        ],
    ),
    (
        "Heritage Mountain",
        "Buyers here often want detached houses and townhouses on the north shore, with a forested setting.",
        [
            ("blog/2026-11-26-port-moody-neighbourhoods-for-newcomers.html", "Port Moody neighbourhoods"),
        ],
    ),
    (
        "College Park",
        "Buyers here often want a lower-density street, with a trail link down toward the water.",
        [
            ("blog/2026-11-26-port-moody-neighbourhoods-for-newcomers.html", "Port Moody neighbourhoods"),
        ],
    ),
    (
        "Glenayre",
        "Buyers here often want a quieter residential street, with the 180 bus toward Moody Centre.",
        [
            ("blog/2026-11-26-port-moody-neighbourhoods-for-newcomers.html", "Port Moody neighbourhoods"),
        ],
    ),
    (
        "Ioco / Pleasantside",
        "Buyers here often want the older Ioco townsite character, with a bus toward Moody Centre Station.",
        [
            ("blog/2026-11-26-port-moody-neighbourhoods-for-newcomers.html", "Port Moody neighbourhoods"),
        ],
    ),
    (
        "Klahanie / Newport",
        "Buyers here often look at strata condos and townhomes; Newport sits near Inlet Centre Station.",
        [
            ("blog/2026-11-11-living-near-inlet-centre-station-port-moody.html", "Inlet Centre station"),
            ("blog/2026-12-23-strata-living-in-port-moody-newcomers.html", "Strata living in Port Moody"),
        ],
    ),
]

PREP = [
    (
        "video",
        "Photos and video",
        "Clear photos and a short video so buyers can see the rooms, the light and the outlook before they book a showing.",
    ),
    (
        "plan",
        "Floor plan",
        "A floor plan helps buyers understand the layout, including people looking from out of town.",
    ),
    (
        "doc",
        "Strata docs package",
        "For a condo or townhouse, have the Form B, bylaws, minutes, depreciation report and insurance summary ready early.",
    ),
    (
        "home",
        "MLS, REW and realtor.ca",
        "The listing goes on MLS and is shown on realtor.ca, with exposure on REW as well, so buyers can find it.",
    ),
    (
        "pin",
        "Relocation-buyer reach",
        "I also reach buyers moving to Port Moody from out of province, including people who start with a video walkthrough before they travel.",
    ),
]


def _plain(html):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html)).strip()


def _check(fragment):
    if re.search(r"Tri-Cities(?!\s*,\s*BC)", fragment):
        raise SystemExit("port moody seller: bare Tri-Cities")
    hit = re.search(r"\b(?:best|top|#1|expert)\b", fragment, re.I)
    if hit:
        raise SystemExit(f"port moody seller: do not use {hit.group(0)!r}")
    if "Tenant Relocation" in fragment or "tenant-cta-bar" in fragment:
        raise SystemExit("port moody seller: tenant banner")
    if "How I price it" in fragment or "Market snapshot" in fragment:
        raise SystemExit("port moody seller: omitted section leaked")


def _icon(key):
    return f'<div class="icon">{ICONS[key]}</div>'


def _schema():
    address = {
        "@type": "PostalAddress",
        "streetAddress": "2326 Clarke St",
        "addressLocality": "Port Moody",
        "addressRegion": "BC",
        "postalCode": "V3H 1Y8",
        "addressCountry": "CA",
    }
    agent = {
        "@type": "RealEstateAgent",
        "@id": SITE + PAGE + "#agent",
        "name": "Devin Desaulniers",
        "jobTitle": "Real Estate Associate",
        "url": SITE + PAGE,
        "image": SITE + "assets/img/devin-standing-800.jpg",
        "telephone": "604-809-1032",
        "email": EMAIL,
        "address": address,
        "areaServed": [
            {"@type": "Place", "name": "Port Moody"},
            {"@type": "Place", "name": "Tri-Cities, BC"},
        ],
        "parentOrganization": {
            "@type": "RealEstateAgent",
            "name": "Axford Real Estate",
            "address": address,
        },
    }
    faq = {
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a},
            }
            for q, a in FAQS
        ],
    }
    data = {"@context": "https://schema.org", "@graph": [agent, faq]}
    return '<script type="application/ld+json">\n' + json.dumps(data, indent=2, ensure_ascii=False) + "\n</script>"


def _hoods():
    cards = []
    for name, line, links in HOODS:
        link_html = "".join(
            f'<a class="card-link" href="{href}">{label} {ICONS["arrow"]}</a>'
            for href, label in links
        )
        cards.append(
            f'<article class="card hood-card">{_icon("pin")}<h3>{name}</h3>'
            f"<p>{line}</p><div class=\"card-links\">{link_html}</div></article>"
        )
    return "".join(cards)


def _prep():
    cards = []
    for key, title, text in PREP:
        cards.append(
            f'<article class="tip-card"><p class="tip-kicker"><span class="icon">{ICONS[key]}</span>'
            f"<span>Prep</span></p><h3>{title}</h3><p>{text}</p></article>"
        )
    return "".join(cards)


def _faqs():
    return "".join(
        f'<div class="faq-item"><h3>{q}</h3><div class="ans"><p>{a}</p></div></div>'
        for q, a in FAQS
    )


def render():
    photo = picture(
        "assets/img/devin-standing",
        (480, 800),
        800,
        1000,
        ALT,
        sizes_attr="(max-width: 699px) 70vw, 220px",
        eager="auto",
    )
    body = f"""
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Selling · Port Moody · Axford Real Estate</span>
    <h1>Selling your house in Port Moody: how I'd do it</h1>
    <p class="lead">A short walkthrough of the neighbourhoods buyers ask about, how I prepare and market a Port Moody home, and a free 15-minute call if you want to talk it through.</p>
    <div class="btn-row">
      <a class="btn btn-light" href="{BOOK}">Book a free 15-minute call {ICONS["arrow"]}</a>
      <a class="btn btn-ghost-light" href="{TEL}">{ICONS["phone"]} Call or text {PHONE}</a>
    </div>
  </div>
</section>
<nav class="page-nav" aria-label="On this page"><div class="container"><span class="pn-label">On this page</span><a href="#intro">About me</a><a href="#neighbourhoods">Neighbourhoods</a><a href="#prep">Prep and marketing</a><a href="#faq">FAQ</a><a href="#contact">Contact</a></div></nav>

<section class="section" id="intro">
  <div class="container sell-intro">
    <figure class="portrait">{photo}<figcaption><strong>Devin Desaulniers</strong><span>Real Estate Associate · Axford Real Estate</span></figcaption></figure>
    <div>
      <h2>A Port Moody REALTOR® on Clarke Street</h2>
      <p class="lead">I'm Devin Desaulniers, a REALTOR® with Axford Real Estate on Clarke Street in Port Moody. I help Tri-Cities, BC owners sell their homes. If you are thinking of selling in Port Moody, I can walk through how I would prepare and market your home, and we can talk it through on a free 15-minute call.</p>
      <p>My office is at Axford Real Estate, 2326 Clarke St, Port Moody, BC V3H 1Y8. For a wider look at the city, start with the <a href="port-moody.html">Port Moody guide</a> and <a href="blog/2026-11-23-is-port-moody-a-good-place-to-live.html">whether Port Moody is a good place to live</a>.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{BOOK}">Book a free 15-minute call {ICONS["arrow"]}</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--paper" id="neighbourhoods">
  <div class="container">
    <div class="sec-head">
      <div>
        <span class="eyebrow">Port Moody</span>
        <h2>Neighbourhoods buyers ask about</h2>
      </div>
      <div class="sec-head-aside">
        <p class="lead">Each pocket draws a slightly different buyer. These notes stay general. The linked posts go into the streets, stations and daily life.</p>
      </div>
    </div>
    <div class="card-grid-3">
      {_hoods()}
    </div>
    <p class="sell-credit">More on the city: <a href="port-moody.html">Port Moody realtor and neighbourhood guide</a>, <a href="blog/2026-11-23-is-port-moody-a-good-place-to-live.html">Is Port Moody a good place to live?</a>, and <a href="blog/2026-12-23-strata-living-in-port-moody-newcomers.html">strata living in Port Moody</a>.</p>
  </div>
</section>

<section class="section" id="prep">
  <div class="container">
    <div class="sec-head">
      <div>
        <span class="eyebrow">Before it goes live</span>
        <h2>Prep and marketing checklist</h2>
      </div>
      <div class="sec-head-aside">
        <p class="lead">These are the pieces I line up before a Port Moody home is shown. What matters most still depends on the house, the strata, and the buyer.</p>
      </div>
    </div>
    <div class="tip-grid">
      {_prep()}
    </div>
  </div>
</section>

<section class="section section--paper" id="faq">
  <div class="container narrow-wide">
    <span class="eyebrow">Questions</span>
    <h2>Selling a house in Port Moody</h2>
    <div class="faq-list">{_faqs()}</div>
    <p class="sell-credit">Strata papers buyers ask about are covered in <a href="blog/2026-12-23-strata-living-in-port-moody-newcomers.html">strata living in Port Moody</a>.</p>
  </div>
</section>

<section class="section section--night" id="contact">
  <div class="container narrow">
    <span class="eyebrow">Contact</span>
    <h2>Talk through selling in Port Moody</h2>
    <p>Devin Desaulniers<br>Axford Real Estate<br>2326 Clarke St, Port Moody, BC V3H 1Y8<br><a href="{TEL}">604-809-1032</a><br><a href="mailto:{EMAIL}">devin@axfordrealestate.ca</a></p>
    <div class="btn-row">
      <a class="btn btn-light" href="{BOOK}">Book a free 15-minute call {ICONS["arrow"]}</a>
      <a class="btn btn-ghost-light" href="{TEL}">{ICONS["phone"]} Call or text {PHONE}</a>
    </div>
  </div>
</section>
"""
    _check(body)
    _check(_plain(body))
    page = head(
        TITLE,
        DESC,
        "selling",
        og_image="assets/img/devin-standing-800.jpg",
        page_url=PAGE,
        extra_head=_schema(),
        agent_knows=["Selling a house in Port Moody", "Port Moody real estate", "Tri-Cities, BC real estate"],
        agent_description=DESC,
        agent_area_served=[
            {"@type": "Place", "name": "Port Moody"},
            {"@type": "Place", "name": "Tri-Cities, BC"},
        ],
    )
    page += body
    page += foot()
    html = str(page)
    if "tenant-cta-bar" in html or "Tenant Relocation Service" in html:
        raise SystemExit("port moody seller: tenant banner on rendered page")
    if "Axford Real Estate" not in html:
        raise SystemExit("port moody seller: brokerage missing")
    if "G-P4RSVBCD8E" not in html:
        raise SystemExit("port moody seller: GA4 missing")
    return html
