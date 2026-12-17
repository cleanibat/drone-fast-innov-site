#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Générateur du site Drone Fast Innov (dronefastinnov.fr).

  python3 build.py              -> dist/  (production, indexable, formulaire contact.php)
  python3 build.py --preview    -> docs/  (aperçu GitHub Pages /drone-fast-innov-site/, noindex, envoi simulé)
"""
import os, sys, json, shutil, html, datetime, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from data import *  # noqa

PREVIEW = '--preview' in sys.argv
BASE = '/drone-fast-innov-site/' if PREVIEW else '/'
OUT = os.path.join(ROOT, 'docs' if PREVIEW else 'dist')
TODAY = datetime.date.today().isoformat()
SIZES = json.load(open(os.path.join(ROOT, 'assets/img/sizes.json')))
VER = hashlib.md5((open(os.path.join(ROOT, 'src/site.css')).read() + open(os.path.join(ROOT, 'src/site.js')).read()).encode()).hexdigest()[:8]
E = html.escape
SITEMAP = []
SVC = {s['k']: s for s in SERVICES}

def u(p=''): return BASE + p.lstrip('/')
def absu(p=''): return DOMAIN + '/' + p.lstrip('/')

# ------------------------------------------------------------------ icônes
def _s(d, fill=False, vb='0 0 24 24'):
    a = 'fill="currentColor"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg viewBox="{vb}" {a} aria-hidden="true">{d}</svg>'
I = {
 'check': _s('<path d="M20 6L9 17l-5-5"/>'),
 'x': _s('<path d="M18 6L6 18M6 6l12 12"/>'),
 'phone': _s('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>'),
 'arrow': _s('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 'mail': _s('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>'),
 'pin': _s('<path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/>'),
 'star': _s('<path d="M10 1.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9L10 15l-5.2 2.7 1-5.9L1.5 7.7l5.9-.8z"/>', True, '0 0 20 20'),
 'shield': _s('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/>'),
 'camera': _s('<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>'),
 'doc': _s('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M9 13h6M9 17h4"/>'),
 'drone': _s('<circle cx="5" cy="5" r="3"/><circle cx="19" cy="5" r="3"/><circle cx="5" cy="19" r="3"/><circle cx="19" cy="19" r="3"/><path d="M7 7l3 3M17 7l-3 3M7 17l3-3M17 17l-3-3"/><rect x="9.5" y="9.5" width="5" height="5" rx="1.2"/>'),
 'pole': _s('<path d="M4 21L19 4"/><path d="M17 2.5l4 4M15.5 8.5l-2-2"/><path d="M2.5 21.5h5"/>'),
 'lift': _s('<rect x="7" y="3" width="10" height="5" rx="1"/><path d="M9 8l6 4-6 4 6 4M5 21h14"/>'),
 'brush': _s('<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="2"/><path d="M12 5v3M12 16v3M5 12h3M16 12h3"/>'),
 'gutter': _s('<path d="M3 6h18v4a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z"/><path d="M16 13v8"/><circle cx="8" cy="9" r="1"/>'),
 'drop': _s('<path d="M12 2.7S5 10 5 14.5a7 7 0 0 0 14 0C19 10 12 2.7 12 2.7z"/>'),
 'home': _s('<path d="M3 10.5L12 3l9 7.5V21H3z"/><path d="M9 21v-7h6v7"/>'),
 'wall': _s('<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 9h18M3 15h18M9 4v5M15 9v6M9 15v5"/>'),
 'sun': _s('<rect x="3" y="9" width="18" height="11" rx="1"/><path d="M3 14.5h18M9 9v11M15 9v11M12 2v3M5.6 4.6l1.4 1.4M18.4 4.6L17 6"/>'),
 'leaf': _s('<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>'),
 'digger': _s('<path d="M2 18h12v-5H6l-2 3"/><path d="M14 13l4-6 4 3-2 4"/><circle cx="5" cy="19.5" r="1.5"/><circle cx="11" cy="19.5" r="1.5"/>'),
 'clock': _s('<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>'),
}
SVC_ICON = {'toiture': 'home', 'facade': 'wall', 'solaire': 'sun', 'gouttieres': 'gutter', 'inspection': 'camera', 'amenagement': 'digger'}
G_LOGO = '<svg class="g-logo" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg>'
def stars(n=5): return f'<span class="stars" role="img" aria-label="{n} étoiles sur 5">' + I['star'] * n + '</span>'

LOGO_MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true"><g fill="none" stroke-width="3"><path d="M20 20L9 9M20 20l11-11M20 20L9 31M20 20l11 11" stroke="currentColor"/>'
             '<circle cx="9" cy="9" r="6" stroke="var(--orange)"/><circle cx="31" cy="9" r="6" stroke="var(--orange)"/><circle cx="9" cy="31" r="6" stroke="var(--orange)"/><circle cx="31" cy="31" r="6" stroke="var(--orange)"/></g>'
             '<rect x="15.5" y="15.5" width="9" height="9" rx="2.5" fill="currentColor"/></svg>')

# ------------------------------------------------------------------ images
def _best(name):
    for w in (960, 1600, 480):
        if os.path.exists(os.path.join(ROOT, f'assets/img/{name}-{w}.webp')): return w
def srcset(name):
    return ', '.join(f"{u(f'assets/img/{name}-{w}.webp')} {w}w" for w in (480, 960, 1600)
                     if os.path.exists(os.path.join(ROOT, f'assets/img/{name}-{w}.webp')))
def img(name, alt='', sizes='(max-width: 760px) 100vw, 50vw', eager=False, pos=None):
    w, h = SIZES[name]
    attrs = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    if pos: attrs += f' style="object-position:{pos}"'
    return f'<img src="{u(f"assets/img/{name}-{_best(name)}.webp")}" srcset="{srcset(name)}" sizes="{sizes}" width="{w}" height="{h}" alt="{E(alt)}" {attrs}>'

# ------------------------------------------------------------------ tête
def head(title, desc, path, schema=None, index=True, preload=None):
    canon = absu(path)
    robots = 'noindex, nofollow' if PREVIEW else ('index, follow, max-image-preview:large' if index else 'noindex, follow')
    if GTM_ID and not PREVIEW:
        gtm = f"""<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>"""
    else:
        gtm = '<!-- Google Tag Manager : renseigner GTM_ID dans src/data.py -->'
    ld = ''.join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '</script>\n' for s in (schema or []))
    pre = ''
    if preload:
        pre = f'<link rel="preload" as="image" href="{u(f"assets/img/{preload}-{_best(preload)}.webp")}" imagesrcset="{srcset(preload)}" imagesizes="(max-width: 980px) 100vw, 50vw" fetchpriority="high">\n'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0a1626">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{absu('assets/img/og-drone-fast-innov.jpg')}">
<link rel="icon" href="{u('favicon.ico')}" sizes="48x48">
<link rel="icon" href="{u('assets/img/icon-192.png')}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{u('assets/img/icon-180.png')}">
<link rel="preload" href="{u('assets/fonts/intertight.woff2')}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{u('assets/fonts/inter.woff2')}" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="{u('assets/css/site.css')}?v={VER}">
<script src="{u('assets/js/site.js')}?v={VER}" defer></script>
{gtm}
{ld}</head>
"""

def org_schema():
    return {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": DOMAIN + "/#entreprise",
        "name": BRAND, "url": DOMAIN + "/", "telephone": PHONE_INTL, "email": EMAIL,
        "logo": absu('assets/img/icon-512.png'), "image": absu('assets/img/og-drone-fast-innov.jpg'),
        "description": "Nettoyage et traitement de toitures et de façades à la perche, à la nacelle ou au drone, autour de Seurre (Côte-d’Or, Saône-et-Loire, Jura).",
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": POSTCODE, "addressLocality": CITY, "addressRegion": "Bourgogne-Franche-Comté", "addressCountry": "FR"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "areaServed": [{"@type": "City", "name": c} for c in ZONE_ALL],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": RATING.replace(',', '.'), "reviewCount": REVIEW_COUNT, "bestRating": 5},
        "sameAs": [GMB_URL, FACEBOOK, INSTAGRAM], "founder": {"@type": "Person", "name": OWNER},
        "identifier": {"@type": "PropertyValue", "propertyID": "SIRET", "value": SIRET.replace(' ', '')},
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": absu(s['slug'])}} for s in SERVICES],
    }
def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}
def crumb_schema(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": absu(p)} for i, (n, p) in enumerate(items)]}

# ------------------------------------------------------------------ en-tête / pied
def brand_html():
    return f'<a class="brand" href="{u()}" aria-label="{BRAND}, accueil">{LOGO_MARK}<span><b>Drone Fast <i>Innov</i></b><small>Toiture · Façade</small></span></a>'

NAV = [(s['nav'], s['slug']) for s in SERVICES[:5]] + [('Méthodes', 'nos-methodes/'), ('Réalisations', 'realisations/')]

def header(current=''):
    cur = ' aria-current="page"'
    nav = ''.join(f'<a href="{u(p)}"{cur if p == current else ""}>{n}</a>' for n, p in NAV)
    mnav = ''.join(f'<a href="{u(s["slug"])}"><span>{I[SVC_ICON[s["k"]]]}</span>{E(s["nav"])}</a>' for s in SERVICES)
    mnav += f'<a href="{u("nos-methodes/")}"><span>{I["drone"]}</span>Méthodes et matériel</a><a href="{u("realisations/")}"><span>{I["camera"]}</span>Réalisations</a>'
    return f"""<body><a class="skip" href="#contenu">Aller au contenu</a>
<header class="hdr"><div class="hdr-in">{brand_html()}<nav class="nav" aria-label="Menu principal">{nav}</nav>
<div class="hdr-cta"><a class="hdr-tel" href="tel:{PHONE_INTL}" aria-label="Appeler le {PHONE}">{I['phone']}<span>{PHONE}</span></a><a class="btn btn-or btn-sm" href="{u('contact/')}">Devis gratuit</a></div>
<button class="burger" type="button" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i></button></div></header>
<nav class="mnav" id="mnav" aria-label="Menu mobile">{mnav}<a class="btn btn-or btn-block" href="{u('contact/')}">Demander un devis gratuit {I['arrow']}</a>
<p class="mnav-tel"><a href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></p></nav>
<main id="contenu">"""

def footer():
    year = datetime.date.today().year
    svc = ''.join(f'<li><a href="{u(s["slug"])}">{E(s["name"])}</a></li>' for s in SERVICES)
    towns = ''.join(f'<li>{E(t)}</li>' for t in ZONE_MAIN)
    cities = ''.join(f'<li><a href="{u(c["slug"])}">Toiture à {E(c["name"])}</a></li>' for c in CITIES)
    return f"""</main>
<footer class="ftr"><div class="wrap">
<div class="ftr-top"><div><span class="eyebrow">Devis gratuit</span><h2>Votre toit mérite <em>la bonne méthode.</em></h2></div><div class="btns"><a class="btn btn-or" href="{u('contact/')}">Demander un devis {I['arrow']}</a><a class="btn btn-line" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a></div></div>
<div class="ftr-grid">
<div>{brand_html()}<p>Nettoyage et traitement de toitures, façades, murs et panneaux solaires, à la perche, à la nacelle ou au drone.</p>
<a class="ftr-rating" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}<b>{RATING}</b>{stars()}<span>{REVIEW_COUNT} avis</span></a></div>
<div><h4>Prestations</h4><ul>{svc}</ul></div>
<div><h4>Secteur</h4><ul>{towns}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:{PHONE_INTL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{STREET}<br>{POSTCODE} {CITY}</li>{cities}<li><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a> · <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a></li></ul></div>
</div>
<div class="ftr-bottom"><span>© {year} {BRAND} · {OWNER} · SIRET {SIRET}</span><span><a href="{u('mentions-legales/')}">Mentions légales</a> · <a href="{u('confidentialite/')}">Confidentialité</a></span></div></div></footer>
<nav class="mbar" aria-label="Actions rapides"><a class="m-tel" href="tel:{PHONE_INTL}">{I['phone']}Appeler</a><a class="m-devis" href="{u('contact/')}">Devis gratuit {I['arrow']}</a></nav>
</body></html>"""

def write(path, content, sitemap=True):
    dest = os.path.join(OUT, path, 'index.html') if path else os.path.join(OUT, 'index.html')
    if path.endswith('.html'): dest = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'w').write(content)
    if sitemap: SITEMAP.append(path)

# ------------------------------------------------------------------ blocs
def eyebrow(t): return f'<span class="eyebrow">{E(t)}</span>'
def intro(eb, h2, p='', center=False):
    return (f'<div class="sec-head{" center" if center else ""} rv"><div>{eyebrow(eb)}<h2>{h2}</h2></div>' + (f'<p>{p}</p>' if p else '') + '</div>')
def reas_list():
    return '<ul class="reas">' + ''.join(f'<li>{I["check"]}{E(r)}</li>' for r in REASSURANCE) + '</ul>'

def google_chip(dark=True):
    return (f'<a class="gchip{"" if dark else " gchip-light"}" href="{GMB_URL}" target="_blank" rel="noopener">{G_LOGO}<b>{RATING}</b>{stars()}'
            f'<span>{REVIEW_COUNT} avis Google</span></a>')

def hero(h1, lead, photo, alt, crumbs=None, photo2=None, badge='Drone pulvérisateur', small=False, ctas=True):
    cr = ''
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Fil d’Ariane"><a href="' + u() + '">Accueil</a><b>/</b>' + '<b>/</b>'.join(
            (f'<a href="{u(p)}">{E(n)}</a>' if k < len(crumbs) - 1 else f'<span aria-current="page">{E(n)}</span>') for k, (n, p) in enumerate(crumbs)) + '</nav>'
    c = (f'<div class="hero-ctas"><a class="btn btn-or" href="#devis">Demander un devis gratuit {I["arrow"]}</a>'
         f'<a class="btn btn-line" href="tel:{PHONE_INTL}">{I["phone"]}{PHONE}</a></div>{reas_list()}') if ctas else ''
    sub = f'<figure class="hero-sub">{img(photo2, "", "220px")}</figure>' if photo2 else ''
    return f"""<section class="hero{' hero-sm' if small else ''}"><div class="wrap hero-grid">
<div class="hero-main">{cr}<div class="hero-top">{eyebrow(TAGLINE + ' · ' + ZONE_DEPTS)}</div><h1>{h1}</h1><p class="lead">{lead}</p>{c}</div>
<div class="hero-media"><figure class="hero-img">{img(photo, alt, '(max-width:980px) 100vw, 46vw', eager=True)}<figcaption><span class="dot"></span>{E(badge)}</figcaption></figure>{sub}{google_chip()}</div>
</div></section>"""

def trust_strip():
    items = [('shield', 'Assuré', 'RC pro et assurance drone'), ('doc', 'Devis gratuit', 'Visite et diagnostic sur place'),
             ('camera', 'Vues aériennes', 'Avant et après, offertes'), ('pin', '50 à 60 km', 'autour de Seurre')]
    return '<section class="trust"><div class="wrap trust-in">' + ''.join(
        f'<div class="trust-it">{I[i]}<span><b>{E(a)}</b>{E(b)}</span></div>' for i, a, b in items) + '</div></section>'

def service_cards(exclude=None, limit=None):
    out = ''; n = 0
    for s in SERVICES:
        if s['k'] == exclude: continue
        n += 1
        if limit and n > limit: break
        out += (f'<a class="card rv" href="{u(s["slug"])}"><div class="card-img">{img(s["photo"], s["alt"], "(max-width:640px) 100vw, 50vw")}</div>'
                f'<div class="card-ov"><span class="card-ico">{I[SVC_ICON[s["k"]]]}</span><h3>{E(s["name"])}</h3><p>{E(s["card"])}</p></div><span class="card-arr">{I["arrow"]}</span></a>')
    return f'<div class="cards{" cards-even" if exclude else ""}">{out}</div>'

def materiel_grid():
    return '<div class="specs">' + ''.join(
        f'<div class="spec rv"><div class="spec-top"><span class="spec-ico">{I[ic]}</span><span class="spec-val">{E(v)}<small>{E(un)}</small></span></div><h3>{E(t)}</h3><p>{E(p)}</p></div>'
        for ic, v, un, t, p in MATERIEL) + '</div>'

def methodes_toit():
    rows = ''.join(f'<div class="meth rv"><span class="meth-n">{n}</span><div class="meth-h"><h3>{E(t)}</h3><span class="meth-tool">{E(tool)}</span></div>'
                   f'<p>{E(p)}</p><p class="meth-for"><b>Pour :</b> {E(f)}</p></div>' for n, t, tool, p, f in METHODES_TOIT)
    return f'<div class="meths">{rows}</div>'

def drone_yes_no():
    oui = ''.join(f'<li>{I["check"]}{E(x)}</li>' for x in DRONE_OUI)
    non = ''.join(f'<li>{I["arrow"]}{E(x)}</li>' for x in DRONE_NON)
    return f"""<div class="yn rv"><div class="yn-col yn-yes"><h3>{I['drone']}Le drone, quand il est utile</h3><ul>{oui}</ul></div>
<div class="yn-col yn-no"><h3>{I['pole']}La perche ou la nacelle, plutôt pour</h3><ul>{non}</ul></div></div>"""

def methodes_section(full=False):
    more = '' if full else f'<p class="more-row"><a class="btn btn-ghost" href="{u("nos-methodes/")}">Voir tout notre matériel {I["arrow"]}</a></p>'
    return f"""<section class="sec sec-dark grid-bg" id="methodes"><div class="wrap">
{intro('Méthodes et matériel', 'Le drone est un outil. <em>Pas le seul.</em>', 'Chaque toiture est différente. Nous choisissons la méthode selon le matériau, l’état des tuiles et l’accès, et nous vous l’expliquons avant de commencer.')}
{materiel_grid()}
<div class="sub-head rv"><h3 class="h-sub">Quatre façons de traiter une toiture</h3></div>
{methodes_toit()}
{drone_yes_no()}
{more}</div></section>"""

def before_after(pairs=None):
    items = AVANT_APRES if pairs is None else [p for p in AVANT_APRES if p[0] in pairs]
    out = ''
    for a, b, t, d in items:
        out += (f'<figure class="ba rv"><div class="ba-imgs"><div class="ba-img">{img(a, t + ", avant", "(max-width:640px) 50vw, 25vw")}<span>Avant</span></div>'
                f'<div class="ba-img">{img(b, t + ", après", "(max-width:640px) 50vw, 25vw")}<span class="after">Après</span></div></div>'
                f'<figcaption><b>{E(t)}</b>{E(d)}</figcaption></figure>')
    return f'<div class="bas">{out}</div>'

def avis_section(limit=None, dark=False):
    items = AVIS[:limit] if limit else AVIS
    cards = ''.join(f'<blockquote class="avis rv"><div class="avis-top">{stars(n)}{"<span class=tag>" + E(tag) + "</span>" if tag else ""}</div><p>« {E(t)} »</p>'
                    f'<footer><span class="av">{E(nm[0])}</span><span><b>{E(nm)}</b>{E(when)} · Google</span></footer></blockquote>' for nm, n, when, tag, t in items)
    return f"""<section class="sec{' sec-sky' if not dark else ''}" id="avis"><div class="wrap">
<div class="sec-head rv"><div>{eyebrow('Avis clients')}<h2>{RATING}/5, <em>{REVIEW_COUNT} avis Google</em></h2></div>
<div class="avis-sum">{google_chip(False)}<p>Avis publiés sur notre fiche Google, reproduits tels quels.</p></div></div>
<div class="avis-grid">{cards}</div></div></section>"""

def steps():
    return '<div class="steps">' + ''.join(f'<div class="step rv"><span class="step-n">0{k + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for k, (t, p) in enumerate(ETAPES)) + '</div>'

def gallery(names=None):
    items = [r for r in REALISATIONS if names is None or r[0] in names]
    if names:
        extra = [n for n in names if n not in [r[0] for r in items]]
        items += [(n, '', '') for n in extra]
        items.sort(key=lambda r: names.index(r[0]))
    lay = ['w2 h2', 'h2', '', '', 'w2', '', 'h2', '', 'w2', '', '', '']
    out = ''
    for k, (n, t, d) in enumerate(items):
        cap = f'<figcaption>{E(t)}<span>{E(d)}</span></figcaption>' if t else ''
        out += f'<figure class="{lay[k % len(lay)] if names is None else ["w2 h2", "h2", "", ""][k % 4]} rv">{img(n, t or "Chantier Drone Fast Innov", "(max-width:640px) 85vw, 50vw")}{cap}</figure>'
    return f'<div class="gallery">{out}</div>'

def faq(items):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{E(q)}<i aria-hidden="true"></i></summary><p>{E(a)}</p></details>' for q, a in items) + '</div>'
def faq_section(items):
    return f"""<section class="sec"><div class="wrap faq-grid"><div class="faq-side rv">{eyebrow('Questions fréquentes')}<h2>Vos questions, <em>nos réponses</em></h2>
<p>Une autre question ? Appelez-nous, nous vous répondons directement.</p><div class="btns"><a class="btn btn-dark" href="#devis">Demander un devis {I['arrow']}</a><a class="btn btn-ghost" href="tel:{PHONE_INTL}">{PHONE}</a></div></div>
{faq(items)}</div></section>"""

MAP_SRC = 'https://maps.google.com/maps?q=Seurre&ll=46.99,5.10&z=9&t=m&hl=fr&output=embed'
def zone_section():
    towns = ''.join(f'<li>{E(t)}</li>' for t in ZONE_ALL)
    return f"""<section class="sec sec-sky"><div class="wrap zone">
<div class="rv">{eyebrow('Zone d’intervention')}<h2>Autour de Seurre, <em>dans un rayon de 50 à 60 km</em></h2>
<p>Basés à {CITY}, à côté de Seurre, nous intervenons en {ZONE_DEPTS} : de Dijon à Lons-le-Saunier, de Beaune à Dole.</p>
<ul class="towns">{towns}</ul>
<a class="btn btn-dark" href="#devis">Vérifier pour ma commune {I['arrow']}</a></div>
<div class="zone-map rv"><iframe src="{MAP_SRC}" title="Carte du secteur d’intervention autour de Seurre" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div></div></section>"""

# ------------------------------------------------------------------ formulaire
def form_card(source, preset=None, title='Votre devis gratuit', sub='Gratuit et sans engagement. Nous vous rappelons dans la journée.'):
    preview_attr = f' data-preview="{u("merci/")}"' if PREVIEW else ''
    projets = ''.join(f'<label class="opt"><input type="checkbox" name="Projet[]" value="{E(l)}"{" checked" if k == preset else ""}><span>{I[SVC_ICON[k]]}{E(l)}</span></label>' for k, l in FORM_PROJETS)
    biens = ''.join(f'<label class="opt opt-s"><input type="radio" name="Bien" value="{E(b)}"><span>{E(b)}</span></label>' for b in FORM_BIENS)
    surf = ''.join(f'<option>{E(s)}</option>' for s in FORM_SURFACES)
    note = '<p class="preview-note">Aperçu : l’envoi est simulé. Une fois le site en ligne, la demande arrive par e-mail.</p>' if PREVIEW else ''
    return f"""<form class="form-card devis" id="devis-form" method="post" action="{u('contact.php')}" enctype="multipart/form-data"{preview_attr}>
 <div class="fc-head"><h3>{E(title)}</h3><span class="fc-step" aria-hidden="true">Étape <b>1</b>/3</span></div><p class="sub">{E(sub)}</p>
 <div class="progress" aria-hidden="true"><span></span><span></span><span></span></div>
 <p class="f-alert" role="alert" hidden></p>
 <input type="hidden" name="Source" value="{E(source)}"><input type="hidden" name="_t" value=""><input type="hidden" name="gclid" value=""><input type="hidden" name="utm" value="">
 <div class="hp" aria-hidden="true"><label>Ne pas remplir <input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
 <div class="f-step">
  <fieldset><legend>Que faut-il nettoyer ? <i>(plusieurs choix possibles)</i></legend><div class="opts" data-need-one>{projets}</div></fieldset>
  <fieldset><legend>Type de bien</legend><div class="opts opts-4">{biens}</div></fieldset>
  <p class="f-err">Choisissez au moins une prestation.</p>
  <div class="f-nav"><button class="btn btn-or" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="row"><div class="fld"><label for="f-commune">Commune</label><input id="f-commune" name="Commune" required autocomplete="address-level2" placeholder="Ex. Seurre, Beaune, Dole"></div>
  <div class="fld"><label for="f-surf">Surface approximative</label><select id="f-surf" name="Surface">{surf}</select></div></div>
  <div class="fld"><label for="f-msg">Quelques mots sur votre besoin <i>(facultatif)</i></label><textarea id="f-msg" name="Message" placeholder="Ex. toiture en tuiles mécaniques couverte de mousse, maison de plain-pied, pas de grattage depuis 10 ans…"></textarea></div>
  <div class="fld"><label for="f-photos">Photos <i>(facultatif, elles nous aident à préparer la visite)</i></label><input id="f-photos" type="file" name="photos[]" accept="image/*" multiple></div>
  <p class="f-err">Indiquez la commune.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-or" type="button" data-next>Continuer {I['arrow']}</button></div>
 </div>
 <div class="f-step">
  <div class="fld"><label for="f-nom">Nom et prénom</label><input id="f-nom" name="Nom" required autocomplete="name"></div>
  <div class="row"><div class="fld"><label for="f-tel">Téléphone</label><input id="f-tel" name="Téléphone" type="tel" required autocomplete="tel" pattern="[0-9 +.\(\)\-]{{10,}}" placeholder="06 12 34 56 78"></div>
  <div class="fld"><label for="f-mail">E-mail <i>(facultatif)</i></label><input id="f-mail" name="Email" type="email" autocomplete="email"></div></div>
  <p class="f-err">Indiquez votre nom et un numéro de téléphone valide.</p>
  <div class="f-nav"><button class="btn btn-ghost" type="button" data-prev>Retour</button><button class="btn btn-or" type="submit">Recevoir mon devis</button></div>
  <p class="consent">Vos informations servent uniquement à traiter votre demande. <a href="{u('confidentialite/')}">Confidentialité</a></p>
 </div>
 <p class="f-or">Plus simple ? Appelez le <a href="tel:{PHONE_INTL}">{PHONE}</a></p>
 {note}
</form>"""

def quote_section(source, preset=None, h2='Parlons de <em>votre toiture</em>'):
    return f"""<section class="sec sec-dark grid-bg" id="devis"><div class="wrap quote">
<div class="quote-side rv">{eyebrow('Devis gratuit')}<h2>{h2}</h2>
<p>Trois étapes, une minute. Nous vous rappelons pour organiser une visite et vous remettre un devis détaillé.</p>
<ul class="checks">
 <li>{I['check']}<span><b>Visite et diagnostic gratuits</b><br>Nous venons voir l’état réel de la toiture ou de la façade.</span></li>
 <li>{I['check']}<span><b>Un devis écrit et détaillé</b><br>Méthode, produits, surface et prix, sans engagement.</span></li>
 <li>{I['check']}<span><b>Vues aériennes offertes</b><br>Photos par drone avant et après le chantier.</span></li>
</ul>
<div class="contact-lines"><a href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a href="mailto:{EMAIL}">{I['mail']}{EMAIL}</a></div>
</div><div class="rv">{form_card(source, preset)}</div></div></section>"""

def split(eb, h2, p, photo, alt, extra='', reverse=False, cls=''):
    return f"""<section class="sec {cls}"><div class="wrap split{' split-rev' if reverse else ''}">
<div class="split-img rv">{img(photo, alt, '(max-width:960px) 100vw, 50vw')}</div>
<div class="rv">{eyebrow(eb)}<h2>{h2}</h2><p>{p}</p>{extra}</div></div></section>"""

# ================================================================== PAGES
def build_home():
    body = hero('Nettoyage de toiture et de façade, <em>au drone, à la perche ou à la nacelle</em>',
                f'Démoussage, traitement et nettoyage de toitures, façades, murs et panneaux solaires autour de Seurre, Beaune, Dijon, Dole et Chalon-sur-Saône. Nous choisissons l’outil selon votre toit, pas l’inverse.',
                'drone-faitage', 'Drone pulvérisant un traitement anti-mousse sur une toiture', photo2='pignon-apres')
    body += trust_strip()
    body += f"""<section class="sec"><div class="wrap">{intro('Nos prestations', 'Toitures, façades <em>et tout ce qui est en hauteur</em>', 'Une seule entreprise pour la toiture, la façade, les murs, les gouttières et les panneaux solaires, chez les particuliers comme chez les professionnels.')}
{service_cards()}</div></section>"""
    body += methodes_section()
    body += f"""<section class="sec"><div class="wrap">{intro('Avant / après', 'Des résultats <em>que l’on peut voir</em>', 'Photos de nos chantiers, sans retouche.')}
{before_after()}<p class="more-row"><a class="btn btn-ghost" href="{u('realisations/')}">Toutes nos réalisations {I['arrow']}</a></p></div></section>"""
    body += avis_section(limit=9)
    body += f"""<section class="sec"><div class="wrap">{intro('Comment ça se passe', 'Du premier appel <em>aux photos après chantier</em>')}{steps()}</div></section>"""
    body += zone_section()
    body += faq_section(FAQ_GENERALE)
    body += quote_section('Accueil')
    write('', head('Nettoyage de toiture et façade par drone autour de Seurre | Drone Fast Innov',
                   'Démoussage, traitement et nettoyage de toitures, façades et panneaux solaires au drone, à la perche ou à la nacelle autour de Seurre, Beaune, Dijon, Dole et Chalon. Devis gratuit, 4,9/5 sur Google.',
                   '', schema=[org_schema(), faq_schema(FAQ_GENERALE)], preload='drone-faitage') + header() + body + footer())

def build_service(s):
    k = s['k']
    faqs = s['faq'] + [f for f in FAQ_GENERALE if f[0] not in [x[0] for x in s['faq']]][:4]
    body = hero(s['h1'], s['lead'], s['photo'], s['alt'], crumbs=[(s['name'], s['slug'])], badge=s['name'])
    body += trust_strip()
    tiles = ''.join(f'<div class="feat rv"><span class="feat-n">0{n + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for n, (t, p) in enumerate(s['items']))
    body += f"""<section class="sec"><div class="wrap">{intro('Ce que nous faisons', E(s['name']) + ' : <em>en détail</em>')}<div class="feats">{tiles}</div>
<ul class="tags rv">{''.join(f'<li>{E(t)}</li>' for t in s['tags'])}</ul></div></section>"""
    if k in ('toiture', 'solaire', 'facade', 'gouttieres'):
        body += methodes_section()
    pairs = {'toiture': ['tuiles-avant', 'toiture-solaire-avant'], 'facade': ['pignon-avant', 'mur-avant'], 'solaire': ['toiture-solaire-avant']}.get(k)
    if pairs:
        body += f"""<section class="sec"><div class="wrap">{intro('Avant / après', 'Le résultat <em>en photos</em>')}{before_after(pairs)}</div></section>"""
    body += f"""<section class="sec{' sec-sky' if pairs else ''}"><div class="wrap">{intro('Sur le terrain', 'Quelques <em>chantiers</em>')}{gallery(s['gal'])}</div></section>"""
    body += avis_section(limit=6, dark=False) if k != 'amenagement' else ''
    body += f"""<section class="sec"><div class="wrap">{intro('Comment ça se passe', 'Quatre étapes, <em>c’est tout</em>')}{steps()}</div></section>"""
    body += zone_section()
    body += faq_section(faqs)
    body += quote_section(s['name'], k, h2=f'Votre projet de {E(s["nav"].lower())}, <em>en une minute</em>' if k not in ('inspection', 'amenagement') else 'Parlons de <em>votre projet</em>')
    body += f"""<section class="sec sec-sky"><div class="wrap">{intro('Nos autres prestations', 'Tout l’extérieur, <em>au même endroit</em>')}{service_cards(exclude=k)}</div></section>"""
    schema = [org_schema(), faq_schema(faqs), crumb_schema([('Accueil', ''), (s['name'], s['slug'])]),
              {"@context": "https://schema.org", "@type": "Service", "name": s['name'], "serviceType": s['name'], "url": absu(s['slug']),
               "provider": {"@id": DOMAIN + "/#entreprise"}, "areaServed": ZONE_DEPTS, "description": s['desc']}]
    write(s['slug'], head(s['title'], s['desc'], s['slug'], schema=schema, preload=s['photo']) + header(s['slug']) + body + footer())

def build_city(c):
    s = SVC['toiture']
    near = ', '.join(c['near'])
    body = hero(f'Nettoyage de toiture à {E(c["name"])}, <em>au drone ou à la perche</em>',
                f'{c["intro"]} Nous intervenons à {c["name"]} et autour ({near}) pour le démoussage, le traitement et l’hydrofuge de votre toiture.',
                'drone-maison', 'Drone traitant une toiture de maison', crumbs=[(f'Toiture à {c["name"]}', c['slug'])], badge=f'Intervention à {c["name"]}')
    body += trust_strip()
    tiles = ''.join(f'<div class="feat rv"><span class="feat-n">0{n + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for n, (t, p) in enumerate(s['items']))
    body += f"""<section class="sec"><div class="wrap">{intro(f'{c["name"]} et alentours', f'Ce que nous faisons <em>à {E(c["name"])}</em>', f'Maisons, bâtiments agricoles et communes de {c["dept"]} : nous choisissons la méthode selon vos tuiles et l’accès.')}<div class="feats">{tiles}</div></div></section>"""
    body += methodes_section()
    body += f"""<section class="sec"><div class="wrap">{intro('Avant / après', 'Le résultat <em>en photos</em>')}{before_after()}</div></section>"""
    body += avis_section(limit=6)
    body += zone_section()
    body += faq_section(s['faq'] + FAQ_GENERALE[:4])
    body += quote_section(f'Toiture {c["name"]}', 'toiture', h2=f'Votre toiture à {E(c["name"])}, <em>en une minute</em>')
    body += f"""<section class="sec sec-sky"><div class="wrap">{intro('Nos prestations', 'Tout l’extérieur, <em>au même endroit</em>')}{service_cards(exclude='toiture')}</div></section>"""
    title = f'Nettoyage de toiture à {c["name"]} ({c["dept"]}) | Drone Fast Innov'
    desc = f'Démoussage et traitement de toiture à {c["name"]} et alentours, au drone, à la perche ou à la nacelle. Devis gratuit, 4,9/5 sur Google.'
    write(c['slug'], head(title, desc, c['slug'], schema=[org_schema(), crumb_schema([('Accueil', ''), (f'Toiture à {c["name"]}', c['slug'])])], preload='drone-maison')
          + header() + body + footer())

def build_methodes():
    body = hero('Nos méthodes <em>et notre matériel</em>', 'Perche télescopique de 15 m, nacelle, drone pulvérisateur, brosse motorisée, aspirateur à gouttières : nous venons avec l’outil adapté à votre toiture et à votre façade.',
                'drone-au-sol', 'Drone pulvérisateur posé au sol avant un chantier', crumbs=[('Méthodes et matériel', 'nos-methodes/')], photo2='drone-gros-plan', badge='Notre drone pulvérisateur')
    body += methodes_section(full=True)
    atelier = [('Réserve d’eau de 180 L', 'Avec enrouleur : le chantier démarre même sans point d’eau à proximité immédiate.'),
               ('Batterie 2 000 W', 'Et un convertisseur 220 V pour alimenter le matériel sur place.'),
               ('Pulvérisateur à batterie', 'Pour appliquer les traitements au sol, sur les murs et les murets.'),
               ('Matériel rangé', 'Utilitaire aménagé sur mesure : chaque outil a sa place, prêt à l’emploi.')]
    body += f"""<section class="sec"><div class="wrap">{intro('Un véhicule-atelier', 'Équipés pour travailler <em>en autonomie</em>', 'Notre utilitaire est aménagé sur mesure pour arriver sur le chantier avec tout le nécessaire.')}
<div class="feats">{''.join(f'<div class="feat rv"><span class="feat-n">0{n + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for n, (t, p) in enumerate(atelier))}</div></div></section>"""
    body += f"""<section class="sec sec-sky"><div class="wrap">{intro('Sécurité', 'Personne <em>sur votre toit</em>')}
<div class="feats">{''.join(f'<div class="feat rv"><span class="feat-n">0{n + 1}</span><h3>{E(t)}</h3><p>{E(p)}</p></div>' for n, (t, p) in enumerate([
        ('Depuis le sol', 'La perche et le drone permettent de traiter la toiture sans marcher sur les tuiles, ce qui évite d’en casser.'),
        ('Pas de haute pression sur les tuiles', 'Grattage, basse pression et traitement : des méthodes qui respectent le matériau.'),
        ('Vols déclarés', 'Les vols du drone sont préparés et déclarés quand le secteur l’exige.'),
        ('Assurances', 'Responsabilité civile professionnelle, atteintes à l’environnement comprises, et assurance drone.')]))}</div></div></section>"""
    body += faq_section(FAQ_GENERALE[:4])
    body += quote_section('Méthodes')
    write('nos-methodes/', head('Méthodes et matériel de nettoyage de toiture | Drone Fast Innov',
          'Perche télescopique 15 m, nacelle, drone pulvérisateur, brosse motorisée, aspirateur à gouttières : la bonne méthode pour chaque toiture autour de Seurre.',
          'nos-methodes/', schema=[org_schema(), faq_schema(FAQ_GENERALE[:4]), crumb_schema([('Accueil', ''), ('Méthodes et matériel', 'nos-methodes/')])], preload='drone-au-sol')
          + header('nos-methodes/') + body + footer())

def build_realisations():
    body = hero('Nos <em>réalisations</em>', 'Toitures, façades, murs, panneaux solaires et aménagements extérieurs : des photos de nos chantiers, prises au sol et par drone.',
                'mur-pendant', 'Mur en cours de nettoyage', crumbs=[('Réalisations', 'realisations/')], badge='Chantier en cours', ctas=False, small=True)
    body += f"""<section class="sec"><div class="wrap">{intro('Avant / après', 'Le même endroit, <em>avant et après</em>')}{before_after()}</div></section>"""
    body += f"""<section class="sec sec-sky"><div class="wrap">{intro('En images', 'Sur nos <em>chantiers</em>')}{gallery()}</div></section>"""
    body += avis_section(limit=6)
    body += quote_section('Réalisations')
    write('realisations/', head('Réalisations : toitures et façades nettoyées | Drone Fast Innov',
          'Photos avant/après de toitures, façades, murs et panneaux solaires nettoyés par Drone Fast Innov autour de Seurre, Beaune, Dijon et Dole.', 'realisations/',
          schema=[org_schema(), crumb_schema([('Accueil', ''), ('Réalisations', 'realisations/')])], preload='mur-pendant') + header('realisations/') + body + footer())

def build_contact():
    body = hero('Demande de <em>devis gratuit</em>', f'Décrivez votre besoin en trois étapes ou appelez le {PHONE}. Nous vous rappelons dans la journée pour organiser la visite.',
                'drone-hangar', 'Drone au travail sur un bâtiment agricole', crumbs=[('Contact', 'contact/')], badge='Devis gratuit', ctas=False, small=True)
    body += quote_section('Contact', h2='Votre demande, <em>en une minute</em>')
    body += zone_section()
    write('contact/', head('Contact et devis gratuit | Drone Fast Innov',
          f'Demandez votre devis gratuit de nettoyage de toiture, façade ou panneaux solaires autour de Seurre. Téléphone {PHONE} ou formulaire.', 'contact/',
          schema=[org_schema()], preload='drone-hangar') + header('contact/') + body + footer())

def simple_page(path, title, desc, h1, content, index=True):
    body = f"""<section class="sec page-top"><div class="wrap prose"><nav class="crumbs crumbs-dark"><a href="{u()}">Accueil</a><b>/</b><span>{E(h1)}</span></nav><h1>{E(h1)}</h1>{content}</div></section>"""
    write(path, head(title, desc, path, index=index) + header() + body + footer(), sitemap=index)

def build_legal():
    L = LEGAL
    rows = [('Entreprise', f'{BRAND}, {L["statut"]}'), ('Exploitant', OWNER), ('Siège', L['siege']), ('SIRET', L['siret']), ('TVA', L['tva']),
            ('Directeur de la publication', L['directeur']), ('Assurances', L['assurance'])]
    lst = ''.join(f'<li><b>{a} :</b> {E(b)}</li>' for a, b in rows if b)
    med = f'<h2>Médiation de la consommation</h2><p>{E(L["mediateur"])}</p>' if L['mediateur'] else ''
    simple_page('mentions-legales/', 'Mentions légales | Drone Fast Innov', 'Mentions légales du site dronefastinnov.fr.', 'Mentions légales', f"""
<h2>Éditeur du site</h2><ul>{lst}<li><b>Téléphone :</b> {PHONE}</li><li><b>E-mail :</b> <a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
<h2>Hébergement</h2><p>{E(HOST)}.</p>{med}
<h2>Propriété intellectuelle</h2><p>Les textes et photos de ce site appartiennent à {BRAND}. Toute reproduction sans autorisation écrite est interdite.</p>
<h2>Données personnelles</h2><p>Voir notre <a href="{u('confidentialite/')}">politique de confidentialité</a>.</p>""", index=False)

def build_privacy():
    simple_page('confidentialite/', 'Politique de confidentialité | Drone Fast Innov', f'Comment {BRAND} traite les données transmises par le formulaire de devis.', 'Politique de confidentialité', f"""
<h2>Données collectées</h2><p>Lorsque vous nous contactez par le formulaire, par téléphone ou par e-mail, nous pouvons recueillir : nom et prénom, téléphone, adresse e-mail, commune, description de votre besoin et les photos que vous choisissez d’envoyer.</p>
<h2>Utilisation</h2><ul><li>répondre à votre demande et organiser la visite ;</li><li>préparer et vous transmettre un devis ;</li><li>assurer le suivi de votre demande.</li></ul>
<h2>Base légale</h2><p>Le traitement repose sur votre demande de devis et sur les mesures précontractuelles nécessaires à son établissement.</p>
<h2>Destinataires</h2><p>Les informations sont destinées à {BRAND} et aux prestataires techniques nécessaires au fonctionnement du site (hébergeur, messagerie). Elles ne sont jamais vendues.</p>
<h2>Durée de conservation</h2><p>Les données des demandes sans suite sont conservées au plus trois ans après le dernier contact.</p>
<h2>Mesure d’audience et publicité</h2><p>Le site peut utiliser des outils de Google (Google Tag Manager, Google Ads) et de Meta pour mesurer l’efficacité de nos annonces, par exemple le nombre de demandes reçues après un clic.</p>
<h2>Vos droits</h2><p>Vous disposez d’un droit d’accès, de rectification, d’effacement, de limitation et d’opposition. Écrivez-nous à <a href="mailto:{EMAIL}">{EMAIL}</a>. Vous pouvez aussi saisir la CNIL (cnil.fr).</p>
<h2>Responsable du traitement</h2><p>{OWNER}, {BRAND}, {LEGAL['siege']}.</p>""")

def build_merci():
    body = f"""<section class="sec page-top"><div class="wrap merci"><div class="ico">{I['check']}</div>
<h1>Merci, votre demande est <em>bien envoyée</em></h1>
<p>Nous vous rappelons dans la journée pour organiser la visite. Si c’est urgent, appelez-nous directement.</p>
<div class="hero-ctas"><a class="btn btn-or" href="tel:{PHONE_INTL}">{I['phone']}{PHONE}</a><a class="btn btn-ghost" href="{u()}">Retour au site</a></div>
</div></section>"""
    write('merci/', head('Demande envoyée | Drone Fast Innov', 'Votre demande de devis a bien été envoyée.', 'merci/', index=False) + header() + body + footer(), sitemap=False)

def build_404():
    body = f"""<section class="sec page-top"><div class="wrap merci"><h1>Page <em>introuvable</em></h1><p>Cette page n’existe pas ou a été déplacée.</p>
<div class="hero-ctas"><a class="btn btn-or" href="{u()}">Retour à l’accueil</a><a class="btn btn-ghost" href="{u('contact/')}">Demander un devis</a></div></div></section>"""
    write('404.html', head('Page introuvable | Drone Fast Innov', 'Page introuvable.', '404.html', index=False) + header() + body + footer(), sitemap=False)

# ------------------------------------------------------------------ fichiers techniques
HTACCESS = r"""# Drone Fast Innov — Apache
Options -Indexes
DirectoryIndex index.html
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^(.*)$ https://%{HTTP_HOST}/$1 [R=301,L]
RewriteCond %{HTTP_HOST} ^www\.(.+)$ [NC]
RewriteRule ^(.*)$ https://%1/$1 [R=301,L]

# Anciennes adresses (site local.fr)
RewriteRule ^traitement-de-toiture/?$ /nettoyage-de-toiture/ [R=301,L]
RewriteRule ^prise-de-vue-aerienne/?$ /inspection-de-toiture-par-drone/ [R=301,L]
RewriteRule ^demoussage-de-toit-a-dole/?$ /nettoyage-toiture-dole/ [R=301,L]
RewriteRule ^nettoyage-de-gouttieres-a-dole/?$ /nettoyage-de-gouttieres/ [R=301,L]

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript application/json image/svg+xml application/xml
</IfModule>
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType image/webp "access plus 1 year"
  ExpiresByType image/png "access plus 1 year"
  ExpiresByType image/jpeg "access plus 1 year"
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType text/css "access plus 1 year"
  ExpiresByType application/javascript "access plus 1 year"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Strict-Transport-Security "max-age=31536000"
</IfModule>
"""

def build_files():
    if PREVIEW:
        open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nDisallow: /\n')
        open(os.path.join(OUT, '.nojekyll'), 'w').write('')
    else:
        open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /merci/\n\nSitemap: {DOMAIN}/sitemap.xml\n')
        open(os.path.join(OUT, '.htaccess'), 'w').write(HTACCESS)
        shutil.copy(os.path.join(ROOT, 'src/contact.php'), os.path.join(OUT, 'contact.php'))
    svc = [s['slug'] for s in SERVICES]
    urls = ''.join(f'<url><loc>{absu(p)}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if p == "" else ("0.8" if p in svc else "0.6")}</priority></url>' for p in SITEMAP)
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, 'assets/img'), os.path.join(OUT, 'assets/img'), ignore=shutil.ignore_patterns('sizes.json'))
    shutil.copytree(os.path.join(ROOT, 'assets/fonts'), os.path.join(OUT, 'assets/fonts'))
    os.makedirs(os.path.join(OUT, 'assets/css')); os.makedirs(os.path.join(OUT, 'assets/js'))
    shutil.copy(os.path.join(ROOT, 'src/site.css'), os.path.join(OUT, 'assets/css/site.css'))
    shutil.copy(os.path.join(ROOT, 'src/site.js'), os.path.join(OUT, 'assets/js/site.js'))
    shutil.copy(os.path.join(ROOT, 'favicon.ico'), os.path.join(OUT, 'favicon.ico'))
    build_home()
    for s in SERVICES: build_service(s)
    for c in CITIES: build_city(c)
    build_methodes(); build_realisations(); build_contact(); build_legal(); build_privacy(); build_merci(); build_404()
    build_files()
    n = sum(len(f) for _, _, f in os.walk(OUT))
    print(f'{"Aperçu" if PREVIEW else "Production"} : {OUT} ({n} fichiers, {len(SITEMAP)} pages indexables)')

if __name__ == '__main__':
    main()
