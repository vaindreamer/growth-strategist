"""Score how much a business needs a landing page, and how good a lead it is.

need_score (0-100): how broken or missing their conversion setup is.
fit_score (0-100): signs they have money and customers (reviews, rating, phone, email).
priority = weighted mix, used to sort the sheet. Tier: HOT / WARM / COLD.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .places import Business
from .website import SiteReport, stale_copyright

# (points, short code, plain-English issue used in the sheet and in emails)
ISSUES = {
    "no_website": (45, "No website: customers who find you on Google have nowhere to book"),
    "social_only": (35, "Website link points to social media/a directory, not a page you own"),
    "site_down": (40, "Website didn't load (broken or expired)"),
    "no_https": (10, "No HTTPS: browsers show 'Not secure'"),
    "no_mobile": (15, "Not mobile-friendly (no responsive viewport)"),
    "slow": (10, "Slow homepage (over 4 seconds)"),
    "heavy": (5, "Heavy homepage (over 3 MB)"),
    "no_cta": (12, "No clear call to action like 'Book a free session'"),
    "no_booking": (10, "No online booking or scheduling"),
    "no_form": (8, "No lead capture form"),
    "no_testimonials": (5, "No testimonials or reviews on the site"),
    "stale": (8, "Footer copyright is 2+ years old: site looks unmaintained"),
    "no_meta": (4, "Missing meta description (weak Google listing)"),
    "no_pixel": (5, "No ad/analytics tracking installed"),
    "diy_builder": (3, "Built on a DIY template builder"),
}


@dataclass
class Score:
    need: int = 0
    fit: int = 0
    priority: int = 0
    tier: str = "COLD"
    issue_codes: list[str] = field(default_factory=list)

    @property
    def issues(self) -> list[str]:
        return [ISSUES[c][1] for c in self.issue_codes]

    @property
    def top_issue(self) -> str:
        return self.issues[0] if self.issues else ""


def score(biz: Business, site: SiteReport) -> Score:
    codes: list[str] = []
    if not biz.website:
        codes.append("no_website")
    elif site.social_only:
        codes.append("social_only")
    elif not site.reachable:
        codes.append("site_down")
    else:
        if not site.https:
            codes.append("no_https")
        if not site.mobile_viewport:
            codes.append("no_mobile")
        if not site.has_cta:
            codes.append("no_cta")
        if not site.has_booking_tool:
            codes.append("no_booking")
        if not site.has_form and not site.has_booking_tool:
            codes.append("no_form")
        if site.load_seconds and site.load_seconds > 4:
            codes.append("slow")
        if site.page_kb and site.page_kb > 3000:
            codes.append("heavy")
        if stale_copyright(site):
            codes.append("stale")
        if not site.has_testimonials:
            codes.append("no_testimonials")
        if not site.meta_description:
            codes.append("no_meta")
        if not site.has_pixel:
            codes.append("no_pixel")
        if site.builder in ("wix", "godaddy", "weebly"):
            codes.append("diy_builder")

    codes.sort(key=lambda c: -ISSUES[c][0])
    need = min(100, sum(ISSUES[c][0] for c in codes))

    fit = 0
    n = biz.review_count or 0
    fit += 35 if n >= 50 else 25 if n >= 15 else 15 if n >= 5 else 5 if n >= 1 else 0
    if biz.rating:
        fit += 20 if biz.rating >= 4.5 else 12 if biz.rating >= 4.0 else 5
    if site.emails:
        fit += 25
    if biz.phone:
        fit += 10
    if site.socials:
        fit += 10  # active on social = already spending effort on marketing
    fit = min(100, fit)

    priority = round(need * 0.6 + fit * 0.4)
    # HOT = clearly needs a page AND is an established business (reviews, rating).
    if (need >= 35 and fit >= 45) or priority >= 65:
        tier = "HOT"
    elif priority >= 40 or need >= 35:
        tier = "WARM"
    else:
        tier = "COLD"
    return Score(need=need, fit=fit, priority=priority, tier=tier, issue_codes=codes)
