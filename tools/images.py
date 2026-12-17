"""Prépare les images du site (WebP 480/960/1600 + tailles) et les icônes.
Usage : python3 tools/images.py
Sources : vraies photos de chantier de Jérôme, reprises de l'ancien site drone-fast-innov.fr (dossier sources/).
Les images générées par IA de l'ancien site ne sont PAS reprises.
"""
import os, json
from PIL import Image, ImageOps, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SRC = os.path.join(ROOT, 'sources')
OUT = os.path.join(ROOT, 'assets', 'img')
os.makedirs(OUT, exist_ok=True)
WIDTHS = [480, 960, 1600]

# Recadrages (gauche, haut, droite, bas en fraction) : retire le cadre orange/bleu ajouté par l'ancien site
CROP = {
    'drone-gros-plan': (.07, .06, .72, .93),
    'drone-hangar': (.27, .09, .93, .91),
    'vue-aerienne-pavillon': (.26, .13, .92, .90),
    'toiture-lichens': (.25, .11, .93, .91),
    'cheminee': (.09, .06, .73, .92),
    'vue-aerienne-toiture': (.08, .12, .73, .92),
    'gouttiere-echelle': (0, .08, 1, 1),
}

sizes = {}
for f in sorted(os.listdir(SRC)):
    name, ext = os.path.splitext(f)
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp'):
        continue
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert('RGB')
    if name in CROP:
        l, t, r, b = CROP[name]; W, H = im.size
        im = im.crop((int(W * l), int(H * t), int(W * r), int(H * b)))
    if max(im.size) > 2400:  # photos de téléphone : on limite avant de décliner
        im.thumbnail((2400, 2400), Image.LANCZOS)
    sizes[name] = list(im.size)
    for w in WIDTHS:
        if w > im.size[0] and w != WIDTHS[0]:
            continue
        r = min(1, w / im.size[0])
        im.resize((round(im.size[0] * r), round(im.size[1] * r)), Image.LANCZOS).save(
            os.path.join(OUT, f'{name}-{w}.webp'), 'WEBP', quality=80, method=6)
json.dump(sizes, open(os.path.join(OUT, 'sizes.json'), 'w'), indent=1)

# Image de partage (Open Graph) 1200x630 : drone en pulvérisation
og = ImageOps.exif_transpose(Image.open(os.path.join(SRC, 'drone-faitage.png'))).convert('RGB')
og = ImageOps.fit(og, (1200, 630), Image.LANCZOS, centering=(.5, .45))
og.save(os.path.join(OUT, 'og-drone-fast-innov.jpg'), 'JPEG', quality=84, optimize=True)

# Icônes : quadricoptère blanc sur le rouge de l'utilitaire (même dessin que le logo SVG du site)
NAVY, ORANGE = (217, 38, 28, 255), (255, 255, 255, 255)
def icon(px, pad=True):
    s = 4  # suréchantillonnage
    S = px * s
    im = Image.new('RGBA', (S, S), NAVY if pad else (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if pad:
        im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * .16), fill=NAVY)
    c = S / 2; k = S * .2  # demi-écart entre rotors
    w = int(S * .055)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.line((c, c, c + dx * k, c + dy * k), fill=(255, 255, 255, 255), width=w)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = c + dx * k, c + dy * k; r = S * .125
        d.ellipse((x - r, y - r, x + r, y + r), outline=ORANGE, width=int(S * .05))
    r = S * .085
    d.rounded_rectangle((c - r, c - r, c + r, c + r), radius=int(r * .45), fill=(255, 255, 255, 255))
    return im.resize((px, px), Image.LANCZOS)

icon(180).save(os.path.join(OUT, 'icon-180.png'), optimize=True)
icon(192).save(os.path.join(OUT, 'icon-192.png'), optimize=True)
icon(512).save(os.path.join(OUT, 'icon-512.png'), optimize=True)
icon(48).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(48, 48), (32, 32), (16, 16)])
print(len(sizes), 'photos')
