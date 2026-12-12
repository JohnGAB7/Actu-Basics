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
| Bayes consolidé (DEC-038) en manga : `2026-12-manga-probabilites-totales-bayes.yaml` ; A2.01 au format étudiant, animation `arbre`, QCM | Claude (fil « Produire les vidéos du parcours actuariel ») | `claude/project-thread-5ozrmb` | #79, #88 | `contenus/fiches/2026-12-manga-probabilites-totales-bayes.yaml`, `contenus/fiches/2026-11-act-a2-s01-bayes.yaml`, `production/lmec/animations.py`, `pedagogie.py`, `scenes_pedagogiques.py` | Fiche manga consolidée (storyboard 14 pages + PR #79 + PR #81), 18 pages FR et EN, calculs vérifiés ; aperçu rendu le 12/12 (8 min 24, sans illustrations) ; attend la validation de JG. Partage du 12/12 : conception des leçons par le fil « Concevoir les leçons vidéo manga », production par ce fil. |
| Parcours statistique, vidéo 2 « D'où viennent les données : sources, échantillons et biais de sélection » (manga, FR et EN), puis vidéos 4, 7… (DEC-053, DEC-055) | Claude (fil « Produire les vidéos du parcours statistique ») | `claude/project-thread-5ozrmb` | #79, #88 | `docs/storyboards/2026-12-manga-stat-02-sources-echantillons-biais/`, `contenus/fiches/2026-12-manga-stat-02-sources-echantillons-biais.yaml`, `production/lmec/manga/pages_echantillons.py` | Fiche FR et EN de 27 pages, brouillon non validé par JG ; 3 types de page manga nouveaux (`tableau-pieges`, `echantillons`, `cible`). Attend 2 images de JG (détecteur de fumée, enveloppe scellée), puis rendu. Ensuite : vidéo 4 « Outils de calcul 1 ». |
| Parcours statistique, vidéo 1 « Décrire une étude : population, échantillon, variables et échelles de mesure » (manga, FR et EN) | Claude (fil « Concevoir les leçons ») | `claude/project-thread-2bebif` | #92 (fusionnée) | `contenus/fiches/2026-12-manga-stat-01-decrire-une-etude.yaml` | Fiche de 42 pages, brouillon non validé par JG. Rendu d'aperçu lancé le 12/12 (run 49000104435). Reste : fiche de mise en ligne après le rendu. |
| Parcours statistique, vidéo 3 « Observer ou expérimenter, mesurer juste et repérer les erreurs de données » (manga, FR et EN) | Claude (fil « Concevoir les leçons ») | `claude/project-thread-2bebif` | à venir | `docs/storyboards/2026-12-manga-stat-03-*`, `contenus/fiches/2026-12-manga-stat-03-*` | Réservée le 12/12. La vidéo 2 est transmise au fil « Parcours actuariel » (DEC-055). Moteur : 8 types de page fusionnés par #92 (dont `scene`). |
| Kit manga Afrique (10 situations, storyboard 13 pages) | ChatGPT | `chatgpt/manga-africa-support-pack-20261211` | #81 (brouillon) | `docs/creative/manga-afrique/` | DEC-038 : source de situations pour la consolidation Bayes. |
| A2.04 : garder la vidéo de mutualisation | Claude | `claude/a2-04-ancienne-video` | #74 | 2 fiches A2 | En attente depuis le 07/12. |
| Épisode manga « Pourcentages, graphiques et hasard » (5 nouveaux types de page manga : graphique, simulation, surface, sommaire et chapitres, chiffre réel) | Claude (fil « état des lieux ») | `claude/project-thread-dtki8m` (repartie de `main` après #87) | à ouvrir | `production/lmec/manga/`, nouvelle fiche manga | Storyboard soumis à JG le 12/12 ; attend sa validation et deux images ChatGPT. |

## À réserver (non commencé)

| Travail | Décision | Dépend de | Remarque |
|---|---|---|---|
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
