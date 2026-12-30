"""Meet Devin: the about page on devindesaulniers.ca.

The homepage keeps its shorter About section. This page is the longer
profile. The video and the off-the-clock photos stay empty until Devin
pastes a YouTube id and sends photos.
"""
import json
import re

from partials import (
    BROKERAGE_ADDR,
    EMAIL,
    ICONS,
    PHONE,
    SITE,
    SOCIAL,
    TEL,
    foot,
    head,
    lead_form,
    picture,
    social_row,
)

PAGE = "about.html"

# Paste a YouTube id into data-youtube-id. site.js then builds a lazy
# youtube-nocookie iframe. An empty id leaves the slot hidden.
VIDEO_COMMENT = "<!-- VIDEO: paste YouTube ID -->"

_ADDR = {
    "@type": "PostalAddress",
    "streetAddress": "2326 Clarke St",
    "addressLocality": "Port Moody",
    "addressRegion": "BC",
    "postalCode": "V3H 1Y8",
    "addressCountry": "CA",
}

ABOUT_TITLE = "Meet Devin | Devin Desaulniers, REALTOR® with Axford Real Estate"
ABOUT_DESC = (
    "I'm Devin Desaulniers, a REALTOR® with Axford Real Estate in Port Moody. "
    "Licensed since 2020. I help buyers, sellers and people moving to the Tri-Cities, BC."
)


def _person_jsonld():
    same = [url for _, url in SOCIAL]
    data = {
        "@context": "https://schema.org",
        "@type": "ProfilePage",
        "@id": SITE + "about.html#profile",
        "url": SITE + "about.html",
        "name": "Meet Devin",
        "mainEntity": {
            "@type": "Person",
            "@id": SITE + "about.html#devin",
            "name": "Devin Desaulniers",
            "jobTitle": "REALTOR®",
            "description": ABOUT_DESC,
            "url": SITE + "about.html",
            "image": SITE + "assets/img/about/headshot-bw-1179.jpg",
            "telephone": PHONE,
            "email": EMAIL,
            "worksFor": {
                "@type": "Organization",
                "name": "Axford Real Estate",
                "address": _ADDR,
            },
            "workLocation": {
                "@type": "Place",
                "name": "Axford Real Estate",
                "address": _ADDR,
            },
            "homeLocation": {
                "@type": "Place",
                "name": "Coquitlam, BC",
            },
            "address": _ADDR,
            "sameAs": same,
        },
    }
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(data, indent=2, ensure_ascii=False)
        + "\n</script>"
    )


def _page_nav(items):
    links = "".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in items)
    return (
        '<nav class="page-nav" aria-label="On this page"><div class="container">'
        f'<span class="pn-label">On this page</span>{links}</div></nav>'
    )


def _help_card(href, icon, kicker, title, detail):
    return (
        f'<a class="meet-card" href="{href}">'
        f'<span class="meet-card-icon">{ICONS[icon]}</span>'
        f'<span class="meet-card-k">{kicker}</span>'
        f'<span class="meet-card-t">{title}</span>'
        f'<span class="meet-card-d">{detail}</span>'
        f"</a>"
    )


# name -> (srcset widths, displayed width, displayed height)
# Width and height match the largest file picture() uses as src.
_SHOTS = {
    "headshot-bw": ((480, 800, 1179), 1179, 1558),
    "headshot-kitchen": ((480, 800, 1179), 1179, 1550),
    "headshot-axford": ((480, 800, 1280), 1280, 1280),
    "games-night-1": ((480, 800, 1280), 1280, 1706),
    "games-night-2": ((480, 800, 1280), 1280, 960),
    "cat-desk": ((480, 800, 1280), 1280, 1706),
    "cat-balcony": ((480, 800, 1280), 1280, 1706),
    "wedding": ((480, 800, 1280), 1280, 854),
    "hike-boardwalk": ((480, 800, 1280), 1280, 1706),
    "hike-turquoise-lake": ((480, 800, 1280), 1280, 1706),
    "hike-boat": ((480, 800, 1280), 1280, 1706),
    "hike-coast-boulder": ((480, 800, 1280), 1280, 960),
    "pickleball": ((480, 800, 1280), 1280, 1706),
    "canoe": ((480, 800, 1280), 1280, 1706),
    "fifa-fan-fest": ((480, 800, 1280), 1280, 1706),
    "okanagan-sunset": ((480, 800, 1280), 1280, 816),
    "okanagan-hike-view": ((480, 800, 1280), 1280, 960),
    "okanagan-lake-view": ((480, 800, 1280), 1280, 960),
    "coffee-nemesis": ((480, 800, 1179), 1179, 880),
    "office-port-moody": ((480, 800, 1280), 1280, 720),
}


def _shot(name, alt, sizes_attr, eager=False):
    widths, w, h = _SHOTS[name]
    return picture(
        f"assets/img/about/{name}",
        widths,
        w,
        h,
        alt,
        "",
        eager=eager,
        sizes_attr=sizes_attr,
    )


def _cluster(modifier, caption, photos):
    shots = "".join(
        _shot(name, alt, sizes)
        for name, alt, sizes in photos
    )
    return (
        f'<figure class="meet-cluster">'
        f'<div class="meet-mosaic meet-mosaic--{modifier}">{shots}</div>'
        f"<figcaption>{caption}</figcaption>"
        f"</figure>"
    )


def _visible_text(html):
    main = re.search(r"<main\b[\s\S]*?</main>", html)
    chunk = main.group(0) if main else html
    chunk = re.sub(r"<script\b[\s\S]*?</script>", " ", chunk)
    chunk = re.sub(r"<!--[\s\S]*?-->", " ", chunk)
    return re.sub(r"<[^>]+>", " ", chunk)


def _check(html):
    plain = _visible_text(html)
    if re.search(r"William\s+Chen", html, re.I):
        raise SystemExit("about: William Chen review")
    if "tenant-cta-bar" in html or "$1,500 + GST" in html or "Tenant Relocation" in html:
        raise SystemExit("about: tenant fee or banner")
    if re.search(r"\b(?:best|expert)\b", plain, re.I):
        raise SystemExit("about: do not call Devin best or expert")
    if "top-rated" not in plain:
        raise SystemExit("about: brokerage line missing")
    leftover = re.sub(r"top-rated", "", plain, flags=re.I)
    if re.search(r"\btop\b", leftover, re.I):
        raise SystemExit("about: top used outside the brokerage line")
    if "Axford Real Estate" not in plain:
        raise SystemExit("about: Axford Real Estate must be visible")
    if VIDEO_COMMENT not in html:
        raise SystemExit("about: video comment missing")
    if "coming soon" in plain.lower():
        raise SystemExit("about: coming-soon tile still on the page")
    if "hike-lake-rock" in html:
        raise SystemExit("about: shirtless lake photo must not be on the page")
    if "Nemesis Coffee" not in plain or "Black Sugar Coffee House" not in plain:
        raise SystemExit("about: coffee caption missing")
    if "youtube.com/embed" in html or "youtube-nocookie.com/embed/" in html.split(VIDEO_COMMENT, 1)[-1][:800]:
        # The player is created in site.js only after an id is set.
        if 'data-youtube-id=""' in html and re.search(r"<iframe\b", html):
            raise SystemExit("about: iframe rendered before a YouTube id is set")
    if re.search(r"Tri-Cities(?!\s*,\s*BC)", plain):
        raise SystemExit("about: bare Tri-Cities")


def render():
    photo = _shot(
        "headshot-bw",
        "Devin Desaulniers, REALTOR® with Axford Real Estate, in a black-and-white studio portrait",
        "(max-width: 959px) 100vw, 46vw",
        eager=True,
    )
    kitchen = _shot(
        "headshot-kitchen",
        "Devin Desaulniers smiling in a kitchen, wearing a black button-up shirt",
        "(max-width: 959px) 80vw, 440px",
    )
    axford = _shot(
        "headshot-axford",
        "Devin Desaulniers in a brown blazer, with the Axford Real Estate logo behind him",
        "(max-width: 899px) 70vw, 320px",
    )
    pair = "(max-width: 699px) 46vw, 360px"
    hike = "(max-width: 799px) 46vw, 280px"
    wide = "(max-width: 799px) 92vw, 400px"
    trio = "(max-width: 699px) 92vw, 360px"
    big = "(max-width: 799px) 92vw, 640px"
    fun = "".join([
        _cluster("pair", "This is my cat, Roy.", [
            ("cat-desk", "Devin's tabby cat Roy standing on a kitchen counter beside an open laptop", pair),
            ("cat-balcony", "Devin's tabby cat Roy lying in the sun on a balcony", pair),
        ]),
        _cluster("solo", "My wife and me on our wedding day.", [
            ("wedding", "Devin Desaulniers and his wife on their wedding day, standing forehead to forehead outdoors", wide),
        ]),
        _cluster("hike", "Big hiker. I've done a lot of hikes around BC.", [
            ("hike-boardwalk", "Two people walking a wooden boardwalk through a mountain meadow on a hike in BC", hike),
            ("hike-turquoise-lake", "A rocky path beside a turquoise lake on a hike in BC", hike),
            ("hike-coast-boulder", "Devin Desaulniers sitting on a boulder among wind-shaped trees on a coastal hike in BC", hike),
            ("hike-boat", "Devin Desaulniers in a cap with a group of hikers on a boat, backpacks beside them", big),
        ]),
    ])
    office = _cluster("solo", "My office: Axford Real Estate at 2326 Clarke St in Port Moody, British Columbia.", [
        ("office-port-moody", "The Axford Real Estate office, a renovated character house with a front porch and an Axford sign at 2326 Clarke St, Port Moody, BC", wide),
    ])
    games = _cluster("solo", "I'm an avid board game person. Games night is a must.", [
        ("games-night-2", "A fantasy board game with cards, dice and miniatures", wide),
    ])
    activities = "".join([
        f'<figure class="meet-one">{_shot("pickleball", "Two people playing pickleball on an outdoor court", trio)}<figcaption>Pickleball with friends.</figcaption></figure>',
        f'<figure class="meet-one">{_shot("canoe", "Paddling a canoe on a calm channel, with reeds and mountains ahead", trio)}<figcaption>Out paddling.</figcaption></figure>',
        f'<figure class="meet-one">{_shot("fifa-fan-fest", "Devin Desaulniers and friends at the FIFA Fan Festival in Vancouver", trio)}<figcaption>FIFA Fan Festival in Vancouver.</figcaption></figure>',
    ])
    okanagan = _cluster("wide", "The Okanagan is our home away from home.", [
        ("okanagan-sunset", "Sunset over a lake in the Okanagan, with rooftops in the foreground", wide),
        ("okanagan-hike-view", "A view from a hike over forest and a lake in the Okanagan", wide),
        ("okanagan-lake-view", "A wide view of a lake and mountains in the Okanagan", wide),
    ])
    coffee = _cluster("solo", "Big coffee advocate. My current favourite spots are Nemesis Coffee in Coquitlam and Black Sugar Coffee House in Port Moody.", [
        ("coffee-nemesis", "A bright coffee shop with tall windows, a long communal table, and a service counter", wide),
    ])
    cards = "".join([
        _help_card(
            "buyers.html",
            "home",
            "Buying",
            "Buy a home",
            "Showings, offers and neighbourhoods in the Tri-Cities, BC and Greater Vancouver.",
        ),
        _help_card(
            "selling.html",
            "handshake",
            "Selling",
            "Sell a home",
            "A look at recent sales near you, then help listing and selling your home.",
        ),
        _help_card(
            "relocating-to-greater-vancouver.html",
            "pin",
            "Relocating",
            "Move here",
            "Moving to the Tri-Cities, BC or Greater Vancouver. I'll help you sort the area before you arrive.",
        ),
        _help_card(
            "tenants.html",
            "key",
            "Renting",
            "Find a rental",
            "A rental search on your side, with showings in person or on a video call.",
        ),
    ])
    page = head(
        ABOUT_TITLE,
        ABOUT_DESC,
        "about",
        og_image="assets/img/about/headshot-bw-1179.jpg",
        page_url=PAGE,
        og_type="profile",
        extra_head=_person_jsonld(),
        agent_description=ABOUT_DESC,
        agent_knows=[
            "Buying homes in Greater Vancouver",
            "Selling homes in Greater Vancouver",
            "Relocation to Greater Vancouver",
            "Tri-Cities, BC real estate",
        ],
    )
    page += f'''
<section class="hero meet-hero">
  <div class="container hero-inner">
    <div class="hero-copy">
      <span class="eyebrow">Meet Devin</span>
      <h1>Devin Desaulniers</h1>
      <p class="lead">REALTOR® with Axford Real Estate</p>
      <p class="meet-hello">Lifelong Coquitlam local, licensed since 2020.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="#contact">Get in touch {ICONS["arrow"]}</a>
        <a class="btn btn-outline" href="{TEL}">Call or text {PHONE}</a>
      </div>
    </div>
  </div>
  <figure class="hero-photo">
    {photo}
    <figcaption><strong>Devin Desaulniers</strong><span>REALTOR® · Axford Real Estate</span></figcaption>
  </figure>
</section>

{_page_nav([("experience", "My experience"), ("help", "How I can help"), ("off-the-clock", "Off the clock"), ("contact", "Get in touch")])}

<section class="section meet-video-slot" id="video" aria-label="Video">
  <div class="container">
    {VIDEO_COMMENT}
    <div class="sec-head"><div><span class="eyebrow">Watch</span><h2>Thinking about moving to Greater Vancouver?</h2></div></div>
    <p>I've lived in Greater Vancouver my whole life, and I help people relocate to Coquitlam, Port Coquitlam, Port Moody, Burnaby and across Greater Vancouver, whether they're renting or buying. Coffee's on me.</p>
    <figure class="meet-video" data-youtube-id="a5o9mWHKNEM" data-youtube-title="Thinking about moving to Greater Vancouver? Watch this (2027)" hidden></figure>
    <noscript><p><a href="https://www.youtube.com/watch?v=a5o9mWHKNEM">Watch on YouTube</a></p></noscript>
    <script type="application/ld+json">{{"@context":"https://schema.org","@type":"VideoObject","name":"Thinking about moving to Greater Vancouver? Watch this (2027)","description":"Devin Desaulniers, REALTOR® with Axford Real Estate, on relocating to Greater Vancouver, BC.","thumbnailUrl":"https://i.ytimg.com/vi/a5o9mWHKNEM/maxresdefault.jpg","uploadDate":"2026-12-30T17:24:37Z","embedUrl":"https://www.youtube-nocookie.com/embed/a5o9mWHKNEM","contentUrl":"https://www.youtube.com/watch?v=a5o9mWHKNEM"}}</script>
  </div>
</section>

<section class="section" id="experience">
  <div class="container about-grid">
    <figure class="about-photo">{kitchen}</figure>
    <div class="about-copy">
      <span class="eyebrow">Experience</span>
      <h2>My real estate experience</h2>
      <p class="about-lead">I'm a REALTOR® with Axford Real Estate, one of Greater Vancouver's top-rated brokerages.</p>
      <p>I'm a lifelong Coquitlam local. I've lived in the Greater Vancouver area for 28 years, I work in Port Moody, and I play soccer on a Port Coquitlam team, so I know the Tri-Cities, BC especially well. I love this area, and I know it as a resident, not just from a map.</p>
      <p>I've been licensed since 2020. For the last seven years I've been helping people relocate to and from Vancouver. I help buyers, sellers and people relocating to the Tri-Cities, BC and Greater Vancouver, with a focus on Coquitlam, Port Coquitlam and Port Moody.</p>
      <p class="inline-links"><a href="{TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>Office: Axford Real Estate, {BROKERAGE_ADDR}</p>
      <p class="inline-links">Area guides: <a href="coquitlam.html">Coquitlam</a> · <a href="port-moody.html">Port Moody</a> · <a href="port-coquitlam.html">Port Coquitlam</a> · <a href="burquitlam-neighbourhood-guide.html">Burquitlam</a> · <a href="newcomer-buyers.html">Newcomer buyers</a></p>
      {social_row()}
      <ul class="facts">
        <li><b>2020</b><span>Licensed in real estate</span></li>
        <li><b>28 years</b><span>Living in the Greater Vancouver area</span></li>
        <li><b>7 years</b><span>Helping people relocate to &amp; from Vancouver</span></li>
        <li><b>Coquitlam</b><span>Lifelong local</span></li>
        <li><b>Port Moody</b><span>Where I work · Tri-Cities, BC focus</span></li>
        <li class="fact-wide"><b>Axford Real Estate</b><span>One of Greater Vancouver's top-rated brokerages · {BROKERAGE_ADDR}</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--paper" id="help">
  <div class="container">
    <div class="sec-head"><div><span class="eyebrow">For you</span><h2>How I can help you</h2></div></div>
    <div class="meet-help-layout">
      <figure class="meet-axford">{axford}<figcaption>Devin Desaulniers · Axford Real Estate</figcaption></figure>
      <div class="meet-help">
        {cards}
      </div>
    </div>
  </div>
</section>

<section class="section" id="off-the-clock">
  <div class="container">
    <div class="sec-head"><div><span class="eyebrow">Away from work</span><h2>Off the clock</h2></div></div>
    <div class="meet-fun">
      {okanagan}
      {fun}
      <div class="meet-trio">{activities}</div>
      {office}
      {coffee}
      {games}
    </div>
  </div>
</section>

<section class="section section--paper contact" id="contact">
  <div class="container">
    <div class="contact-intro">
      <span class="eyebrow">Get in touch</span>
      <h2>Tell me what you need</h2>
      <p class="lead">Buying, selling, renting, or moving to the Tri-Cities, BC or Greater Vancouver? Answer a few questions and I'll follow up.</p>
    </div>
    <div class="contact-lead">
      <div class="contact-form-col">
        {lead_form("about", "h3")}
      </div>
      <div class="contact-aside">
        <h3>Call, text, or email</h3>
        <ul class="contact-list">
          <li><span class="cl-icon">{ICONS["phone"]}</span><div><small>Cell</small><a href="{TEL}">{PHONE}</a></div></li>
          <li><span class="cl-icon">{ICONS["mail"]}</span><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
          <li><span class="cl-icon">{ICONS["building"]}</span><div><small>Brokerage</small><span>Axford Real Estate<br>{BROKERAGE_ADDR}</span></div></li>
        </ul>
      </div>
    </div>
  </div>
</section>
'''
    page += foot()
    _check(str(page))
    return str(page)
