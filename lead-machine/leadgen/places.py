"""Find US businesses with the Google Places API (New) Text Search endpoint.

Docs: https://developers.google.com/maps/documentation/places/web-service/text-search
Each query returns at most 60 places (3 pages of 20). To get more leads, use more
specific queries and more cities rather than one broad query.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field

import requests

SEARCH_URL = "https://places.googleapis.com/v1/places:searchText"

# Only request what we use: the field mask decides what you are billed for.
FIELD_MASK = ",".join(
    [
        "places.id",
        "places.displayName",
        "places.formattedAddress",
        "places.addressComponents",
        "places.nationalPhoneNumber",
        "places.websiteUri",
        "places.rating",
        "places.userRatingCount",
        "places.googleMapsUri",
        "places.businessStatus",
        "places.primaryTypeDisplayName",
        "nextPageToken",
    ]
)


@dataclass
class Business:
    place_id: str
    name: str
    address: str = ""
    city: str = ""
    state: str = ""
    phone: str = ""
    website: str = ""
    rating: float | None = None
    review_count: int = 0
    maps_url: str = ""
    category: str = ""
    niche: str = ""
    search_query: str = ""
    extra: dict = field(default_factory=dict)


def _component(components: list[dict], kind: str, short: bool = False) -> str:
    for c in components or []:
        if kind in c.get("types", []):
            return c.get("shortText" if short else "longText", "")
    return ""


def parse_place(p: dict, niche: str = "", query: str = "") -> Business | None:
    """Turn one Places API result into a Business. Returns None for non-US or closed places."""
    comps = p.get("addressComponents", [])
    if _component(comps, "country", short=True) not in ("US", ""):
        return None
    if p.get("businessStatus") not in (None, "OPERATIONAL"):
        return None
    return Business(
        place_id=p["id"],
        name=(p.get("displayName") or {}).get("text", ""),
        address=p.get("formattedAddress", ""),
        city=_component(comps, "locality"),
        state=_component(comps, "administrative_area_level_1", short=True),
        phone=p.get("nationalPhoneNumber", ""),
        website=p.get("websiteUri", ""),
        rating=p.get("rating"),
        review_count=p.get("userRatingCount", 0) or 0,
        maps_url=p.get("googleMapsUri", ""),
        category=(p.get("primaryTypeDisplayName") or {}).get("text", ""),
        niche=niche,
        search_query=query,
    )


def search(api_key: str, query: str, city: str, niche: str = "", max_results: int = 60,
           session: requests.Session | None = None) -> list[Business]:
    """Search e.g. 'personal trainer in Austin, TX'. Returns up to 60 US businesses."""
    s = session or requests.Session()
    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": api_key,
        "X-Goog-FieldMask": FIELD_MASK,
    }
    body: dict = {"textQuery": f"{query} in {city}", "regionCode": "US", "pageSize": 20}
    results: list[Business] = []
    while len(results) < max_results:
        r = s.post(SEARCH_URL, json=body, headers=headers, timeout=30)
        if r.status_code != 200:
            raise RuntimeError(f"Places API error {r.status_code}: {r.text[:300]}")
        data = r.json()
        for p in data.get("places", []):
            b = parse_place(p, niche=niche, query=query)
            if b:
                results.append(b)
        token = data.get("nextPageToken")
        if not token:
            break
        body["pageToken"] = token
        time.sleep(2)  # next page token needs a moment to become valid
    return results[:max_results]
