# 12 Dec 2026: fixes for typos / joined names in English source ingredient lists (found by audit /tmp/qc/code/inci_audit.py).
# RAW = (old, new) replacements on the raw list before splitting. ALIAS2 = AU/AAN or variant name -> INCI name used for the NMPA lookup.
A = "Water Dipropylene Glycol Glycerin Butylene Glycol Niacinamide 1,2-Hexanediol Cetyl Ethylhexanoate Panthenol Allantoin Xylitol Centella Asiatica Leaf Extract Lactobacillus Ferment Lysate Lactococcus Ferment Lysate Bifida Ferment Lysate Caprylyl Glycol Sorbitan Laurate Hydrogenated Lecithin Hydrolyzed Hyaluronic Acid Tocopherol Asiaticoside Madecassic Acid Asiatic Acid Acetyl Dipeptide-1 Cetyl Ester Acetyl Hexapeptide-1 Palmitoyl Tripeptide-5 Beta-Glucan Ceramide NP Acetyl Octapeptide-3 hydrogenated Vegetable Oil Behenyl Alcohol Polyglyceryl-3 Methylglucose Distearate Arginine Carbomer Adenosine Hydroxyethylcellulose Ethylhexylglycerin Disodium EDTA"
A2 = "Water, Dipropylene Glycol, Glycerin, Butylene Glycol, Niacinamide, 1,2-Hexanediol, Cetyl Ethylhexanoate, Panthenol, Allantoin, Xylitol, Centella Asiatica Leaf Extract, Lactobacillus Ferment Lysate, Lactococcus Ferment Lysate, Bifida Ferment Lysate, Caprylyl Glycol, Sorbitan Laurate, Hydrogenated Lecithin, Hydrolyzed Hyaluronic Acid, Tocopherol, Asiaticoside, Madecassic Acid, Asiatic Acid, Acetyl Dipeptide-1 Cetyl Ester, Acetyl Hexapeptide-1, Palmitoyl Tripeptide-5, Beta-Glucan, Ceramide NP, Acetyl Octapeptide-3, Hydrogenated Vegetable Oil, Behenyl Alcohol, Polyglyceryl-3 Methylglucose Distearate, Arginine, Carbomer, Adenosine, Hydroxyethylcellulose, Ethylhexylglycerin, Disodium EDTA"
RAW = [(A, A2),
 ('Seed OilOlea Europaea', 'Seed Oil, Olea Europaea'), ('(Hazelnut) Seed Oi,', '(Hazelnut) Seed Oil,'), ('Camellia Japonica Seed Oi,', 'Camellia Japonica Seed Oil,'),
 ('Seed OilCoccinia', 'Seed Oil, Coccinia'), ('Coralina Officinalis', 'Corallina Officinalis'), ('NiacinamideGuaiazulene', 'Niacinamide, Guaiazulene'),
 ('1.2-HexanediolPentylene Glycol', '1,2-Hexanediol, Pentylene Glycol'), ('Leaf ExtractOriganum', 'Leaf Extract, Origanum'),
 ('Sodium CitrateSodium Gluconate', 'Sodium Citrate, Sodium Gluconate'), ('JasminumOfficinale (asmine) flower Water', 'Jasminum Officinale (Jasmine) Flower Water'),
 ('Chamomila Recutita', 'Chamomilla Recutita'), ('SalviaOfficinalis', 'Salvia Officinalis'), ('Seed xtract', 'Seed Extract'), ('CetearylAlcohol', 'Cetearyl Alcohol'),
 ('/lsostearyl/', '/Isostearyl/'), ('Viny!lDimethicone', 'Vinyl Dimethicone'), ('Sorbitan lsostearate', 'Sorbitan Isostearate'),
 ('Sodium HyaluronateCaffeine', 'Sodium Hyaluronate, Caffeine'), ('Sodium PhytateCyanocobalamin', 'Sodium Phytate, Cyanocobalamin'), ('Tocopherol.Pullulan', 'Tocopherol, Pullulan'),
 ('Avena Sativa (0at Kernel Extract', 'Avena Sativa (Oat) Kernel Extract'), ('Brassica Oleracea talica (BroccoliExtract', 'Brassica Oleracea Italica (Broccoli) Extract'),
 ('Camelia Sinensis', 'Camellia Sinensis'), ('FruitExtract', 'Fruit Extract'), ('SodiumDNA', 'Sodium DNA'), ('Triethylhexano,', 'Triethylhexanoin,'),
 ('Copper, Tripeptide-1 Tripeptide-1', 'Copper Tripeptide-1'), ('Fragrance(Parfum)', 'Fragrance (Parfum)'), ('Sativum(Garlic)', 'Sativum (Garlic)'),
 ('Cocoamidopropyl Betaine', 'Cocamidopropyl Betaine')]
ALIAS2 = {'shea butter': 'butyrospermum parkii (shea) butter', 'avocado oil': 'persea gratissima (avocado) oil', 'castor seed oil': 'ricinus communis (castor) seed oil',
 'dimeticone': 'dimethicone', 'dimethicone 100': 'dimethicone', 'disodium edetate': 'disodium edta', 'medium chain triglycerides': 'caprylic/capric triglyceride',
 'anhydrous citric acid': 'citric acid', 'alkyl c12-15 benzoate': 'c12-15 alkyl benzoate', 'oatmeal colloidal (avena sativa)': 'avena sativa (oat) kernel flour',
 'c12-14 alketh-12': 'c12-14 pareth-12'}
import re as _re
RAW += [('CetearylEthylhexanoate', 'Cetearyl Ethylhexanoate'), ('CannabisSativa', 'Cannabis Sativa'), ('Stigma Extract Limonene', 'Stigma Extract, Limonene'),
        ('(BIG W)', ''), ('(10 ppm)', ''), ('parfum: ', 'parfum, '), ('Parfum: ', 'Parfum, ')]
def fix_raw(s):
    for a, b in RAW: s = s.replace(a, b)
    # footnote markers and the footnote sentences after the list (Jojoba Company, Antipodes)
    s = _re.sub(r'\.\s*[\^◊♦†‡*]+\s*[A-Za-z][^,;]*$', '', s.strip())
    s = _re.sub(r'\.\s*[\^◊♦†‡*]+\s*[A-Za-z].*$', '', s)
    s = _re.sub(r'[\^◊♦†‡]+', '', s)
    return s
