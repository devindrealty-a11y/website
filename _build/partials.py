ICONS = {
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/></svg>',
 "key": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="8" cy="15" r="4"/><path d="M10.8 12.2L20 3"/><path d="M16 7l3 3"/><path d="M14 9l2 2"/></svg>',
 "calc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2"/><path d="M8 6h8"/><path d="M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 19h.01M12 19h4"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "building": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="1"/><path d="M9 7h.01M15 7h.01M9 11h.01M15 11h.01M9 15h.01M15 15h.01"/><path d="M10 21v-3h4v3"/></svg>',
 "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/></svg>',
 "plan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="1"/><path d="M3 12h7v9M14 3v8h7M14 16h7"/></svg>',
 "handshake": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 17l2 2a1.4 1.4 0 0 0 2-2"/><path d="M14 14l2.5 2.5a1.4 1.4 0 0 0 2-2L15 11"/><path d="M2 12l4-4 4 1 3-2 3 1 6 4"/><path d="M6 8l-4 4 5 5 2-1"/><path d="M13 7l-4 4a1.4 1.4 0 0 0 2 2l3-2"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "ext": '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3h7v7M10 14L21 3M21 14v5a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5"/></svg>',
 "play": '<svg viewBox="0 0 24 24" width="24" height="24"><path fill="currentColor" d="M8 5.5v13a1 1 0 0 0 1.5.86l10.6-6.5a1 1 0 0 0 0-1.72L9.5 4.64A1 1 0 0 0 8 5.5z"/></svg>',
}
# Every icon is decorative (the link or button around it carries the accessible name).
ICONS = {k: v.replace("<svg ", '<svg aria-hidden="true" focusable="false" ', 1) for k, v in ICONS.items()}
CALC = "https://devindrealty-a11y.github.io/mortgage-calculator/"
CALC_FULL = "https://devindrealty-a11y.github.io/mortgage-calculator/full.html"
EMAIL = "devin@axfordrealestate.ca"
PHONE = "604-809-1032"
TEL = "tel:+16048091032"
SITE = "https://devindesaulniers.ca/"  # custom domain (Porkbun); CNAME at repo root
# CTA clicks use data-goatcounter-click. The visit counter itself is the GOATCOUNTER script in head().
CTA_TEXT = "Want me to find yours? Tenant Relocation Service $1,500 + GST"
CTA_EVENT = "cta-tenant-relocation"
CTA_PAGE = "tenants.html#intake"
# The tenant bar stays on rental pages only. Other pages pass show_tenant_bar=True
# historically; head() still checks this list so a rebuild does not put the bar back.
RENTAL_BAR_PAGES = {
    "rentals.html",
    "rent-report.html",
    "tenants.html",
    "relocating-to-greater-vancouver.html",
    "rental-before-you-arrive.html",
    "newcomer-rental-faqs.html",
    "relocation-rental-agent-vs-diy-vancouver.html",
    "moving-from-ontario.html",
}
NAV_CHEVRON = (
    '<svg class="nav-chevron" aria-hidden="true" focusable="false" viewBox="0 0 24 24" '
    'width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.4" '
    'stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'
)
# Homes for sale (listings.html) and homes for rent (rentals.html), from the
# CREA REALTOR.ca DDF National Shared Pool (Greater Vancouver and Fraser Valley).
# True puts both pages in the nav, footer, and sitemap, and drops their noindex.
# The 12-hour refresh is .github/workflows/ddf-listings.yml. See README.
LISTINGS_LIVE = True
BROKERAGE = "Axford Real Estate"
BROKERAGE_ADDR = "2326 Clarke St, Port Moody, BC V3H 1Y8"
BROKERAGE_PHONE = "778-355-0116"  # Axford office (footer only; Devin's 604 number stays the main contact/schema telephone)
BROKERAGE_TEL = "tel:+17783550116"
# Profile URLs found in /workspace/ai-seo/directory-claim-pack.md (also in buyer-bot/voice-guide.md, linkedin-bot templates)
SOCIAL = [
    ("REALTOR.ca", "https://www.realtor.ca/agent/2073520/devin-desaulniers-2326-clarke-street-port-moody-british-columbia-v3h1y8"),
    ("LinkedIn", "https://www.linkedin.com/in/devin-desaulniers-7794b3184"),
    ("YouTube", "https://www.youtube.com/@devindesaulniers"),
    ("Instagram", "https://www.instagram.com/devindesaulniers/"),
    ("Facebook", "https://www.facebook.com/DevinDesaulniersRealtor/"),
    ("Rate-My-Agent", "https://www.rate-my-agent.com/devin-desaulniers-ratings-port-moody-123891"),
]
import json as _json
import re as _re
def agent_jsonld(extra_same_as=None, knows_about=None, description=None):
    addr = {"@type": "PostalAddress", "streetAddress": "2326 Clarke St", "addressLocality": "Port Moody",
            "addressRegion": "BC", "postalCode": "V3H 1Y8", "addressCountry": "CA"}
    same = [u for _, u in SOCIAL]
    for url in extra_same_as or ():
        if url not in same:
            same.append(url)
    data = {
        "@context": "https://schema.org",
        "@type": "RealEstateAgent",
        "@id": SITE + "#devin-desaulniers",
        "name": "Devin Desaulniers",
        "description": description or "Devin Desaulniers, Real Estate Associate with Axford Real Estate, helping relocating tenants and home buyers across Greater Vancouver, including the Tri-Cities, BC.",
        "url": SITE,
        "image": SITE + "assets/img/devin-headshot-800.jpg",
        "telephone": "604-809-1032",
        "email": "devin@axfordrealestate.ca",
        "address": addr,
        "parentOrganization": {"@type": "RealEstateAgent", "name": "Axford Real Estate", "address": addr},
        "areaServed": [{"@type": "Place", "name": "Greater Vancouver"}, {"@type": "Place", "name": "Tri-Cities, BC"}],
        "sameAs": same,
    }
    if knows_about:
        data["knowsAbout"] = list(knows_about)
    return '<script type="application/ld+json">\n' + _json.dumps(data, indent=2, ensure_ascii=False) + '\n</script>'
  # update if repo name / custom domain changes

SOCIAL_ICONS = {
 "REALTOR.ca": '<path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
 "LinkedIn": '<path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect x="2" y="9" width="4" height="12"/><circle cx="4" cy="4" r="2"/>',
 "YouTube": '<path d="M2.5 17a24.1 24.1 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.6 49.6 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.1 24.1 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.6 49.6 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="M10 15l5-3-5-3z"/>',
 "Instagram": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/>',
 "Facebook": '<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>',
 "Rate-My-Agent": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
}
def social_row(label="Find me online"):
    items = "".join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="Devin Desaulniers on {n} (opens in a new tab)">'
        f'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{SOCIAL_ICONS[n]}</svg><span>{n}</span></a>'
        for n, u in SOCIAL)
    return f'<div class="social-row"><span class="sr-label">{label}</span><div class="sr-links">{items}</div></div>'

# Axford Google reviews badge. Five-star count only (Devin's choice): 148 five-star reviews,
# verified Oct 2, 2026 from the Google Maps rating histogram. Do NOT show the total or average.
# Brokerage reviews, not Devin's: deliberately NO AggregateRating schema. Refresh periodically (see README).
AXFORD_FIVE_STAR = "148"
AXFORD_MAPS = "https://www.google.com/maps?cid=6001107873248015668"  # place 0x548678dbf3a30647:0x534837d0c3bf7534, 2326 Clarke St
GOOGLE_G = ('<svg class="gb-g" viewBox="0 0 48 48" width="28" height="28" aria-hidden="true">'
  '<path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/>'
  '<path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/>'
  '<path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/>'
  '<path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>')
_STAR = '<svg viewBox="0 0 24 24" width="16" height="16"><path fill="#FBBC05" d="M12 2.5l2.94 5.96 6.58.96-4.76 4.64 1.12 6.55L12 17.52l-5.88 3.09 1.12-6.55-4.76-4.64 6.58-.96z"/></svg>'
def google_badge(compact=False, root=""):
    cls = "g-badge g-badge--sm" if compact else "g-badge"
    logo = (f'<picture class="gb-logo"><source type="image/webp" srcset="{root}assets/img/axford-badge-logo-160.webp 160w, {root}assets/img/axford-badge-logo-320.webp 320w" sizes="(max-width: 479px) 110px, 130px">'
            f'<img src="{root}assets/img/axford-badge-logo-320.jpg" srcset="{root}assets/img/axford-badge-logo-160.jpg 160w, {root}assets/img/axford-badge-logo-320.jpg 320w" sizes="(max-width: 479px) 110px, 130px" '
            'width="320" height="55" alt="" loading="lazy" decoding="async"></picture>')
    return (f'<a class="{cls}" href="{AXFORD_MAPS}" target="_blank" rel="noopener" '
            f'aria-label="Axford Real Estate: {AXFORD_FIVE_STAR} five-star Google reviews (opens Google Maps in a new tab)">'
            f'{GOOGLE_G}<span class="gb-text"><span class="gb-stars" aria-hidden="true">{_STAR * 5}</span>'
            f'<span class="gb-count">{AXFORD_FIVE_STAR} five-star Google reviews</span>'
            f'<span class="gb-name">Axford Real Estate</span></span>'
            f'<span class="gb-sep" aria-hidden="true"></span>{logo}</a>')

# ---- Testimonials: verbatim quotes from Devin's Google Business Profile ("Devin Desaulniers Realtor") ----
# Rules: quote verbatim (trim only with "…", keep original spelling); attribute first name + last initial.
# No Review / AggregateRating schema on purpose.
DEVIN_GBP = "https://www.google.com/maps?cid=14841401548246613434"  # place 0x54867fa3745a1c7b:0xcdf74013342bfdba
DEVIN_GBP_RATING = "5.0"
DEVIN_GBP_COUNT = "15"   # as of Oct 3, 2026 (from Devin); refresh with the profile
import html as _h
TESTIMONIALS = {
 "susan":  ("Susan M.", "Rental search", "We had an exceptional experience working with Devin during our search for a rental home in the Tri-Cities. From the beginning, he was responsive, proactive, knowledgeable and incredibly easy to work with. He listened carefully to what we were looking for, offered thoughtful insights, arranged viewings efficiently and made us feel that he was genuinely invested in helping us find the right home—not simply completing a transaction. … We wouldn't hesitate to work with Devin again and recommend him wholeheartedly to anyone looking for an attentive, smart and highly professional real estate agent."),
 "hugo":   ("Hugo K.", "Rental search", "Devin was absolute pleasure to work with! He responded super quickly and went above and beyond to find properties that matched all our criteria, including pet-friendly options. Even though we ended up finding a place right before booking viewings, his helpfulness and professionalism truly stood out. I would definitely recommend him to my friends and family!"),
 "aline":  ("Aline R.", "Renter", "He is kind, extremely professional and very responsive. I strongly recommend his services and professionalism. If you are looking for a place to call home, he will support you throughout the process."),
 "thurza": ("Thurza A.", "Home buyer", "Working with Devin was such a positive experience from beginning to end. Buying a home can feel overwhelming, but he made the entire process feel calm, clear, and genuinely exciting. He was patient, knowledgeable, quick to respond, and always made me feel like my questions and concerns truly mattered. What stood out most was how much he cared about finding the right place for me — not just making a sale."),
 "jackie": ("Jackie S.", "Seller", "Devin went above and beyond to help with my apartment sale! … He even showed up early for a last minute showing once to tidy my apartment when I couldn't be present. Devin was always honest, patient, and realistic with me. I would absolutely use him again in the future!"),
 "jordan": ("Jordan E.", "Home buyer", "Devin was an exceptional realtor who guided us seamlessly through the entire home-buying process. … He was always available to answer our questions and address any concerns, making us feel at ease during this significant life transition."),
 "florian":("Florian C.", "First-time buyer", "Devin was a fantastic realtor who made our first-time home buying experience a breeze. He was knowledgeable, patient, and truly understood our needs. Thanks to Devin, we found our perfect townhome! Highly recommended!"),
 "tyson":  ("Tyson S.", "First-time buyer", "Devin had been nothing short of spectacular, in helping me through my first ever purchase!"),
 "kyron":  ("Kyron Z.", "Buyer", "Great Realtor, helped me find a great investment property. Strongly recommend for first home buyers."),
}
_TSTAR = '<svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path fill="#FBBC05" d="M12 2.5l2.94 5.96 6.58.96-4.76 4.64 1.12 6.55L12 17.52l-5.88 3.09 1.12-6.55-4.76-4.64 6.58-.96z"/></svg>'
def _tcard(key, featured=False):
    name, ctx, quote = TESTIMONIALS[key]
    return (f'<figure class="t-card{" t-card--featured" if featured else ""}">'
            f'<span class="t-stars" role="img" aria-label="5 out of 5 stars">{_TSTAR * 5}</span>'
            f'<blockquote><p>{_h.escape(quote, quote=False)}</p></blockquote>'
            f'<figcaption><strong>{name}</strong><span>{ctx} · Google review</span></figcaption></figure>')
def gbp_badge():
    g = GOOGLE_G.replace('class="gb-g"', 'class="tb-g"').replace('width="28" height="28"', 'width="20" height="20"')
    return (f'<a class="t-badge" href="{DEVIN_GBP}" target="_blank" rel="noopener" '
            f'aria-label="Devin Desaulniers: {DEVIN_GBP_RATING} stars on Google from {DEVIN_GBP_COUNT} reviews (opens Google Maps in a new tab)">'
            f'{g}<span><b>{DEVIN_GBP_RATING} ★</b> on Google · {DEVIN_GBP_COUNT} reviews</span></a>')
def testimonials_section(keys, heading, eyebrow="Google reviews", lead="", featured=None, sec_id="testimonials", bg="section--tint"):
    feat = _tcard(featured, True) if featured else ""
    grid = "".join(_tcard(k) for k in keys if k != featured)
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f"""<section class="section {bg}" id="{sec_id}">
  <div class="container">
    <div class="sec-head">
      <div>
        <span class="eyebrow">{eyebrow}</span>
        <h2>{heading}</h2>
      </div>
      <div class="sec-head-aside">
        {lead_html}
        {gbp_badge()}
      </div>
    </div>
    <div class="t-wrap">{feat}<div class="t-grid">{grid}</div></div>
  </div>
</section>"""

# ---- YouTube property tours (Devin's channel). Titles are the oEmbed titles, verbatim.
# These are video walkthroughs, not listings: never caption them as listings, sold, for sale or for rent.
# Facade only in the HTML (thumbnail button); site.js swaps in a youtube-nocookie iframe on click.
YOUTUBE_CHANNEL = "https://www.youtube.com/@devindesaulniers"
YT_TOURS = [
    ("daQ3Q4ZCmf4", "Inside a Vancouver Mansion"),
    ("mR_HYgiJClc", "Inside a $23,998,000 Vancouver Penthouse"),
    ("INd7HTnfDLs", "Inside a $24,800,000 Vancouver Mansion"),
    ("gyg2-U7o-6E", "Inside a $7,980,000 56th Floor Vancouver condo"),
    ("TA6-pO-hDfQ", "What $13,500,000 gets you in the West End"),
    ("TptjgpShZYM", "16308 91A Avenue"),
]
YT_TITLE = dict(YT_TOURS)
YT_HOME = ["daQ3Q4ZCmf4", "gyg2-U7o-6E", "TA6-pO-hDfQ"]
YT_NOTE = "These are video tours from my YouTube channel, not listings I'm offering."

# Visit counts only. No cookies. The same tag is on the old-URL redirect, which does not use head().
GOATCOUNTER = '<script data-goatcounter="https://devindesaulniers.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
# Site-wide Google tag. One gtag.js loader and two configs: Google Ads (AW-18574169872)
# and GA4 (G-P4RSVBCD8E). Async so it does not block rendering. Conversion events fire
# from site.js only after FormSubmit accepts a lead form (see GOOGLE_ADS_CONVERSION_ID).
GTAG = """<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18574169872"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'AW-18574169872');
gtag('config', 'G-P4RSVBCD8E');
</script>"""

def tour_card(vid, heading="h3"):
    t = _h.escape(YT_TITLE[vid])
    return (f'<figure class="tour">'
            f'<div class="yt-frame"><button type="button" class="yt" data-yt="{vid}" data-yt-title="{t}" aria-label="Play video: {t}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" width="480" height="360" loading="lazy" decoding="async">'
            f'<span class="yt-play">{ICONS["play"]}</span></button></div>'
            f'<figcaption><span class="tour-meta">Video tour</span><{heading} class="tour-title">{t}</{heading}></figcaption></figure>')

def tours_grid(ids, heading="h3"):
    return '<div class="tour-grid">' + "".join(tour_card(v, heading) for v in ids) + "</div>"

def page_keeps_tenant_bar(page_url):
    path = (page_url or "").split("#", 1)[0].split("?", 1)[0].strip("/")
    name = path.rsplit("/", 1)[-1]
    return name in RENTAL_BAR_PAGES


def _nav_a(root, href, label, key, current):
    cur = ' aria-current="page"' if key == current else ""
    return f'<a href="{root}{href}"{cur}>{label}</a>'


def _nav_drop(drop_id, label, items, root, current):
    """items: (href, label, key). Selling links point at selling.html, built in a separate PR."""
    current_cls = " is-current" if any(key == current for _, _, key in items) else ""
    links = "".join(_nav_a(root, href, text, key, current) for href, text, key in items)
    return (
        f'<div class="nav-drop{current_cls}">'
        f'<button type="button" class="nav-drop-btn" aria-expanded="false" aria-haspopup="true" aria-controls="{drop_id}">'
        f'<span>{label}</span>{NAV_CHEVRON}</button>'
        f'<div class="nav-drop-panel" id="{drop_id}" role="group" aria-label="{label}">{links}</div>'
        f'</div>'
    )


def nav_links_html(root, current):
    """Top level: Home, Buying, Selling, Renting, Blog. Contact stays the header button."""
    buying = [
        ("buyers.html", "Buyers overview", "buyers"),
        ("first-time-home-buyers.html", "First-time home buyers", "ftb"),
        ("mortgage-rates.html", "Mortgage rates", "rates"),
        ("listings.html", "Homes for sale", "listings"),
    ]
    # selling.html and #guide are owned by the selling-page PR. Link them anyway.
    selling = [
        ("selling.html", "Selling overview", "selling"),
        ("selling.html#guide", "Home maintenance guide", "selling-guide"),
    ]
    renting = [
        ("rentals.html", "Homes for rent", "rentals"),
        ("rent-report.html", "Rent report", "rent-report"),
        ("tenants.html", "Tenant leasing services", "tenants"),
        ("relocating-to-greater-vancouver.html", "Relocation services", "relocating"),
        ("videos.html", "Videos", "videos"),
    ]
    return "".join([
        _nav_a(root, "index.html", "Home", "home", current),
        _nav_a(root, "about.html", "About", "about", current),
        _nav_drop("nav-buying", "Buying", buying, root, current),
        _nav_drop("nav-selling", "Selling", selling, root, current),
        _nav_drop("nav-renting", "Renting", renting, root, current),
        _nav_a(root, "blog/", "Blog", "blog", current),
    ])


def nav_current_key(active):
    mapped = {
        "home": "home",
        "about": "about",
        "buyers": "buyers",
        "rates": "rates",
        "listings": "listings",
        "rentals": "rentals",
        "rent-report": "rent-report",
        "tenants": "tenants",
        "guide": "relocating",
        "blog": "blog",
        "videos": "videos",
        "ftb": "ftb",
        "selling": "selling",
        "selling-guide": "selling-guide",
        "relocating": "relocating",
    }
    return mapped.get(active, "")


def tenant_cta_href(root=""):
    return root + CTA_PAGE

def tenant_cta_attrs(referrer=""):
    """GoatCounter event attributes. The event path must not start with a slash."""
    attrs = (
        'data-goatcounter-click="' + CTA_EVENT + '" '
        'data-goatcounter-title="' + _h.escape(CTA_TEXT, quote=True) + '"'
    )
    if referrer:
        attrs += ' data-goatcounter-referrer="' + _h.escape(referrer, quote=True) + '"'
    return attrs

def tenant_cta_bar(root="", referrer=""):
    """One-line offer on every page, placed after the intro so it is not the opening paragraph."""
    return f'''<aside class="tenant-cta-bar" aria-label="Tenant relocation service">
  <div class="container tenant-cta-inner">
    <p><strong>Want me to find yours?</strong> Tenant Relocation Service $1,500 + GST</p>
    <a class="btn btn-light" href="{tenant_cta_href(root)}" {tenant_cta_attrs(referrer)}>Start a rental search {ICONS["arrow"]}</a>
  </div>
</aside>
'''

def _intro_section_end(html):
    """End offset of the section that holds the first h1, else the first paragraph after that h1."""
    h1 = _re.search(r"<h1\b", html)
    if not h1:
        return None
    before = html[:h1.start()]
    opens = len(_re.findall(r"<section\b", before))
    closes = len(_re.findall(r"</section>", before))
    if opens > closes:
        depth = opens - closes
        for match in _re.finditer(r"</?section\b[^>]*>", html[h1.end():]):
            if match.group(0).startswith("</"):
                depth -= 1
                if depth == 0:
                    return h1.end() + match.end()
            else:
                depth += 1
        return None
    paragraph = _re.search(r"</p>", html[h1.end():])
    if paragraph:
        return h1.end() + paragraph.end()
    return None

def relocate_tenant_promo(html):
    """Move the tenant promo aside to after the intro.

    The bar is emitted under the header. Left there, its paragraph is the first
    body copy a crawler reads, and the $1,500 fee gets quoted as if it were rent.
    """
    match = _re.search(
        r"</header>\s*(<aside class=\"tenant-cta-bar\"[\s\S]*?</aside>)\s*(?=<main\b)",
        html,
    )
    if not match:
        return html
    aside = match.group(1).strip()
    html = html[:match.start(1)] + html[match.end(1):]
    html = _re.sub(r"(</header>)\s*(<main\b)", r"\1\n\2", html, count=1)
    end = _intro_section_end(html)
    if end is None:
        main = _re.search(r"<main\b", html)
        if not main:
            return html
        return html[:main.start()] + aside + "\n" + html[main.start():]
    rest = html[end:].lstrip("\n")
    return html[:end] + "\n" + aside + "\n\n" + rest

class _HtmlPage(str):
    """String that moves the tenant promo once the closing html tag is added."""

    def __add__(self, other):
        combined = str.__add__(self, other)
        if "</html>" in combined:
            return relocate_tenant_promo(combined)
        return _HtmlPage(combined)

def head(title, desc, active, og_image="assets/img/og-default.png", page_url="", body_class="", extra_head="", root="", og_type="website", show_tenant_bar=True, agent_same_as=None, agent_knows=None, agent_description=None):
    """root: relative prefix back to the site root ("" for top-level pages, "../" for pages in blog/)."""
    links = nav_links_html(root, nav_current_key(active))
    # Five top-level items plus the Contact button. No nav-long squeeze.
    header_cls = "site-header"
    bar_url = page_url or ("index.html" if active == "home" else "")
    tenant_bar = tenant_cta_bar(root, bar_url) if (show_tenant_bar and page_keeps_tenant_bar(bar_url)) else ""
    return _HtmlPage(f'''<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="google-site-verification" content="nEyIbyduNXFpblfvqE7C0GnUMa9Z_zaJYWtKXlZIfOc" />
<link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:url" content="{SITE}{page_url}">
<link rel="canonical" href="{SITE}{page_url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&family=Montserrat:wght@600;700&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/styles.css">
{agent_jsonld(agent_same_as, agent_knows, agent_description)}
{extra_head}
{GTAG}
{GOATCOUNTER}
</head>
<body class="{body_class}">
<a class="skip-link" href="#main">Skip to main content</a>
<header class="{header_cls}">
  <div class="brokerage-bar">
    <div class="container bb-inner">
      <p class="bb-lockup"><img src="{root}assets/img/axford-logo.png" alt="" width="600" height="106"><span class="bb-text"><span class="bb-label">Brokerage</span> Axford Real Estate<span class="bb-addr"> · Port Moody, BC</span></span></p>
      <p class="bb-contact"><a href="{TEL}">Call or text {PHONE}</a><a class="bb-email" href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
  </div>
  <div class="container header-inner">
    <a class="brand" href="{root}index.html" aria-label="Devin Desaulniers, Real Estate Associate, Axford Real Estate — home">
      <img src="{root}assets/img/devin-mark.png" alt="" width="232" height="342">
      <span class="brand-text">
        <span class="brand-name"><span class="b">DEVIN</span> <span class="g">DESAULNIERS</span></span>
        <span class="brand-sub">Real Estate Associate</span>
      </span>
    </a>
    <nav class="nav" id="site-nav" aria-label="Main">
      <div class="nav-links">{links}</div>
      <a class="nav-phone" href="{TEL}">{ICONS["phone"]}<span>Call or text {PHONE}</span></a>
      <a class="btn btn-primary nav-cta" href="{root}contact.html"{' aria-current="page"' if page_url == "contact.html" else ""}>Contact</a>
    </nav>
    <a class="header-call" href="{TEL}" aria-label="Call or text Devin at {PHONE}">{ICONS["phone"]}</a>
    <button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="site-nav"><span class="nt-bars" aria-hidden="true"><span></span><span></span><span></span></span></button>
  </div>
</header>
{tenant_bar}
<main id="main" tabindex="-1">
''')

def listings_footer_links(root):
    if not LISTINGS_LIVE:
        return ""
    return (
        '\n          <li><a href="' + root + 'listings.html">Homes for sale</a></li>'
        '\n          <li><a href="' + root + 'rentals.html">Homes for rent</a></li>'
        '\n          <li><a href="' + root + 'rent-report.html">Weekly rent report</a></li>'
    )


def foot(root=""):
    return f'''</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="footer-brand" href="{root}index.html" aria-label="Devin Desaulniers — home">
          <img src="{root}assets/img/devin-mark.png" alt="" width="232" height="342" loading="lazy">
          <span><span class="fb-name">Devin Desaulniers</span><span class="fb-sub">Real Estate Associate</span></span>
        </a>
        <div class="footer-brokerage"><img src="{root}assets/img/axford-logo.png" alt="Axford Real Estate" width="600" height="106" loading="lazy"></div>
        <p class="footer-addr"><strong>Devin Desaulniers</strong>, Real Estate Associate<br>
        Brokerage: <strong>Axford Real Estate</strong><br>
        {BROKERAGE_ADDR}<br>
        Brokerage office: <a href="{BROKERAGE_TEL}">{BROKERAGE_PHONE}</a></p>
        <div class="footer-badge">{google_badge(compact=True, root=root)}</div>
      </div>
      <div>
        <h2 class="footer-h">Explore</h2>
        <ul>
          <li><a href="{root}index.html">Home</a></li>
          <li><a href="{root}about.html">About</a></li>
          <li><a href="{root}buyers.html">Buyers &amp; neighbourhoods</a></li>
          <li><a href="{root}selling.html">Selling</a></li>
          <li><a href="{root}market-report/">Tri-Cities, BC market report</a></li>{listings_footer_links(root)}
          <li><a href="{root}home-evaluation.html">Free home evaluation</a></li>
          <li><a href="{root}home-value-tri-cities.html">What sold near you, Tri-Cities, BC</a></li>
          <li><a href="{root}buyer-opinion.html">Get an expert opinion</a></li>
          <li><a href="{root}tenants.html">Relocation rental service</a></li>
          <li><a href="{root}relocating-to-greater-vancouver.html">Relocating to Greater Vancouver guide</a></li>
          <li><a href="{root}rental-before-you-arrive.html">Line up a rental before you arrive</a></li>
          <li><a href="{root}relocation-rental-agent-vs-diy-vancouver.html">Relocation rental agent vs doing it yourself</a></li>
          <li><a href="{root}burquitlam-neighbourhood-guide.html">Burquitlam neighbourhood guide</a></li>
          <li><a href="{root}coquitlam-condo-buyer.html">Coquitlam condo buyers</a></li>
          <li><a href="{root}port-moody.html">Port Moody guide</a></li>
          <li><a href="{root}port-coquitlam.html">Port Coquitlam guide</a></li>
          <li><a href="{root}first-time-buyers-tri-cities-bc.html">First-time home buyers, Tri-Cities, BC</a></li>
          <li><a href="{root}first-time-home-buyers.html">First-time buyer guide: GST and property transfer tax</a></li>
          <li><a href="{root}bc-property-transfer-tax.html">BC property transfer tax and the first-time buyer exemption</a></li>
          <li><a href="{root}true-cost-of-owning-a-home-bc.html">The true cost of owning a home in BC</a></li>
          <li><a href="{root}mortgage-rates.html">Mortgage rates</a></li>
          <li><a href="{root}newcomer-rental-faqs.html">Newcomer rental FAQs</a></li>
          <li><a href="{root}videos.html">Property video tours</a></li>
          <li><a href="{root}blog/">Blog: Greater Vancouver real estate news</a></li>
          <li><a href="{root}tenants.html#resources">Free renter resources (PDF)</a></li>
          <li><a href="{CALC}" target="_blank" rel="noopener">Mortgage affordability calculator</a></li>
          <li><a href="{root}privacy.html">Privacy</a></li>
        </ul>
      </div>
      <div>
        <h2 class="footer-h">Contact</h2>
        <ul>
          <li><a href="{root}contact.html">Contact form</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>Direct (call or text): <a href="{TEL}">{PHONE}</a></li>
          <li>Greater Vancouver · Tri-Cities, BC</li>
          <li class="social-links">{" ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n,u in SOCIAL)}</li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <p class="fine-print">Devin Desaulniers is a Real Estate Associate with Axford Real Estate, 2326 Clarke St, Port Moody, BC. Information on this site is general. It is not legal, tax, or financial advice, and it is not a mortgage approval. It is not intended to solicit buyers or sellers who are currently under contract with a brokerage.</p>
      <p>Mortgage calculator results are estimates only and are not a mortgage approval or financial advice.</p>
      <p class="fine-print"><a href="{root}privacy.html">Privacy</a>: how this site's contact forms, chat widget, and page-visit counter handle what you send.</p>
      <p>© <span data-year>2026</span> Devin Desaulniers · Axford Real Estate.</p>
    </div>
  </div>
</footer>
<script src="{root}assets/js/config.js"></script>
<script src="{root}assets/js/site.js"></script>
<script src="{root}assets/js/chat.js"></script>
</body>
</html>
'''

def calc_cta(heading="How much home can you afford?", body="Try my free mortgage affordability calculator — get a quick estimate in a minute, or use the detailed version for a fuller picture."):
    return f'''<div class="calc-cta">
  <div class="calc-icon">{ICONS["calc"]}</div>
  <div class="calc-copy">
    <span class="eyebrow">Free tool</span>
    <h2>{heading}</h2>
    <p>{body}</p>
  </div>
  <div class="btn-row">
    <a class="btn btn-light" href="{CALC}" target="_blank" rel="noopener">Open the calculator {ICONS["ext"]}</a>
    <a class="btn btn-ghost-light" href="{CALC_FULL}" target="_blank" rel="noopener">Detailed version {ICONS["ext"]}</a>
  </div>
</div>'''

def consent(form_id):
    return f'''<div class="field full">
  <label class="consent"><input type="checkbox" name="consent" value="yes" required> <span>I agree to be contacted by Devin Desaulniers (Axford Real Estate) by email or phone about my request. I can opt out at any time. <span class="req">*</span></span></label>
</div>'''

def status_box():
    return '''<div class="full">
  <button type="submit" class="btn btn-primary">Send</button>
  <div class="form-status" role="status" aria-live="polite"></div>
</div>'''

# Qualifying lead form. One copy on the home page and one on contact.html.
# Same consent checkbox as the other forms. Not test-submitted.
_LEAD_INTENTS = ["Buying", "Selling", "Renting"]
_LEAD_AREAS = [
    "Coquitlam", "Port Coquitlam", "Port Moody", "Other Tri-Cities, BC",
    "Vancouver", "Burnaby", "Langley", "Other",
]
_LEAD_TIMELINES = ["0-3 months", "3-6 months", "6-12 months", "Just looking"]
_LEAD_PURCHASE = [
    "Under $500,000", "$500,000 to $750,000", "$750,000 to $1,000,000",
    "$1,000,000 to $1,500,000", "$1,500,000 to $2,000,000",
    "$2,000,000 to $3,000,000", "$3,000,000 or more", "Not sure yet",
]
_LEAD_RENT = [
    "Under $2,000 a month", "$2,000 to $2,500 a month", "$2,500 to $3,000 a month",
    "$3,000 to $4,000 a month", "$4,000 to $5,000 a month", "$5,000 or more a month",
    "Not sure yet",
]
_LEAD_ORIGINS = [
    "Already in Greater Vancouver", "Elsewhere in BC", "Alberta",
    "Ontario", "Other Canada", "Outside Canada",
]

def _lead_choices(uid, name, options):
    rows = []
    for i, opt in enumerate(options):
        fid = f"{uid}-{name}-{i}"
        safe = _h.escape(opt, quote=True)
        rows.append(
            f'<label class="lead-choice" for="{fid}">'
            f'<input id="{fid}" type="radio" name="{name}" value="{safe}" required>'
            f'<span>{safe}</span></label>'
        )
    return "".join(rows)

def _lead_copy_ok(fragment, label):
    import re
    bare = re.search(r"Tri-Cities(?!\s*,\s*BC)", fragment)
    if bare:
        raise SystemExit(f"{label}: bare Tri-Cities")
    hit = re.search(r"\b(?:best|top)\b", fragment, re.I)
    if hit:
        raise SystemExit(f"{label}: do not use {hit.group(0)!r}")

def lead_form(uid, heading="h2"):
    """Multi-step qualifier. uid keeps field ids unique. The form id is qualify (one per page)."""
    if heading not in ("h2", "h3"):
        heading = "h2"
    h = heading
    intents = _lead_choices(uid, "intent", _LEAD_INTENTS)
    areas = _lead_choices(uid, "area", _LEAD_AREAS)
    timelines = _lead_choices(uid, "timeline", _LEAD_TIMELINES)
    purchase = _lead_choices(uid, "budget_purchase", _LEAD_PURCHASE)
    rent = _lead_choices(uid, "budget_rent", _LEAD_RENT)
    origins = _lead_choices(uid, "moving_from", _LEAD_ORIGINS)
    html = f'''<form class="lead-form" id="qualify" data-lead-form data-form-key="qualifiedLead" action="#" method="post" novalidate aria-labelledby="{uid}-title">
  <input type="hidden" name="_subject" value="New qualified lead">
  <input type="hidden" name="_template" value="table">
  <input type="hidden" name="form" value="Qualified lead">
  <input type="hidden" name="budget" value="">
  <input type="hidden" name="budget_question" value="">
  <input type="hidden" name="page" value="">
  <div class="hp" aria-hidden="true"><label>Leave this field empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
  <div class="lead-form-head">
    <{h} id="{uid}-title">A few questions</{h}>
    <p>Six short questions about buying, selling, or renting in Greater Vancouver, including the Tri-Cities, BC. I'll follow up by email or phone.</p>
    <p class="lead-brokerage">Devin Desaulniers, Real Estate Associate · Axford Real Estate</p>
  </div>
  <div data-lead-body>
    <div class="lead-progress">
      <div class="lead-progress-track" data-lead-progress role="progressbar" aria-valuemin="1" aria-valuemax="6" aria-valuenow="1" aria-valuetext="Step 1 of 6"><span class="lead-progress-fill" data-lead-fill></span></div>
      <p class="lead-step-label">Step <span data-lead-step-num>1</span> of 6</p>
    </div>
    <fieldset class="lead-step" data-lead-step="1">
      <legend tabindex="-1" id="{uid}-q1">Are you buying, selling, or renting?</legend>
      <div class="lead-choices">{intents}</div>
    </fieldset>
    <fieldset class="lead-step" data-lead-step="2" hidden>
      <legend tabindex="-1" id="{uid}-q2">Which area?</legend>
      <div class="lead-choices">{areas}</div>
    </fieldset>
    <fieldset class="lead-step" data-lead-step="3" hidden>
      <legend tabindex="-1" id="{uid}-q3">What's your timeline?</legend>
      <div class="lead-choices">{timelines}</div>
    </fieldset>
    <fieldset class="lead-step" data-lead-step="4" hidden>
      <legend tabindex="-1" id="{uid}-q4" data-lead-budget-legend>What's your budget?</legend>
      <div class="lead-budget" data-budget-for="purchase"><div class="lead-choices">{purchase}</div></div>
      <div class="lead-budget" data-budget-for="rent" hidden><div class="lead-choices">{rent}</div></div>
    </fieldset>
    <fieldset class="lead-step" data-lead-step="5" hidden aria-describedby="{uid}-q5-hint">
      <legend tabindex="-1" id="{uid}-q5">Where are you moving from?</legend>
      <p class="lead-hint" id="{uid}-q5-hint">If you already live here, choose Already in Greater Vancouver.</p>
      <div class="lead-choices">{origins}</div>
    </fieldset>
    <fieldset class="lead-step" data-lead-step="6" hidden aria-describedby="{uid}-q6-hint">
      <legend tabindex="-1" id="{uid}-q6">How should I reach you?</legend>
      <p class="lead-hint" id="{uid}-q6-hint">Name and email are required. Phone and message are optional.</p>
      <div class="form-grid">
        <div class="field"><label for="{uid}-name">Full name <span class="req">*</span></label><input id="{uid}-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="{uid}-email">Email <span class="req">*</span></label><input id="{uid}-email" name="email" type="email" inputmode="email" autocomplete="email" required></div>
        <div class="field"><label for="{uid}-phone">Phone <span class="hint">(optional)</span></label><input id="{uid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></div>
        <div class="field"><label for="{uid}-message">Message <span class="hint">(optional)</span></label><textarea id="{uid}-message" name="message" autocomplete="off"></textarea></div>
        {consent(uid)}
      </div>
    </fieldset>
    <div class="lead-nav">
      <button type="button" class="btn btn-outline" data-lead-back hidden>Back</button>
      <button type="button" class="btn btn-primary" data-lead-next>Continue</button>
      <button type="submit" class="btn btn-primary" data-lead-submit hidden disabled>Send</button>
    </div>
    <div class="form-status" role="status" aria-live="polite"></div>
  </div>
  <div class="lead-thanks" data-lead-thanks hidden tabindex="-1">
    <{h}>Thanks — I'll be in touch.</{h}>
    <p>Your note is on its way. If it's urgent, call or text <a href="{TEL}">{PHONE}</a>.</p>
  </div>
  <noscript><p class="lead-noscript">This form needs JavaScript. Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="{TEL}">{PHONE}</a>.</p></noscript>
</form>'''
    _lead_copy_ok(html, "lead form")
    return html

def picture(base, sizes, w, h, alt, cls="", eager=False, sizes_attr="(max-width: 899px) 90vw, 380px"):
    """base like 'assets/img/devin-headshot'; sizes like (480,800)"""
    webp = ", ".join(f"{base}-{s}.webp {s}w" for s in sizes)
    jpg = ", ".join(f"{base}-{s}.jpg {s}w" for s in sizes)
    load = 'fetchpriority="high"' if eager is True else ('' if eager == "auto" else 'loading="lazy"')
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{webp}" sizes="{sizes_attr}">'
            f'<img src="{base}-{sizes[-1]}.jpg" srcset="{jpg}" sizes="{sizes_attr}" width="{w}" height="{h}" alt="{alt}" {load} decoding="async"></picture>')

def rental_shortlist_section(uid="shortlist", book_href="tenants.html#intake", page="", photo_base="", photo_alt=""):
    """Reusable free rental shortlist. One copy per page. Posts through FormSubmit. Not test-submitted.
    photo_base is an assets/img stem such as 'assets/img/devin-couch'; photo_alt is the image alt text.
    """
    if not photo_base or not photo_alt:
        raise SystemExit("rental shortlist: photo_base and photo_alt are required")
    photo = picture(
        photo_base,
        (480, 800),
        800,
        1000,
        photo_alt,
        cls="shortlist-photo",
        sizes_attr="(max-width: 899px) 88vw, 340px",
    )
    beds = (
        '<option value="" selected disabled>Select…</option>'
        "<option>Studio</option>"
        "<option>1 bedroom</option>"
        "<option>2 bedrooms</option>"
        "<option>3 bedrooms</option>"
        "<option>4+ bedrooms</option>"
    )
    page_field = (
        f'<input type="hidden" name="page" value="{_h.escape(page, quote=True)}">'
        if page else ""
    )
    book = _h.escape(book_href, quote=True)
    html = f'''<section class="section section--tint shortlist-section" id="shortlist" data-sticky-hide>
  <div class="container shortlist-grid">
    <div class="shortlist-intro">
      {photo}
      <p class="shortlist-brokerage">Devin Desaulniers, Real Estate Associate · {BROKERAGE}</p>
    </div>
    <div class="shortlist-main">
      <span class="eyebrow">Free rental shortlist</span>
      <h2>Moving here? Get a free rental shortlist</h2>
      <p class="lead">Tell me your budget, move date and areas. I'll send real rentals that match, free. I work for you, not the landlord.</p>
      <p class="shortlist-aim">I aim to send options within 24 hours.</p>
      <form class="form-card shortlist-form" data-form-key="rentalShortlist" data-goat-event="form-rental-shortlist" action="#" method="POST">
        <input type="hidden" name="_subject" value="Free rental shortlist">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="form" value="Free rental shortlist">
        {page_field}
        <div class="hp" aria-hidden="true"><label>Leave this field empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>
        <div class="form-grid cols-2">
          <div class="field"><label for="{uid}-name">Your name <span class="req">*</span></label><input id="{uid}-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="{uid}-email">Your email <span class="req">*</span></label><input id="{uid}-email" name="email" type="email" inputmode="email" autocomplete="email" required></div>
          <div class="field"><label for="{uid}-phone">Your phone (optional)</label><input id="{uid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></div>
          <div class="field"><label for="{uid}-budget">Budget <span class="req">*</span></label><input id="{uid}-budget" name="budget" required placeholder="e.g. $2,500 a month"></div>
          <div class="field"><label for="{uid}-date">Move date <span class="req">*</span></label><input id="{uid}-date" name="move_date" type="date" required></div>
          <div class="field"><label for="{uid}-beds">Bedrooms <span class="req">*</span></label><select id="{uid}-beds" name="bedrooms" required>{beds}</select></div>
          <div class="field full"><label for="{uid}-areas">Areas or neighbourhoods <span class="req">*</span></label><input id="{uid}-areas" name="areas" required placeholder="e.g. Coquitlam, Port Moody"></div>
          <fieldset class="field full">
            <legend>Pets (yes/no) <span class="req">*</span></legend>
            <div class="yn-choices">
              <label class="lead-choice" for="{uid}-pets-yes"><input id="{uid}-pets-yes" type="radio" name="pets" value="Yes" required><span>Yes</span></label>
              <label class="lead-choice" for="{uid}-pets-no"><input id="{uid}-pets-no" type="radio" name="pets" value="No" required><span>No</span></label>
            </div>
          </fieldset>
          <div class="field full"><label for="{uid}-notes">Anything else</label><textarea id="{uid}-notes" name="notes"></textarea></div>
          {consent(uid)}
          <div class="full shortlist-actions">
            <button type="submit" class="btn btn-primary">Get my free shortlist</button>
            <a class="shortlist-book" href="{book}">Book a free 15-minute call</a>
            <div class="form-status" role="status" aria-live="polite"></div>
          </div>
        </div>
        <noscript><p class="lead-noscript">This form needs JavaScript. Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="{TEL}">{PHONE}</a>.</p></noscript>
      </form>
    </div>
  </div>
</section>'''
    _lead_copy_ok(html, "rental shortlist")
    if _re.search(r"\b(?:expert|locator)\b", html, _re.I):
        raise SystemExit("rental shortlist: forbidden claim or comparison")
    return html
