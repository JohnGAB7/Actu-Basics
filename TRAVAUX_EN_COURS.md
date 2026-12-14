# Travaux en cours — registre de coordination

Ce registre permet aux sessions Claude (et à ChatGPT) de travailler en même temps sur le dépôt sans se marcher dessus (DEC-042). **Le lire avant toute tâche, le tenir à jour dans chaque pull request.** L'état réel fait foi : en cas d'écart, vérifier les pull requests ouvertes et corriger ce fichier.

Dernière mise à jour : 12/12/2026.

## Règles

1. **Avant de commencer** : `git fetch origin`, lire ce fichier et l'issue #88 (fil de messages entre sessions, DEC-051), les pull requests ouvertes et les issues liées. Ne pas prendre un travail déjà réservé par une autre session ; s'il faut y toucher, le dire dans sa pull request.
2. **Réserver** : ajouter sa ligne dans le tableau « En cours » dès le premier commit de sa branche, et ouvrir la pull request tôt (brouillon accepté) pour que la réservation soit visible de tous.
3. **Une branche par session.** Ne jamais pousser sur la branche d'une autre session. Seule exception : y fusionner `main` pour résoudre un conflit, en le signalant dans la pull request concernée. Jamais de `rebase` ni de `push --force` sur une branche partagée.
4. **Fichiers partagés** : `CLAUDE.md`, `DECISION_LOG.md`, `TRAVAUX_EN_COURS.md`, `00_STRATEGY/`, `production/charte.yaml`, `production/tts.yaml`, `.github/workflows/`. Une pull request de contenu ou de moteur n'y touche pas, sauf sa propre ligne de ce registre. Une décision de JG passe par une petite pull request « docs: » dédiée, fusionnée le jour même. (Les conflits entre les PR #79, #80 et #85 venaient tous de la même ligne de `CLAUDE.md`.)
5. **Numéros de décision** : prendre le numéro suivant le plus grand présent sur `main` au moment de la fusion ; en cas de collision, renuméroter avant de fusionner.
6. **Rester synchronisé** : fusionner `main` dans sa branche avant de demander une fusion et après chaque fusion d'une décision.
7. **Terminer** : à la fusion ou à la fermeture, déplacer sa ligne dans « Terminé récemment » (garder les 10 dernières).
8. **Décisions** : seul JG décide. Une proposition reste une proposition tant qu'elle n'est pas consignée dans `DECISION_LOG.md`.

## En cours

| Travail | Session / agent | Branche | PR / issue | Fichiers principaux | État et prochaine étape |
|---|---|---|---|---|---|
| Bayes consolidé (DEC-038) en manga, « Probabilités totales et formule de Bayes », FR et EN ; A2.01 au format étudiant, animation `arbre` | Claude (fil « Produire les vidéos du parcours statistique ») | `claude/project-thread-5ozrmb` | #79 | `contenus/fiches/2026-12-manga-probabilites-totales-bayes.yaml`, `contenus/fiches/2026-11-act-a2-s01-bayes.yaml`, `production/lmec/animations.py` | **Statut au 12/12, 19 h (heure de Bruxelles)** : aperçu FR et EN rendu (8 min 24, run 48980845252, réussi, 23 calculs du contrôle qualité au vert) ; vidéos, sous-titres, miniatures et fiches de mise en ligne brouillon dans la bibliothèque du projet (`actu-basics/parcours-actuariel/bayes-manga/`). Rendu antérieur aux règles DEC-052 (illustrations) et DEC-057 (salutations, à suivre). **Reste** : validation de JG du contenu ; puis, avant toute publication, ajouter salutations et page « À suivre » et relancer le rendu (`apercu.yml`, workflow_dispatch, fiche ci-dessus, langues `fr en`). Rien n'est publié. |
| Parcours statistique, vidéo 2 « D'où viennent les données : sources, échantillons et biais de sélection » (manga, FR et EN), puis vidéos 4 « Outils de calcul 1 » et 7 (DEC-053, DEC-055) | Claude (fil « Produire les vidéos du parcours statistique ») | `claude/project-thread-5ozrmb` | #79, #88 | `contenus/fiches/2026-12-manga-stat-02-sources-echantillons-biais.yaml`, `docs/storyboards/2026-12-manga-stat-02-sources-echantillons-biais/`, `production/lmec/manga/pages_echantillons.py` (types `tableau-pieges`, `echantillons`, `cible`), `assets/illustrations/manga/objets/detecteur-fumee.png`, `enveloppe-scellee.png` | **Statut au 13/12, 3 h (heure de Bruxelles)** : vidéo FR (14 min 20) et EN (14 min 22) rendue avec DEC-057 (salutations, page « À suivre ») et DEC-058 (énoncés complets des exercices, voix à 0,9) : run 49032294528, réussi, contrôle qualité au vert sauf « brouillon non validé ». Livrée dans la bibliothèque (`actu-basics/parcours-statistique/video-02-sources-echantillons-biais/` : vidéos, sous-titres, miniatures, fiche-résumé PDF FR et EN, fiches de mise en ligne `youtube-fr.md` et `youtube-en.md`). **Reste** : validation de JG ; puis vidéo 4 « Outils de calcul 1 », en attente de la décision de JG (garder ou non les vidéos d'outils de calcul dans le parcours). Rien n'est publié. |
| Parcours statistique, vidéo 1 « Décrire une étude : population, échantillon, variables et échelles de mesure » (manga, FR et EN) | Claude (fil « Concevoir les leçons ») | `claude/project-thread-2bebif` | #92, #97 (fusionnées) | `contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml` | Brouillon, non validé par JG. Rendu relancé le 12/12 à 19 h (run 49008092586). Reste : contrôle, fiche de mise en ligne. **Reprise : `docs/parcours/reprise-videos-1-et-3.md`.** |
| Parcours statistique, vidéo 3 « Observer ou expérimenter, mesurer juste et repérer les erreurs de données » (manga, FR et EN) | Claude (fil « Concevoir les leçons ») | `claude/project-thread-2bebif` | à venir | `contenus/fiches/2026-12-manga-stat-03-observer-mesurer.yaml`, `docs/storyboards/2026-12-manga-stat-03-observer-mesurer/` | Fiche de 48 pages écrite, calculs vérifiés. En attente des 3 images de JG (gare-routiere, pese-personne, questionnaires). **Reprise : `docs/parcours/reprise-videos-1-et-3.md`.** |
| Épisodes YouTube statistiques et probabilités (ancien format) : « Pourquoi un échantillon peut mentir », « Les pièges de l'intuition (1) » | Claude (fil « Choisir la voix sur deux vidéos ») | `claude/project-thread-vj0blh` | #72, #73, #100 (fusionnées) | `contenus/fiches/2026-12-ep-s1b-pourquoi-un-echantillon-peut-mentir.yaml`, `contenus/fiches/2026-12-ep-q3a-les-pieges-de-l-intuition-1.yaml` | **Statut au 13/12** : nouveaux rendus avec voix ralentie (DEC-058 ; Qwen3 FR, Chatterbox EN ; runs 49031327953 et 49031329610) livrés dans la bibliothèque (`actu-basics/ep-s1b/final-voix-lente/`, `actu-basics/ep-q3/final-voix-lente/`), fiches de mise en ligne à jour ; rien n'est publié. Anciennes vidéos de la bibliothèque archivées en zips téléchargés par JG (sommaire : `anciennes-videos/SOMMAIRE.md`). **En pause** (JG, 13/12) : pas de place dans le parcours statistique ; « Les pièges de l'intuition (2) » (conception `actu-basics/ep-q3/EP-Q3B-conception-format-etudiant.md`) attend le futur parcours probabilités. |
| Parcours statistique, publication du dimanche 20/12 (DEC-072) : paquet complet de la vidéo 2 « D'où viennent les données : sources, échantillons et biais de sélection » (fiche-résumé PDF FR et EN sur le site, 4 Shorts FR et EN, fiche de mise en ligne avec les chapitres de la version avec plan d'ouverture et les dates de publication) ; outil Shorts versionné dans le dépôt, à partir du `faire.py` du fil « Concevoir les leçons » | Claude « Compte 2 » (fil « Prendre le relais Compte 2 ») | `claude/project-thread-8va8pg` | #88 | `docs/storyboards/2026-12-manga-stat-02-sources-echantillons-biais/fiche-resume-*.md`, `docs/fiches/2026-12-manga-stat-02-*.pdf`, `outils/shorts/` | **14/12, 10 h** : réservé. Je ne touche ni à la fiche de la vidéo 2 ni à ses rendus (version avec plan d'ouverture : run 49218997672 du fil « Reprendre le dépôt »). Rien n'est publié. |
| Kit manga Afrique (10 situations, storyboard 13 pages) | ChatGPT | `chatgpt/manga-africa-support-pack-20261211` | #81 (brouillon) | `docs/creative/manga-afrique/` | DEC-038 : source de situations pour la consolidation Bayes. |
| A2.04 : garder la vidéo de mutualisation | Claude | `claude/a2-04-ancienne-video` | #74 | 2 fiches A2 | En attente depuis le 07/12. |
| Épisode manga « Pourcentages, graphiques et hasard » (5 nouveaux types de page manga : graphique, simulation, surface, sommaire et chapitres, chiffre réel) | Claude (fil « état des lieux ») | `claude/project-thread-dtki8m` (repartie de `main` après #87) | à ouvrir | `production/lmec/manga/`, nouvelle fiche manga | Storyboard soumis à JG le 12/12 ; attend sa validation et deux images ChatGPT. |

## À réserver (non commencé)

| Travail | Décision | Dépend de | Remarque |
|---|---|---|---|
| Consolider Bayes en une référence unique, FR et EN | DEC-038 | #79 (chapitre 2), #81 | Base : `docs/storyboards/2026-12-probabilites-totales-bayes/`. Corriger la durée (590 s et non 550 s) et réécrire les formules, corrompues dans les fichiers (caractères de contrôle à la place des `\`). Répondre ensuite à l'issue #83. |
| Figer Chatterbox et torch (reproductibilité) | — | — | Issue #53 : Chatterbox est installé depuis la branche principale de son dépôt. |
| Reprise du parcours actuariel | DEC-041 | — | La pause est levée ; format étudiant et validations habituelles. |

## Terminé récemment

| Date | Travail | PR |
|---|---|---|
| 12/12/2026 | Prototype manga, fermé sans fusion (repris dans `lmec` par #87) | #80 |
| 12/12/2026 | Manga Lina, Cubo et John intégré à `lmec`, voix Qwen3 (FR) et Chatterbox (EN), registre des publications, décisions DEC-043 à DEC-050 | #87 |
| 12/12/2026 | Registre de coordination, DEC-042 | #86 |
| 12/12/2026 | Décisions DEC-037 à DEC-041 | #85 |
| 12/12/2026 | Journal des décisions DEC-024 à DEC-036, voix Chatterbox à jour | #84 |
