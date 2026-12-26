# Les parcours ACTU-BASICS (moteur des « Labs »)

Un espace d'apprentissage par parcours, dans le site Actu-Basics (décisions de JG du 19 et du 20/12/2026). Sur le site, on dit « parcours » (plus parlant), même si ce sont des Labs. Le site Actuarial Lab (dépôt `JohnGAB7/AB-Actuarial-Lab`) y est migré : même moteur, mêmes séances, même compte.

| Lab | Contenus | Adresse publique |
|---|---|---|
| Statistique | `contenus/statistique/` | https://johngab7.github.io/Actu-Basics/labs/statistique/ |
| Probabilités | `contenus/probabilites/` | https://johngab7.github.io/Actu-Basics/labs/probabilites/ |
| Mathématiques (« Les maths de l'actuaire : des bases aux examens professionnels », 23 leçons, DEC-121) | `contenus/mathematiques/` | https://johngab7.github.io/Actu-Basics/labs/mathematiques/ |
| Actuariat | `contenus/actuariat/` | https://johngab7.github.io/Actu-Basics/labs/actuariat/ |

Liste des parcours : la page « Parcours » du site (`docs/parcours/`, `docs/en/paths/`). Un seul compte pour tout Actu-Basics : `/compte/` (FR) et `/compte/en/` (EN), construit par `construire.py --tous` dans `_site/_compte/`. Le logo ramène toujours au site Actu-Basics ; le nom du parcours, à l'accueil du parcours. Mode clair/sombre partagé avec le site (`site/assets/theme.js`, copie dans `docs/assets/js/`). Parcours Finance : plus tard.

## Principe

- Une séance dure environ 25 minutes et s'affiche une étape à la fois : vidéo, rappel, questions, calcul à la main, code Python (testé dans le navigateur avec Pyodide), vocabulaire anglais.
- Un module = une vidéo manga du parcours, dans l'ordre des vidéos (DEC-086 pour l'actuariat). Un module sans séance s'affiche « à venir » ; s'il a déjà sa vidéo (`videos_intro`), il a sa page.
- Le texte propre à chaque Lab (nom, accroches, page d'accueil) est dans le bloc `lab:` de `contenus/<lab>/parcours.yaml`. Sans bloc, ce sont les textes du Lab actuariel.
- Logo : le seul logo global du site (`docs/assets/img/`, langue de la page, variante claire en mode clair et sombre en mode sombre), seulement réduit proportionnellement à la construction. Jamais redessiné.
- Identifiants de séance uniques entre Labs (`a1/s01`, `stat-01/s01`, `proba-01/s01`) : un même compte et une même progression servent à tous les Labs.

## Utiliser

```bash
cd labs
python -m pip install -r requirements.txt
python -m pytest                                  # « skipped » : exercice pas encore écrit
python tools/construire.py --tous --verifier      # vérifie les plans et séances de tous les Labs
python tools/construire.py --tous                 # écrit _site/<lab>/ pour chaque Lab
python tools/construire.py --lab statistique      # un seul Lab
```

Publication : workflow `.github/workflows/site.yml` (« Site et Labs »), qui assemble `docs/` et les Labs et les publie sur GitHub Pages après fusion sur `main`.

## Règles reprises du Lab actuariel

Voir `docs/REGLES-LAB-ACTUARIEL.md` : aucun support de cours, aucun CV ni donnée personnelle, aucun secret ; les exercices de code restent des squelettes (`raise NotImplementedError`), le corrigé vit dans `tests/` ; chaque chiffre d'une séance est recalculé dans les tests ; comptes Supabase avec la seule clé publique `sb_publishable_…`.
