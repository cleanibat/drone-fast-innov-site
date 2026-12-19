"""Décline le logo de Jérôme (sources/logo/logo-original.webp, reçu le 19/12/2026) : fond retiré, aplats nettoyés.
Usage : python3 tools/logo.py   ->  assets/img/logo-*.webp, icônes et favicon
"""
import os
from PIL import Image, ImageChops
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
OUT = os.path.join(ROOT, 'assets', 'img')
ORANGE, NAVY = (255, 115, 5), (2, 36, 95)
src = Image.open(os.path.join(ROOT, 'sources/logo/logo-original.webp')).convert('RGB')

def detoure(im):
    """Blanc -> transparent, en gardant l'anticrénelage (couleur d'origine une fois posé sur du blanc)."""
    r, g, b = im.split()
    a = ImageChops.invert(ImageChops.darker(ImageChops.darker(r, g), b)).point(lambda v: 0 if v < 22 else v)
    px, al = im.load(), a.load(); out = Image.new('RGBA', im.size); o = out.load()
    for y in range(im.height):
        for x in range(im.width):
            v = al[x, y]
            if v: o[x, y] = tuple(max(0, min(255, round(255 + (c - 255) * 255 / v))) for c in px[x, y]) + (v,)
    return out

def aplat(im, couleur, canal):
    """Texte en couleur unie : retire les marbrures du fichier d'origine."""
    a = im.split()[canal].point(lambda v: max(0, min(255, round((215 - v) * 255 / 150))))
    out = Image.new('RGBA', im.size, couleur + (0,)); out.putalpha(a); return out

emb = src.crop((88, 160, 712, 780))
emb.paste((255, 255, 255), (690 - 88, 0, emb.width, 560 - 160))      # le début du texte ne doit pas rester dans l'emblème
emb = detoure(emb); emb = emb.crop(emb.getbbox())
nom = aplat(src.crop((680, 385, 1925, 505)), ORANGE, 2)               # canal bleu : orange sombre, blanc clair
base = src.crop((680, 515, 1925, 560))
bas = aplat(base, NAVY, 0)
for x0, x1 in ((1110, 1140), (1395, 1425)):                           # les deux points orange
    bas.paste(aplat(base.crop((x0 - 680, 0, x1 - 680, 45)), ORANGE, 2), (x0 - 680, 0))
nom_c = nom.crop(nom.getbbox())

def ecrire(im, nom_f, h):
    im.resize((round(im.width * h / im.height), h), Image.LANCZOS).save(os.path.join(OUT, nom_f), 'WEBP', quality=90, method=6)
    print(nom_f, round(im.width * h / im.height), h)
ecrire(emb, 'logo-emblem.webp', 180)
ecrire(nom_c, 'logo-nom.webp', 54)

complet = Image.new('RGBA', src.size, (0, 0, 0, 0))
e2 = src.copy(); e2.paste((255, 255, 255), (690, 0, 2000, 560)); e2.paste((255, 255, 255), (712, 0, 2000, 938)); e2 = detoure(e2)
complet.alpha_composite(e2); complet.alpha_composite(nom, (680, 385)); complet.alpha_composite(bas, (680, 515))
complet = complet.crop(complet.getbbox()); ecrire(complet, 'logo-complet.webp', 300)

def icone(px, marge=.07):
    S = 1024; fond = Image.new('RGBA', (S, S), (255, 255, 255, 255)); t = int(S * (1 - 2 * marge)); k = t / max(emb.size)
    e = emb.resize((round(emb.width * k), round(emb.height * k)), Image.LANCZOS)
    fond.alpha_composite(e, ((S - e.width) // 2, (S - e.height) // 2)); return fond.convert('RGB').resize((px, px), Image.LANCZOS)
for p in (180, 192, 512): icone(p).save(os.path.join(OUT, f'icon-{p}.png'), optimize=True)
icone(48, .01).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(48, 48), (32, 32), (16, 16)])
