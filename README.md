# Drone Fast Innov – refonte du site (V1)

Refonte totale de drone-fast-innov.fr (site local.fr) pour Jérôme Decailliot, coaché CleanScale. Futur domaine : **dronefastinnov.fr** (hébergement pas encore acheté).

Site statique (HTML/CSS/JS, sans CMS) généré par `build.py` à partir de `src/data.py`.

- Aperçu (non indexé, formulaire simulé) : https://cleanibat.github.io/drone-fast-innov-site/
- Production : `python3 build.py` → `dist/` (`.htaccess`, `contact.php`, sitemap inclus)
- Aperçu : `python3 build.py --preview` → `docs/` (servi par GitHub Pages)
- Images : `python3 tools/images.py` (sources dans `sources/`, WebP 480/960/1600, icônes)

## Parti pris
- Toiture et façade en premier ; le drone est présenté comme **un outil parmi d’autres** (perche, nacelle, drone, travail au sol), sans fiche technique du matériel.
- Design (17/12, 3e version) : clair, aéré, arrondi, centré sur ses photos ; orange en accent (choix d'Aymeric le 19/12, à la place du rouge de l'utilitaire), Plus Jakarta Sans. Hero photo pleine largeur + vidéo du drone, cartes de prestations, carte Google de la zone. Ni gadgets (viseur, radar) ni fiche technique du matériel.
- Section « Quatre façons de traiter une toiture » : traitement seul, grattage + traitement, basse pression + traitement, hydrofuge en option ; et « drone : quand oui, quand non ».
- Uniquement les **vraies photos** de Jérôme reprises de l’ancien site (images IA écartées, cadres orange/bleu retirés). Logo : celui fourni par Jérôme le 19/12 (`sources/logo/`), décliné par `python3 tools/logo.py` (emblème, nom, version complète, icônes).
- 14 avis Google reproduits mot pour mot (noms abrégés), relevés le 17/12/2026. Écartés : « c’est mon pote » et le texte de Jean-Michel S.

## Pages
| Page | Adresse |
|---|---|
| Accueil | `/` |
| Toiture | `/nettoyage-de-toiture/` (reçoit `/traitement-de-toiture`) |
| Façade et murs | `/nettoyage-de-facade-et-bardage/` |
| Panneaux solaires et fenêtres de toit | `/nettoyage-de-panneaux-solaire-et-de-fenetres-de-toit/` |
| Gouttières | `/nettoyage-de-gouttieres/` (reçoit `/nettoyage-de-gouttieres-a-dole`) |
| Inspection et photos drone | `/inspection-de-toiture-par-drone/` (reçoit `/prise-de-vue-aerienne`) |
| Terrassement et aménagement | `/amenagement-exterieur/` (hors menu principal) |
| Toiture à Dole / à Chalon | `/nettoyage-toiture-dole/`, `/nettoyage-de-toiture-chalon-sur-saone/` (reçoit `/demoussage-de-toit-a-dole`) |
| Méthodes et matériel, Réalisations, Contact, Mentions légales, Confidentialité, Merci, 404 | |

Les redirections ne servent que si l’ancien domaine est redirigé vers le nouveau : drone-fast-innov.fr appartient au contrat local.fr (jusqu’en 09/2030).

## À confirmer avec Jérôme (rien n’a été inventé, mais ces points viennent des appels ou de nos recommandations)
1. **Téléphone** : 06 68 19 60 67 (fiche Google et ancien site) ; le pré-audit indiquait 06 64 11 46 83.
2. **Méthodes** : « pas de haute pression sur les tuiles ni directement sur le crépi » et le nettoyage **basse pression à la cloche** (il a les cloches, le système basse pression était « à venir » le 16/12).
3. **Rappel dans la journée** (il dit rappeler dans l’heure) et **vues aériennes offertes**.
4. Assurances : compagnie et numéro de contrat RC pro / drone pour les mentions légales.
5. Médiateur de la consommation (obligatoire), statut TVA (passage à la TVA évoqué pour 2027).
6. Photos manquantes : la perche, la nacelle, le véhicule floqué, une gouttière, une terrasse ; la vidéo drone d’octobre-novembre.
7. Garde-t-on la page terrassement ? (Aymeric : pas dans la pub drone ; elle est hors menu, en bas de page.)

## Mise en ligne (étape 2)
1. Acheter l’hébergement + dronefastinnov.fr, brancher le déploiement (workflow SSH ou FTP du kit), `python3 build.py`, envoyer `dist/`.
2. SPF du domaine pour `no-reply@dronefastinnov.fr` (`src/contact.php` envoie à drone.fast.innov@gmail.com, copie cachée à Aymeric).
3. GTM : `GTM_ID` dans `src/data.py`, régénérer ; conversions Google Ads ; bandeau cookies.
4. Tester le formulaire de bout en bout (`contact.php?test=1`), Search Console + sitemap, mettre à jour la fiche Google avec le nouveau site.
5. SEO (étape suivante) : pages ville Beaune, Dijon, Seurre, Louhans…
