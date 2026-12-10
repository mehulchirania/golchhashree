# ---------------- catalogue data (from the company's own IndiaMART catalogue, Dec 2026) ----------------
# Source: https://www.indiamart.com/golchhashreepolymerschemicals/ (profile and category pages).
# Prices deliberately not published: they change. Specs are as listed by the company.

# Extra spec rows appended to existing product pages
SPEC_ADD = {
 'pvc-stabilizer': [('Brand', 'Goldstab'), ('One-pack lead stabilizer', 'Powder, purity 99%, density 1.125-1.130 g/cm³, bulk density 0.75-0.85 g/cc, moisture 0.3-0.5%'),
                    ('Lead-free option', 'Goldstab Ca-Zn stabilizer for plumbing and SWR pipe, foam board, window profiles and fittings'),
                    ('Also available', 'Goldstab lead stearate (fine powder, melting point 100-110 °C); Goldstab Ba-Zn liquid stabilizer for shoe compounds'),
                    ('Packing', '25 kg bags (powders); 200 kg drums (liquid)'), ('Minimum order', 'From 100 kg (Ca-Zn, lead stearate); 300 kg (one-pack)')],
 'tin-stabilizer': [('Brand', 'Shital Industries'), ('Methyl tin', 'Liquid, density 1.17 g/cm³'), ('Also available', 'Shital antimony tin stabilizer (liquid)'),
                    ('Packing', '220 kg; HDPE barrels'), ('Minimum order', '220 kg (methyl tin)')],
 'cpw': [('Form', 'Liquid')],
 'stearic-acid': [('Grade', 'Stearic Acid SK, PVC grade'), ('Feedstock', 'Palm based'), ('Iodine value', '≤ 3.0'), ('Acid value', '200-210'),
                  ('Packing', '50 kg'), ('Minimum order', '200 kg')],
 'calcium-carbonate': [('Uncoated: GP 3', 'Ground calcium carbonate, 4 micron, whiteness and purity 98% and above'),
                       ('Coated: GP 3C', 'Stearic-acid coated (1%), 3.5 micron, purity 99%, whiteness 97%'),
                       ('GP 3C used in', 'PVC pipes, PVC cables, masterbatch, uPVC profiles, rubber'),
                       ('Packing', '25 kg laminated bags'), ('Minimum order', '2000 kg (GP 3C)')],
 'dbp': [('Brand', 'Marvel'), ('CAS number', '84-74-2'), ('Formula', 'C16H22O4'), ('Molecular weight', '278.34 g/mol'), ('Density', '1.05 g/cm³'), ('Minimum order', '200 kg')],
}
for k, rows in SPEC_ADD.items():
    have = {r[0] for r in SPEC[k][0]}
    SPEC[k][0][:] = [r for r in SPEC[k][0] if r[0] not in {x[0] for x in rows}] + rows

# New product pages
NEW = {
'dop': dict(
  title='DOP (Dioctyl Phthalate) plasticizer, Kolkata', short='Dioctyl phthalate plasticizer for flexible PVC',
  desc='DOP (dioctyl phthalate) plasticizer, 99% purity, UPC brand from Malaysia, in 200 kg barrels. Quote from Golchhashree Polymers & Chemicals, Kolkata.',
  lead='A general-purpose plasticizer for flexible PVC, supplied in 200 kg barrels.',
  over=['DOP (dioctyl phthalate) is a widely used plasticizer that makes PVC soft and flexible. It is used in cables, footwear, film and sheet, leather cloth and other flexible PVC compounds.',
        'We supply plasticizer-grade DOP of the UPC brand, made in Malaysia, at 99% purity.'],
  apps=['Wire and cable compounds', 'Footwear and soles', 'Flexible film and sheet', 'Leather cloth and coated fabrics'],
  spec=[('Brand', 'UPC'), ('Country of origin', 'Malaysia'), ('Grade', 'Plasticizer grade'), ('Purity', '99%'), ('Form', 'Liquid'), ('Packing', '200 kg barrels')],
  related=['dbp', 'epoxy-plasticizer', 'cpw']),
'epoxy-plasticizer': dict(
  title='Epoxy plasticizer (ESBO) supplier, Kolkata', short='Epoxidised soybean oil, secondary plasticizer',
  desc='Epoxidised soybean oil (ESBO) epoxy plasticizer by Shital Industries, in 200 kg drums. Quote from Golchhashree Polymers & Chemicals, Kolkata.',
  lead='Epoxidised soybean oil (ESBO), a secondary plasticizer and co-stabilizer for PVC.',
  over=['Epoxidised soybean oil is made by epoxidising soybean oil. In PVC it works as a secondary plasticizer and also supports heat and light stability alongside the primary stabilizer.',
        'We supply ESBO made by Shital Industries in 200 kg drums.'],
  apps=['Flexible PVC compounds', 'Film and sheet', 'Co-stabilizer with mixed-metal stabilizers'],
  spec=[('Brand', 'Shital Industries'), ('Type', 'Epoxidised soybean oil'), ('Grade', 'Industrial'), ('Form', 'Liquid'), ('Packing', '200 kg drums')],
  related=['dop', 'pvc-stabilizer', 'tin-stabilizer']),
'titanium-dioxide': dict(
  title='Titanium Dioxide (rutile) supplier, Kolkata', short='Rutile TiO₂ for white pigmentation',
  desc='Rutile titanium dioxide powder from China for PVC, plastics, rubber, paint and ink. 25 kg bags. Quote from Golchhashree, Kolkata.',
  lead='Rutile-grade titanium dioxide, the white pigment for PVC, plastics, rubber, paint and ink.',
  over=['Titanium dioxide gives whiteness and opacity. Rutile grade is preferred in plastics and outdoor use for its weather resistance.',
        'Our titanium dioxide is rutile grade, made in China, with whiteness of 98% or more.'],
  apps=['PVC and plastics', 'Rubber', 'Paints', 'Printing inks'],
  spec=[('Grade', 'Rutile'), ('Country of origin', 'China'), ('Form', 'Powder'), ('Purity', '95-97%'), ('Whiteness', '≥ 98%'), ('Packing', '25 kg HDPE bags')],
  related=['pigments-colours', 'calcium-carbonate', 'pe-masterbatches']),
'pe-wax': dict(
  title='PE Wax and PVC lubricants, Kolkata', short='Polyethylene and oxidised PE waxes for PVC processing',
  desc='Polyethylene wax, oxidised PE wax (Qualiwax PE3, Honeywell AC 316A) and Goldstab one-pack lubricant for PVC processing. 25 kg packing. Golchhashree, Kolkata.',
  lead='Polyethylene and oxidised polyethylene waxes that lubricate PVC during processing.',
  over=['PE waxes act as external lubricants in rigid PVC, helping melt flow and release from metal surfaces. Oxidised grades add some internal lubrication and work well in pipe and profile formulations.',
        'We stock imported PE wax, Qualiwax PE3 oxidised PE wax made in India, Honeywell AC 316A from the USA, and the Goldstab one-pack lubricant.'],
  apps=['Rigid PVC pipes and profiles', 'Textile', 'Hot-melt inks (AC 316A)'],
  spec=[('PE wax (imported)', 'White flakes, melting point 105-110 °C, softening point 95-100 °C'),
        ('Qualiwax PE3', 'Oxidised PE wax, off-white, melting point 95-100 °C, made in India'),
        ('Honeywell AC 316A', 'Oxidised PE wax powder, softening point 110-115 °C, made in the USA'),
        ('Goldstab one-pack lubricant', 'Off-white flakes, melting point 95-100 °C, made in India'),
        ('Packing', '25 kg')],
  related=['stearic-acid', 'pvc-stabilizer', 'processing-aid']),
'impact-modifier': dict(
  title='Impact modifiers for PVC (acrylic, MBS, CPE), Kolkata', short='Acrylic, MBS and CPE impact modifiers',
  desc='Acrylic impact modifier IM 333 (Shital), Formosa M-41 MBS and CPE for PVC. Minimum order 250 kg. Golchhashree Polymers & Chemicals, Kolkata.',
  lead='Impact modifiers that make rigid PVC tougher and less brittle.',
  over=['Impact modifiers absorb energy in rigid PVC so the finished part resists cracking. Acrylic grades suit outdoor profiles, MBS grades suit clear products, and CPE is a cost-effective option for pipes and profiles.',
        'We supply Shital IM 333 acrylic impact modifier, Formosa M-41 MBS and chlorinated polyethylene (CPE).'],
  apps=['uPVC window and door profiles', 'Pipes and fittings', 'Sheets and foam board'],
  spec=[('Shital IM 333', 'Acrylic, white powder, purity 98%, density 0.25-0.50 g/cm³, volatiles 1.0%'),
        ('Formosa M-41', 'MBS impact modifier, powder'), ('CPE', 'Chlorinated polyethylene'),
        ('Packing', 'HDPE bags'), ('Minimum order', '250 kg (IM 333)')],
  related=['processing-aid', 'pvc-resin', 'pvc-stabilizer']),
'processing-aid': dict(
  title='Acrylic processing aid for PVC, Kolkata', short='Acrylic processing aids LP 40 and Formosa P 201',
  desc='Acrylic processing aids Shital LP 40 and Formosa P 201 for rigid PVC. Minimum order 250 kg. Golchhashree Polymers & Chemicals, Kolkata.',
  lead='Acrylic processing aids that help rigid PVC fuse evenly and give a better surface finish.',
  over=['Processing aids speed up fusion of PVC compounds and improve melt strength, which gives smoother surfaces and steadier output in pipes, profiles and foam board.',
        'We supply Shital LP 40 and Formosa P 201 acrylic processing aids.'],
  apps=['Pipes and profiles', 'Foam board', 'Sheets'],
  spec=[('Shital LP 40', 'Acrylic, white powder, purity 98-99%, bulk density 0.40-0.55 g/cm³, volatiles 1.0-1.5%'),
        ('Formosa P 201', 'Acrylic processing aid, powder'), ('Packing', 'PP bags'), ('Minimum order', '250 kg')],
  related=['impact-modifier', 'pe-wax', 'pvc-stabilizer']),
'pigments-colours': dict(
  title='Pigments and colours for plastics, Kolkata', short='Organic pigments in all colours',
  desc='Organic pigments in all colours for plastics, paints, inks and rubber. Light fastness 8, heat stability 251-300 °C. 25 kg packing. Golchhashree, Kolkata.',
  lead='Organic pigments in all colours for plastics, paints and coatings, inks and rubber.',
  over=['Our organic pigments are industrial grade powders with outstanding light fastness and heat stability suitable for plastics processing.',
        'Tell us the shade and the polymer you colour and we will suggest a pigment, or a masterbatch if that suits you better.'],
  apps=['Plastics', 'Paints and coatings', 'Inks', 'Rubber'],
  spec=[('Type', 'Organic pigments'), ('Colours', 'All colours'), ('Form', 'Powder'), ('Light fastness (BWS)', '8 (outstanding)'), ('Heat stability', '251-300 °C'), ('Packing', '25 kg')],
  related=['pe-masterbatches', 'titanium-dioxide', 'calcium-carbonate']),
}
for k, d in NEW.items():
    n, _, g, _ = P[k]
    P[k] = (n, d['short'], g, True)
    DETAIL[k] = dict(title=d['title'], desc=d['desc'], lead=d['lead'], grades=[], over=d['over'], app_title='Applications', apps=d['apps'], related=d['related'],
                     owner='Details from the company IndiaMART catalogue (Dec 2026). Confirm brands and packing are current.')
    SPEC[k] = (d['spec'], '', [])

BRANDS = ['Goldstab', 'Shital Industries', 'KeviChem', 'Formosa', 'Honeywell', 'UPC']
GSTIN = '19AARFG1308G1ZD'
