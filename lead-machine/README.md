# Lead Machine

Finds US fitness, health & beauty, and coaching businesses on Google, checks their
website and social media, scores how badly they need a landing page, writes a
personalized cold email and DM for each one, and drops it all into a Google Sheet.

```
Google Places API ──> website crawl ──> score ──> email + DM ──> Google Sheet (+ CSV backup)
  name, phone,         emails, socials,   HOT /      based on their    sorted by priority,
  rating, reviews,     mobile, speed,     WARM /     biggest website   duplicates skipped
  website              booking, CTA       COLD       problem
```

## What you get per lead

| Column group | Details |
|---|---|
| Lead ranking | **Tier** (HOT/WARM/COLD), **Priority**, **Need Score** (how broken their site is), **Fit Score** (reviews, rating, reachable) |
| Contact | Phone, best email (their own domain first), other emails |
| Social | Facebook, Instagram, TikTok, LinkedIn, YouTube, X, plus a count |
| Website audit | Has website, mobile friendly, HTTPS, load time, online booking, site builder, **Top Issue**, all issues |
| Outreach | Offer, email subject, email body, DM script (for leads with no email) |
| Tracking | **Status** column (starts as `New`). Change it to Contacted / Replied / Won. Re-runs never overwrite it. |

## One-time setup (about 20 minutes)

### 1. Install
```bash
cd lead-machine
```
```bash
pip install -r requirements.txt
```
```bash
cp config.example.json config.json
```
Edit `config.json`: your name, business, **a real mailing address** (US law requires one in
cold emails), plus the niches and cities you want.

### 2. Google Places API key
1. Go to https://console.cloud.google.com and create a project.
2. Turn on billing, then enable **Places API (New)**.
3. Go to **APIs & Services → Credentials → Create credentials → API key**. Restrict the key to Places API (New).
4. Set the key in your terminal:
```bash
export GOOGLE_PLACES_API_KEY="your-key"
```

**Cost:** each search call returns up to 20 businesses. The fields used (website, phone,
rating) are billed under Google's *Text Search Enterprise* SKU, which includes a free monthly
allowance. Above that you pay roughly $35 per 1,000 calls. Check
https://developers.google.com/maps/billing-and-pricing/pricing for current numbers and set
a budget alert in Cloud Billing.

### 3. Google Sheet access
1. In the same Cloud project, enable the **Google Sheets API**.
2. Go to **IAM & Admin → Service Accounts → Create**, then open it: **Keys → Add key → JSON**.
   Save the file as `lead-machine/service-account.json`. It is git-ignored; never share it.
3. Create a blank Google Sheet. Click **Share** and add the service account's email
   (`...@...iam.gserviceaccount.com`) as **Editor**.
4. Copy the sheet ID from its URL (`docs.google.com/spreadsheets/d/`**`THIS_PART`**`/edit`) into
   `config.json` → `google_sheet.spreadsheet_id`.

## Run it

Every campaign in `config.json`:
```bash
python run.py
```
A quick one-off search:
```bash
python run.py --niche fitness --query "personal trainer" --city "Miami, FL" --city "Dallas, TX"
```
CSV only, no Google Sheet:
```bash
python run.py --no-sheet
```

Niches with built-in offers: `fitness`, `beauty`, `coaching`. Google caps each query at 60
results, so use several specific queries ("pilates studio", "lash studio") and several cities
rather than one broad search.

## Working the sheet

1. Filter **Tier = HOT**. These are established businesses (good reviews) with a broken or missing site.
2. **Has email:** review the email body, tweak the first line if you know something specific, and send.
3. **No email but has Instagram/Facebook:** send the **DM Script**.
4. **No email or socials:** call the phone number. The Top Issue is your opener.
5. Update **Status** as you go.

### Staying compliant and out of spam (US)
- **CAN-SPAM:** every email already includes who you are, your mailing address, and an opt-out
  line. Honor opt-outs within 10 days, and never use a misleading subject.
- Send from a **separate domain** (e.g. `getyourname.com`), not your main one. Set up SPF, DKIM
  and DMARC, and warm the inbox up for 2–3 weeks.
- Keep it to **30–50 emails per inbox per day**, sent by hand or with a cold-email tool
  (Instantly, Smartlead, lemlist). Import the CSV there.
- Leads marked "website didn't load": open the site yourself before you send the
  "your site is down" email.
- Only email business addresses, and don't run the crawler against sites that block bots.

## Tests
```bash
python -m pytest -q
```
