# Site public ACTU-BASICS

Site pédagogique bilingue (français / anglais), servi par GitHub Pages avec les parcours (`labs/`, workflow « Site et Labs »).

## Les pages générales sont générées (JG, 30/12/2026)

Toutes les pages générales de `docs/` sont écrites par **`labs/tools/site_general.py`** à partir des données des parcours.
**Ne pas les modifier à la main** : modifier les données, puis relancer le générateur.

```
python3 labs/tools/site_general.py            # réécrit les pages
python3 labs/tools/site_general.py --verifier # vérifie qu'elles sont à jour (aussi fait par labs/tests/test_site_general.py)
```

| Page | FR | EN | Source |
|---|---|---|---|
| Accueil (dernières vidéos, chiffres, parcours, méthode, ressources) | `/` | `/en/` | données des parcours |
| Parcours (point de départ, étapes, feuille de route) | `/parcours/` | `/en/paths/` | générateur |
| Vidéos (toutes les vidéos longues + zone « Format court », DEC-098) | `/videos/` | `/en/videos/` | `videos_intro`, `actu_basics.videos` des séances, `courts` |
| Bibliothèque (recherche dans tous les modules : séance, vidéo, fiche, animation, Shorts) | `/bibliotheque/` | `/en/library/` | `parcours.yaml` |
| Fiches-résumé PDF | `/fiches/` | `/en/sheets/` | `docs/fiches/*.pdf`, titres des `docs/storyboards/*/fiche-resume-*.md` |
| À propos, leçon écrite A0.01, conditions, confidentialité | `/a-propos/`… | `/en/about/`… | `labs/contenus/site/pages/*.html` |

Hors générateur : `docs/fiches-du-soir/` (fil « Fiches du soir », `outils/fiches-du-soir/index_site.py`), `docs/tiktok/`
(retour de l'outil de publication), renvois `docs/labs/`, PDF de `docs/fiches/` (`outils/fiches_pdf/generer.py`, qui relance
le générateur pour la page des fiches).

## Ajouter une vidéo ou un Short

- **Vidéo longue** : dans le module (`videos_intro`) ou la séance (`actu_basics.videos`), avec `sortie` (heure de Bruxelles,
  ex. `2027-01-02T10:00`). Avant cette date, la page affiche « Sortie le … » ; après, la vidéo passe en ligne d'elle-même
  (`assets/js/site.js`), sans reconstruire le site.
- **Short** : entrée `courts` du module (voir `labs/tools/validation_contenus.py`). Les noms des comptes TikTok et YouTube sont à un seul endroit, `labs/contenus/site/comptes.yaml` : tous les liens du site (Shorts compris) en sont tirés. Changer un nom là seulement, une fois le changement fait sur TikTok et confirmé par JG.
- **Fiche-résumé** : PDF dans `docs/fiches/` ; si son numéro ne suit pas l'identifiant du module, compléter `FICHE_MODULE`
  dans le générateur.
- Puis `python3 labs/tools/site_general.py` et commit des pages.

## Règles

- Logos officiels seulement (`assets/img/`), thème clair/sombre (`ab-theme`) et version légère (`ab-leger`) partagés avec les parcours.
- Version légère (DEC-136) : pas de vignettes ni d'animation ; la qualité complète reste la version normale.
- Exemples : Actu-Basics Assurance / Actu-Basics Insurance, toujours annoncée comme entreprise fictive.
- Adresses déjà publiées : ne jamais les changer (test `test_adresses_publiees_gardees`).
