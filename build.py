import os, json, html
from PIL import Image
ROOT = r'C:\Users\mehul\Documents\Projects\golchhashree\site'
A = ROOT + r'\assets'
SITE = 'https://golchhashree.com'   # OWNER: confirm canonical domain
PHONE_D = '+91 98317 22083'; PHONE_T = '+919831722083'; WA = '919831722083'
ADDR = '1, Old Court House Corner, Room No. 11, 1st Floor, Kolkata - 700001'

def dim(f):
    im = Image.open(os.path.join(A, f)); return im.size
def img(f, alt, cls='', lazy=True, sizes=None, extra=''):
    w, h = dim(f)
    return f'<img src="{{R}}assets/{f}" alt="{html.escape(alt)}" width="{w}" height="{h}"{" loading=\"lazy\" decoding=\"async\"" if lazy else ""}{f" class=\"{cls}\"" if cls else ""} {extra}>'.replace('  >', '>')

# ---------------- data ----------------
P = {  # slug: (name, short, group, has_page)
 'pvc-resin': ('PVC Resin', 'Imported suspension grades K-57 and K-67', 'Resins', True),
 'pvc-stabilizer': ('PVC Stabilizer', 'Lead-based one-pack stabilizer systems', 'Stabilizers', True),
 'tin-stabilizer': ('Tin Stabilizer', 'Liquid tin stabilizer for rigid and clear PVC', 'Stabilizers', True),
 'cpw': ('Chlorinated Paraffin Wax (CPW)', 'Plasticizer and flame retardant', 'Plasticizers', True),
 'dbp': ('Dibutyl Phthalate (DBP)', 'Plasticizer for coatings and cellulose resins', 'Plasticizers', True),
 'dop': ('DOP (Dioctyl Phthalate)', 'Enquire for specs', 'Plasticizers', False),
 'epoxy-plasticizer': ('Epoxy Plasticizer', 'Enquire for specs', 'Plasticizers', False),
 'stearic-acid': ('Stearic Acid', 'PVC grade, for lubricity and thermal stability', 'Fillers and additives', True),
 'calcium-carbonate': ('Calcium Carbonate', 'Mineral filler for PVC, PP and PE', 'Fillers and additives', True),
 'titanium-dioxide': ('Titanium Dioxide', 'Enquire for specs', 'Fillers and additives', False),
 'pe-wax': ('P.E. Wax', 'Enquire for specs', 'Fillers and additives', False),
 'impact-modifier': ('Impact Modifier', 'Enquire for specs', 'Fillers and additives', False),
 'processing-aid': ('Processing Aid', 'Enquire for specs', 'Fillers and additives', False),
 'pe-masterbatches': ('P.E. Masterbatches', '1000+ shades and custom colours', 'Masterbatches and pigments', True),
 'pigments-colours': ('Pigments & Colours', 'Enquire for specs', 'Masterbatches and pigments', False),
}
GROUPS = [
 ('Resins', 'Base polymer for pipes, profiles and films.'),
 ('Stabilizers', 'Heat and light protection during PVC processing.'),
 ('Plasticizers', 'For flexible PVC compounds, coatings and resins.'),
 ('Fillers and additives', 'Fillers, lubricants and processing additives.'),
 ('Masterbatches and pigments', 'Colour for polyolefins and engineering plastics.'),
]
FEATURED = ['pvc-resin', 'pvc-stabilizer', 'tin-stabilizer', 'cpw', 'stearic-acid', 'calcium-carbonate', 'pe-masterbatches', 'dbp']

DETAIL = {
'pvc-resin': dict(
  title='PVC Resin (K-57, K-67) supplier in Kolkata',
  desc='Imported suspension PVC resin in K-57 and K-67 grades for pipes and fittings, profiles and packaging films. Request a quote from Golchhashree, Kolkata.',
  lead='Imported suspension PVC resin in several grades, for pipes and fittings, profiles and packaging films.',
  grades=['K-57', 'K-67'],
  over=['Golchhashree Polymers & Chemicals offers imported suspension PVC resin in different grades. The widely used grades are K-57 and K-67.',
        'PVC is used across construction, buildings, electronics, health care and automobiles, in products such as siding, piping, and cable and wire insulation. Because the resin sets the quality of the finished part, we supply it against the grade and application you specify.'],
  app_title='Suited to', apps=['Pipes and fittings', 'PVC profiles', 'Packaging films'],
  related=['pvc-stabilizer', 'dbp', 'calcium-carbonate'],
  owner='OWNER: add country of origin / manufacturer, packing (25 kg bags?), and grade datasheets. Confirm K-value grades actually stocked.'),
'pvc-stabilizer': dict(
  title='PVC Stabilizer (lead-based one-pack) in Kolkata',
  desc='Lead-based one-pack PVC stabilizer systems for rigid pipes, profiles, foam board, sheets and fittings. Request a quote from Golchhashree, Kolkata.',
  lead='One-pack stabilizer systems that protect PVC from heat, oxygen and ultraviolet light during processing.',
  grades=[],
  over=['PVC stabilizers prevent the degradation of polyvinyl chloride caused by heat, oxygen and ultraviolet light, mainly during processing but also in service.',
        'A one-pack system supplies the stabilizer and the lubricating waxes together, so the processor doses a single additive. Systems can be matched to the compound and the processing technology you run.'],
  app_title='Applications', apps=['Rigid pipes (ASTM D 1785, BIS 4985, BIS 12818)', 'Agriculture, casing, corrugated, plumbing and pressure pipe', 'Non-pressure, plumbing and SWR pipe (BIS 13592)', 'Conduit pipe and suction pipe', 'Door and window profiles', 'Foam board, rigid sheets and WPC sheets', 'Edge band, PVC laminates and sliding', 'Fittings, column and foam core pipes'],
  related=['tin-stabilizer', 'pvc-resin', 'stearic-acid'],
  owner='OWNER: the old page described another company\'s one-pack stabilizers and named it. Confirm whose product you supply, the lead-based range, and which BIS/ASTM references apply, then restore any manufacturer name you are permitted to use.'),
'tin-stabilizer': dict(
  title='Tin Stabilizer for PVC in Kolkata',
  desc='Liquid tin stabilizer for PVC pipes, films, profiles, hoses and medical tubing. Appearance, specific gravity and tin content listed. Quote from Golchhashree, Kolkata.',
  lead='A liquid tin stabilizer for rigid and clear PVC, with heat stability and transparency in small dosage.',
  grades=[],
  over=['Tin stabilizers are used as additives in plastics and coatings. In plastic processing they support extrusion, injection moulding and blow moulding of products such as bottles, containers and PVC cards.',
        'They hold stable chemical characteristics across processing temperatures and can be stored for a long period.'],
  app_title='Applications', apps=['CPVC pipes and fittings', 'PVC pipes and fittings', 'PVC films (calendering, shrink, rigid)', 'PVC leather cloth, hose pipes and garden pipes', 'PVC window and door profiles', 'Medical tubing, food-grade blister trays and PVC toys'],
  related=['pvc-stabilizer', 'pvc-resin', 'dbp'],
  owner='OWNER: old page was written about another company\'s tin stabilizer ("99% pure" claim removed). Confirm the specification below matches the grade you supply (source showed "19.3 + 0.2%", read here as plus or minus) and add the manufacturer if permitted. Food-contact claim needs a certificate before it is promoted.'),
'cpw': dict(
  title='Chlorinated Paraffin Wax (CPW) in Kolkata',
  desc='Chlorinated paraffin wax (CPW) as plasticizer and flame retardant for PVC compounds, cables, footwear, paints and lubricants. Quote from Golchhashree.',
  lead='Chlorinated paraffin wax for PVC compounds, flame-retardant treatments, paints and lubricants.',
  grades=[],
  over=['Chlorinated paraffins are carbon-chain hydrocarbons that have been chlorinated. They are produced by chlorinating paraffin fractions obtained from petroleum distillation.',
        'The three common commercial feedstocks are paraffins with carbon numbers of C10-13 (short chain), C14-17 (intermediate chain) and C18-30 (long chain).'],
  app_title='Applications', apps=['Plasticizer in PVC compounds for wires and cables, footwear and toys', 'PVC tubing for irrigation, gardening and industrial use', 'PVC flooring, film and sheets, rexine, cloth coating', 'Rubber products such as V belts', 'Flame retardant for impregnating textiles and fabrics', 'Fire-proof paints', 'Adhesives, sealants and caulks', 'Lubricants for automotive and metalworking operations'],
  related=['dbp', 'pvc-resin', 'pvc-stabilizer'],
  owner='OWNER: the old page stated "97% to 98% chlorines". That figure is not typical for CPW, so it was removed. Add the chlorine percentage, chain length and viscosity of the grades you actually supply.'),
'stearic-acid': dict(
  title='PVC Grade Stearic Acid supplier in Kolkata',
  desc='PVC grade stearic acid for lubricity, thermal and light stability in PVC pipes and profiles. Bulk quantities, quote from Golchhashree, Kolkata.',
  lead='PVC grade stearic acid, a white waxy solid used in PVC processing, available in bulk quantities.',
  grades=[],
  over=['Stearic acid (octadecanoic acid) is a naturally occurring long-chain fatty acid. In PVC it eases processing into different shapes and contributes thermal stability, lubricity and strength to pipes and other structures.',
        'It appears as a white waxy solid and dissolves in alkyl acetates and alcohols. We supply it in bulk quantities.'],
  app_title='', apps=[],
  related=['pvc-stabilizer', 'pvc-resin', 'calcium-carbonate'],
  owner='OWNER: add grade (single, double or triple pressed?), origin, melting point, acid value and packing size.'),
'calcium-carbonate': dict(
  title='Calcium Carbonate filler for plastics, Kolkata',
  desc='Calcium carbonate mineral filler for PVC, polypropylene and polyethylene compounds, wire and cable. Request a quote from Golchhashree, Kolkata.',
  lead='A mineral filler for PVC, polypropylene and polyethylene compounds.',
  grades=[],
  over=['Calcium carbonate (CaCO3) is one of the most widely used mineral fillers in plastics, particularly in styrenic polymers and polyolefins. It is available worldwide and is not hard to grind, which makes it one of the most economical ingredients in a compound.',
        'Used as an additive it can improve gloss, opacity and clarity. When properly dispersed, nano-size particles can also raise the impact strength and flexural modulus of similar plastics.',
        'It can be added to many thermoplastic resins. Polypropylene compounds are often filled with it to increase rigidity at high temperatures. In low-density polyethylene it is used to improve flexibility for wire and cable, and in wrapping and bundling rope.'],
  app_title='', apps=[],
  related=['pvc-resin', 'pe-masterbatches', 'stearic-acid'],
  owner='OWNER: add particle size (mesh or micron), coated or uncoated, whiteness, origin and packing. The old copy contained a stray "Rephrase" instruction and unclear claims; they were rewritten, please verify.'),
'pe-masterbatches': dict(
  title='P.E. Masterbatches, 1000+ shades, Kolkata',
  desc='Colour masterbatches for LDPE, LLDPE, HDPE, PP, HIPS, ABS, GPPS and nylon. Custom shades, 1000+ shade database, heavy-metal-free options. Quote from Golchhashree.',
  lead='Colour masterbatches with a database of more than 1000 shades, plus custom colour matching.',
  grades=[],
  over=['Our masterbatches are made through a controlled process with quality control, to keep supply consistent. Good dispersion of the colourants makes them suitable for applications such as thin film and nonwovens.',
        'Apart from custom-made colour shades, we have a database of more than 1000 shades to choose from. Heavy-metal-free colour masterbatches with high fastness can be offered for demanding applications.'],
  app_title='', apps=[],
  related=['pigments-colours', 'calcium-carbonate', 'titanium-dioxide'],
  owner='OWNER: confirm whether masterbatches are made by you or sourced, the carrier resins, let-down ratios and minimum order quantity. Old copy said "Our Master Batches are made", keep only if true.'),
'dbp': dict(
  title='Dibutyl Phthalate (DBP) plasticizer, Kolkata',
  desc='DBP (dibutyl phthalate) plasticizer for protective coatings based on cellulose acetate, ethyl cellulose and vinyl polymers. Quote from Golchhashree, Kolkata.',
  lead='A low-cost plasticizer for cellulose nitrate and coatings based on cellulose acetate, ethyl cellulose and vinyl polymers.',
  grades=[],
  over=['DBP is an almost colourless, oily liquid with little or no odour (or a slight ester odour), free of foreign matter. It is insoluble in water but miscible with organic solvents.',
        'It is an excellent low-cost plasticizer for cellulose nitrate, with a lower specific gravity and lower freezing point. It is used effectively in protective coatings based on cellulose acetate, ethyl cellulose and vinyl polymers.'],
  app_title='', apps=[],
  related=['dop', 'epoxy-plasticizer', 'cpw'],
  owner='OWNER: add purity, density, packing (drum size) and origin.'),
}

# Spec rows: only facts present in source/html. gap = what to ask the owner for.
SPEC = {
 'pvc-resin': ([('Type', 'Imported suspension PVC resin'), ('Grades', 'K-57, K-67'), ('Processability', 'Easy'), ('Volatile content', 'Low'), ('Heat stability', 'Excellent'), ('Particle size', 'Uniform'), ('Bulk density', 'High'), ('Fisheye count', 'Low'), ('Compatibility', 'With plasticizers and stabilizers')],
   'K-value range, bulk density and volatile content figures', ['Grades', 'Type', 'Heat stability']),
 'pvc-stabilizer': ([('Type', 'Lead-based, one-pack system'), ('Supplied as', 'Stabilizer and lubricating waxes together'), ('Output', 'Higher, which lowers processing cost'), ('Finish', 'Superior gloss'), ('Wall thickness', 'Uniform, so fewer rejections and less wastage'), ('Equipment wear', 'Longer life of screw and barrel'), ('Consistency', 'Steady impact strength and pressure test results')],
   'Composition, lead content and recommended dosage', ['Type', 'Output', 'Finish']),
 'tin-stabilizer': ([('Appearance', 'Clear liquid'), ('Specific gravity at 25 \u00b0C', '1.16 to 1.18'), ('Tin content', '19.3 \u00b1 0.2%'), ('Dynamic heat stability', 'Superior'), ('Transparency and weatherability', 'Outstanding'), ('Early colour hold', 'Excellent')],
   'Packing, shelf life and certificates', ['Appearance', 'Specific gravity at 25 \u00b0C', 'Tin content']),
 'cpw': ([('Type', 'Chlorinated paraffin wax'), ('Made by', 'Chlorinating paraffin fractions from petroleum distillation'), ('Short chain feedstock', 'C10-13'), ('Intermediate chain feedstock', 'C14-17'), ('Long chain feedstock', 'C18-30')],
   'Chlorine content, viscosity and the grade supplied', ['Type', 'Short chain feedstock', 'Long chain feedstock']),
 'stearic-acid': ([('Chemical name', 'Octadecanoic acid'), ('Grade', 'PVC grade'), ('Appearance', 'White waxy solid'), ('Solubility', 'Alkyl acetates and alcohols'), ('Purity', 'Highly pure'), ('Light stability', 'Good, in PVC products'), ('Supply', 'Bulk quantities')],
   'Melting point, acid value and packing size', ['Grade', 'Appearance', 'Supply']),
 'calcium-carbonate': ([('Chemical formula', 'CaCO3'), ('Type', 'Mineral filler'), ('Used in', 'PVC, polypropylene and polyethylene compounds'), ('As an additive', 'Can improve gloss, opacity and clarity')],
   'Particle size, coating, whiteness and packing', ['Chemical formula', 'Type', 'Used in']),
 'pe-masterbatches': ([('Shade database', '1000+ shades'), ('Custom colours', 'Made to order'), ('Heavy-metal-free', 'Available, with high fastness'), ('Suitable polymers', 'LDPE, LLDPE, HDPE, PPH, PPR, HIPS, ABS, GPPS, nylon'), ('Dispersion', 'Good; suits thin film and nonwovens')],
   'Carrier resin, let-down ratio and minimum order', ['Shade database', 'Custom colours', 'Heavy-metal-free']),
 'dbp': ([('Appearance', 'Almost colourless, oily liquid'), ('Odour', 'Little or none, or a slight ester odour'), ('Water', 'Insoluble'), ('Organic solvents', 'Miscible'), ('Used in', 'Coatings based on cellulose nitrate, cellulose acetate, ethyl cellulose and vinyl polymers')],
   'Purity, density and drum size', ['Appearance', 'Water', 'Organic solvents']),
}

import re
_NUM = re.compile(r'(ASTM D \d+|BIS \d+|K-\d+|C\d+-\d+|(?<![A-Za-z])\d[\d.]*(?: ?\u00b1 ?\d[\d.]*)?(?: ?%| ?\u00b0C)?\+?)')
def num(text):
    """Escape text and wrap numeric tokens (grades, standards, measurements) in the mono register."""
    return _NUM.sub(r'<span class="num">\1</span>', html.escape(text))

INDUSTRIES = [
 ('agriculture', 'Agriculture', 'Rigid pipes and fittings, flexible tubes, hoses'),
 ('appliances', 'Appliances', 'White goods, kitchen products'),
 ('automotive', 'Automotive', 'Injection moulded products, compounders'),
 ('building', 'Building & Construction', 'Doors, windows, partitions, floor and wall coverings'),
 ('cement', 'Cement', 'Speciality chemicals and cement grinding aid'),
 ('consumer', 'Consumer Goods', 'Toys, sports goods, footwear, household goods'),
 ('electrical', 'Electricals & Electronics', 'Wires, cables, electrical conduits'),
 ('fibres', 'Fibres & Filaments', 'Nonwoven, industrial filaments, cosmetic filaments'),
 ('food', 'Food', 'Films, containers'),
 ('furniture', 'Furniture', 'Injection moulded chairs and tables'),
 ('healthcare', 'HealthCare', 'Blood bags, tubing, heart catheters, IV fluid bags'),
 ('infrastructure', 'Infrastructure', 'Pipes, geotextiles'),
 ('packaging', 'Packaging', 'Bottles and containers, blister packaging, films, woven sacks, bulk packaging'),
 (None, 'Paint & Ink', 'Ask us which products suit your formulation.'),
 ('telecom', 'Telecom', 'Telecom ducts, cables and wire, electronic devices'),
]
APPS = [
 ('pipe-fitting', 'PVC Pipe & Fitting'), ('cable', 'PVC Cable Compounds'), ('plastisol', 'Plastisol Compounds'),
 ('footwear', 'PVC Footwear'), (None, 'CPVC Compounds for Pipes & Fittings'), ('tubing', 'PVC Flexible Tubing & Suction Hose'),
 ('foam-board', 'WPC-PVC, PVC Foam Board, Edge Banding Tapes, Laminates'), ('polyolefin', 'Polyolefin / Engg Compound + Masterbatch'),
 ('film', 'PVC Film'), ('tpr', 'TPR Compound'),
]

# ---------------- shared pieces ----------------
def logo(cls='', white=False):
    if white: return '<img src="{R}assets/logo-white.png" alt="Golchhashree Polymers &amp; Chemicals" width="436" height="187">'
    return ('<picture><source media="(prefers-color-scheme: dark)" srcset="{R}assets/logo-white.png">'
            '<img src="{R}assets/logo.png" alt="Golchhashree Polymers &amp; Chemicals" width="436" height="187"></picture>')

NAV = [('products/', 'Products'), ('industries/', 'Industries'), ('about/', 'About'), ('contact/', 'Contact')]

def header(cur):
    links = ''.join(f'<a href="{{R}}{h}"{" aria-current=\"page\"" if cur==h else ""}>{t}</a>' for h, t in NAV)
    mlinks = ''.join(f'<a href="{{R}}{h}">{t}</a>' for h, t in NAV)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="{{R}}" aria-label="Golchhashree Polymers &amp; Chemicals, home">{logo()}</a>
    <nav class="nav" aria-label="Main">{links}</nav>
    <a class="hdr-tel" href="tel:{PHONE_T}" aria-label="Call {PHONE_D}"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h3.5l1.8 4.5-2.2 1.4a11 11 0 0 0 5 5l1.4-2.2L19 14.5V18a1.5 1.5 0 0 1-1.6 1.5C10.7 19 5 13.3 4.5 6.6A1.5 1.5 0 0 1 5 4z"/></svg><span class="num">{PHONE_D}</span></a>
    <a class="btn btn-primary btn-sm hdr-quote" href="{{R}}contact/#quote">Request a quote</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mobile-nav">Menu</button>
  </div>
  <nav class="mobile-nav" id="mobile-nav" aria-label="Mobile">{mlinks}<a class="mnav-tel" href="tel:{PHONE_T}">Call <span class="num">{PHONE_D}</span></a><a class="btn btn-primary" href="{{R}}contact/#quote">Request a quote</a></nav>
</header>"""

def footer(dock=True):
    d = '<div class="dock"><a class="btn btn-primary" href="{R}contact/#quote">Request a quote</a></div>' if dock else ''
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        {logo(white=True)}
        <p class="about">Importer and distributor of polymers and industrial chemicals. Kolkata, since 2008. Parent company: Golchha Polymers &amp; Chemicals.</p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="tel:{PHONE_T}">{PHONE_D}</a></li>
          <li><a href="mailto:sales@golchhashree.com">sales@golchhashree.com</a></li>
          <li><a href="mailto:info@golchhashree.com">info@golchhashree.com</a></li>
          <li>Office hours 10:00 to 18:00</li>
        </ul>
      </div>
      <div>
        <h2>Office</h2>
        <address>1, Old Court House Corner,<br>Room No. 11, 1st Floor,<br>Kolkata - 700001</address>
      </div>
      <div>
        <h2>Site</h2>
        <ul>
          <li><a href="{{R}}products/">Products</a></li>
          <li><a href="{{R}}industries/">Industries</a></li>
          <li><a href="{{R}}about/">About</a></li>
          <li><a href="{{R}}about/#careers">Careers</a></li>
          <li><a href="{{R}}contact/">Contact</a></li>
        </ul>
      </div>
    </div>
    <p class="legal">&copy; 2026 Golchhashree Polymers &amp; Chemicals. All rights reserved.</p>
    <!-- OWNER: confirm copyright year, add GST/registration details if you want them shown, and add social links only once real profile URLs exist. Developer credit omitted; add back if desired. -->
    <!-- OWNER: the floating WhatsApp bubble was removed to cut clutter. WhatsApp is still offered on the contact page and after the quote form; confirm the number is on WhatsApp before launch. -->
  </div>
</footer>
{d}
<script src="{{R}}assets/main.js" defer></script>"""

def quote_form(compact=False, product=None, band=True):
    prods = json.dumps([[s, v[0]] for s, v in P.items()], ensure_ascii=False)
    inds = json.dumps([i[1] for i in INDUSTRIES], ensure_ascii=False)
    esc = lambda j: html.escape(j, quote=True)
    return f'''<div class="form wz" id="quote" data-products="{esc(prods)}" data-industries="{esc(inds)}" data-phone="{PHONE_D}" data-phone-t="{PHONE_T}" data-wa="{WA}">
  <div class="wz-basic">
    <h2 class="wz-basic-h">Send your requirement</h2>
    <form action="mailto:sales@golchhashree.com?subject=Quote%20request%20from%20the%20website" method="post" enctype="text/plain">
      <div class="field"><label for="b-need">Products and monthly quantity <span class="req" aria-hidden="true">*</span></label><textarea id="b-need" name="Products and quantity" rows="3" required></textarea></div>
      <div class="field"><label for="b-name">Your name <span class="req" aria-hidden="true">*</span></label><input id="b-name" name="Name" type="text" autocomplete="name" required></div>
      <div class="field"><label for="b-phone">Phone <span class="req" aria-hidden="true">*</span></label><input id="b-phone" name="Phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
      <button class="btn btn-primary" type="submit">Prepare quote email</button>
    </form>
    <p class="fine">Or call <a class="num" href="tel:{PHONE_T}">{PHONE_D}</a> or <a href="https://wa.me/{WA}?text=Hello%2C%20I%20would%20like%20a%20quote." rel="noopener">message us on WhatsApp</a>.</p>
  </div>
</div>'''

def quote_band(product=None, h='Need a quote?'):
    href = '{R}contact/' + (f'?product={product}' if product else '') + '#quote'
    return f"""<section class="cta-sec" id="quote-band" aria-labelledby="qb-h">
  <div class="wrap">
    <div class="cta-card">
      <div>
        <h2 id="qb-h">{h}</h2>
        <p>Tell us the product, quantity and city. We reply with availability and rates.</p>
      </div>
      <div class="cta-actions">
        <a class="btn btn-primary" href="{href}">Request a quote</a>
        <a class="cta-tel" href="tel:{PHONE_T}">Or call {PHONE_D}</a>
      </div>
    </div>
  </div>
</section>"""

ORG = {
 "@type": ["LocalBusiness", "Organization"],
 "@id": SITE + "/#org",
 "name": "Golchhashree Polymers & Chemicals",
 "alternateName": "GPCL",
 "url": SITE + "/",
 "logo": SITE + "/assets/logo.png",
 "image": SITE + "/assets/og.jpg",
 "description": "Importer, marketer and distributor of PVC resin, stabilizers, plasticizers, fillers, masterbatches and other polymers and industrial chemicals in Kolkata, India.",
 "telephone": PHONE_T,
 "email": "sales@golchhashree.com",
 "foundingDate": "2008",
 "parentOrganization": {"@type": "Organization", "name": "Golchha Polymers & Chemicals"},
 "address": {"@type": "PostalAddress", "streetAddress": "1, Old Court House Corner, Room No. 11, 1st Floor", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "postalCode": "700001", "addressCountry": "IN"},
 "geo": {"@type": "GeoCoordinates", "latitude": 22.570181, "longitude": 88.349661},
 "areaServed": ["Eastern India", "India"],
 "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": PHONE_T, "email": "sales@golchhashree.com", "availableLanguage": ["English", "Hindi", "Bengali"]}]
}
# OWNER: opening days not stated on old site (only 10:00-18:00), so openingHoursSpecification is omitted. Languages assumed, confirm.

def page(path, title, desc, body, cur='', jsonld=None, og_type='website', extra_head=''):
    depth = path.count('/')
    R = '../' * depth if depth else './'
    if depth == 0: R = ''
    url = SITE + '/' + path
    graph = [ORG] + (jsonld or [])
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#2018a0">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Golchhashree Polymers &amp; Chemicals">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{{R}}assets/favicon.png" type="image/png">
<link rel="preload" href="{{R}}assets/fonts/archivo-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{{R}}assets/style.css">
<script>document.documentElement.classList.add('js')</script>
{extra_head}<script type="application/ld+json">
{ld}
</script>
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer(dock=cur != 'contact/')}
</body>
</html>
'''
    doc = doc.replace('{R}', R)
    out = os.path.join(ROOT, *path.split('/')) if path else ROOT
    if path.endswith('.html'):
        fn = out
    else:
        fn = os.path.join(out, 'index.html')
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, 'w', encoding='utf-8', newline='\n').write(doc)

def pcard(slug, big=False, depth_prefix='{R}'):
    name, short, grp, has = P[slug]
    f = f'tile-{slug}.webp'
    if has:
        href = f'{depth_prefix}products/{slug}/'; go = 'View details'; cls = 'pcard'
    else:
        href = f'{depth_prefix}contact/?product={slug}#quote'; go = 'Enquire for specs'; cls = 'pcard stub'
    desc = short if has else 'Available on enquiry.'
    return f"""<a class="{cls}" href="{href}">
  <div class="ph">{img(f, name + ' product sample')}</div>
  <div class="pb"><h3>{html.escape(name)}</h3><p>{html.escape(desc)}</p><span class="go">{go}</span></div>
</a>"""

def ind_icon(f, name, cls=''):
    if f:
        return img(f'ind-{f}.png', '', lazy=True).replace('alt=""', 'alt="" aria-hidden="true"') if False else img(f'ind-{f}.png', '')
    return ('<span class="ind-svg" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3.5c3 3.8 5.5 6.6 5.5 10a5.5 5.5 0 0 1-11 0c0-3.4 2.5-6.2 5.5-10z"/></svg></span>'
            '<!-- OWNER: icon file for Paint & Ink was missing on the old site; a neutral drop is used until you supply one -->')

# ---------------- HOME ----------------
def home():
    cards = ''.join(pcard(s) for s in FEATURED)
    inds = ''.join(f'<li><a href="{{R}}industries/#{f or "paint-ink"}">{ind_icon(f, n)}<span>{html.escape(n)}</span></a></li>' for f, n, _ in INDUSTRIES)
    body = f"""
<section class="hero">
  <div class="wrap">
    <div class="stage">
      <div class="hero-copy">
        <h1>PVC resin and polymer chemicals for Eastern India</h1>
        <p class="lead">Imported PVC resin, stabilizers, plasticizers and masterbatches, supplied from Kolkata since 2008.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="{{R}}contact/#quote">Request a quote</a>
          <a class="link-arrow" href="{{R}}products/">Browse products</a>
        </div>
      </div>
      <div class="hero-media">
        {img('hero-pvc-resin.webp', 'White PVC resin powder pouring into a shallow blue dish', lazy=False, extra='fetchpriority="high"')}
      </div>
      <a class="tag" href="{{R}}products/pvc-resin/" aria-label="PVC resin, imported suspension grades K-57 and K-67"><small>Imported suspension PVC resin</small><b><span>K-57</span><span>K-67</span></b></a>
    </div>
  </div>
</section>

<section aria-labelledby="h-prod">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-prod">Products</h2><p>Our main lines for PVC and polymer processors.</p></div>
    <div class="prod-grid lead-first">{cards}</div>
    <p class="more"><a class="link-arrow" href="{{R}}products/">View all 15 products</a></p>
  </div>
</section>

<section class="tinted" aria-labelledby="h-ind">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-ind">Industries we serve</h2></div>
    <ul class="chips-row">{inds}</ul>
  </div>
</section>

<section class="about-sec" aria-labelledby="h-about">
  <div class="wrap">
    <div class="sec-head"><h2 id="h-about">About us</h2><p>Imported PVC resin, stabilizers, plasticizers and masterbatches, supplied from Kolkata since 2008.</p></div>
    <dl class="facts-strip">
      <div><dt>Founded in Kolkata</dt><dd class="num">2008</dd></div>
      <div><dt>Product lines</dt><dd class="num">15</dd></div>
      <div><dt>Industries served</dt><dd class="num">15</dd></div>
    </dl>
  </div>
</section>

<section aria-labelledby="h-why">
  <div class="wrap why">
    <div><h2 id="h-why">Why manufacturers buy from us</h2></div>
    <div class="why-list">
      <div><h3>Reliable supply</h3><p>A dependable link in your supply chain.</p></div>
      <div><h3>Consistent quality</h3><p>Quality products and service that earn your confidence.</p></div>
      <div><h3>Fair prices, current information</h3><p>Competitive rates, value-addition services and up-to-date market information.</p></div>
    </div>
  </div>
</section>
<!-- OWNER: Testimonials from the old site were removed (they described lab research, not PVC supply, and used a stock avatar). Send 2-3 genuine customer quotes with name, role and company to add them back. -->
{quote_band()}
"""
    page('', 'Golchhashree Polymers & Chemicals | PVC resin and polymer chemicals, Kolkata',
         'Kolkata importer and distributor of PVC resin, stabilizers, CPW, stearic acid, calcium carbonate, masterbatches and DBP for manufacturers across Eastern India. Request a quote.',
         body, cur='')

# ---------------- PRODUCTS INDEX ----------------
def products_index():
    docs = [s for s, v in P.items() if v[3]]
    enq = [s for s, v in P.items() if not v[3]]
    cards = ''.join(pcard(s) for s in docs)
    rows = ''.join(f'<tr><th scope="row">{html.escape(P[s][0])}</th><td>{html.escape(P[s][2])}</td><td><a class="link-arrow" href="{{R}}contact/?product={s}#quote">Enquire</a></td></tr>' for s in enq)
    body = f'''
<div class="wrap page-title">
  <div class="crumbs"><ol><li><a href="{{R}}">Home</a></li><li aria-current="page">Products</li></ol></div>
  <h1>Products</h1>
  <p class="lead">Fifteen product lines for PVC and polymer processors. Eight have full details. For the rest, ask and we send specs and rates.</p>
</div>
<section class="flush" aria-labelledby="h-doc"><div class="wrap">
  <h2 id="h-doc" class="h-sub">Products with full details</h2>
  <div class="prod-grid">{cards}</div>
</div></section>
<section class="flush" aria-labelledby="h-enq"><div class="wrap">
  <h2 id="h-enq" class="h-sub">Also available on enquiry</h2>
  <p class="muted narrow enq-lead">No datasheet online yet. Ask and we send specifications and rates.</p>
  <div class="enq-wrap"><table class="enq"><thead><tr><th scope="col">Product</th><th scope="col">Category</th><th scope="col"><span class="sr">Action</span></th></tr></thead><tbody>{rows}</tbody></table></div>
<!-- OWNER: confirm DOP, Epoxy Plasticizer, Titanium Dioxide, P.E. Wax, Impact Modifier, Processing Aid and Pigments & Colours are actively stocked. They have no copy yet, so the table shows category only. Replace "Category" with a one-line verified use for each, and add grades, packing and datasheets when available. -->
</div></section>
{quote_band(h='Not sure which grade you need?')}
'''
    lds = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": SITE + "/products/"}]}]
    page('products/', 'Products | PVC resin, stabilizers, plasticizers, masterbatches | Golchhashree',
         'Browse 15 polymer and chemical product lines from Golchhashree, Kolkata: PVC resin, lead and tin stabilizers, CPW, DBP, DOP, stearic acid, calcium carbonate and masterbatches.',
         body, cur='products/', jsonld=lds)

# ---------------- PRODUCT DETAIL ----------------
def product_page(slug):
    d = DETAIL[slug]; name = P[slug][0]
    hf = f'hero-{slug}.webp'
    hero = img(hf, f'{name} product photograph', cls='pd-hero', lazy=False)
    grades = ('<div class="grades" aria-label="Grades">' + ''.join(f'<span class="num">{g}</span>' for g in d['grades']) + '</div>') if d['grades'] else ''
    over = ''.join(f'<p>{html.escape(t)}</p>' for t in d['over'])
    rows_, gap, keys = SPEC[slug]
    ds = f'{{R}}contact/?product={slug}&amp;type=datasheet#quote'
    trs = ''.join(f'<tr><th scope="row">{html.escape(k)}</th><td>{num(v)}</td></tr>' for k, v in rows_)
    trs += f'<tr class="gap"><th scope="row">Further specifications</th><td>Specs on request. <a href="{ds}">Request datasheet</a><!-- OWNER: add {html.escape(gap)}. Replace this row with real values. --></td></tr>'
    sections = f'<section><h2>Overview</h2>{over}</section>'
    sections += f'<section><h2>Specifications</h2><div class="spec-wrap"><table class="spec-table"><thead><tr><th scope="col">Property</th><th scope="col">Value</th></tr></thead><tbody>{trs}</tbody></table></div></section>'
    if d['apps']:
        sections += f'<section><h2>{html.escape(d["app_title"])}</h2><ul class="app-list">' + ''.join(f'<li>{num(x)}</li>' for x in d['apps']) + '</ul></section>'
    sections += '''<section><h2>What to include in your enquiry</h2>
<p>We quote faster when we know the details below. Datasheets and packing information are available on request.</p>
<ul class="need"><li>Grade or specification you use today</li><li>Quantity and how often you buy</li><li>Delivery city</li><li>The product you make with it</li></ul></section>'''
    rel = ''.join(pcard(s) for s in d['related'])
    lookup = dict(rows_)
    facts = ''.join(f'<div><dt>{html.escape(k)}</dt><dd>{num(lookup[k])}</dd></div>' for k in keys)
    body = f'''
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="{{R}}">Home</a></li><li><a href="{{R}}products/">Products</a></li><li aria-current="page">{html.escape(name)}</li></ol></nav>
  <div class="pd-head">
    <div class="pd-intro"><h1>{html.escape(name)}</h1><p class="lead">{html.escape(d['lead'])}</p>{grades}<div class="pd-quick"><a class="btn btn-primary btn-sm" href="{{R}}contact/?product={slug}#quote">Request a quote</a><a class="link-arrow" href="{ds}">Request datasheet</a></div></div>
    <div class="pd-fig">{hero}</div>
  </div>
  <div class="pd-grid">
    <div class="pd-main">{sections}
      <section><h2>Related products</h2><div class="related">{rel}</div></section>
    </div>
    <aside class="aside" aria-label="Quote and datasheet">
      <div class="card">
        <h2>{html.escape(name)}</h2>
        <dl class="facts">{facts}</dl>
        <a class="btn btn-primary" href="{{R}}contact/?product={slug}#quote">Request a quote</a>
        <a class="btn btn-ghost" href="{ds}">Request datasheet</a>
        <p class="mini">Or call <a class="num" href="tel:{PHONE_T}">{PHONE_D}</a></p>
      </div>
    </aside>
  </div>
</div>
<!-- {d['owner']} -->
'''
    lds = [
      {"@type": "Product", "name": name, "description": d['desc'], "image": SITE + "/assets/" + hf, "category": P[slug][2],
       "brand": {"@id": SITE + "/#org"}, "url": SITE + f"/products/{slug}/"},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Products", "item": SITE + "/products/"},
        {"@type": "ListItem", "position": 3, "name": name, "item": SITE + f"/products/{slug}/"}]}]
    page(f'products/{slug}/', d['title'] + ' | Golchhashree', d['desc'], body, cur='products/', jsonld=lds)

# ---------------- INDUSTRIES ----------------
def industries():
    items = ''.join(f'<li class="ind-item" id="{(f or "paint-ink")}">{ind_icon(f, n)}<div><h3>{html.escape(n)}</h3><p>{html.escape(s)}</p></div></li>' for f, n, s in INDUSTRIES)
    apps = ''
    for f, n in APPS:
        if f: apps += f'<div class="acard">{img(f"app-{f}.webp", n)}<h3>{html.escape(n)}</h3></div>'
        else: apps += f'<div class="acard txt"><div class="tx" aria-hidden="true">CPVC</div><h3>{html.escape(n)}</h3></div><!-- OWNER: the CPVC image was broken on the old site, supply a photo to replace this typographic card -->'
    body = f'''
<div class="wrap page-title">
  <div class="crumbs"><ol><li><a href="{{R}}">Home</a></li><li aria-current="page">Industries</li></ol></div>
  <h1>Industries and applications</h1>
  <p class="lead">Polymers and chemicals that go into pipes, cables, footwear, films, packaging and more.</p>
</div>
<section class="flush" aria-labelledby="h-i"><div class="wrap">
  <h2 id="h-i" class="h-sub">Industries served</h2>
  <ul class="ind-list">{items}</ul>
</div></section>
<section class="flush" aria-labelledby="h-a"><div class="wrap">
  <h2 id="h-a" class="h-sub">PVC and polyolefin applications</h2>
  <div class="app-grid">{apps}</div>
</div></section>
{quote_band(h='Tell us what you make')}
'''
    lds = [{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Industries", "item": SITE + "/industries/"}]}]
    page('industries/', 'Industries and applications | Golchhashree Polymers & Chemicals',
         'Polymers and chemicals for 15 industries: agriculture, automotive, building, cables, packaging, healthcare, telecom and more. PVC pipe, cable, footwear, film and masterbatch applications.',
         body, cur='industries/', jsonld=lds)

# ---------------- ABOUT ----------------
def about():
    body = f'''
<div class="wrap page-title">
  <div class="crumbs"><ol><li><a href="{{R}}">Home</a></li><li aria-current="page">About</li></ol></div>
  <h1>About Golchhashree Polymers &amp; Chemicals</h1>
  <p class="lead">One of Eastern India's leading chemicals and polymers distributors, based in Kolkata.</p>
</div>
<section class="flush"><div class="wrap split">
  <div class="prose">
    <p>Golchhashree Polymers &amp; Chemicals is a chemical distribution and trading company in Kolkata, founded in 2008. It is a one-stop source for PVC needs. Our parent company, Golchha Polymers &amp; Chemicals, has been in this business for more than a decade.</p>
    <p>We are engaged in the import, marketing and distribution of industrial chemicals and polymers, and we have been at the forefront of a constantly evolving polymer market.</p>
    <p>Our biggest assets are a team of dedicated and qualified professionals committed to excellence and continuous improvement. Our management offers years of experience and holds to one philosophy: we all report to our customer, whose needs and direction lead us to continued success.</p>
    <p>The company is poised for further growth and expansion as we increase our client base locally and nationally.</p>
    <!-- OWNER: home page said "domestic and international markets", about page said "locally and nationally". Confirm which is current. Add team, warehouse and office photos when available (gallery was empty, so it was dropped). -->
  </div>
  <div class="card">
    <h2>At a glance</h2>
    <dl class="contact-list">
      <div><dt>Founded</dt><dd>2008, Kolkata</dd></div>
      <div><dt>Parent company</dt><dd>Golchha Polymers &amp; Chemicals</dd></div>
      <div><dt>Business</dt><dd>Import, marketing and distribution of polymers and industrial chemicals</dd></div>
      <div><dt>Office</dt><dd>{ADDR}</dd></div>
    </dl>
  </div>
</div></section>
<section class="tinted" aria-labelledby="h-vm"><div class="wrap">
  <div class="duo">
    <div><h2 id="h-vm">Vision</h2><p>To keep innovating, taking the vision of our forefathers further each day, creating great business value for our customers and lasting relationships through high quality services.</p></div>
    <div><h2>Mission</h2><p>Grow 20% to 25% year on year irrespective of market conditions. Enhance customer experience with competitive prices, value-addition services and up-to-date market information. Build a diverse and creative team to have a positive impact on social communities.</p></div>
  </div>
</div></section>
<section aria-labelledby="h-cv"><div class="wrap">
  <div class="sec-head"><h2 id="h-cv">Core values</h2></div>
  <div class="values">
    <div><h3>Quality services</h3><p>We are committed to making sure our products and services conform to quality standards, to deliver quality and efficiency.</p></div>
    <div><h3>Reliability</h3><p>Our specialists aim to deliver the most dependable products and services across diverse industries.</p></div>
    <div><h3>Fellowship</h3><p>We develop business processes that help us build a strong and long-lasting enterprise.</p></div>
  </div>
</div></section>
<section id="careers" aria-labelledby="h-car"><div class="wrap split even">
  <div><h2 id="h-car" class="h-sub">Careers</h2>
  <p class="muted narrow">We do not list open roles at the moment. If you would like to work with us, email your CV and the role you are interested in.</p></div>
  <div class="career-act"><a class="btn btn-ghost" href="mailto:info@golchhashree.com?subject=Career%20enquiry">Email your CV to info@golchhashree.com</a></div>
  <!-- OWNER: no open roles were listed. Add roles here when hiring. The old career form was not connected to anything, so it was replaced with an email link. -->
</div></section>
{quote_band()}
'''
    lds = [{"@type": "AboutPage", "name": "About Golchhashree Polymers & Chemicals", "url": SITE + "/about/"}]
    page('about/', 'About us | Golchhashree Polymers & Chemicals, Kolkata',
         'Kolkata chemicals and polymers distributor founded in 2008. Parent company Golchha Polymers & Chemicals. Our vision, mission and core values.',
         body, cur='about/', jsonld=lds)

# ---------------- CONTACT ----------------
def contact():
    body = f'''
<div class="wrap page-title">
  <div class="crumbs"><ol><li><a href="{{R}}">Home</a></li><li aria-current="page">Contact</li></ol></div>
  <h1>Request a quote</h1>
  <p class="lead">Answer a few quick questions, tap to choose. We reply with availability and rates.</p>
</div>
<section class="flush"><div class="wrap split">
  <div>{quote_form(compact=False)}</div>
  <div>
    <div class="card office-card">
      <h2>Office and contact</h2>
      <dl class="contact-list">
        <div><dt>Address</dt><dd><address>1, Old Court House Corner,<br>Room No. 11, 1st Floor,<br>Kolkata - 700001</address><span class="loc">Near BBD Bagh, central Kolkata</span></dd></div>
        <div><dt>Hours</dt><dd><span class="num">10:00 to 18:00</span></dd></div>
        <div><dt>Phone</dt><dd><a class="num" href="tel:{PHONE_T}">{PHONE_D}</a></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}?text=Hello%2C%20I%20would%20like%20a%20quote." rel="noopener">Message us</a></dd></div>
        <div><dt>Quotes</dt><dd><a href="mailto:sales@golchhashree.com">sales@golchhashree.com</a></dd></div>
        <div><dt>General</dt><dd><a href="mailto:info@golchhashree.com">info@golchhashree.com</a></dd></div>
      </dl>
      <div class="btn-row office-act">
        <a class="btn btn-primary" href="https://www.google.com/maps/dir/?api=1&amp;destination=22.570181,88.349661" rel="noopener">Get directions</a>
        <a class="btn btn-ghost" href="https://www.google.com/maps/search/?api=1&amp;query=22.570181,88.349661" rel="noopener">Open in Google Maps</a>
      </div>
      <!-- OWNER: working days are not stated anywhere (e.g. Mon-Sat?). WhatsApp availability must be confirmed before this link goes live. Map pin uses the coordinates already in the structured data; confirm they point to the office door. -->
    </div>
  </div>
</div></section>
'''
    lds = [{"@type": "ContactPage", "name": "Contact Golchhashree Polymers & Chemicals", "url": SITE + "/contact/"}]
    page('contact/', 'Request a quote | Contact Golchhashree, Kolkata',
         'Request a quote for PVC resin, stabilizers, CPW, stearic acid, calcium carbonate or masterbatches. Call +91 98317 22083 or email sales@golchhashree.com. Office at BBD Bagh, Kolkata.',
         body, cur='contact/', jsonld=lds)

def notfound():
    body = '''<div class="wrap page-title nf"><h1>Page not found</h1><p class="lead">That page does not exist. Try the product list or contact sales.</p><div class="btn-row"><a class="btn btn-primary" href="/products/">Browse products</a><a class="link-arrow" href="/contact/">Contact sales</a></div></div>'''
    page('404.html', 'Page not found | Golchhashree', 'Page not found.', body)
    # 404 is served from arbitrary depths: make asset paths root-absolute
    fn = os.path.join(ROOT, '404.html')
    s = open(fn, encoding='utf-8').read()
    s = s.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('srcset="assets/', 'srcset="/assets/')
    s = s.replace('href="products/"', 'href="/products/"').replace('href="industries/"', 'href="/industries/"').replace('href="about/', 'href="/about/').replace('href="contact/', 'href="/contact/').replace('href=""', 'href="/"').replace('href="about/#', 'href="/about/#')
    s = s.replace('<meta name="description"', '<meta name="robots" content="noindex">\n<meta name="description"')
    open(fn, 'w', encoding='utf-8', newline='\n').write(s)

home(); products_index(); industries(); about(); contact(); notfound()
for s in DETAIL: product_page(s)

urls = ['', 'products/', 'industries/', 'about/', 'contact/'] + [f'products/{s}/' for s in DETAIL]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-04</lastmod></url>\n' for u in urls) + '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(sm)
open(os.path.join(ROOT, 'robots.txt'), 'w', newline='\n').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
print('ok')
