# 11 Dec 2026: official English product names can carry claim words (acne, wrinkle, menopause...).
# Images show a cleaned name; the Chinese name stays the main name. Ordered substitutions.
import re
SUBS = [
 (r'^\s*Deep Wrinkle\s*$', 'Retinol Correxion'), (r'Blemish Care', 'Daily Care'),
 (r'Acne Pimple Master Patch', 'Master Patch'),
 (r'Rapid Wrinkle Repair\s*', ''), (r'Anti-?Wrinkle\s*', ''), (r'Wrinkle Reverse\s*', ''), (r'\s*Deep Wrinkle', ''),
 (r'Fine Line Rewind\s*', ''), (r'Line Reduction\s*', ''),
 (r'Anti-?Blemish\s*', ''), (r'Blemish Rescue\s*', ''), (r'Blemish Banish\s*', ''),
 (r'Anti-?Age?ing\s*', ''), (r'Anti-?Aging\s*', ''),
 (r'Menopause\s*', ''), (r'De-?Puffing\s*', ''), (r'Redness Relief\s*', ''),
 (r'Dark Spot Fade\s*', ''), (r'Spot All Kill\s*', ''), (r'Hyperpigmentation\s*', ''), (r'Pigment(ation)? Perfect\s*', ''), (r'Pigmentation\s*', ''),
 (r'Stop Pimples\s*', ''), (r'Acne Control\s*', ''), (r'Acne Clear\s*', 'Clear '), (r'Acne Spot\s*', ''), (r'Acne\s*', ''),
 (r'Pimple\s*', ''), (r'Breakout\s*', ''), (r'Derma Skin Clear', 'Derma Skin'), (r'\bSpot\s*', ''),
]
CLAIM = re.compile(r'acne|pimple|blemish|breakout|wrinkle|line reduction|fine line|menopause|puffing|pigment|eczema|rosacea|redness|whiten|anti-?age|anti-?aging|\bspots?\b|scar\b', re.I)
def clean_en(s):
    s = str(s or ''); o = s
    for a, b in SUBS: s = re.sub(a, b, s, flags=re.I)
    s = re.sub(r'(?i)\b(anti-?)?(acne|pimples?|blemish(es)?|breakouts?|wrinkles?|menopause|de-?puffing|hyperpigmentation|pigmentation|pigment|eczema|rosacea|redness|whitening|ageing|aging)\b\s*', '', s)
    s = re.sub(r'\s*·\s*(·\s*)+', ' · ', s); s = re.sub(r'(^\s*·\s*|\s*·\s*$)', '', s)
    s = re.sub(r'\s{2,}', ' ', s).strip(' ·+&')
    return s if s else o
if __name__ == '__main__':
    import sys
    for l in sys.stdin: print(clean_en(l.strip()), '|', bool(CLAIM.search(clean_en(l.strip()))))
