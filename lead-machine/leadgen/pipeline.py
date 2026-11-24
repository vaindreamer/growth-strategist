"""Run the whole machine: search -> crawl -> score -> write outreach -> export."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor

import requests

from . import outreach, places, scoring, website


def build_row(biz: places.Business, site: website.SiteReport, sc: scoring.Score, out: outreach.Outreach) -> dict:
    s = site.socials
    return {
        "Status": "New",
        "Tier": sc.tier,
        "Priority": sc.priority,
        "Need Score": sc.need,
        "Fit Score": sc.fit,
        "Business": biz.name,
        "Niche": biz.niche,
        "Category": biz.category,
        "City": biz.city,
        "State": biz.state,
        "Phone": biz.phone,
        "Email": site.emails[0] if site.emails else "",
        "Other Emails": ", ".join(site.emails[1:4]),
        "Website": biz.website,
        "Has Website": "Yes" if biz.website and site.reachable and not site.social_only else "No",
        "Facebook": s.get("facebook", ""),
        "Instagram": s.get("instagram", ""),
        "TikTok": s.get("tiktok", ""),
        "LinkedIn": s.get("linkedin", ""),
        "YouTube": s.get("youtube", ""),
        "X/Twitter": s.get("x_twitter", ""),
        "Social Count": len(s),
        "Rating": biz.rating or "",
        "Reviews": biz.review_count,
        "Top Issue": sc.top_issue,
        "All Issues": "; ".join(sc.issues),
        "Site Builder": site.builder,
        "Load Time (s)": site.load_seconds or "",
        "Mobile Friendly": "Yes" if site.mobile_viewport else "No" if site.reachable else "",
        "HTTPS": "Yes" if site.https else "No" if site.reachable else "",
        "Online Booking": "Yes" if site.has_booking_tool else "No" if site.reachable else "",
        "Offer": out.offer,
        "Email Subject": out.subject if site.emails else "",
        "Email Body": out.email if site.emails else "",
        "DM Script": out.dm,
        "Google Maps": biz.maps_url,
        "Address": biz.address,
        "Search Query": biz.search_query,
        "Place ID": biz.place_id,
    }


def process(biz: places.Business, sender: dict, session: requests.Session) -> dict:
    site = website.audit_website(biz.website, session=session)
    # If the listing points to Facebook/Instagram, count that as their social profile.
    if site.social_only and biz.website:
        for name, pat in website.SOCIAL_PATTERNS.items():
            if pat.match(biz.website):
                site.socials.setdefault(name, biz.website)
    sc = scoring.score(biz, site)
    out = outreach.write(biz, site, sc, sender)
    return build_row(biz, site, sc, out)


def run(config: dict, api_key: str, max_per_query: int = 60, workers: int = 8, log=print) -> list[dict]:
    session = requests.Session()
    adapter = requests.adapters.HTTPAdapter(pool_connections=workers, pool_maxsize=workers)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    found: dict[str, places.Business] = {}
    for camp in config["campaigns"]:
        for city in camp["cities"]:
            for q in camp["queries"]:
                try:
                    results = places.search(api_key, q, city, niche=camp["niche"], max_results=max_per_query)
                except RuntimeError as e:
                    log(f"  ! {q} in {city}: {e}")
                    continue
                new = [b for b in results if b.place_id not in found]
                for b in new:
                    found[b.place_id] = b
                log(f"  {q} in {city}: {len(results)} found, {len(new)} new")

    log(f"Auditing {len(found)} businesses...")
    sender = config.get("sender", {})
    with ThreadPoolExecutor(max_workers=workers) as pool:
        rows = list(pool.map(lambda b: process(b, sender, session), found.values()))

    with_site = [r for r in rows if r["Website"] and "social media" not in r["Top Issue"]]
    down = [r for r in with_site if "didn't load" in r["Top Issue"]]
    if with_site and len(down) / len(with_site) > 0.5:
        raise RuntimeError(
            f"{len(down)} of {len(with_site)} websites failed to load. That usually means your own "
            "internet/firewall is blocking requests, not that the sites are down. Nothing was exported."
        )

    min_score = config.get("min_score_for_email", 0)
    for r in rows:
        if r["Priority"] < min_score:
            r["Email Subject"] = r["Email Body"] = ""
    rows.sort(key=lambda r: -r["Priority"])
    return rows
