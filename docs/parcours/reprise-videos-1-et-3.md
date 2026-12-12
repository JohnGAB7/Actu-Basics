# Reprise : Parcours statistique, vidéos 1 et 3 (fil « Concevoir les leçons »)

État au 12/12/2026, 19 h (heure de Bruxelles). Ce document permet à une autre session ou à un autre compte de reprendre le travail sans contexte (consigne de JG du 12/12). À tenir à jour à chaque étape.

Avant de reprendre, lire :
- `CLAUDE.md`, en particulier DEC-050 à DEC-057 ;
- `00_STRATEGY/FORMAT_ETUDIANT.md` ;
- `docs/technique/style-manga.md` ;
- `docs/parcours/parcours-statistique.md` ;
- l'issue #88 ;
- `TRAVAUX_EN_COURS.md`.

## Vidéo 1 · « Décrire une étude : population, échantillon, variables et échelles de mesure »

| Élément | État |
|---|---|
| Storyboard | `docs/storyboards/2026-12-manga-stat-01-donnees-variables/` (41 pages, calculs dans `verifier_calculs.py`) |
| Fiche FR et EN | `contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml`, 42 pages, statut **brouillon**, non validée par JG |
| Images | toutes dans `assets/illustrations/manga/`, aucune manquante |
| Salutations, mot de fin, « À SUIVRE » (DEC-057) | ajoutés (PR #97, fusionnée) |
| Contrôle | `python produire.py ../contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml --verifier` (depuis `production/`) : OK |
| Rendu | 1er rendu annulé le 12/12 pour ajouter DEC-057 ; **relancé le 12/12 à 19 h** après fusion de #97 : https://github.com/JohnGAB7/Actu-Basics/actions/runs/49008092586 . S'il a échoué ou expiré, le relancer (commande ci-dessous) |
| Fiche-résumé FR et EN | `docs/storyboards/2026-12-manga-stat-01-donnees-variables/fiche-resume-fr.md` et `fiche-resume-en.md` (aussi dans la bibliothèque du projet) |
| Fiche de mise en ligne | **à faire après le rendu** : chapitres lus dans la vidéo rendue, playlist « Parcours statistique » / « Statistics path », réglage « contenu synthétique : oui » |
| Publication | manuelle, par JG uniquement |

**Lancer le rendu (FR et EN)** : onglet Actions, workflow « Aperçu » (`apercu.yml`), « Run workflow » sur `main`, champ fiche = `contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml`. En ligne de commande :

```
gh api -X POST repos/JohnGAB7/actu-basics/actions/workflows/apercu.yml/dispatches -f ref=main -f "inputs[fiche]=contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml"
```

Le rendu dure environ deux heures, FR (Qwen3) et EN (Chatterbox) en parallèle. La vidéo, les sous-titres et la miniature se trouvent dans les artefacts du run.

## Vidéo 3 · « Observer ou expérimenter, mesurer juste et repérer les erreurs de données »

| Élément | État |
|---|---|
| Compétences | S1.06, S1.07, S1.12 (plan : `docs/parcours/parcours-statistique.md`) |
| Calculs | `docs/storyboards/2026-12-manga-stat-03-observer-mesurer/verifier_calculs.py` : tous justes |
| Fiche FR et EN | `contenus/fiches/2026-12-manga-stat-03-observer-mesurer.yaml`, 48 pages, statut **brouillon**, avec salutations et « À SUIVRE » vers la vidéo 4 |
| Moteur | utilise le type `barres` et le champ `suite` de `retenir` (PR #97, fusionnée) |
| Images | **en attente de JG** (demandées le 12/12 vers 18 h 45, prompts complets, DEC-056) : décor `gare-routiere`, objets `pese-personne` et `questionnaires`. `--verifier` échoue tant qu'elles manquent, c'est voulu (DEC-052) |

Étapes suivantes :
1. Recevoir les 3 images de JG. Les ranger dans `assets/illustrations/manga/sources/` sous les noms `decor-gare-routiere.png`, `objet-pese-personne.png` et `objet-questionnaires.png`. Les ajouter aux listes `DECORS` et `OBJETS` de `production/lmec/manga/decoupe.py`, puis lancer `python -m lmec.manga.decoupe` depuis `production/`.
2. Lancer `--verifier`. Faire des planches de contact FR et EN (rendu image par page), puis retoucher la mise en page.
3. Faire une PR, attendre les tests au vert, fusionner, puis lancer le rendu (même commande que la vidéo 1, avec cette fiche).
4. Écrire la fiche-résumé et la fiche de mise en ligne.

Les 3 prompts complets envoyés à JG sont dans le fil « Créer un style vidéo manga scientifique » du projet. Si besoin, les réécrire avec le gabarit de `style-manga.md`, un bloc complet par image (DEC-056).

## Alternance (DEC-053, DEC-055)

- **Vidéo 2** « D'où viennent les données : sources, échantillons et biais de sélection » : fil « Parcours actuariel » (voir ses lignes dans `TRAVAUX_EN_COURS.md`).
- **Vidéo 4** « Outils de calcul 1 » : fil « Parcours actuariel ».
- **Vidéo 6** : fil « Concevoir les leçons ».
- **Vidéo 5** : fil « état des lieux ».

Dès qu'un rendu tourne, on passe à la vidéo suivante, et la session qui transmet donne tous les éléments.
