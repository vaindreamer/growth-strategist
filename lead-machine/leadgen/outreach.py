"""Write a personalized cold email (and a DM fallback) for each lead.

Emails follow US CAN-SPAM rules: honest subject, who you are, a real mailing address,
and a clear way to opt out. Keep sending volume low per inbox (30-50/day) and
warm up new domains first.
"""
from __future__ import annotations

from dataclasses import dataclass

from .places import Business
from .scoring import Score
from .website import SiteReport

# One core offer per niche. See OFFER.md for the reasoning and pricing.
NICHE_OFFERS = {
    "fitness": {
        "customer": "new clients",
        "action": "book a free intro session",
        "offer": "a done-for-you landing page built around a free intro session, with booking and "
                 "reminders wired in, live in 7 days",
        "guarantee": "If it isn't live in 7 days, you don't pay.",
    },
    "beauty": {
        "customer": "first-time clients",
        "action": "book their first appointment",
        "offer": "a new-client booking page with a first-visit offer, your best reviews up front, and "
                 "online booking, live in 7 days",
        "guarantee": "If it isn't live in 7 days, you don't pay.",
    },
    "coaching": {
        "customer": "qualified prospects",
        "action": "book a discovery call",
        "offer": "a discovery-call landing page with a short application form so you only talk to "
                 "serious buyers, live in 7 days",
        "guarantee": "If it isn't live in 7 days, you don't pay.",
    },
}
DEFAULT_OFFER = {
    "customer": "new customers",
    "action": "book with you",
    "offer": "a done-for-you landing page that turns Google and social traffic into bookings, live in 7 days",
    "guarantee": "If it isn't live in 7 days, you don't pay.",
}

# What the problem costs them, phrased per issue.
ISSUE_HOOKS = {
    "no_website": "I noticed {name} doesn't have a website linked on Google, so people who find you there "
                  "can't see your services or {action} on the spot.",
    "social_only": "I noticed your Google listing sends people to a social page instead of a site you own, "
                   "so there's no simple way for them to {action}.",
    "site_down": "I tried to visit your website from your Google listing and it didn't load. Anyone searching "
                 "for you right now is hitting a dead end.",
    "no_mobile": "I checked your site on my phone and it isn't built for mobile, which is where most people "
                 "will find you.",
    "no_cta": "I looked through your site and there's no clear button to {action}, so visitors have to work "
              "out the next step themselves.",
    "no_booking": "I looked through your site and couldn't find a way to {action} online. Most people won't "
                  "call; they'll just move to the next result.",
    "no_https": "Your site shows a 'Not secure' warning in Chrome, which scares off a lot of first-time visitors.",
    "slow": "Your homepage took over 4 seconds to load for me, and most mobile visitors leave before that.",
    "stale": "Your site's footer still shows an older year, so it can look like the business isn't active.",
    "no_form": "There's no form on your site to capture visitors who aren't ready to book yet.",
}


@dataclass
class Outreach:
    subject: str
    email: str
    dm: str
    offer: str


def _compliment(biz: Business) -> str:
    if biz.rating and biz.rating >= 4.5 and biz.review_count >= 10:
        return f"{biz.rating:.1f} stars from {biz.review_count} Google reviews is impressive."
    if biz.review_count >= 5:
        return f"Your clients clearly like you: {biz.review_count} reviews on Google."
    city = biz.city or "your area"
    return f"I came across {biz.name} while looking at {city} businesses on Google."


def write(biz: Business, site: SiteReport, sc: Score, sender: dict) -> Outreach:
    o = NICHE_OFFERS.get(biz.niche, DEFAULT_OFFER)
    hook_code = next((c for c in sc.issue_codes if c in ISSUE_HOOKS), None)
    hook = ISSUE_HOOKS[hook_code].format(name=biz.name, action=o["action"]) if hook_code else (
        f"Your site looks solid, but I think a dedicated page could turn more visitors into {o['customer']}."
    )
    city = biz.city or "your area"

    subjects = {
        "no_website": f"{biz.name}'s Google listing",
        "social_only": f"quick idea for {biz.name}",
        "site_down": f"{biz.name}'s website is down",
    }
    subject = subjects.get(hook_code, f"more {o['customer']} for {biz.name}")

    first_name = sender.get("name", "").split(" ")[0] or "Me"
    email = f"""Hi {biz.name} team,

{_compliment(biz)} {hook}

I build landing pages for {city}-area businesses like yours. I'd like to offer {o['offer']}. {o['guarantee']}

Want me to send a free 2-minute video showing what I'd change? Just reply "yes".

{first_name}
{sender.get('company', '')}
{sender.get('website', '')}

{sender.get('mailing_address', '')}
{sender.get('unsubscribe_line', 'Reply STOP and I will not contact you again.')}""".strip()

    dm_hook = ISSUE_HOOKS[hook_code].format(name="your business", action=o["action"]) if hook_code else hook
    dm = (
        f"Hey! Love what you're doing at {biz.name}. {dm_hook} "
        f"I help {city} businesses fix exactly this with a simple page that gets people to {o['action']}. "
        f"Mind if I send over a quick free mockup?"
    )
    return Outreach(subject=subject, email=email, dm=dm, offer=o["offer"])
