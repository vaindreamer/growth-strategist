# Pain vs. Soreness Workshop: GHL setup

`index.html` is a full preview of the page. Open it in a browser to see what you're building. The `ghl/` folder holds the same page split into sections you can paste into GoHighLevel.

## Files

Every section file is **self-contained**: it brings its own fonts, styles and script. You don't need any header or tracking code. Paste each file whole, from the first line to the last.


| File | What it is | Where it goes in GHL |
|---|---|---|
| `ghl/01-nav.html` | Top bar (stays fixed at the top while scrolling) | Section 1 |
| `ghl/02-hero.html` | Headline, hero photo, pain scale, event ticket | Section 2 |
| `ghl/03-marquee.html` | Scrolling orange banner | Section 3 |
| `ghl/04-partners.html` | Logos + "Two teams. One goal." | Section 4 |
| `ghl/05-sore-vs-pain.html` | Sore vs. Pain split | Section 5 |
| `ghl/06-learn.html` | What you'll learn (01–05) | Section 6 |
| `ghl/07-questions.html` | Questions we'll dig into | Section 7 |
| `ghl/08-screens.html` | Bonus on-site screens | Section 8 |
| `ghl/09-journey.html` | Evaluate → Treat → Rebuild → Thrive | Section 9 |
| `ghl/10-hosts.html` | Dani + Coach Mimi | Section 10 |
| `ghl/11-agenda.html` | Agenda + "This is for you if…" | Section 11 |
| `ghl/12-register.html` | Save your seat + **GHL form slot** | Section 12 |
| `ghl/13-footer.html` | Footer + disclaimer | Section 13 |
| `ghl/ALL-IN-ONE.html` | Every section in one block | Use instead of the above if you'd rather paste once |

## Steps

1. **Upload the images** in `images/` to GHL **Media Library**, and copy each file's URL.
2. **Swap the image tokens.** Each one appears exactly once:

   | Token | Image | Section file |
   |---|---|---|
   | `IMAGE_URL_HERO` | `hero-stronger-together.jpg` | 02-hero |
   | `IMAGE_URL_FOOTHILLS_LOGO` | `foothills-logo.jpg` | 04-partners |
   | `IMAGE_URL_QFITU_LOGO` | `qfitu-logo.jpg` | 04-partners |
   | `IMAGE_URL_DANI` | `dani-goettl-vergne.jpg` | 10-hosts |
   | `IMAGE_URL_MIMI` | `coach-mimi.jpg` | 10-hosts |
   | `IMAGE_URL_STOREFRONT` | `foothills-storefront.jpg` | 12-register |

3. **Sections:** for each section file, add a new GHL section and set it to **full width** with **0 padding** on all sides (and no background color). Add a **Custom JS/HTML** element to it and paste the file in.
4. **Form:** open `12-register.html`, find `PASTE YOUR GHL FORM EMBED CODE HERE`, and paste your form's embed code there (**Sites → Forms → your form → Integrate → Embed**). Then delete the `<div class="ghl-placeholder">…</div>` line under it.

Every "Reserve My Seat" / "Save My Seat" button links to `#register`, which is the section that holds the form, so the buttons scroll straight to it.

**Using GHL's own Form element instead of the embed code?** Delete the whole `<div class="ghl-form">…</div>` block in `12-register.html`. Put a GHL **Form** element in its own section right below it, and set that section's **Element ID** to `register-form`. Then change the `#register` links to `#register-form` in every file.

## Troubleshooting

- **Photo shows as text instead of an image:** that section still has an `IMAGE_URL_...` placeholder (or the link is wrong). Replace it with the GHL Media Library URL.
- **Plain black text, blue links, Times font:** only part of a section file was pasted. Paste the whole file, including the `<link>`, `<style>` and `<script>` parts.
- **Gaps or light strips between sections:** set each GHL section, row and column to **0 padding / 0 margin**. The sections stretch to the full screen width on their own, even inside GHL's fixed-width rows.
- **The GHL builder canvas can look different from the live page.** Check it with GHL's **Preview** button or on the published page.

## Before publishing

- Have Foothills review the clinical wording in **05-sore-vs-pain** (there's an HTML comment marking it).
- Fill in the Foothills phone number in **13-footer** (`[PHONE]`).
- Dani's photo source is low-resolution (436×664). If you can, swap in a larger one.

## Editing later

The `source/` folder holds the editable section sources. After you change a `.src` file there, run this:

```bash
python3 source/build_ghl.py
```

It rebuilds `ghl/` and `index.html`. Every section's CSS gets scoped to its own wrapper (`.qf.qf-<section>`), so it won't clash with GHL's theme or with the other sections.
