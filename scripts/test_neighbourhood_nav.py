#!/usr/bin/env python3
"""Neighbourhoods menu: production URLs by default, one preview switch, on-site guides kept."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_build"))
import partials


PROD = [
    "https://movingtocoquitlam.com/",
    "https://movingtoportmoody.com/",
    "https://movingtoportcoquitlam.com/",
    "https://movingtoburnaby.com/",
    "https://movingtogreatervancouver.com/",
]
PREVIEW = [
    "https://devindrealty-a11y.github.io/movingto-preview/coquitlam/",
    "https://devindrealty-a11y.github.io/movingto-preview/port-moody/",
    "https://devindrealty-a11y.github.io/movingto-preview/port-coquitlam/",
    "https://devindrealty-a11y.github.io/movingto-preview/burnaby/",
    "https://devindrealty-a11y.github.io/movingto-preview/greater-vancouver/",
]
EVENTS = [
    "nav-neighbourhood-coquitlam",
    "nav-neighbourhood-port-moody",
    "nav-neighbourhood-port-coquitlam",
    "nav-neighbourhood-burnaby",
    "nav-neighbourhood-greater-vancouver",
]
GUIDES = [
    "coquitlam.html",
    "port-moody.html",
    "port-coquitlam.html",
    "burquitlam-neighbourhood-guide.html",
    "relocating-to-greater-vancouver.html",
]


def _order(html, needles):
    indexes = [html.index(n) for n in needles]
    assert indexes == sorted(indexes), needles


def check(html, urls):
    assert 'aria-controls="nav-neighbourhoods"' in html
    assert 'aria-expanded="false"' in html
    assert 'aria-haspopup="true"' in html
    assert 'id="nav-neighbourhoods"' in html
    assert ">Neighbourhoods</span>" in html
    start = html.index('id="nav-neighbourhoods"')
    end = html.index("</div></div>", start)
    panel = html[start:end]
    assert "Guides on this site" in panel
    _order(panel, urls)
    _order(panel, EVENTS)
    _order(panel, GUIDES)
    assert panel.index(urls[-1]) < panel.index("Guides on this site") < panel.index(GUIDES[0])
    for event, url in zip(EVENTS, urls):
        assert f'href="{url}" data-goatcounter-click="{event}"' in panel
    for guide in GUIDES:
        assert f'href="{guide}"' in panel
    # City names stay the visible labels, in order, before the on-site group.
    labels = ["Coquitlam", "Port Moody", "Port Coquitlam", "Burnaby", "Greater Vancouver"]
    visible = [f">{label}</a>" for label in labels]
    _order(panel, visible)
    assert panel.index(visible[-1]) < panel.index("Guides on this site")


def main():
    assert partials.NEIGHBOURHOOD_PREVIEW is False
    prod = partials.nav_links_html("", "")
    check(prod, PROD)
    assert "movingto-preview" not in prod
    # On-site Coquitlam guide is the current page; the external city link is not.
    here = partials.nav_links_html("", partials.nav_current_key("area-guide", "coquitlam.html"))
    assert 'href="coquitlam.html" aria-current="page"' in here
    assert "nav-drop is-current nav-drop--align-end" in here
    assert 'href="https://movingtocoquitlam.com/" data-goatcounter-click="nav-neighbourhood-coquitlam"' in here
    # The Greater Vancouver guide page stays current under Renting, where it already lived.
    gv = partials.nav_links_html("", partials.nav_current_key("guide", "relocating-to-greater-vancouver.html"))
    assert 'href="relocating-to-greater-vancouver.html" aria-current="page"' in gv
    assert gv.index('id="nav-renting"') < gv.index('aria-current="page"') < gv.index('id="nav-neighbourhoods"')
    # Blog posts keep the Blog item current and use the subfolder prefix.
    blog = partials.nav_links_html("../", partials.nav_current_key("blog", "blog/index.html"))
    assert 'href="../blog/" aria-current="page"' in blog
    assert 'href="../coquitlam.html"' in blog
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
