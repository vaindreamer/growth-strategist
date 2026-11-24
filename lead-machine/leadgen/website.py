"""Crawl a business website: find emails, social profiles, and audit landing-page quality.

Only the homepage plus a few contact/about pages are fetched, politely, with a normal
timeout. Emails are taken from mailto: links and visible text, including the simple
"name [at] domain [dot] com" obfuscation.
"""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from datetime import date
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/130.0 Safari/537.36"
)

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,24}")
OBFUSCATED_RE = re.compile(
    r"([A-Za-z0-9._%+-]+)\s*[\[\(]\s*at\s*[\]\)]\s*([A-Za-z0-9-]+)\s*[\[\(]\s*dot\s*[\]\)]\s*([A-Za-z]{2,24})",
    re.I,
)
# Addresses that are never a real contact (image names, platform placeholders, etc.)
JUNK_EMAIL_PARTS = (
    "example.", "sentry", "wixpress", "domain.com", "email.com", "yourdomain", "@2x",
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", "godaddy", "squarespace.com",
    "noreply", "no-reply", "@sentry", "u003e",
)

SOCIAL_PATTERNS = {
    "facebook": re.compile(r"https?://(?:www\.|m\.)?facebook\.com/(?!sharer|share|plugins|dialog|tr\b)[^\s\"'<>?#]+", re.I),
    "instagram": re.compile(r"https?://(?:www\.)?instagram\.com/(?!p/|reel/|explore/)[A-Za-z0-9_.]+", re.I),
    "tiktok": re.compile(r"https?://(?:www\.)?tiktok\.com/@[A-Za-z0-9_.]+", re.I),
    "linkedin": re.compile(r"https?://(?:www\.)?linkedin\.com/(?:company|in)/[^\s\"'<>?#]+", re.I),
    "youtube": re.compile(r"https?://(?:www\.)?youtube\.com/(?:@|c/|channel/|user/)[^\s\"'<>?#]+", re.I),
    "x_twitter": re.compile(r"https?://(?:www\.)?(?:twitter|x)\.com/(?!intent|share|home)[A-Za-z0-9_]+", re.I),
}

BOOKING_TOOLS = (
    "calendly.com", "acuityscheduling", "mindbodyonline", "mindbody", "vagaro.com", "glossgenius",
    "squareup.com/appointments", "square.site", "booksy.com", "fresha.com", "schedulicity",
    "janeapp.com", "zenoti", "boulevard", "trainerize", "pushpress", "wodify", "zen planner",
    "zenplanner", "momence", "marianatek", "tidycal", "hubspot.com/meetings", "setmore",
    "simplybook", "leadconnectorhq", "msgsndr", "gohighlevel",
)
CTA_WORDS = (
    "book now", "book a", "book your", "schedule", "free consult", "free class", "free trial",
    "get started", "claim", "apply now", "start today", "join now", "free session", "free call",
    "discovery call", "strategy call",
)
SITE_BUILDERS = {
    "wix": ("wix.com", "wixstatic", "_wixCIDX"),
    "squarespace": ("squarespace", "static1.squarespace"),
    "godaddy": ("godaddy", "img1.wsimg.com"),
    "wordpress": ("wp-content", "wp-includes"),
    "shopify": ("cdn.shopify",),
    "weebly": ("weebly",),
    "webflow": ("webflow",),
    "gohighlevel": ("leadconnectorhq", "msgsndr"),
}
SOCIAL_ONLY_HOSTS = ("facebook.com", "instagram.com", "linktr.ee", "linkin.bio", "tiktok.com", "yelp.com",
                     "booksy.com", "vagaro.com", "mindbodyonline.com", "business.site", "sites.google.com")
CONTACT_PATH_HINTS = ("contact", "about", "connect", "get-in-touch", "book", "team")


@dataclass
class SiteReport:
    url: str = ""
    reachable: bool = False
    status_code: int | None = None
    error: str = ""
    final_url: str = ""
    https: bool = False
    load_seconds: float | None = None
    page_kb: int | None = None
    mobile_viewport: bool = False
    title: str = ""
    meta_description: str = ""
    h1: str = ""
    has_form: bool = False
    has_booking_tool: bool = False
    has_cta: bool = False
    has_testimonials: bool = False
    has_pixel: bool = False
    copyright_year: int | None = None
    builder: str = ""
    social_only: bool = False
    emails: list[str] = field(default_factory=list)
    socials: dict[str, str] = field(default_factory=dict)


def clean_emails(candidates, site_domain: str = "") -> list[str]:
    seen: dict[str, None] = {}
    for e in candidates:
        e = e.strip().strip(".").lower()
        if any(j in e for j in JUNK_EMAIL_PARTS):
            continue
        if len(e) > 80 or e.count("@") != 1:
            continue
        seen.setdefault(e, None)
    # Put addresses on the business's own domain first, then personal-looking ones.
    def rank(e: str):
        dom = e.split("@")[1]
        on_domain = bool(site_domain) and site_domain.endswith(dom.removeprefix("www."))
        generic = e.split("@")[0] in ("info", "hello", "contact", "admin", "office", "support")
        return (not on_domain, generic, e)
    return sorted(seen, key=rank)


def extract_emails(html: str, soup: BeautifulSoup) -> list[str]:
    found = []
    for a in soup.select('a[href^="mailto:"]'):
        found.append(a["href"][7:].split("?")[0])
    text = soup.get_text(" ")
    found += EMAIL_RE.findall(text)
    found += EMAIL_RE.findall(html)  # catches emails in JSON-LD/scripts
    for user, dom, tld in OBFUSCATED_RE.findall(text):
        found.append(f"{user}@{dom}.{tld}")
    return found


def extract_socials(html: str) -> dict[str, str]:
    out = {}
    for name, pat in SOCIAL_PATTERNS.items():
        m = pat.search(html)
        if m:
            out[name] = m.group(0).rstrip("/\\.")
    return out


def analyze_html(html: str, report: SiteReport) -> BeautifulSoup:
    """Fill in the on-page audit fields of a report from homepage HTML."""
    soup = BeautifulSoup(html, "html.parser")
    low = html.lower()
    report.mobile_viewport = bool(soup.find("meta", attrs={"name": re.compile("^viewport$", re.I)}))
    report.title = (soup.title.get_text(strip=True) if soup.title else "")[:120]
    md = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    report.meta_description = (md.get("content", "") if md else "")[:200]
    h1 = soup.find("h1")
    report.h1 = h1.get_text(" ", strip=True)[:120] if h1 else ""
    report.has_form = bool(soup.find("form")) or "typeform.com" in low or "jotform" in low
    report.has_booking_tool = any(t in low for t in BOOKING_TOOLS)
    visible = soup.get_text(" ").lower()
    report.has_cta = any(w in visible for w in CTA_WORDS)
    report.has_testimonials = any(w in visible for w in ("testimonial", "reviews", "what our clients", "what clients say", "★★★★★"))
    report.has_pixel = any(t in low for t in ("fbq(", "connect.facebook.net", "gtag(", "googletagmanager"))
    years = [int(y) for y in re.findall(r"(?:©|&copy;|copyright)\s*(?:\d{4}\s*[-–]\s*)?((?:19|20)\d{2})", low)]
    report.copyright_year = max(years) if years else None
    for name, sigs in SITE_BUILDERS.items():
        if any(s.lower() in low for s in sigs):
            report.builder = name
            break
    return soup


def _get(session: requests.Session, url: str, timeout: float):
    start = time.monotonic()
    r = session.get(url, timeout=timeout, headers={"User-Agent": USER_AGENT}, allow_redirects=True)
    return r, time.monotonic() - start


def audit_website(url: str, session: requests.Session | None = None, timeout: float = 15,
                  max_extra_pages: int = 3) -> SiteReport:
    report = SiteReport(url=url)
    if not url:
        return report
    if not url.startswith("http"):
        url = "http://" + url
    host = urlparse(url).netloc.lower()
    if any(h in host for h in SOCIAL_ONLY_HOSTS):
        report.social_only = True
    s = session or requests.Session()
    # Try the listed URL, then the other scheme, before calling a site "down".
    alt = url.replace("https://", "http://", 1) if url.startswith("https://") else url.replace("http://", "https://", 1)
    r = None
    for attempt in (url, alt):
        try:
            r, secs = _get(s, attempt, timeout)
            break
        except requests.RequestException as e:
            report.error = type(e).__name__
    if r is None:
        return report
    report.error = ""
    report.status_code = r.status_code
    report.final_url = r.url
    report.https = r.url.startswith("https://")
    report.load_seconds = round(secs, 2)
    report.page_kb = len(r.content) // 1024
    if r.status_code >= 400 or "text/html" not in r.headers.get("Content-Type", "text/html"):
        report.error = f"HTTP {r.status_code}"
        return report
    report.reachable = True
    html = r.text
    soup = analyze_html(html, report)
    emails = extract_emails(html, soup)
    socials = extract_socials(html)

    if not report.social_only:
        base_host = urlparse(r.url).netloc
        links = []
        for a in soup.find_all("a", href=True):
            full = urljoin(r.url, a["href"])
            p = urlparse(full)
            if p.netloc == base_host and any(h in p.path.lower() for h in CONTACT_PATH_HINTS):
                if full.split("#")[0] not in links and full.split("#")[0] != r.url:
                    links.append(full.split("#")[0])
        for link in links[:max_extra_pages]:
            try:
                sub, _ = _get(s, link, timeout)
            except requests.RequestException:
                continue
            if sub.status_code == 200:
                sub_soup = BeautifulSoup(sub.text, "html.parser")
                emails += extract_emails(sub.text, sub_soup)
                for k, v in extract_socials(sub.text).items():
                    socials.setdefault(k, v)
                if sub_soup.find("form"):
                    report.has_form = True
                if any(t in sub.text.lower() for t in BOOKING_TOOLS):
                    report.has_booking_tool = True

    domain = urlparse(r.url).netloc.lower().removeprefix("www.")
    report.emails = clean_emails(emails, domain)
    report.socials = socials
    return report


def stale_copyright(report: SiteReport, today: date | None = None) -> bool:
    year = (today or date.today()).year
    return report.copyright_year is not None and report.copyright_year <= year - 2
