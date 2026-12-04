# Golchhashree Polymers & Chemicals - business analysis and redesign brief

All facts below come from https://golchhashree.com/ (crawled 2026-12-04). Anything not on the site is marked as an open question, not assumed. Raw HTML is in `source/html/`, assets in `source/assets/`, full text in `source/content.md`.

## 1. What the business is

- Kolkata-based importer, marketer and distributor of PVC/polymer raw materials and industrial chemicals. Founded 2008. Parent company: Golchha Polymers & Chemicals ("in this business for more than a decade").
- Positioning on site: "Eastern India's one of the leading Chemicals & Polymers Distributor", "a one stop source for all your PVC needs". Stated mission: grow 20-25% YOY, competitive prices, value-addition services, up-to-date market information. Core values: Quality Services, Reliability, Fellowship. Three pillars on home: Reliability, Best Quality, Feasibility.
- Address: 1, Old Court House Corner, Room No. 11, 1st Floor, Kolkata - 700001 (BBD Bagh, central business district). Phone +91 98317 22083. Emails sales@ and info@golchhashree.com. Hours 10:00-18:00 (days unstated).

## 2. What it offers

Products (products.php lists 14 plus Pigments & Colours):

| Product | Own page | Notes from site |
|---|---|---|
| PVC Resin | PVC_Resin.php | Imported suspension PVC resin; grades K-57 and K-67; for pipes and fittings, profiles, packaging films; 6 listed properties (easy processability, low volatile, heat stability, uniform particle size, high bulk density and low fisheye, compatibility) |
| PVC Stabilizer (nav label "Lead Stabilizer") | PVC_Stabilizer.php | One-pack lead-based stabilizers; advantages list; applications with BIS/ASTM pipe standards |
| Tin Stabilizer | Tin_Stabilizer.php | Features list; spec: clear liquid, SG 1.16-1.18 at 25C, tin content 19.3 +/- 0.2%; applications |
| Chlorinated Paraffin Wax (CPW) | CPW.php | 97-98% chlorine description; applications (plasticizer, flame retardant, paints, lubricants) |
| Stearic Acid | Stearic_Acid.php | PVC grade; highly pure; light stability |
| Calcium Carbonate | Calcium_Carbonate.php | Mineral filler for PVC/PP/PE |
| P.E. Masterbatches | P_E_Masterbatches.php | 1000+ shades, custom colours, heavy-metal-free options, suits LDPE/LLDPE/HDPE/PPH/PPR/HIPS/ABS/GPPS/Nylon |
| Dibutyl Phthalate (DBP) | DBP.php | Plasticizer description |
| DOP (Dioctyl Phthalate), Epoxy Plasticizer, Titanium Di Oxide, P.E. Wax, Impact Modifier, Processing Aid, Pigments & Colours | none (image + name only) | Listed on products.php; no copy available |

Application areas (products.php, 10 items): PVC Pipe & Fitting, PVC Cable Compounds, Plastisol Compounds, PVC Footwear, CPVC Compounds for Pipes & Fittings (image broken on live site), PVC Flexible Tubing & Suction Hose, WPC-PVC / PVC Foam Board / Edge Banding Tapes / Laminates, Polyolefin / Engg Compound + Masterbatch, PVC Film, TPR Compound.

Industries served (15, with sub-examples, home and about): Agriculture, Appliances, Automotive, Building & Construction, Cement, Consumer Goods, Electricals & Electronics, Fibres & Filaments, Food, Furniture, HealthCare, Infrastructure, Packaging, Paint & Ink, Telecom.

Services: import, marketing, distribution; competitive pricing, value-addition services, market information; "Need Estimate? request a quote" CTA. No prices, MOQs, grades tables, datasheets/TDS/COA, certifications or brand/manufacturer names are published.

## 3. Customers

Inferred from the content (not stated outright):
- B2B buyers, not consumers: manufacturers and compounders of PVC pipes and fittings, wire and cable compounds, footwear, films, profiles, foam boards, plastisols, masterbatch users, paint/ink and cement-additive buyers.
- Primary geography: Kolkata and Eastern India (stated), "domestic and international markets" as growth aim.
- Roles: procurement managers, factory owners/production heads, purchase agents; people comparing grades and suppliers, asking for rates, bulk quantities (Stearic Acid page mentions "bulk amounts"), and reliable on-time supply.
- Intent: find a supplier for a specific grade, get a quote, call or message a sales person, confirm credibility (years in business, parent company, location). Likely mobile-heavy and WhatsApp/phone-first (typical for Indian B2B trading; unverified, confirm with owner).
- Secondary audience: job seekers (career page) and possibly lab/research buyers (one testimonial).

## 4. What the site must do (conversion actions)

1. Request a quote / enquiry for a named product (with product, grade, quantity, city fields).
2. Tap-to-call +91 98317 22083 (sticky on mobile).
3. WhatsApp enquiry (number to be confirmed by owner; none on site today).
4. Visit / get directions to the office (address + map, hours).
5. Email sales@golchhashree.com.
6. Trust-building: founded 2008, parent company, industries served, product detail depth.
7. Secondary: Careers application.

## 5. Weaknesses of the current site

Conversion and function
- Contact form and career form both have `action="#"`; nothing is submitted. Quote requests cannot actually be sent.
- Header "Need Estimate? request a quote" button is the only prominent CTA; no WhatsApp, no click-to-call on most pages.
- Product-page CTA shows 786-344-9868 but links to tel:789456123 (wrong number). Visible email in the header/footer/contact is info@golchhshree.com (misspelt domain) - mail sent there is likely lost.
- Social icons all link to "#". Gallery page says "coming soon". Footer lacks Products link.

Content and trust
- Home hero text is generic quotes about chemistry and farming plus a Dutch-language placeholder paragraph ("Toe lot sap ten europeesch ...") under "We are top industrial leader".
- Template leftovers: "chemical research / mechanical engineering / civil engineering" blocks, "Pixeden" and other placeholder partner logos (partner-01..05, one repeated), stock avatar from pixabay for testimonials.
- Testimonials (Vamsi Krishna, D. B. Ramachary, Mr. Sukalyan Bhadra) talk about lab research, purity and customized intermediates, which does not match a PVC distributor; origin should be verified with the owner before reuse.
- Product copy appears borrowed from other manufacturers ("Goldstab Organics", "Shital Industry" named on stabilizer pages), which is a credibility and copyright risk.
- Typos: "resourses", "Chemicalis", "uarantee", "Imports"/"Import" inconsistent, "DOP to Dioctyl Phthalate (DOP)", "Lead Stabilizer" vs "PVC Stabilizer", "P E Masterbatches" vs "P.E. Masterbatches". Copyright still 2022.
- No prices/enquiry hooks per product, no grades/specs tables, no datasheets, no certifications, no named customers, no days of operation, no GST/registration details.
- 7 of 15 listed products have no detail page; home product list is only 8.

UX / visual
- Purchased Bootstrap 4 template (jQuery 2.2.4, slick, wow.js, isotope, magnific-popup, 3 icon fonts) with orange accent that does not match the indigo logo.
- Product images are tiny low-quality tiles (several service-single images are only a few KB); industry icons are 80x80 pngs; "Paint & Ink" icon file is missing (404) and CPVC image missing/unreachable.
- Navigation omits Career; product pages repeat a 14-item sidebar and CTA, no breadcrumbs beyond template, no search/filter.

Mobile and speed
- Many render-blocking CSS/JS files (about 9 CSS, 11 JS), Google Fonts @import, icon fonts, carousel for hero. Measured TTFB ~1.8 s on the home page (single sample, cf-cache-status DYNAMIC, PHP pages not cached).
- No viewport issues in markup (has meta viewport) but template responsive quality and tap targets are untested; ~15 MB of originals in the asset set, mostly photographic backgrounds.

SEO
- No meta description on any page; home title is just the company name; product pages reuse generic "Products | ..." titles (PVC_Resin.php) or similar.
- No Open Graph, canonical, structured data (no LocalBusiness / Organization / Product schema). No sitemap.xml (404). robots.txt only contains Cloudflare content-signal boilerplate.
- URLs are `.php` with mixed case and underscores (`P_E_Masterbatches.php`). Images mostly lack alt text. Single H1 usage inconsistent.
- No Google Business Profile link, address not marked up.

## 6. Redesign brief

Goal: a fast, credible B2B catalogue and quote-generation site for a Kolkata PVC/chemicals distributor, mobile-first, with phone/WhatsApp/quote always one tap away.

Direction (derived from assets, not invented): use the logo's indigo (#2018a0) as the primary, near-black #282828 for text, and the logo's small orange dot (#e87818) as the single action accent (current CSS accent #ff5820 is close). Keep Montserrat (headings) / Roboto (body) or swap to a similar pair; both already in use. The strongest real imagery is the coloured masterbatch granules hero (`img/a.jpg`, 1920x850) and the factory photos (`images/home-01/about-image-0x.jpg`, `tab-content-01.jpg`); product tiles need re-shooting or replacement by the owner.

### Sitemap

1. Home `/`
2. Products `/products/` (grouped: Resins, Stabilizers, Plasticizers, Fillers and additives, Masterbatches and pigments)
3. Product detail x 8 with real copy: PVC Resin, PVC Stabilizer, Tin Stabilizer, CPW, Stearic Acid, Calcium Carbonate, P.E. Masterbatches, DBP (+ lightweight stub cards for DOP, Epoxy Plasticizer, TiO2, P.E. Wax, Impact Modifier, Processing Aid, Pigments & Colours, each ending in "Ask for this product")
4. Industries `/industries/` (15 real industries; can be one page with anchors)
5. About `/about/` (story, vision, mission, core values)
6. Contact / Request a quote `/contact/` (working form + map + address + hours)
7. Careers `/careers/`
8. Gallery: hide until the owner provides photos (currently "coming soon")

### Global elements
- Sticky mobile bar: Call (+91 98317 22083), WhatsApp (number TBC), Get a Quote.
- Header: logo, nav (Products, Industries, About, Contact, Careers), primary button "Request a quote".
- Footer: logo-white, address, hours, phone, emails (correct domain, golchhashree.com), links, "(c) 2026" (year to confirm), developer credit as owner prefers.
- Social icons only once real URLs are supplied.

### Home - section plan
1. Hero: headline from real positioning, e.g. "Polymers and industrial chemicals, imported and distributed from Kolkata" (reuses "Imports And Distribution Of Polymers And Industrial Chemicals"); sub-line "Eastern India's leading chemicals and polymers distributor since 2008"; CTAs: Request a quote / Call now / WhatsApp. Image: `img/a.jpg`.
2. Trust strip: Founded 2008; Parent company Golchha Polymers & Chemicals; Kolkata (BBD Bagh) office; 15 industries served; 14 products. (Only these facts; no invented counts.) The template counters on the live site were not verified.
3. Products: 8 featured product cards (PVC Resin, PVC Stabilizer, Tin Stabilizer, CPW, Stearic Acid, Calcium Carbonate, P.E. Masterbatches, DBP) with images from `images/*.jpg` and `service-single/*`, link to detail pages; "View all 14 products".
4. Why us: Reliability, Best Quality, Feasibility, with the real one-line descriptions ("Develop a reliable link in supply chain management", "Win confidence of customers by supplying quality products & services", "Cater to every customer, every time, anywhere and everywhere") plus the mission bullets on competitive prices, value-added services, market information.
5. Industries we serve: 15-tile grid with existing icons (`images/*.png`; recreate Paint & Ink icon, original file missing) and the sub-examples text.
6. Applications: the 10 application names with the existing `img/*.jpg` images (CPVC image needs a replacement).
7. About teaser: "Who we are" paragraph, vision/mission, `about-image-01..03.jpg`.
8. Testimonials: show only if owner confirms they are real and from customers; otherwise omit this section. Do not use the pixabay avatar.
9. Final CTA + contact: phone, emails, address, hours, embedded map, short quote form.

### Product detail template
Name, hero image, "Ask for price" button, overview paragraph (existing copy, with the foreign company names removed or corrected after owner confirmation), key features list, specification block where present (Tin Stabilizer), applications list, related products, sticky quote CTA pre-filled with the product name. Enhancement requests for the owner: grades, packaging sizes, origin/brand, datasheet PDFs.

### Contact / quote page
Fields: name, company, phone, email, product(s), quantity, city, message. Must deliver to sales@golchhashree.com (and optionally WhatsApp). Show address, hours, phone, map (Old Court House Corner, Kolkata 700001; lat/long approx 22.570181, 88.349661).

### About, Industries, Careers
- About: existing About Us copy (cleaned of typos), vision, mission, three core values (Quality Services, Reliability, Fellowship) with `img/quality-services-1.png`, `realiability-1.png`, `fellowship-1.png`.
- Industries: 15 items with sub-examples exactly as listed.
- Careers: existing application form concept with CV upload; no open roles are listed on the site, so state "send your CV" without inventing roles.

### SEO and technical plan
- Unique titles and meta descriptions per page, LocalBusiness/Organization + Product schema, Open Graph image from the logo/hero, XML sitemap, clean URLs with redirects from the old `.php` URLs, alt text, descriptive H1 per page, Google Business Profile link if one exists.
- Performance: static site, WebP/AVIF, self-hosted fonts subset, no jQuery/slick/wow, lazy-loaded images, hosted on a CDN (the domain is already behind Cloudflare).

### Open questions for the owner
1. WhatsApp number and whether 786-344-9868 or +91 98317 22083 is correct.
2. Correct email domain (golchhashree.com vs the "golchhshree" typo) and where the forms should send.
3. Working days; real social profile URLs; GST/registration details.
4. Which testimonials are genuine; any named customers or brands represented; certifications.
5. Are the stabilizer descriptions of own products or of principals (Goldstab, Shital)? Are DOP, Epoxy Plasticizer, TiO2, P.E. Wax, Impact Modifier, Processing Aid, Pigments actively stocked?
6. Product photos, factory/warehouse photos for the gallery, grades and datasheets.
7. Target geography beyond Eastern India, and whether prices may be shown.
