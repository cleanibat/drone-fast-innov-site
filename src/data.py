# -*- coding: utf-8 -*-
"""Contenu du site Drone Fast Innov. Tout ce qui est affiché vient d'ici.
Sources : ancien site drone-fast-innov.fr, fiche Google (avis relevés le 17/12/2026), appels CleanScale des 07/12 et 16/12/2026,
pré-audit du 04/12/2026. Rien n'est inventé : ce qui reste à confirmer est listé dans le README.
"""

BRAND = 'Drone Fast Innov'
DOMAIN = 'https://dronefastinnov.fr'
OWNER = 'Jérôme Decailliot'
PHONE = '06 68 19 60 67'            # numéro de la fiche Google et de l'ancien site (le pré-audit donnait 06 64 11 46 83 : à confirmer)
PHONE_INTL = '+33668196067'
EMAIL = 'drone.fast.innov@gmail.com'
STREET = '5 rue du Bourg'
POSTCODE = '71270'
CITY = 'Mont-lès-Seurre'
GEO = (46.9484624, 5.1273633)
SIRET = '788 672 871 00027'
GTM_ID = ''                          # ex. 'GTM-XXXXXXX' : vide = pas de balise
RATING = '4,9'
REVIEW_COUNT = 18
GMB_URL = 'https://www.google.com/maps?cid=6573876223962816220'
FACEBOOK = 'https://www.facebook.com/people/Drone-fast-innov/61566128777186/'
INSTAGRAM = 'https://www.instagram.com/drone_fast_innov/'
TAGLINE = 'Nettoyage de toiture et de façade'

LEGAL = {
    'statut': 'Entreprise individuelle (micro-entreprise)',
    'siege': f'{STREET}, {POSTCODE} {CITY}',
    'siret': SIRET,
    'tva': 'TVA non applicable, art. 293 B du CGI',   # à confirmer : passage à la TVA évoqué pour 2027
    'directeur': OWNER,
    'assurance': 'Responsabilité civile professionnelle et assurance drone',  # compagnie et n° de contrat à ajouter
    'mediateur': '',                                   # médiateur de la consommation : obligatoire, à fournir
}
HOST = 'Hébergeur à préciser lors de la mise en ligne'

REASSURANCE = ['Visite et devis gratuits', f'{RATING}/5 sur {REVIEW_COUNT} avis Google', 'Assuré RC pro et drone', 'Particuliers, communes et pros']

# --------------------------------------------------------------------------- zone
ZONE_DEPTS = 'Côte-d’Or, Saône-et-Loire et Jura'
ZONE_MAIN = ['Seurre', 'Beaune', 'Dijon', 'Chalon-sur-Saône', 'Dole', 'Louhans', 'Lons-le-Saunier']
ZONE_MORE = ['Saint-Jean-de-Losne', 'Nuits-Saint-Georges', 'Auxonne', 'Verdun-sur-le-Doubs', 'Chagny', 'Pierre-de-Bresse', 'Brazey-en-Plaine', 'Genlis']
ZONE_ALL = ZONE_MAIN + ZONE_MORE
# Coordonnées des communes pour la carte de la zone (latitude, longitude)
ZONE_GEO = {
    'Seurre': (47.0006, 5.1500), 'Beaune': (47.0250, 4.8370), 'Dijon': (47.3220, 5.0410), 'Chalon-sur-Saône': (46.7810, 4.8540),
    'Dole': (47.0920, 5.4900), 'Louhans': (46.6270, 5.2250), 'Lons-le-Saunier': (46.6750, 5.5550), 'Saint-Jean-de-Losne': (47.1030, 5.2630),
    'Nuits-Saint-Georges': (47.1370, 4.9490), 'Auxonne': (47.1930, 5.3890), 'Verdun-sur-le-Doubs': (46.8970, 5.0210), 'Chagny': (46.9100, 4.7530),
    'Pierre-de-Bresse': (46.8830, 5.2580), 'Brazey-en-Plaine': (47.1360, 5.2150), 'Genlis': (47.2410, 5.2240),
}
ZONE_RADIUS_KM = 60

# --------------------------------------------------------------------------- comment on atteint le toit (sans fiche technique : une phrase utile par outil)
ACCES = [
    ('pole', 'Depuis le sol, à la perche', 'Sur la plupart des maisons, c’est la perche qui fait le travail : brosse, grattage ou traitement, sans marcher sur vos tuiles.'),
    ('drone', 'Au drone', 'Pour les grandes toitures, les bâtiments agricoles et les toits qu’on ne peut pas atteindre autrement.'),
    ('lift', 'À la nacelle', 'Pour travailler au plus près des pignons, des façades et des gouttières.'),
    ('drop', 'Au sol', 'Murs, murets, terrasses et allées : brosse, nettoyeur et traitement adapté au support.'),
]

# Méthodes de nettoyage de toiture (demande d'Aymeric : méthodes séparées, avec ou sans hydrofuge)
METHODES_TOIT = [
    ('01', 'Traitement seul', 'Perche ou drone',
     'Le produit est pulvérisé sur toute la toiture. Mousses et lichens meurent puis partent avec les pluies, en quelques semaines.',
     'Toits peu encrassés, tuiles fragiles, grandes surfaces.'),
    ('02', 'Grattage et traitement', 'Perche et brosse motorisée',
     'Les mousses épaisses sont retirées à la brosse, puis la toiture est traitée en profondeur. Le résultat se voit dès la fin du chantier.',
     'Mousse épaisse, tuiles plates ou mécaniques.'),
    ('03', 'Basse pression et traitement', 'Cloche rotative',
     'Un nettoyage à basse pression, du haut vers le bas, sans forcer sur les tuiles, suivi d’un rinçage et du traitement.',
     'Toitures très encrassées aux tuiles en bon état.'),
    ('+', 'Hydrofuge', 'En option',
     'Appliqué sur une toiture propre et sèche, il fait perler l’eau et ralentit le retour des mousses.',
     'Tuiles poreuses, toits exposés au nord ou sous les arbres.'),
]

DRONE_OUI = ['Grandes toitures et bâtiments agricoles', 'Toits hauts, en pente forte ou fragiles', 'Accès impossible avec une perche ou une nacelle', 'Panneaux solaires sur de grandes surfaces']
DRONE_NON = ['Maisons accessibles depuis le sol', 'Toits où il faut d’abord gratter la mousse', 'Gouttières, pignons et façades', 'Secteurs où le vol n’est pas autorisé']

ETAPES = [
    ('On vous rappelle', 'Par téléphone ou via le formulaire, vous décrivez votre toiture ou votre façade. Nous vous rappelons dans la journée.'),
    ('Visite et diagnostic', 'Nous venons voir sur place, gratuitement. Le drone de prise de vue montre l’état réel du toit, photos à l’appui.'),
    ('Devis détaillé', 'Méthode, produits, surface et prix : le devis écrit détaille tout, sans engagement.'),
    ('Chantier et photos', 'Intervention à la date convenue, chantier rendu propre. Les vues aériennes avant et après vous sont offertes.'),
]

# --------------------------------------------------------------------------- avis Google (relevés le 17/12/2026, mot pour mot, noms abrégés)
# Écartés : « c'est mon pote » (Sylvain P.) et le texte de Jean-Michel S. qui ressemble à une réponse de l'entreprise.
AVIS = [
    ('Elisabeth L.', 5, 'il y a un mois', 'Terrasse et escalier', 'Nous avons fait appel à Drone Fast Innov pour le nettoyage de notre terrasse et de notre escalier, et nous sommes ravis du résultat ! Le travail est soigné, efficace et très professionnel. Notre terrasse et notre escalier ont retrouvé une seconde jeunesse !'),
    ('Erwan P.', 5, 'il y a 2 ans', 'Toiture et panneaux solaires', 'Ils ont fait un travail exceptionnel sur notre maison de vacances, en nettoyant notre toiture et nos panneaux solaires. Grâce à leur technologie de pointe et à leur expertise, tout a été fait rapidement, en toute sécurité, et sans aucun dommage.'),
    ('Kevin F.', 5, 'il y a un mois', 'Toiture', 'Entreprise efficace et travail soigné ! En quelques semaines, on voit déjà l’efficacité du produit sur ma toiture ! Je recommande.'),
    ('Jordan S.', 5, 'il y a un an', None, 'Une prestation qui est à la fois technologique et d’un professionnalisme extraordinaire. Les conseils de Jérôme sont très utiles pour les propriétaires d’une maison qui veulent en prendre soin.'),
    ('Marvin O.', 5, 'il y a 7 mois', 'Maison', 'Personnel très professionnel, efficace et à l’écoute. Le nettoyage de notre maison a donné des résultats bluffants en peu de temps. Je recommande à 100 %.'),
    ('Sylvie S.', 5, 'il y a un an', 'Façade', 'Bluffée par le résultat. J’ai à nouveau une maison neuve ! Bientôt la toiture. Merci Jérôme pour tes conseils et ton professionnalisme.'),
    ('Florian R.', 5, 'il y a 5 mois', None, 'Entreprise sérieuse et professionnelle. L’équipe a su s’adapter aux difficultés rencontrées avec beaucoup de réactivité. En plus d’être très sympathique, le travail réalisé est de grande qualité.'),
    ('Fabienne', 4, 'il y a 7 mois', 'Toiture', 'Très bon travail, appliqué et sérieux. Notre toit de maison a bénéficié du lifting dont il avait besoin.'),
    ('Gero N.', 5, 'il y a 7 mois', None, 'Je recommande à 100 % cette entreprise pour tous vos travaux de nettoyage de toiture, façade ou entretien extérieur. Encore bravo pour ce super boulot !'),
    ('Olivier R.', 5, 'il y a 7 mois', None, 'Jeune homme très sérieux et agréable. Très bon boulot. Travail effectué rapidement et proprement. Je recommande cette entreprise.'),
    ('Delphine G.', 5, 'il y a 6 mois', None, 'Vous pouvez faire confiance, les travaux sont de qualité et dans de très bons délais. Je recommande vivement.'),
    ('L. C.', 5, 'il y a 3 mois', 'Terrassement', 'Les travaux ont été réalisés dans les délais convenus et parfaitement conformes à nos attentes. Le rendu est vraiment très beau. Une prestation de qualité du début à la fin.'),
    ('Christophe D.', 5, 'il y a un an', None, 'Travail très bien réalisé, personne de confiance. Je recommande.'),
    ('Dada B.', 5, 'il y a 2 ans', None, 'Je recommande Drone Fast Innov, personne sérieuse, bon matériel et équipements.'),
]

# --------------------------------------------------------------------------- avant / après (vraies paires de Jérôme)
AVANT_APRES = [
    ('facade-avant', 'facade-apres', 'Façade et pignon', 'Coulures rouges et salissures retirées, enduit rendu à sa couleur'),
    ('mur-avant', 'mur-apres', 'Mur de clôture', 'Mur noirci par le temps, rendu à sa couleur'),
    ('toiture-solaire-avant', 'toiture-solaire-apres', 'Toiture et panneaux solaires', 'Tuiles et panneaux nettoyés'),
    ('tuiles-avant', 'tuiles-apres', 'Toiture en tuiles mécaniques', 'Mousse épaisse retirée avant traitement'),
]

# --------------------------------------------------------------------------- services
FAQ_GENERALE = [
    ('Quelle méthode pour ma toiture ?', 'Elle dépend du matériau, de l’état des tuiles, de la quantité de mousse et de l’accès. Nous la choisissons avec vous lors de la visite : traitement seul, grattage puis traitement, ou basse pression puis traitement, avec ou sans hydrofuge.'),
    ('Le drone peut-il nettoyer tous les toits ?', 'Non. Le drone pulvérise le traitement : il est très utile sur les grandes toitures, les toits hauts ou inaccessibles. Quand il faut gratter la mousse, ou quand la maison est accessible depuis le sol, la perche et la nacelle sont plus adaptées.'),
    ('Combien coûte un nettoyage de toiture ?', 'Le prix dépend de la surface, de l’état de la toiture, de la méthode et de l’accès. Après la visite, vous recevez un devis écrit et détaillé, gratuit et sans engagement.'),
    ('Quelle est la meilleure période ?', 'Le printemps et l’automne conviennent bien. Il faut un temps sec : le traitement doit rester quelques heures sans pluie après l’application.'),
    ('Faut-il être présent pendant le chantier ?', 'Pas forcément. Nous avons besoin d’un accès au terrain et, selon le chantier, à un point d’eau. Nous vous envoyons les photos avant et après.'),
    ('Êtes-vous assurés ?', 'Oui : responsabilité civile professionnelle, qui couvre aussi les atteintes à l’environnement, et une assurance spécifique pour le drone.'),
    ('Intervenez-vous pour les communes et les professionnels ?', 'Oui. En plus des particuliers, nous intervenons pour les mairies, les bâtiments agricoles, les domaines, les entreprises et les bailleurs.'),
]

SERVICES = [
    dict(
        k='toiture', slug='nettoyage-de-toiture/', nav='Toiture', name='Nettoyage de toiture',
        card='Démoussage, grattage, traitement anti-mousse et hydrofuge, à la perche ou au drone.',
        title='Nettoyage et démoussage de toiture autour de Seurre | Drone Fast Innov',
        desc='Démoussage, traitement anti-mousse et hydrofuge de toiture à la perche, à la nacelle ou au drone, autour de Seurre, Beaune, Dijon, Dole et Chalon-sur-Saône. Devis gratuit.',
        h1='Nettoyage de toiture, <em>à la perche ou au drone</em>',
        lead='Mousses, lichens et traces noires abîment les tuiles et retiennent l’eau. Nous nettoyons et traitons votre toiture avec la méthode adaptée à vos tuiles et à l’accès, sans marcher sur le toit.',
        photo='drone-faitage', photo2='toiture-lichens', alt='Drone pulvérisant un traitement sur une toiture',
        items=[
            ('Démoussage et grattage', 'Les mousses épaisses sont retirées à la perche ou à la brosse motorisée, du faîtage à la gouttière.'),
            ('Traitement anti-mousse', 'Pulvérisé à la perche ou au drone, il détruit mousses, lichens et algues jusqu’à la racine.'),
            ('Basse pression', 'Pour les toits très encrassés : nettoyage à la cloche rotative, sans forcer sur les tuiles.'),
            ('Hydrofuge en option', 'Sur une toiture propre et sèche, il fait perler l’eau et ralentit le retour des mousses.'),
        ],
        tags=['Tuiles plates', 'Tuiles mécaniques', 'Tuiles béton', 'Tuiles canal', 'Fibrociment', 'Bâtiments agricoles'],
        faq=[
            ('Combien de temps agit le traitement ?', 'Les mousses meurent en quelques jours, puis la pluie les emporte petit à petit : comptez quelques semaines à quelques mois pour un toit traité sans grattage. Avec un grattage, le résultat se voit dès la fin du chantier.'),
            ('Utilisez-vous la haute pression sur les tuiles ?', 'Non. La haute pression peut casser ou user les tuiles. Nous travaillons par grattage, basse pression et traitement.'),
        ],
        gal=['drone-maison', 'vue-aerienne-pavillon', 'toiture-lichens', 'drone-gros-plan'],
    ),
    dict(
        k='facade', slug='nettoyage-de-facade-et-bardage/', nav='Façade et murs', name='Nettoyage de façade et murs',
        card='Façades, pignons, murs de clôture et bardages : coulures, mousses et traces noires retirées.',
        title='Nettoyage de façade, pignon et mur autour de Seurre | Drone Fast Innov',
        desc='Nettoyage et traitement de façades, pignons, murs de clôture et bardages en Côte-d’Or, Saône-et-Loire et Jura. Produits adaptés à chaque support, devis gratuit.',
        h1='Nettoyage de façade, <em>de pignon et de mur</em>',
        lead='Coulures, mousses, algues vertes et traces noires : nous redonnons leur couleur à vos façades, pignons, murs de clôture et bardages, avec un produit adapté au support et un rinçage maîtrisé.',
        photo='facade-apres-2', photo2='pignon-apres', alt='Façade de maison nettoyée et traitée',
        items=[
            ('Façades et pignons', 'Enduit, crépi ou pierre : application d’un produit adapté, puis rinçage sans abîmer le support.'),
            ('Murs de clôture et murets', 'Murs noircis par le temps et les algues, du sol au chaperon.'),
            ('Bardages', 'Bois, métal ou PVC : nettoyage et traitement selon le matériau.'),
            ('Traitement préventif', 'Un anti-mousse ou un hydrofuge en fin de chantier pour garder la façade propre plus longtemps.'),
        ],
        tags=['Enduit', 'Crépi', 'Pierre', 'Bardage', 'Murs de clôture', 'Bâtiments publics'],
        faq=[
            ('Utilisez-vous la haute pression sur le crépi ?', 'Non, pas directement : elle peut arracher l’enduit. Le produit fait le travail, puis nous rinçons à faible pression.'),
            ('Les plantes et les menuiseries sont-elles protégées ?', 'Oui. Les zones sensibles sont protégées ou rincées à l’eau claire, et le chantier est rendu propre.'),
        ],
        gal=['mur-pendant', 'camion-chantier', 'facade-apres-2', 'drone-hangar'],
    ),
    dict(
        k='solaire', slug='nettoyage-de-panneaux-solaire-et-de-fenetres-de-toit/', nav='Panneaux solaires', name='Panneaux solaires et fenêtres de toit',
        card='Nettoyage à l’eau pure, par drone ou à la perche, sans monter sur les panneaux.',
        title='Nettoyage de panneaux solaires et fenêtres de toit | Drone Fast Innov',
        desc='Nettoyage de panneaux photovoltaïques et de fenêtres de toit à l’eau pure, à la perche ou par drone, autour de Seurre, Beaune et Chalon-sur-Saône. Devis gratuit.',
        h1='Panneaux solaires et fenêtres de toit, <em>nettoyés à l’eau pure</em>',
        lead='Poussière, pollen, fientes et calcaire réduisent la production de vos panneaux. Nous les nettoyons à l’eau pure, depuis le sol ou par drone, sans marcher dessus.',
        photo='drone-panneaux', photo2='drone-hangar', alt='Drone nettoyant des panneaux solaires sur un bâtiment agricole',
        items=[
            ('Eau pure', 'Une eau sans calcaire, qui sèche sans laisser de traces sur le verre.'),
            ('Sans marcher dessus', 'Perche depuis le sol, nacelle ou drone : personne ne monte sur les panneaux.'),
            ('Grandes toitures', 'Le drone traite rapidement les bâtiments agricoles et les grandes installations.'),
            ('Fenêtres de toit', 'Vitrages et cadres des fenêtres de toit nettoyés en même temps.'),
        ],
        tags=['Maisons', 'Bâtiments agricoles', 'Hangars', 'Entreprises', 'Fenêtres de toit'],
        faq=[
            ('À quelle fréquence nettoyer des panneaux solaires ?', 'Cela dépend de leur environnement : près des champs, des arbres ou d’une route, un nettoyage par an est souvent utile. Nous vous conseillons selon l’état constaté.'),
        ],
        gal=['drone-hangar', 'drone-gros-plan', 'drone-maison', 'vue-aerienne-toiture'],
    ),
    dict(
        k='gouttieres', slug='nettoyage-de-gouttieres/', nav='Gouttières', name='Nettoyage de gouttières',
        card='Gouttières vidées depuis le sol et contrôlées à la caméra, descentes comprises.',
        title='Nettoyage de gouttières autour de Seurre et Dole | Drone Fast Innov',
        desc='Nettoyage de gouttières et de chéneaux depuis le sol, avec aspirateur et caméra de contrôle, en Côte-d’Or, Saône-et-Loire et Jura. Devis gratuit.',
        h1='Nettoyage de gouttières, <em>contrôlé à la caméra</em>',
        lead='Feuilles, mousses et boue bouchent les gouttières : l’eau déborde et coule sur la façade. Nous les vidons depuis le sol avec un aspirateur à long tube et vérifions le résultat à la caméra.',
        photo='gouttiere-echelle', photo2='cheminee', alt='Nettoyage d’une gouttière de garage',
        items=[
            ('Aspiration depuis le sol', 'Un long tube et un flexible permettent de vider les gouttières sans échelle dans la plupart des cas.'),
            ('Contrôle à la caméra', 'Une caméra au bout du tube montre l’intérieur de la gouttière avant et après.'),
            ('Descentes et chéneaux', 'Vérification des descentes d’eau pluviale et des chéneaux.'),
            ('Avec la toiture', 'Utile en fin de nettoyage de toiture, pour évacuer les résidus de mousse.'),
        ],
        tags=['Gouttières pendantes', 'Chéneaux', 'Descentes', 'Maisons et bâtiments'],
        faq=[
            ('Quand nettoyer ses gouttières ?', 'Au moins une fois par an, de préférence après la chute des feuilles, et après un nettoyage de toiture.'),
        ],
        gal=['gouttiere-echelle', 'gouttiere-aspirateur', 'vue-aerienne-maison', 'vue-aerienne-pavillon'],
    ),
    dict(
        k='inspection', slug='inspection-de-toiture-par-drone/', nav='Inspection drone', name='Inspection et photos par drone',
        card='Diagnostic de toiture et photos aériennes, sans monter sur le toit.',
        title='Inspection de toiture et photos aériennes par drone | Drone Fast Innov',
        desc='Inspection de toiture par drone, diagnostic avant travaux et photos aériennes de votre bien, autour de Seurre, Beaune, Dijon et Dole.',
        h1='Inspection de toiture <em>et photos par drone</em>',
        lead='Tuiles cassées, mousses, cheminée abîmée, faîtage fissuré : le drone montre l’état réel de votre toiture en quelques minutes, sans échelle ni échafaudage. Les images servent aussi pour une vente, un sinistre ou des travaux.',
        photo='vue-aerienne-toiture', photo2='drone-gros-plan', alt='Toiture vue du dessus par drone',
        items=[
            ('Diagnostic de toiture', 'Photos détaillées de chaque pan, du faîtage, des solins et de la cheminée.'),
            ('Avant / après', 'Des vues aériennes pour comparer avant et après des travaux.'),
            ('Vente immobilière', 'Des images du ciel pour mettre en valeur une maison ou un terrain.'),
            ('Sinistre et assurance', 'Des photos datées pour documenter un dégât après un orage ou une tempête.'),
        ],
        tags=['Toitures', 'Cheminées', 'Maisons à vendre', 'Terrains', 'Bâtiments publics'],
        faq=[
            ('Faut-il une autorisation pour faire voler le drone ?', 'Selon le secteur, certains vols doivent être déclarés à l’avance. Nous nous occupons des démarches ; prévoyez parfois une quinzaine de jours.'),
        ],
        gal=['vue-aerienne-propriete', 'cheminee', 'toiture-lichens', 'vue-aerienne-pavillon'],
    ),
    dict(
        k='amenagement', slug='amenagement-exterieur/', nav='Aménagement extérieur', name='Terrassement et aménagement extérieur',
        card='Terrassement à la mini-pelle, tranchées, nivellement, cours et allées.',
        title='Terrassement et aménagement extérieur autour de Seurre | Drone Fast Innov',
        desc='Terrassement à la mini-pelle, tranchées, nivellement de terrain, cours et allées gravillonnées autour de Seurre. Devis gratuit.',
        h1='Terrassement <em>et aménagement extérieur</em>',
        lead='Avec notre mini-pelle, nous préparons vos cours, allées et terrains : terrassement, nivellement, tranchées et dessouchage.',
        photo='terrassement-3', photo2='mini-pelle-allee', alt='Cour gravillonnée terminée devant une maison',
        items=[
            ('Terrassement', 'Décaissement et préparation du sol pour une cour, une allée ou une terrasse.'),
            ('Cours et allées', 'Mise en place de gravier et finitions propres.'),
            ('Tranchées', 'Pour les réseaux, l’arrosage ou l’évacuation des eaux.'),
            ('Nivellement et dessouchage', 'Terrain remis à niveau, souches retirées.'),
        ],
        tags=['Cours', 'Allées', 'Tranchées', 'Nivellement', 'Dessouchage'],
        faq=[],
        gal=['terrassement-1', 'terrassement-3', 'tranchee', 'terrassement-5'],
    ),
]

# Pages locales (adresses de l'ancien site conservées)
CITIES = [
    dict(slug='nettoyage-toiture-dole/', name='Dole', dept='Jura', near=['Tavaux', 'Damparis', 'Foucherans', 'Choisey', 'Authume', 'Chaussin'],
         intro='À Dole et dans le nord du Jura, les toitures en tuiles mécaniques et en tuiles béton se couvrent vite de mousse, surtout près du Doubs et de la forêt de Chaux.'),
    dict(slug='nettoyage-de-toiture-chalon-sur-saone/', name='Chalon-sur-Saône', dept='Saône-et-Loire', near=['Saint-Marcel', 'Châtenoy-le-Royal', 'Saint-Rémy', 'Champforgeuil', 'Crissey', 'Verdun-sur-le-Doubs'],
         intro='À Chalon-sur-Saône et dans le Chalonnais, l’humidité de la vallée de la Saône favorise mousses et lichens sur les toits comme sur les façades.'),
]

# Réalisations : (image, titre, détail)
REALISATIONS = [
    ('drone-faitage', 'Traitement au drone', 'Pulvérisation sur une toiture à forte pente'),
    ('mur-pendant', 'Mur de clôture, pendant', 'Le contraste entre la partie traitée et la partie sale'),
    ('drone-hangar', 'Bâtiment agricole', 'Façade et panneaux solaires traités au drone'),
    ('facade-apres-2', 'Façade nettoyée', 'Coulures retirées sur un enduit clair'),
    ('camion-chantier', 'Sur le chantier', 'Façade en cours de nettoyage'),
    ('gouttiere-aspirateur', 'Gouttières', 'Vidées depuis le sol à l’aspirateur'),
    ('vue-aerienne-pavillon', 'Vue aérienne', 'Photo offerte après le chantier'),
    ('drone-maison', 'Toiture de maison', 'Traitement au drone sans monter sur le toit'),
    ('tuiles-apres', 'Toiture grattée', 'Mousse épaisse retirée avant traitement'),
    ('toiture-solaire-apres', 'Toiture et panneaux', 'Tuiles et panneaux solaires nettoyés'),
    ('cheminee', 'Inspection', 'Cheminée et souches vues par drone'),
    ('drone-panneaux', 'Panneaux solaires', 'Nettoyage par drone sur un hangar'),
    ('terrassement-3', 'Cour gravillonnée', 'Terrassement et mise en place du gravier'),
    ('vue-aerienne-propriete', 'Propriété vue du ciel', 'Diagnostic des toitures avant travaux'),
]

FORM_PROJETS = [('toiture', 'Toiture'), ('facade', 'Façade ou murs'), ('solaire', 'Panneaux solaires'),
                ('gouttieres', 'Gouttières'), ('inspection', 'Inspection drone'), ('amenagement', 'Terrassement')]
FORM_BIENS = ['Maison', 'Bâtiment agricole ou pro', 'Commune ou copropriété', 'Autre']
FORM_SURFACES = ['Je ne sais pas', 'Moins de 100 m²', '100 à 200 m²', 'Plus de 200 m²']
