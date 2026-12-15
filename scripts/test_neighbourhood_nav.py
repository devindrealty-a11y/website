#!/usr/bin/env python3
"""Neighbourhoods menu: four production URLs by default, Burnaby commented out, one preview switch."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_build"))
import partials


PROD = [
    "https://movingtocoquitlam.com/",
    "https://movingtoportmoody.com/",
    "https://movingtoportcoquitlam.com/",
    "https://movingtogreatervancouver.com/",
]
PREVIEW = [
    "https://devindrealty-a11y.github.io/movingto-preview/coquitlam/",
    "https://devindrealty-a11y.github.io/movingto-preview/port-moody/",
    "https://devindrealty-a11y.github.io/movingto-preview/port-coquitlam/",
    "https://devindrealty-a11y.github.io/movingto-preview/greater-vancouver/",
]
EVENTS = [
    "nav-neighbourhood-coquitlam",
    "nav-neighbourhood-port-moody",
    "nav-neighbourhood-port-coquitlam",
    "nav-neighbourhood-greater-vancouver",
]
LABELS = ["Coquitlam", "Port Moody", "Port Coquitlam", "Greater Vancouver"]


def _order(html, needles):
    indexes = [html.index(n) for n in needles]
    assert indexes == sorted(indexes), needles


def panel_of(html):
    start = html.index('id="nav-neighbourhoods"')
    end = html.index("</div>", start)
    return html[start:end]


def check(html, urls):
    assert 'aria-controls="nav-neighbourhoods"' in html
    assert 'aria-expanded="false"' in html
    assert 'aria-haspopup="true"' in html
    assert ">Neighbourhoods</span>" in html
    panel = panel_of(html)
    assert "Guides on this site" not in panel
    assert "Burnaby" not in panel
    assert "movingtoburnaby.com" not in panel
    assert "burnaby/" not in panel
    _order(panel, urls)
    _order(panel, EVENTS)
    _order(panel, [f">{label}</a>" for label in LABELS])
    for event, url in zip(EVENTS, urls):
        assert f'href="{url}" data-goatcounter-click="{event}"' in panel
    assert panel.count("<a ") == 4


def main():
    assert partials.NEIGHBOURHOOD_PREVIEW is False
    source = open(partials.__file__, encoding="utf-8").read()
    assert '# ("Burnaby", "https://movingtoburnaby.com/", "burnaby/", "nav-neighbourhood-burnaby")' in source
    prod = partials.nav_links_html("", "")
    check(prod, PROD)
    assert "movingto-preview" not in prod
    assert "coquitlam.html" not in prod
    # A city guide on this site does not mark the Neighbourhoods menu current.
    here = partials.nav_links_html("", partials.nav_current_key("area-guide", "coquitlam.html"))
    assert "is-current" not in here
    assert 'aria-current="page"' not in here
    # The Greater Vancouver guide page stays current under Renting.
    gv = partials.nav_links_html("", partials.nav_current_key("guide", "relocating-to-greater-vancouver.html"))
    assert 'href="relocating-to-greater-vancouver.html" aria-current="page"' in gv
    assert gv.index('id="nav-renting"') < gv.index('aria-current="page"') < gv.index('id="nav-neighbourhoods"')
    blog = partials.nav_links_html("../", partials.nav_current_key("blog", "blog/index.html"))
    assert 'href="../blog/" aria-current="page"' in blog
    assert "coquitlam.html" not in blog
    assert 'href="https://movingtocoquitlam.com/"' in blog
    saved = partials.NEIGHBOURHOOD_PREVIEW
    partials.NEIGHBOURHOOD_PREVIEW = True
    try:
        preview = partials.nav_links_html("", "")
        check(preview, PREVIEW)
        for url in PROD:
            assert url not in preview
    finally:
        partials.NEIGHBOURHOOD_PREVIEW = saved
    assert partials.NEIGHBOURHOOD_PREVIEW is False
    print("neighbourhood nav ok")


if __name__ == "__main__":
    main()
