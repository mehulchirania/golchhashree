import os, json, html
from PIL import Image
ROOT = os.environ.get('SITE_ROOT') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'site')
A = os.path.join(ROOT, 'assets')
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
 ('building', 'Building & construction', 'Doors, windows, partitions, floor and wall coverings'),
 ('cement', 'Cement', 'Speciality chemicals and cement grinding aid'),
 ('consumer', 'Consumer goods', 'Toys, sports goods, footwear, household goods'),
 ('electrical', 'Electricals & electronics', 'Wires, cables, electrical conduits'),
 ('fibres', 'Fibres & filaments', 'Nonwoven, industrial filaments, cosmetic filaments'),
 ('food', 'Food', 'Films, containers'),
 ('furniture', 'Furniture', 'Injection moulded chairs and tables'),
 ('healthcare', 'Healthcare', 'Blood bags, tubing, heart catheters, IV fluid bags'),
 ('infrastructure', 'Infrastructure', 'Pipes, geotextiles'),
 ('packaging', 'Packaging', 'Bottles and containers, blister packaging, films, woven sacks, bulk packaging'),
 (None, 'Paint & ink', 'Ask us which products suit your formulation.'),
 ('telecom', 'Telecom', 'Telecom ducts, cables and wire, electronic devices'),
]
APPS = [
 ('pipe-fitting', 'PVC Pipe & Fitting'), ('cable', 'PVC Cable Compounds'), ('plastisol', 'Plastisol Compounds'),
 ('footwear', 'PVC Footwear'), (None, 'CPVC Compounds for Pipes & Fittings'), ('tubing', 'PVC Flexible Tubing & Suction Hose'),
 ('foam-board', 'WPC-PVC, PVC Foam Board, Edge Banding Tapes, Laminates'), ('polyolefin', 'Polyolefin / Engg Compound + Masterbatch'),
 ('film', 'PVC Film'), ('tpr', 'TPR Compound'),
]

# Application -> products. Each link is backed by that product's own copy (apps lists, overview or spec rows).
# Plastisol and TPR pages use standard industry pairings of resins, plasticizers, fillers and colours rather than product-page copy.
APP_SLUG = {'PVC Pipe & Fitting': 'pvc-pipes-fittings', 'PVC Cable Compounds': 'pvc-cable', 'Plastisol Compounds': 'plastisol',
            'PVC Footwear': 'pvc-footwear', 'CPVC Compounds for Pipes & Fittings': 'cpvc-pipes-fittings',
            'PVC Flexible Tubing & Suction Hose': 'pvc-tubing-hose', 'WPC-PVC, PVC Foam Board, Edge Banding Tapes, Laminates': 'foam-board-wpc',
            'Polyolefin / Engg Compound + Masterbatch': 'polyolefin', 'PVC Film': 'pvc-film', 'TPR Compound': 'tpr-compound'}
APP_PRODUCTS = {
 'pvc-pipes-fittings': ['pvc-resin', 'pvc-stabilizer', 'tin-stabilizer', 'stearic-acid', 'calcium-carbonate', 'pe-wax', 'impact-modifier', 'processing-aid'],
 'pvc-cable': ['pvc-resin', 'cpw', 'dop', 'calcium-carbonate'],
 'pvc-footwear': ['pvc-stabilizer', 'cpw', 'dop'],
 'cpvc-pipes-fittings': ['tin-stabilizer'],
 'pvc-tubing-hose': ['pvc-stabilizer', 'tin-stabilizer', 'cpw'],
 'foam-board-wpc': ['pvc-stabilizer', 'impact-modifier', 'processing-aid'],
 'polyolefin': ['pe-masterbatches', 'calcium-carbonate'],
 'pvc-film': ['pvc-resin', 'tin-stabilizer', 'cpw', 'dop', 'epoxy-plasticizer', 'pe-masterbatches'],
 'plastisol': ['pvc-resin', 'dop', 'dbp', 'epoxy-plasticizer', 'pvc-stabilizer', 'calcium-carbonate', 'titanium-dioxide', 'pigments-colours'],
 'tpr-compound': ['calcium-carbonate', 'titanium-dioxide', 'pigments-colours', 'stearic-acid'],
}
# Sentence-case names and short intros for the application pages. Intros only restate what the product pages already say.
APP_NAME = {'pvc-pipes-fittings': 'PVC pipe and fitting', 'pvc-cable': 'PVC cable compounds', 'pvc-footwear': 'PVC footwear',
            'cpvc-pipes-fittings': 'CPVC compounds for pipes and fittings', 'pvc-tubing-hose': 'PVC flexible tubing and suction hose',
            'foam-board-wpc': 'WPC-PVC, PVC foam board, edge banding tapes and laminates',
            'polyolefin': 'Polyolefin and engineering compounds with masterbatch', 'pvc-film': 'PVC film',
            'plastisol': 'Plastisol compounds', 'tpr-compound': 'TPR compound'}
APP_INTRO = {
 'pvc-pipes-fittings': 'PVC resin, stabilizers, lubricants, impact modifiers, processing aids and fillers used in rigid PVC pipes and fittings. Each product page lists grades, brands and packing.',
 'pvc-cable': 'PVC resin, DOP and chlorinated paraffin wax plasticizers, and calcium carbonate filler for PVC wire and cable compounds.',
 'pvc-footwear': 'A stabilizer and two plasticizers, DOP and chlorinated paraffin wax, for PVC compounds. Both plasticizers list footwear and soles among their uses.',
 'cpvc-pipes-fittings': 'Our liquid tin stabilizer lists CPVC pipes and fittings among its uses, with heat stability and transparency in small dosage.',
 'pvc-tubing-hose': 'Stabilizers and chlorinated paraffin wax for PVC tubing, including hose pipes, garden pipes and tubing for irrigation and industrial use.',
 'foam-board-wpc': 'A stabilizer, impact modifier and processing aid for foam board, rigid sheets and WPC sheets.',
 'polyolefin': 'Colour masterbatches, with a database of more than 1000 shades, and calcium carbonate filler for polypropylene and polyethylene compounds.',
 'pvc-film': 'PVC resin, tin stabilizer, plasticizers and colour masterbatches for PVC film, including calendering, shrink and rigid film.',
 'plastisol': 'Plastisol is a liquid mix of PVC resin and plasticizer. PVC resin, plasticizers, a stabilizer, fillers and colours are the materials commonly used to make it.',
 'tpr-compound': 'TPR, or thermoplastic rubber, compounds are soft, flexible materials used in footwear and similar products. Fillers, a pigment and colour system, and a lubricant are commonly added to them.',
}
SLUG_APP = {v: k for k, v in APP_SLUG.items()}

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalogue.py'), encoding='utf-8').read())

# ================= PAGE TEMPLATES (classic layout, refined) =================
# Layout follows the original golchhashree.com: top info bar, logo + contact row,
# dark nav with orange "Request a quote" tab, banner + breadcrumb, product sidebar,
# two-tier navy footer. Cleaned up: working links, no dead social icons, no empty
# Gallery/Career pages, consistent spacing, responsive, accessible, smooth motion.
import re
E = html.escape
EMAIL_S = 'sales@golchhashree.com'; EMAIL_I = 'info@golchhashree.com'
WA_LINK = 'https://wa.me/919831722083?text=' + 'Hello%2C%20I%20have%20an%20enquiry.'
# OWNER: paste the real profile URLs here. Empty ones are hidden automatically.
SOCIAL = [('LinkedIn', ''), ('Facebook', ''), ('Instagram', ''), ('X', '')]
GLYPH = {
 'WhatsApp': 'M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z',
 'LinkedIn': 'M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z',
 'Facebook': 'M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z',
 'Instagram': 'M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.25 1.8-.41 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.06.36-2.23.41-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.8-.25-2.23-.41a3.72 3.72 0 0 1-1.38-.9 3.72 3.72 0 0 1-.9-1.38c-.16-.42-.36-1.06-.41-2.23C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85c.05-1.17.25-1.8.41-2.23.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.42-.16 1.06-.36 2.23-.41C8.42 2.17 8.8 2.16 12 2.16M12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.9.33 4.14.63c-.79.3-1.46.72-2.13 1.38A5.88 5.88 0 0 0 .63 4.14C.33 4.9.13 5.78.07 7.05.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.27.26 2.15.56 2.91.3.79.72 1.46 1.38 2.13a5.88 5.88 0 0 0 2.13 1.38c.76.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.27-.06 2.15-.26 2.91-.56a5.88 5.88 0 0 0 2.13-1.38 5.88 5.88 0 0 0 1.38-2.13c.3-.76.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.27-.26-2.15-.56-2.91a5.88 5.88 0 0 0-1.38-2.13A5.88 5.88 0 0 0 19.86.63C19.1.33 18.22.13 16.95.07 15.67.01 15.26 0 12 0Zm0 5.84a6.16 6.16 0 1 0 0 12.32 6.16 6.16 0 0 0 0-12.32ZM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm6.4-11.85a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88Z',
 'X': 'M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z',
}
def glyph(n, sz=18):
    return f'<svg class="ico glyph" viewBox="0 0 24 24" width="{sz}" height="{sz}" fill="currentColor" aria-hidden="true"><path d="{GLYPH[n]}"/></svg>'
def socials(cls):
    # Until real URLs are filled in, icons still show (demo) but point to '#'.
    items = ''.join(f'<li><a href="{u or "#"}"{" rel=noopener target=_blank" if u else ""} aria-label="Golchhashree on {n}">{glyph(n, 16)}</a></li>' for n, u in SOCIAL)
    return f'<ul class="social {cls}">{items}</ul>' if items else ''

from urllib.parse import quote as urlq
ICON = {
 'shield': '<path d="M12 3 5 6v5c0 4.5 3 8.3 7 10 4-1.7 7-5.5 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
 'hands': '<path d="M2 12l4-4 4 2 3-2 3 1 6 5"/><path d="m8 14 3 3a1.5 1.5 0 0 0 2-2"/><path d="m11 13 3 3a1.5 1.5 0 0 0 2-2l-3-3"/><path d="M2 12l4 5 2-1"/>',
 'paint': '<path d="M5 3h11v5H5z"/><path d="M16 5.5h2.5V11H11v3"/><path d="M10 14h2v7h-2z"/>',
 'pipe': '<path d="M3 8h8a3 3 0 0 1 3 3v10"/><path d="M3 14h4a1 1 0 0 1 1 1v6"/><path d="M3 6v10M12 21h4"/>',
 'chat': '<path d="M4 20l1.3-3.9A8 8 0 1 1 8 19z"/><path d="M9 10h6M9 13h4"/>',
 'phone': '<path d="M5 4h3.5l1.8 4.5-2.2 1.4a11 11 0 0 0 5 5l1.4-2.2L19 14.5V18a1.5 1.5 0 0 1-1.6 1.5C10.7 19 5 13.3 4.5 6.6A1.5 1.5 0 0 1 5 4z"/><path d="M15 3.5a6 6 0 0 1 5.5 5.5M15 7a2.6 2.6 0 0 1 2 2"/>',
 'mail': '<path d="M3 9.5 12 4l9 5.5V19a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1z"/><path d="m3 9.5 9 6 9-6"/>',
 'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 'pin': '<path d="M12 21s-6.5-6-6.5-11a6.5 6.5 0 0 1 13 0c0 5-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
 'doc': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 15.5h5"/>',
 'chev': '<path d="m9 6 6 6-6 6"/>',
 'reliable': '<circle cx="12" cy="8" r="4.5"/><path d="M12 5.5v2.7l1.6 1"/><path d="M4 21v-1.5A5.5 5.5 0 0 1 9.5 14h5a5.5 5.5 0 0 1 5.5 5.5V21"/>',
 'quality': '<circle cx="12" cy="9" r="5.5"/><path d="m9.6 9 1.7 1.7 3.2-3.3"/><path d="m8.5 13.8-1.5 7 5-2.5 5 2.5-1.5-7"/>',
 'reach': '<path d="M3 12h4l2-6 4 12 2-6h6"/>',
}
def ico(n, s=24, cls=''):
    return f'<svg class="ico {cls}" viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

NAV = [('', 'Home'), ('about/', 'About us'), ('products/', 'Products'), ('contact/', 'Contact us')]
SIDEBAR = ['pvc-resin', 'dop', 'dbp', 'cpw', 'tin-stabilizer', 'epoxy-plasticizer', 'pvc-stabilizer', 'titanium-dioxide',
           'calcium-carbonate', 'stearic-acid', 'pe-wax', 'impact-modifier', 'processing-aid', 'pe-masterbatches', 'pigments-colours']
SHORT = {'dop': 'DOP', 'dbp': 'DBP', 'cpw': 'CPW', 'titanium-dioxide': 'Titanium Dioxide', 'pigments-colours': 'Pigments & Colours'}
def pname(s): return SHORT.get(s, P[s][0])
def phref(s): return f'{{R}}products/{s}/' if P[s][3] else f'{{R}}contact/?product={s}#form'

def header(cur):
    links = ''.join(f'<li><a href="{{R}}{h}"{" aria-current=\"page\"" if cur == h else ""}>{t}</a></li>' for h, t in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="topbar"><div class="container topbar-in">
    <div class="topbar-left">{socials("social-top")}<span class="topbar-note">Importers &amp; distributors of polymers and industrial chemicals, Kolkata</span></div>
    <ul class="topbar-links">
      <li><a href="mailto:{EMAIL_S}">{ico("mail", 14)}{EMAIL_S}</a></li>
      <li><a href="mailto:{EMAIL_I}">{ico("mail", 14)}{EMAIL_I}</a></li>
    </ul>
  </div></div>
  <div class="brandbar"><div class="container brandbar-in">
    <a class="logo" href="{{R}}" aria-label="Golchhashree Polymers &amp; Chemicals, home"><img src="{{R}}assets/logo.png" alt="Golchhashree Polymers &amp; Chemicals" width="436" height="187"></a>
    <ul class="hdr-info">
      <li><span class="hdr-ico">{ico("phone", 30)}</span><span><strong>Call us</strong><a href="tel:{PHONE_T}">{PHONE_D}</a></span></li>
      <li><span class="hdr-ico hdr-wa">{glyph("WhatsApp", 22)}</span><span><strong>WhatsApp</strong><a href="{WA_LINK}" rel="noopener" target="_blank">Message us</a></span></li>
      <li><span class="hdr-ico">{ico("mail", 30)}</span><span><strong>Send us mail</strong><a href="mailto:{EMAIL_I}">{EMAIL_I}</a></span></li>
    </ul>
  </div></div>
  <nav class="mainnav" aria-label="Main"><div class="container mainnav-in">
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-list"><span></span><span></span><span></span><b class="sr">Menu</b></button>
    <ul class="nav-list" id="nav-list">{links}</ul>
    <a class="quote-tab" href="{{R}}contact/#form"><span class="quote-ico">{ico("doc", 20)}</span><span><small>Need an estimate?</small><b>Request a quote</b></span></a>
  </div></nav>
</header>'''

def footer():
    links = ''.join(f'<li><a href="{{R}}{h}">{ico("chev", 12)}{t}</a></li>' for h, t in NAV)
    prods = ''.join(f'<li><a href="{phref(s)}">{ico("chev", 12)}{E(pname(s))}</a></li>' for s in FEATURED[:6])
    return f'''<footer class="site-footer">
  <div class="foot-top"><div class="container foot-top-in">
    <a class="logo" href="{{R}}"><img src="{{R}}assets/logo-white.png" alt="Golchhashree Polymers &amp; Chemicals" width="436" height="187" loading="lazy"></a>
    <ul class="foot-info">
      <li>{ico("phone", 30)}<span><strong>Call us</strong><a href="tel:{PHONE_T}">{PHONE_D}</a></span></li>
      <li>{glyph("WhatsApp", 26)}<span><strong>WhatsApp</strong><a href="{WA_LINK}" rel="noopener" target="_blank">Message us</a></span></li>
      <li>{ico("mail", 30)}<span><strong>Send us mail</strong><a href="mailto:{EMAIL_I}">{EMAIL_I}</a></span></li>
      <li>{ico("clock", 30)}<span><strong>Office hours</strong>10:00 am &ndash; 6:00 pm</span></li>
    </ul>
  </div></div>
  <div class="foot-mid"><div class="container foot-grid">
    <div><h2>About us</h2><p>We&rsquo;re one of Eastern India&rsquo;s leading chemicals and polymers distributors. Golchhashree Polymers &amp; Chemicals is a respected name in chemical distribution and trading in Kolkata, founded in 2008.</p>{socials("social-foot")}</div>
    <div><h2>Useful links</h2><ul class="foot-links">{links}</ul></div>
    <div><h2>Products</h2><ul class="foot-links">{prods}</ul></div>
    <div><h2>Office</h2><address>{ico("pin", 18)}<span>1, Old Court House Corner,<br>Room No. 11, 1st Floor,<br>Kolkata &ndash; 700001</span></address></div>
  </div></div>
  <div class="foot-bottom"><div class="container foot-bottom-in"><span>&copy; 2026 Golchhashree Polymers &amp; Chemicals LLP &middot; GSTIN {GSTIN}</span><a href="#main" class="totop">Back to top &uarr;</a></div></div>
</footer>
<script src="{{R}}assets/main.js" defer></script>'''

def banner(title, trail, bg='banner-page.webp'):
    crumbs = '<li><a href="{R}">Home</a></li>' + ''.join(
        (f'<li><a href="{h}">{E(t)}</a></li>' if h else f'<li aria-current="page">{E(t)}</li>') for t, h in trail)
    return f'''<section class="banner" style="background-image:url('{{R}}assets/{bg}')"><div class="container">
  <h1>{E(title)}</h1>
  <nav aria-label="Breadcrumb"><ol class="crumbs">{crumbs}</ol></nav>
</div></section>'''

ORG = {
 "@type": ["LocalBusiness", "Organization"], "@id": SITE + "/#org", "name": "Golchhashree Polymers & Chemicals", "alternateName": "GPCL",
 "url": SITE + "/", "logo": SITE + "/assets/logo.png", "image": SITE + "/assets/og.jpg",
 "description": "Importer, marketer and distributor of PVC resin, stabilizers, plasticizers, fillers, masterbatches and other polymers and industrial chemicals in Kolkata, India.",
 "telephone": PHONE_T, "email": EMAIL_S, "foundingDate": "2008",
 "address": {"@type": "PostalAddress", "streetAddress": "1, Old Court House Corner, Room No. 11, 1st Floor", "addressLocality": "Kolkata", "addressRegion": "West Bengal", "postalCode": "700001", "addressCountry": "IN"},
 "areaServed": ["Eastern India", "India"]}

def page(path, title, desc, body, cur='', jsonld=None, trail=None):
    depth = path.count('/')
    R = '../' * depth
    url = SITE + '/' + path
    crumbs = []
    if path and not path.endswith('.html'):
        parts = [p for p in path.split('/') if p]
        crumbs = [("Home", SITE + "/")]
        for i, p in enumerate(parts):
            crumbs.append((p.replace('-', ' ').capitalize() if i else p.capitalize(), SITE + '/' + '/'.join(parts[:i + 1]) + '/'))
        if len(parts) > 1 and parts[0] == 'products':
            crumbs[2] = ("Products", crumbs[2][1])
            crumbs[-1] = (title.split(' | ')[0], crumbs[-1][1])
        if trail:
            crumbs = [("Home", SITE + "/")] + [(t, SITE + '/' + u) for t, u in trail]
        crumbs = [{"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": n + 1, "name": t, "item": u} for n, (t, u) in enumerate(crumbs)]}]
    site_ld = [{"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Golchhashree Polymers & Chemicals", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-IN"}] if not path else []
    ld = json.dumps({"@context": "https://schema.org", "@graph": [ORG] + site_ld + crumbs + (jsonld or [])}, ensure_ascii=False)
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1a1d3b">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Golchhashree Polymers &amp; Chemicals">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Golchhashree Polymers &amp; Chemicals, Kolkata">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{SITE}/assets/og.jpg">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<link rel="icon" href="{{R}}assets/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Roboto:wght@400;500&display=swap">
<link rel="stylesheet" href="{{R}}assets/style.css">
<script>document.documentElement.classList.add('js')</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    doc = doc.replace('{R}', R)
    fn = os.path.join(ROOT, *path.split('/'), 'index.html') if not path.endswith('.html') else os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    open(fn, 'w', encoding='utf-8', newline='\n').write(doc)

def tile(s):
    return f'''<a class="ptile reveal" href="{phref(s)}"><span class="ptile-img">{img(f"tile-{s}.webp", P[s][0])}</span><span class="ptile-name">{E(P[s][0])}</span></a>'''

def cta_strip():
    return f'''<section class="cta-strip" style="background-image:url('{{R}}assets/cta-bg.webp')"><div class="container cta-strip-in">
  <h2>We provide the highest quality work</h2>
  <a class="btn" href="tel:{PHONE_T}">{ico("phone", 18)} {PHONE_D}</a>
</div></section>'''

# ---------------- HOME ----------------
SLIDES = [
 ('a', 'Resins, stabilizers, plasticizers and additives for PVC processors, stocked in Kolkata.'),
 ('b', 'Distributors of Goldstab, Shital and KeviChem products, with Formosa and Honeywell grades on hand.'),
 ('c', 'Polymers and industrial chemicals, imported and distributed across Eastern India since 2008.'),
]
TESTI = [
 ('Vamsi Krishna', 'Golchhashree Polymers &amp; Chemicals supplied good quality chemicals on time, which helped to meet my project timelines. They responded promptly and quickly.'),
 ('Noopur Prabhakar Walve', 'They shared product details and also guided me on what dosage of calcium I should add in my formulation.'),
 ('Mr. Sukalyan Bhadra', 'I have been using Golchhashree products for the last 3 years. I like Golchhashree, not only because they sell compounds in excellent purity and numerous customized compounds/intermediates, but they are accessible.'),
]
def home():
    slides = ''.join(f'''<div class="slide{" is-active" if i == 0 else ""}" aria-roledescription="slide" aria-label="{i+1} of {len(SLIDES)}"{"" if i == 0 else " aria-hidden=\"true\""}>
      <img src="{{R}}assets/slide-{k}.webp" alt="" width="1920" height="850"{"" if i == 0 else " loading=\"lazy\""} {'fetchpriority="high"' if i == 0 else ''}>
      <div class="slide-cap"><p>{t}</p></div></div>''' for i, (k, t) in enumerate(SLIDES))
    dots = ''.join(f'<button type="button" aria-label="Show slide {i+1}"{" aria-current=\"true\"" if i == 0 else ""}></button>' for i in range(len(SLIDES)))
    feats = [('reliable', 'Reliability', 'Develop a reliable link in supply chain management.'),
             ('quality', 'Best quality', 'Win the confidence of customers by supplying quality products and services.'),
             ('reach', 'Feasibility', 'Cater to every customer, every time, anywhere and everywhere.')]
    feat = ''.join(f'<li class="reveal"><span class="ef-ico">{ico(i, 26)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i, t, d in feats)
    gslug = lambda g: g.split()[0].lower()
    tabs = '<button type="button" role="tab" aria-selected="true" data-f="all">All <span>' + str(len(P)) + '</span></button>' + ''.join(
        f'<button type="button" role="tab" aria-selected="false" data-f="{gslug(g)}">{E(g)} <span>{sum(1 for v in P.values() if v[2] == g)}</span></button>' for g, _ in GROUPS)
    order = [k for g, _ in GROUPS for k, v in P.items() if v[2] == g]
    tiles = ''.join(f'''<a class="pcard" href="{phref(k)}" data-g="{gslug(P[k][2])}"><span class="pcard-img">{img(f"tile-{k}.webp", "")}</span><span class="pcard-body"><small>{E(P[k][2])}</small><b>{E(pname(k))}</b><em>{E(P[k][1])}</em></span></a>''' for k in order)
    more = ''
    testi = ''.join(f'''<figure class="testi reveal"><blockquote><p>{q}</p></blockquote><figcaption><span class="avatar" aria-hidden="true">{n.replace("Mr. ", "")[0]}</span>{n}</figcaption></figure>''' for n, q in TESTI)
    body = f'''
<section class="hero" aria-roledescription="carousel" aria-label="Highlights">
  <div class="slides">{slides}</div>
  <button class="hero-arrow prev" type="button" aria-label="Previous slide">{ico("chev", 22)}</button>
  <button class="hero-arrow next" type="button" aria-label="Next slide">{ico("chev", 22)}</button>
  <div class="hero-dots">{dots}</div>
</section>

<section class="section about-intro"><div class="container narrow center reveal">
  <h1 class="h-sec">Imports and Distribution of Polymers and Industrial Chemicals</h1>
  <p>GPCL is engaged in the import and distribution of polymers and industrial chemicals. We have been at the forefront of a constantly evolving polymer market. We believe in developing long-standing relationships with customers and providing excellent service for all their needs. We started with a vision of being one of Eastern India&rsquo;s leading specialists in providing polymer and chemical raw materials to this ever-growing industry.</p>
  <ul class="facts-row">
    <li><b>2008</b><span>In polymer distribution since</span></li>
    <li><b>5</b><span>Product groups, 15 product lines</span></li>
    <li><b>Kolkata</b><span>Stock and warehouse, delivery by road</span></li>
  </ul>
  <a class="btn" href="{{R}}about/">Read more</a>
</div></section>

<section class="section distributors"><div class="container center">
  <h2 class="h-sec reveal">We are distributors of</h2>
  <ul class="dist-logos">
    <li class="reveal">{img("dist-1.webp", "KeviChem")}</li>
    <li class="reveal">{img("dist-2.webp", "Shital")}</li>
    <li class="reveal">{img("dist-3.webp", "Goldstab")}</li>
  </ul>
</div></section>

<section class="engaged">
  <div class="engaged-media" style="background-image:url('{{R}}assets/engaged-bg.webp')" aria-hidden="true"></div>
  <div class="engaged-panel">
    <h2 class="reveal">We import, market and distribute industrial chemicals and polymers.</h2>
    <ul class="engaged-feats">{feat}</ul>
  </div>
</section>

<section class="section"><div class="container">
  <div class="prod-head reveal">
    <div><h2 class="h-sec left">What we provide</h2><p class="sub left">Fifteen product lines for PVC and plastics processors. Pick one to see grades, brands and packing.</p></div>
    <a class="link-more" href="{{R}}products/">View all products {ico("chev", 14)}</a>
  </div>
  <div class="ptabs reveal" role="tablist" aria-label="Filter products by group">{tabs}</div>
  <div class="pcards" id="pcards">{tiles}</div>
  <div class="prod-ask reveal"><p><b>Looking for something else?</b> Tell us the grade and quantity and we will let you know if we can supply it.</p><a class="btn" href="{{R}}contact/#form">Ask us</a></div>
</div></section>

<section class="section testimonials"><div class="container">
  <div class="center reveal"><h2 class="h-sec light">What <em>clients</em> say</h2><p class="sub">We are able to guarantee a very high level of satisfaction for our clients.</p></div>
  <div class="testi-grid">{testi}</div>
</div></section>
{cta_strip()}
'''
    page('', 'PVC resin, stabilizers & plasticizers, Kolkata | Golchhashree',
         'Importers and distributors of PVC resin, PVC and tin stabilizers, CPW, DOP, DBP, stearic acid, calcium carbonate and masterbatches in Kolkata, Eastern India.', body, cur='')

# ---------------- ABOUT ----------------
def about():
    vals = [('quality', 'Quality services', 'We are committed to ensuring that our products and services conform to quality standards, delivering quality and efficiency.'),
            ('realiability', 'Reliability', 'Our skilful specialists assure the most dependable products and services across diverse industries.'),
            ('fellowship', 'Fellowship', 'We intend to develop business processes which help us create a strong and long-lasting business enterprise.')]
    vmap = {'quality': 'quality', 'realiability': 'shield', 'fellowship': 'hands'}
    vh = ''.join(f'<div class="value reveal"><span class="value-ico">{ico(vmap[f], 30)}</span><h3>{t}</h3><p>{d}</p></div>' for f, t, d in vals)
    inds = ''.join(f'<li class="reveal">{img(f"ind-{f}.png", "") if f else "<span class=ind-ph>" + ico('paint', 40) + "</span>"}<h3>{E(n)}</h3><p>{E(d)}</p></li>' for f, n, d in INDUSTRIES)
    body = banner('About us', [('About us', None)]) + f'''
<section class="section"><div class="container about-grid">
  <div class="reveal">
    <h2 class="h-sec left">Who we are</h2>
    <p>We&rsquo;re one of Eastern India&rsquo;s leading chemicals and polymers distributors. Golchhashree Polymers &amp; Chemicals is a one-stop source for all your PVC needs. Our parent company, Golchha Polymers &amp; Chemicals, has been in this business for more than a decade.</p>
    <p>Our biggest asset is our team of dedicated and qualified professionals, committed to excellence and continuous improvement. Our management brings years of experience and a commitment to the philosophy that we all report to our customer, whose needs and direction will lead us to continued success.</p>
    <p>Our company is poised for further growth and expansion as we increase our client base locally as well as nationally.</p>
  </div>
  <div class="about-img reveal">{img("about-flask.webp", "Laboratory flask")}</div>
</div>
<div class="container two-cards">
  <div class="card reveal"><h3>Our vision</h3><p>We strive to constantly innovate, taking the vision of our forefathers further each day, creating great business value for our customers and lasting relationships with high quality services.</p></div>
  <div class="card reveal"><h3>Our mission</h3><ul class="ticks"><li>Grow continuously by 20&ndash;25% year on year, irrespective of market conditions.</li><li>Enhance customer experience with competitive prices, value-added services and up-to-date market information.</li><li>Build a diverse and creative team that has a positive impact on social communities.</li></ul></div>
</div></section>

<section class="section tint"><div class="container">
  <h2 class="h-sec center reveal">Core values</h2>
  <div class="values">{vh}</div>
</div></section>

<section class="section" id="industries"><div class="container">
  <div class="center reveal"><h2 class="h-sec">Industries we serve</h2></div>
  <ul class="inds">{inds}</ul>
</div></section>
{cta_strip()}
'''
    page('about/', 'About us | Golchhashree Polymers & Chemicals', 'Golchhashree Polymers & Chemicals, Kolkata: one of Eastern India’s leading polymer and chemical distributors since 2008. Vision, mission, core values and industries served.', body, cur='about/')

# ---------------- PRODUCTS ----------------
def products_index():
    tiles = ''.join(f'<div class="pgroup"><div class="pgroup-head reveal"><h3>{E(g)}</h3><p>{E(gd)}</p></div><div class="ptiles">' + ''.join(tile(k) for k, v in P.items() if v[2] == g) + '</div></div>' for g, gd in GROUPS)
    def app_li(f, n):
        pic = img(f"app-{f}.webp", n) if f else "<span class=app-ph>" + ico('pipe', 64) + "</span>"
        sl = APP_SLUG[n]
        if not APP_PRODUCTS.get(sl):
            return f'<li class="app reveal">{pic}<span>{E(n)}</span></li>'
        c = len(APP_PRODUCTS[sl])
        return f'<li class="app reveal"><a class="app-link" href="{{R}}applications/{sl}/">{pic}<span>{E(n)}<small>{c} product{"s" if c != 1 else ""}</small></span></a></li>'
    apps = ''.join(app_li(f, n) for f, n in APPS)
    body = banner('Products', [('Products', None)], 'banner-products.webp') + f'''
<section class="section"><div class="container">
  <nav class="view-toggle" aria-label="Browse products">
    <a href="#by-product" data-view="by-product" aria-current="true">By product</a>
    <a href="#by-application" data-view="by-application">By application</a>
  </nav>
  <div class="view" id="by-product">
    <div class="center reveal"><h2 class="h-sec">Our products</h2><p class="sub">Fifteen product lines in five groups, stocked in Kolkata. Select a product for grades, brands and packing.</p></div>
    {tiles}
  </div>
  <div class="view" id="by-application">
    <div class="center reveal"><h2 class="h-sec">Applications</h2><p class="sub">Select an application to see the products we supply for it.</p></div>
    <ul class="apps">{apps}</ul>
  </div>
</div></section>
{cta_strip()}
'''
    page('products/', 'Products | Golchhashree Polymers & Chemicals', 'PVC resin, lead and tin stabilizers, CPW, DOP, DBP, epoxy plasticizer, stearic acid, calcium carbonate, titanium dioxide, P.E. wax, masterbatches and pigments.', body, cur='products/')

def product_page(slug):
    d = DETAIL[slug]; name = P[slug][0]
    over = ''.join(f'<p>{E(t)}</p>' for t in d['over'])
    rows_ = SPEC[slug][0]
    trs = ''.join(f'<tr><th scope="row">{E(k)}</th><td>{E(v)}</td></tr>' for k, v in rows_)
    grades = ('<p class="grades">' + ''.join(f'<span>{g}</span>' for g in d['grades']) + '</p>') if d['grades'] else ''
    apps = (f'<h2 class="h-sub">{E(d["app_title"])}</h2><ul class="ticks">' + ''.join(f'<li>{E(x)}</li>' for x in d['apps']) + '</ul>') if d['apps'] else ''
    used = [a for a, ps in APP_PRODUCTS.items() if slug in ps]
    used_in = ('<div class="used-in"><h2 class="h-sub">Used in</h2><ul>' + ''.join(f'<li><a href="{{R}}applications/{a}/">{E(APP_NAME[a])}</a></li>' for a in used) + '</ul></div>') if used else ''
    side = ''.join(f'<li><a href="{phref(s)}"{" aria-current=\"page\"" if s == slug else ""}>{E(pname(s))}{ico("chev", 14)}</a></li>' for s in SIDEBAR)
    body = banner(name, [('Products', '{R}products/'), (pname(slug), None)], 'banner-products.webp') + f'''
<section class="section"><div class="container pd-grid">
  <article class="pd-main">
    <div class="pd-img reveal">{img(f"hero-{slug}.webp", name, lazy=False)}</div>
    {grades}
    <p class="lead">{E(d['lead'])}</p>
    {over}
    {apps}
    {used_in}
    <h2 class="h-sub">Specifications</h2>
    <div class="spec-wrap"><table class="spec"><tbody>{trs}<tr><th scope="row">Datasheet</th><td>Available on request. <a href="{{R}}contact/?product={slug}#form">Ask for it</a></td></tr></tbody></table></div>
  </article>
  <aside class="pd-side">
    <nav class="side-list" aria-label="All products"><h2>All products</h2><ul>{side}</ul></nav>
    <div class="side-quote"><h2>Need a quote for {E(pname(slug))}?</h2><p>Tell us the grade, quantity and delivery city.</p><a class="btn" href="{{R}}contact/?product={slug}#form">Request a quote</a><a class="side-tel" href="tel:{PHONE_T}">{ico("phone", 18)} {PHONE_D}</a><a class="side-wa" href="https://wa.me/{WA}?text={urlq('Hello, I would like a quote for ' + name + '.')}" rel="noopener">{ico("chat", 18)} WhatsApp us about {E(pname(slug))}</a></div>
  </aside>
</div></section>
<!-- {d['owner']} -->
'''
    lds = [{"@type": "Product", "name": name, "description": d['desc'], "image": SITE + f"/assets/hero-{slug}.webp", "brand": {"@id": SITE + "/#org"}, "url": SITE + f"/products/{slug}/"}]
    page(f'products/{slug}/', d['title'] + ' | Golchhashree', d['desc'], body, cur='products/', jsonld=lds)

# ---------------- APPLICATIONS ----------------
def application_page(sl):
    name = APP_NAME[sl]; ps = APP_PRODUCTS[sl]; intro = APP_INTRO[sl]
    h1 = f'Products for {name}'
    cards = ''.join(tile(p) for p in ps)
    body = banner(h1, [('Products', '{R}products/'), (name, None)], 'banner-products.webp') + f'''
<section class="section"><div class="container">
  <div class="app-intro reveal"><p class="lead">{E(intro)}</p><p><a href="{{R}}products/#by-application">&larr; All applications</a></p></div>
  <h2 class="h-sub">{len(ps)} product{"s" if len(ps) != 1 else ""} for this application</h2>
  <div class="ptiles app-tiles">{cards}</div>
</div></section>
<section class="section tint"><div class="container center reveal">
  <h2 class="h-sec">Need a quote?</h2><p class="sub">Tell us the grade, quantity and delivery city.</p>
  <a class="btn" href="{{R}}contact/#form">Get a quote</a>
</div></section>
'''
    page(f'applications/{sl}/', f'{h1} | Golchhashree', f'{intro}'[:300], body, cur='products/',
         trail=[('Products', 'products/'), (name, f'applications/{sl}/')])

# ---------------- CONTACT ----------------
def contact():
    opts = ''.join(f'<option value="{s}">{E(P[s][0])}</option>' for s in SIDEBAR)
    def chips(name, items, kind='radio'):
        return '<div class="chips-pick">' + ''.join(f'<label class="pick"><input type="{kind}" name="{name}" value="{E(v)}"{f" data-slug={k}" if k else ""}><span>{E(v)}</span></label>' for k, v in items) + '</div>'
    prod_groups = ''.join(f'<div class="pick-group"><p>{E(g)}</p>' + chips('w-product', [(k, pname(k)) for k, v in P.items() if v[2] == g], 'checkbox') + '</div>' for g, _ in GROUPS)
    prod_groups += '<div class="pick-group"><p>Other</p>' + chips('w-product', [('other', 'Something else')], 'checkbox') + '</div>'
    steps = [
      ('What do you need?', 'Pick one or more.', prod_groups, True),
      ('How much do you need each month?', '', chips('w-qty', [(None, x) for x in ['Under 500 kg', '500 kg to 2 tonnes', '2 to 10 tonnes', 'Over 10 tonnes', 'Not sure yet']]), False),
      ('How often do you buy?', '', chips('w-freq', [(None, x) for x in ['One-time order', 'Every month', 'Every few months', 'Need a sample first']]), False),
      ('Where should we deliver?', '', chips('w-city', [(None, x) for x in ['Kolkata', 'Elsewhere in West Bengal', 'Eastern India (Odisha, Bihar, Jharkhand, North East)', 'Rest of India', 'Outside India']]), False),
      ('How should we reach you?', '', chips('w-via', [(None, x) for x in ['Call', 'WhatsApp', 'Email']]) + '''<div class="row2 wz-fields">
          <div class="field"><label for="w-name">Your name</label><input id="w-name" autocomplete="name" required></div>
          <div class="field"><label for="w-phone">Phone</label><input id="w-phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
        </div>
        <div class="field wz-email" hidden><label for="w-email">Email</label><input id="w-email" type="email" autocomplete="email"></div>
        <div class="field"><label for="w-company">Company <span class="opt">(optional)</span></label><input id="w-company" autocomplete="organization"></div>''', True),
    ]
    n = len(steps)
    fs = ''.join(f'''<fieldset class="wz-step" data-step="{i+1}"{"" if i == 0 else " hidden"}>
        <legend><span class="wz-count">Step {i+1} of {n}</span>{E(q)}</legend>{f'<p class="wz-hint">{E(h)}</p>' if h else ''}
        {body}
      </fieldset>''' for i, (q, h, body, _) in enumerate(steps))
    wizard = f'''<div class="wizard" data-steps="{n}">
      <div class="wz-bar" aria-hidden="true"><span></span></div>
      {fs}
      <div class="wz-done" hidden tabindex="-1"><h3>Thank you, we have your enquiry.</h3><p>We will get back to you shortly by your chosen method.</p><dl class="wz-summary"></dl></div>
      <div class="wz-nav">
        <button type="button" class="btn btn-ghost wz-back" hidden>Back</button>
        <button type="button" class="btn wz-next">Next</button>
      </div>
      <p class="form-note wz-note" role="status" aria-live="polite"></p>
      <p class="mode-switch">Prefer to type? <button type="button" class="linkish" data-mode="plain">Fill in the form instead</button></p>
    </div>'''
    body = banner('Contact us', [('Contact us', None)]) + f'''
<section class="section"><div class="container">
  <div class="reveal"><h2 class="h-sec left">Get a quote</h2><p class="sub left">Answer a few quick questions, it takes under a minute. We reply with availability and rates.</p></div>
  <div class="contact-grid">
    <div class="contact-main reveal" id="form">
    {wizard}
    <form class="cform" id="form-plain" hidden action="https://formsubmit.co/{EMAIL_S}" method="post" novalidate>
      <input type="hidden" name="_subject" value="Website enquiry"><input type="hidden" name="_template" value="table"><input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div class="row2">
        <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
        <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required></div>
      </div>
      <div class="row2">
        <div class="field"><label for="f-email">Email <span class="opt">(optional)</span></label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        <div class="field"><label for="f-product">Product</label><select id="f-product" name="product"><option value="">General enquiry</option>{opts}</select></div>
      </div>
      <div class="field"><label for="f-msg">Your message</label><textarea id="f-msg" name="message" rows="6" placeholder="Grade, monthly quantity, delivery city"></textarea></div>
      <button class="btn" type="submit"><span class="btn-label">Send message</span></button>
      <p class="form-note" role="status" aria-live="polite"></p>
      <p class="mode-switch"><button type="button" class="linkish" data-mode="wizard">Use the quick picker instead</button></p>
    </form>
    </div>
    <aside class="cinfo reveal">
      <ul>
        <li>{ico("pin", 30)}<span><strong>Address</strong>1, Old Court House Corner, Room No. 11, 1st Floor, Kolkata &ndash; 700001</span></li>
        <li>{ico("phone", 30)}<span><strong>Call us</strong><a href="tel:{PHONE_T}">{PHONE_D}</a></span></li>
        <li>{glyph("WhatsApp", 26)}<span><strong>WhatsApp</strong><a href="{WA_LINK}" rel="noopener" target="_blank">+91 98317 22083</a></span></li>
        <li>{ico("mail", 30)}<span><strong>Send us mail</strong><a href="mailto:{EMAIL_S}">{EMAIL_S}</a><a href="mailto:{EMAIL_I}">{EMAIL_I}</a></span></li>
        <li>{ico("clock", 30)}<span><strong>Office hours</strong>10:00 am &ndash; 6:00 pm</span></li>
      </ul>
      <a class="btn btn-wa" href="{WA_LINK}" rel="noopener" target="_blank">{glyph("WhatsApp", 18)} Chat on WhatsApp</a>
      {socials("social-contact")}
    </aside>
  </div>
</div></section>
<section class="map" aria-label="Office location map"><iframe title="Map: 1 Old Court House Corner, Kolkata" src="https://maps.google.com/maps?q=Old%20Court%20House%20Corner%2C%20Kolkata%20700001&z=16&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></section>
'''
    page('contact/', 'Contact us | Golchhashree Polymers & Chemicals', 'Contact Golchhashree Polymers & Chemicals, 1 Old Court House Corner, Kolkata 700001. Call +91 98317 22083 or send us your requirement.', body, cur='contact/')

def notfound():
    body = banner('Page not found', [('404', None)]) + '<section class="section"><div class="container center"><p class="sub">That page does not exist.</p><a class="btn" href="{R}products/">Browse products</a></div></section>'
    page('404.html', 'Page not found | Golchhashree', 'Page not found.', body)
    fn = os.path.join(ROOT, '404.html'); s = open(fn, encoding='utf-8').read()
    s = re.sub(r'(href|src)="(?!https?:|/|#|mailto:|tel:)', r'\1="/', s).replace("url('assets/", "url('/assets/")
    s = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex">', s)
    open(fn, 'w', encoding='utf-8', newline='\n').write(s)

home(); products_index(); about(); contact(); notfound()
for s in DETAIL: product_page(s)
for s in APP_NAME: application_page(s)
urls = ['', 'products/', 'about/', 'contact/'] + [f'products/{s}/' for s in DETAIL] + [f'applications/{s}/' for s in APP_NAME]
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    ''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-10</lastmod></url>\n' for u in urls) + '</urlset>\n')
print('ok')
