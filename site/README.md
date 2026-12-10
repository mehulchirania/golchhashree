# Golchhashree Polymers & Chemicals - redesign demo

Static site: plain HTML, one CSS file, one small JS file. No build step. Serve the `site/` folder with any static server (pages use relative links and `/folder/` URLs, so use a server rather than opening files directly).

## Pages

`/` home, `/products/`, `/products/<slug>/` x8 (pvc-resin, pvc-stabilizer, tin-stabilizer, cpw, stearic-acid, calcium-carbonate, pe-masterbatches, dbp), `/industries/` (industries and applications), `/about/` (includes Careers at `#careers`), `/contact/` (quote form, map), `404.html`, `sitemap.xml`, `robots.txt`.

The 7 products without copy (DOP, Epoxy Plasticizer, Titanium Dioxide, P.E. Wax, Impact Modifier, Processing Aid, Pigments & Colours) appear on the products index as "Enquire for specs" and link to the quote form with the product preselected.

## Improvements over the old site

Fixes
- Phone is +91 98317 22083 everywhere, as a tap-to-call link. The product-page number 786-344-9868 (which linked to a different, broken number) is gone.
- Email domain corrected (old pages showed info@golchhshree.com). Quotes go to sales@golchhashree.com, general mail to info@golchhashree.com.
- Removed: Dutch placeholder text, the generic quote slides, the fake "trusted partners" logos, the unrelated testimonials with stock avatars, the empty gallery, dead social icons, the unconnected career form.
- Removed competitor/principal names (two other companies were named in the stabilizer copy). Typos fixed ("resourses", "Chemicalis", "uarantee", "DOP to Dioctyl", "Rephrase" artefact in the calcium carbonate page).
- A questionable claim was dropped: CPW "97% to 98% chlorines".

Conversion
- Sticky header with "Request a quote" and phone; mobile bottom bar with Call, WhatsApp, Get a quote; desktop WhatsApp button.
- Working quote flow (frontend only): product multi-select chips, quantity and unit, delivery city, company, name, phone, email, notes. Validates, builds a `mailto:` to sales@golchhashree.com, shows a confirmation with the full text, "Open email again", and a WhatsApp fallback. Nothing is sent by the site itself.
- Every product page has a quote band with that product preselected (`?product=slug` also works from any link).

Design, accessibility, speed
- Indigo (#2018a0) and the logo's orange as the single action colour, in a cool paper and ink palette with one 2px radius. Dark mode follows the system setting.
- Semantic landmarks, skip link, visible focus, labelled form with inline errors, AA contrast on text and buttons, `prefers-reduced-motion` respected, content visible without JS.
- No frameworks, no web fonts (system stack), images converted to WebP with width and height set, lazy loading below the fold, hero preloaded via `fetchpriority`. About 1.2 MB of assets in total versus roughly 15 MB of originals.

SEO
- Rebuild with `python3 build.py` (needs Pillow). Output goes to `site/`; set `SITE_ROOT` to override.
- Unique title (home and product titles kept near 60 characters) and meta description per page, canonical, robots (`max-image-preview:large`; 404 is `noindex`), full Open Graph and Twitter tags with `og.jpg` (1200x630, alt, `en_IN`). One `h1` per page.
- JSON-LD: LocalBusiness/Organization on every page, plus WebSite (home), BreadcrumbList (all indexable inner pages), Product, AboutPage and ContactPage where relevant.
- `sitemap.xml`, `robots.txt`, clean URLs. Old `.php` URLs need 301 redirects at launch (for example `/PVC_Resin.php` to `/products/pvc-resin/`, `/about-us.php` to `/about/`, `/contact-us.php` to `/contact/`, `/career.php` to `/about/#careers`, `/gallery.php` to `/`).

## Open questions for the owner

Search the code for `OWNER:` to find each place a gap is marked.

1. **WhatsApp**: is +91 98317 22083 on WhatsApp? The links use it but are unverified. Is it the right number rather than 786-344-9868?
2. **Domain**: confirm golchhashree.com is the canonical domain (used in canonical tags, sitemap, schema) and that sales@ and info@ are monitored. Should forms later post to a real backend or Cloudflare function instead of `mailto:`?
3. **Hours and days**: only "10:00 to 18:00" is known. Which days? Opening hours schema is omitted until then.
4. **Stabilizer copy**: the old pages described another company's lead and tin stabilizers. Whose products do you supply? Can a manufacturer name be shown? Confirm the tin spec (shown as 19.3 +/- 0.2%) and the "food packaging" claim (needs a certificate).
5. **Product facts**: grades stocked, origin, packing size, MOQ, datasheets for all products. CPW chlorine content and grade. Are masterbatches made by you or sourced?
6. **Stub products**: are DOP, Epoxy Plasticizer, TiO2, P.E. Wax, Impact Modifier, Processing Aid and Pigments actively stocked?
7. **Testimonials**: the old ones did not match PVC supply. Send real customer quotes (name, role, company) or leave the section out. Same for named customers or certifications.
8. **Geography**: old pages disagree ("domestic and international" vs "locally and nationally"). Which is right?
9. **Photos**: product photos are the old low-resolution images and several are stock-like. Real product, warehouse and office photos would improve trust. The stock "factory workers" image from the old site was not reused because it is not your team. A CPVC application image and a Paint & Ink icon are missing.
10. **Misc**: copyright year, GST/registration details, real social profile URLs, Google Business Profile link, whether to credit the developer, whether to show prices, careers roles.

## Notes

- Fonts: the system font stack keeps the demo fast and offline-safe. For a stronger identity, self-host one grotesque (WOFF2, `font-display: swap`) and set `--sans` in `assets/style.css`.
- Visual QA was not run in a browser for this build (no server was started). Check layout at 360, 768 and 1280 px and in dark mode before showing it to the client.
