import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest
import requests

from leadgen import outreach, pipeline, places, scoring, website

GOOD_SITE = """<!doctype html><html><head><title>Peak Fitness Austin</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Personal training in Austin">
<script>fbq('init','1')</script></head><body>
<h1>Personal Training That Works</h1><a href="https://calendly.com/peak">Book a free session</a>
<section>What our clients say ★★★★★</section>
<a href="https://www.instagram.com/peakfit_atx/">IG</a>
<a href="https://www.facebook.com/peakfitatx">FB</a>
<a href="/contact">Contact</a><footer>© 2026 Peak Fitness</footer></body></html>"""

CONTACT_PAGE = """<html><body><a href="mailto:coach@peakfit.test">Email</a>
<p>or hello [at] peakfit [dot] test</p><img src="logo@2x.png"></body></html>"""

BAD_SITE = """<html><head><title>Glow Spa</title></head><body>
<p>Welcome to Glow Spa. Call us!</p><p>Email: glowspa@gmail.com</p>
<footer>Copyright 2019 Glow Spa</footer></body></html>"""


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        pages = {"/good": GOOD_SITE, "/contact": CONTACT_PAGE, "/bad": BAD_SITE}
        body = pages.get(self.path)
        self.send_response(200 if body else 404)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write((body or "not found").encode())

    def log_message(self, *a):
        pass


@pytest.fixture(scope="module")
def server():
    srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    yield f"http://127.0.0.1:{srv.server_port}"
    srv.shutdown()


@pytest.fixture
def session():
    s = requests.Session()
    s.trust_env = False  # don't route localhost through any proxy
    return s


SENDER = {"name": "Jane Doe", "company": "Jane Builds", "mailing_address": "1 Main St, Austin, TX 78701"}


def biz(**kw):
    base = dict(place_id="p1", name="Peak Fitness", city="Austin", state="TX", phone="(512) 555-0100",
                rating=4.9, review_count=87, niche="fitness")
    base.update(kw)
    return places.Business(**base)


def test_parse_place_filters_non_us_and_closed():
    us = {"id": "a", "displayName": {"text": "A"}, "businessStatus": "OPERATIONAL",
          "addressComponents": [{"types": ["country"], "shortText": "US", "longText": "United States"},
                                {"types": ["locality"], "longText": "Austin"},
                                {"types": ["administrative_area_level_1"], "shortText": "TX"}],
          "websiteUri": "https://a.com", "userRatingCount": 12, "rating": 4.6}
    b = places.parse_place(us, niche="fitness")
    assert (b.city, b.state, b.website, b.review_count) == ("Austin", "TX", "https://a.com", 12)
    ca = dict(us, addressComponents=[{"types": ["country"], "shortText": "CA"}])
    assert places.parse_place(ca) is None
    closed = dict(us, businessStatus="CLOSED_PERMANENTLY")
    assert places.parse_place(closed) is None


def test_good_site_audit(server, session):
    r = website.audit_website(server + "/good", session=session)
    assert r.reachable and r.mobile_viewport and r.has_booking_tool and r.has_cta and r.has_testimonials
    assert r.socials["instagram"] == "https://www.instagram.com/peakfit_atx"
    assert "facebook" in r.socials
    assert r.emails[0] == "coach@peakfit.test"          # found on the /contact page
    assert "hello@peakfit.test" in r.emails             # de-obfuscated
    assert not any("2x" in e for e in r.emails)         # junk filtered


def test_bad_site_scores_high_need(server, session):
    r = website.audit_website(server + "/bad", session=session)
    assert r.emails == ["glowspa@gmail.com"]
    sc = scoring.score(biz(website=server + "/bad", niche="beauty"), r)
    for code in ("no_mobile", "no_cta", "no_booking", "stale", "no_https"):
        assert code in sc.issue_codes
    assert sc.tier == "HOT"


def test_no_website_lead():
    b = biz(website="")
    r = website.audit_website("")
    sc = scoring.score(b, r)
    assert sc.issue_codes[0] == "no_website"
    out = outreach.write(b, r, sc, SENDER)
    assert "doesn't have a website" in out.email
    assert "1 Main St" in out.email          # CAN-SPAM address
    assert "Peak Fitness" in out.dm


def test_social_only_listing(session):
    b = biz(website="https://www.facebook.com/peakfitatx")
    row = pipeline.process(b, SENDER, session)
    assert row["Has Website"] == "No"
    assert row["Facebook"] == "https://www.facebook.com/peakfitatx"
    assert "social media" in row["Top Issue"]


def test_full_row_good_site(server, session):
    row = pipeline.process(biz(website=server + "/good"), SENDER, session)
    assert row["Email"] == "coach@peakfit.test"
    assert row["Online Booking"] == "Yes"
    assert row["Need Score"] < 40
    assert row["Social Count"] == 2


def test_places_search_paginates(monkeypatch):
    pages = [
        {"places": [{"id": "1", "displayName": {"text": "One"}}], "nextPageToken": "t"},
        {"places": [{"id": "2", "displayName": {"text": "Two"}}]},
    ]
    calls = []

    class FakeResp:
        status_code = 200
        def __init__(self, d): self.d = d
        def json(self): return self.d

    class FakeSession:
        def post(self, url, json, headers, timeout):
            calls.append(dict(json))
            return FakeResp(pages[len(calls) - 1])

    monkeypatch.setattr(places.time, "sleep", lambda s: None)
    res = places.search("KEY", "yoga studio", "Tampa, FL", niche="fitness", session=FakeSession())
    assert [b.name for b in res] == ["One", "Two"]
    assert calls[0]["textQuery"] == "yoga studio in Tampa, FL" and calls[0]["regionCode"] == "US"
    assert calls[1]["pageToken"] == "t"


def test_run_end_to_end_and_network_guard(server, monkeypatch):
    found = [biz(place_id="g", website=server + "/good"),
             biz(place_id="b", name="Glow Spa", website=server + "/bad", niche="beauty"),
             biz(place_id="n", name="No Site Yoga", website="")]
    monkeypatch.setattr(places, "search", lambda *a, **k: found)
    monkeypatch.setattr(pipeline.requests.Session, "trust_env", False, raising=False)
    cfg = {"sender": SENDER, "campaigns": [{"niche": "fitness", "queries": ["q"], "cities": ["Austin, TX"]}]}
    rows = pipeline.run(cfg, "KEY", log=lambda *a: None)
    assert [r["Business"] for r in rows][0] in ("Glow Spa", "No Site Yoga")   # sorted by priority
    assert rows[-1]["Business"] == "Peak Fitness"
    assert rows[0]["Email Body"] or rows[1]["Email Body"]

    dead = [biz(place_id=str(i), website="http://127.0.0.1:1/") for i in range(3)]
    monkeypatch.setattr(places, "search", lambda *a, **k: dead)
    with pytest.raises(RuntimeError, match="failed to load"):
        pipeline.run(cfg, "KEY", log=lambda *a: None)
