# Tâches pour la reprise de la production (dès maintenant, 24/12/2026)

L'autre IA est déjà de retour (JG, 24/12 à 0 h 40) : commencer tout de suite, sans attendre 14 h 01.

Demande de JG du 23/12 au soir : transmettre à l'autre IA (deuxième compte Claude) les tâches pour continuer les projets. Ce fichier les classe par projet et par priorité. Pour chaque tâche, il dit ce qui est déjà fait, où sont les fichiers et comment savoir que c'est terminé.

À lire d'abord :
- `CLAUDE.md` ;
- `TRAVAUX_EN_COURS.md` ;
- l'issue #88 (annonces entre sessions) ;
- la passation du fil Diffusion `docs/technique/passation-diffusion-2026-12-21.md` (mise à jour du 23/12) ;
- `docs/pilotage/organisation.md`.

Aucun jeton ni secret n'est écrit ici : ils sont seulement dans les secrets GitHub.

## 0. Qui fait quoi (JG, 24/12 à 0 h 45 : les deux IA travaillent ensemble, après s'être organisées)

JG accepte maintenant que les deux comptes travaillent en même temps, Actu-Basics compris, à condition de s'organiser d'abord. Cette consigne remplace celle d'un seul compte à la fois sur Actu-Basics.

Règles :
- chaque tâche a un seul responsable ;
- on réserve une tâche sur l'issue #88 avant de commencer ;
- une branche par tâche ;
- seul le fil Diffusion du second compte publie (lots, robot, annulations) ;
- la production déjà lancée continue pendant que la répartition se fait.

Précision de JG (24/12, 0 h 51) : **chaque IA prend des parcours entiers, avec les vidéos longues et tous les Shorts associés.**

| Tâche (vidéos longues + tous leurs Shorts) | Responsable | Branche | Date visée |
|---|---|---|---|
| Parcours actuariel : Shorts longs des vidéos 4 à 7, puis vidéo 8 et suivantes | second compte (fil « Concevoir les leçons vidéo manga ») | une par vidéo, réservée sur #88 | Shorts longs pour le 31/12 ; vidéos dès que possible |
| Parcours probabilités : vidéo 2 et suivantes | second compte (fil « Produire la suite du Parcours probabilités ») | idem | 26/12 et suivants |
| Parcours statistique : **vidéo 7 seulement** (déjà lancée) | second compte (fil « Produire la suite du Parcours statistique ») | idem | 26/12 |
| Excel : Niveau 4 et suivants | second compte (fil Excel, dépôt Excel) | dépôt Excel | Niveau 4 pour le 8/01 (sortie le 11/01) |
| Site : séances suivantes et liens YouTube | second compte (fil « Intégrer les Labs dans le site Actu-Basics ») | idem | au fil des vidéos |
| Publication de tout (lots, calendrier, robot) | second compte (fil Diffusion) | `claude/project-thread-bo3wq9` | chaque jour |
| **Parcours statistique : vidéo 8 et suivantes** | **autre IA** (vidéo 8 commencée) | `claude/project-thread-5998zp` pour la vidéo 8 | 28/12 et suivants |
| **Parcours mathématiques** (DEC-114 : maths de l'actuaire, du niveau junior au niveau avancé ; plan à établir s'il n'existe pas encore) | **autre IA** | à réserver sur #88 | à convenir sur #88 |
| **Anglais : A2 après A2-045** (A1-011 à 040 déjà rendus) | **à attribuer** : l'autre IA ne le prend pas, le dépôt n'est pas rattaché à son projet (#88, 24/12 1 h 05) | dépôt `JG-s-Learning-English` | avant le 25/01, fin de la file A1 |
| **HumanKind Rising : FB08 et suivantes** | **projet HumanKind-Rising-Studio** (JG, 24/12 à 2 h 13) : il crée les vidéos ; le fil Diffusion les récupère seulement pour les programmer, une par jour après FB07 (26/12) | dépôt `HumanKind-Rising-Studio` | dès livraison |

Ce tableau reste une proposition tant que l'autre IA ne l'a pas confirmé sur #88.

## 1. Actu-Basics FR/EN : priorité 1, le stock est à zéro après le 25/12 (responsables : voir le tableau)

- **État.**
  - À 2 vidéos longues par jour sur YouTube et Facebook (DEC-118), toutes les vidéos prêtes sont publiées ou programmées jusqu'au **25/12**. Il n'y a plus rien pour le 26/12 et après.
  - Les Shorts longs (TikTok et Instagram) couvrent le Parcours statistique 3 à 6 (23 au 26/12), puis le Parcours actuariel 1 à 3 et le Parcours probabilités 1 (27 au 30/12).
- **À produire, par responsable :**
  1. Parcours statistique, vidéo 7 : **second compte**, fil « Produire la suite du Parcours statistique ». Plan : `docs/parcours/parcours-statistique.md`.
  2. Parcours statistique, vidéo 8 et suivantes, avec leurs Shorts : **autre IA**. Même plan.
  3. Parcours probabilités, vidéo 2 et suivantes, avec leurs Shorts : **second compte**, fil « Produire la suite du Parcours probabilités ». Plan : `docs/parcours/parcours-probabilites.md`.
  4. Parcours actuariel, Shorts longs des vidéos 4 à 7 (2 par leçon, moins de 3 min, FR et EN ; modèle `lot/shorts-longs/` sur la branche `claude/project-thread-ewyrj3-fichiers`), puis vidéo 8 et suivantes : **second compte**, fil « Concevoir les leçons vidéo manga ». Plan : `docs/parcours/parcours-actuariel-manga.md`.
  5. Parcours mathématiques (DEC-114), avec ses Shorts : **autre IA**. Le plan est à établir s'il n'existe pas encore.
- **Règles.**
  - Respecter la charte : `00_STRATEGY/FORMAT_ETUDIANT.md` et les DEC de `CLAUDE.md`.
  - Voix : Qwen3 en français, Chatterbox en anglais.
  - Éditions FR et EN en même temps.
- **Fini quand :**
  - la vidéo FR et EN est rendue ;
  - son dossier est dans la bibliothèque, avec les zips, la fiche de mise en ligne et `shorts/` (DEC-075, DEC-091) ;
  - elle est annoncée sur #88.

  Objectif : remonter le stock à 10 vidéos prêtes par chaîne (DEC-115).

## 2. Excel : second compte (fil « Produire les vidéos Excel et refaire le site »), priorité 2

- **Nouvelle règle de JG (23/12)** : les Shorts d'exercices sortent toujours dans l'ordre des numéros, après les leçons du niveau, sans jamais sauter un numéro sans le dire. Quand un exercice n'a pas de Short, la légende du Short précédent le renvoie vers la vidéo complète sur YouTube.
- **Niveau 1 (fait).**
  - Exercices 1 à 5 programmés dans l'ordre sur TikTok et Instagram Excel : 1 le 23/12, 2 et 3 le 24/12, 4 et 5 le 25/12.
  - Le Short de l'exercice 6 existe : bibliothèque `actu-basics-excel/niveau-1-cours-complet/shorts-exercices-4-et-6/`. Il reste en réserve. La légende du 5 renvoie vers YouTube.
- **Niveaux 2 et 3 (fait).**
  - Les Shorts manquants sont produits : Niveau 2, exercices 2 et 4 ; Niveau 3, exercices 1 et 4. Ils sont dans `actu-basics-excel/niveau-2-formules-essentielles/shorts/` et `actu-basics-excel/niveau-3-analyse-donnees/shorts/`.
  - La PR #61 du dépôt Excel met l'ordre dans les `shorts.yaml`.
  - Le Niveau 2 sort le lundi 28/12 et le Niveau 3 le lundi 4/01. Le fil Diffusion écrit leurs lots : leçons 1 à 6, puis exercices 1 à 6.
- **À produire (second compte) : le Niveau 4, pour le lundi 11/01, puis les suivants.**
  - Vidéo longue, puis 6 Shorts de leçons et 6 Shorts d'exercices numérotés dans l'ordre.
  - Voix : Qwen3 en français (DEC-077, DEC-079).
  - Ouverture : clip du bureau (DEC-078).
  - Fini quand la vidéo et tous ses Shorts sont rangés dans la bibliothèque et annoncés sur #88 avant le 8/01.

## 3. JG's Learning English (anglais) : autre IA pour la production, fil Diffusion pour la publication

- **État.**
  - Les leçons **A1-001 à A1-040** sont rendues : A1-011 à 040 sont sur la branche `claude/project-thread-ulucbo`, dossier `lot/`.
  - Le fil Diffusion les publie à raison d'une par jour : A1-011 le 26/12 (vidéo longue à 18 h, Short à 20 h), et ainsi de suite jusqu'à A1-040 vers le 24/01.
  - A2-041 à 045 sont rendues et en attente.
- **À produire (autre IA) : l'A2 après A2-045**, avec ses Shorts.
  - Dépôt `JohnGAB7/JG-s-Learning-English`. Charte : `tools/videos/CHARTE-VIDEOS.md`.
  - Rendu avec `render-videos.yml`, `parts=manga`.
- **Fini quand** chaque leçon et son Short sont rendus et annoncés sur #88, avant la fin de la file A1.

## 4. HumanKind Rising : projet HumanKind-Rising-Studio (production), fil Diffusion (programmation)

- **État.** Les vidéos longues FB02 à FB07 sont programmées jusqu'au 26/12, une par jour et par plateforme (YouTube et Facebook à l'horizontale, TikTok et Instagram à la verticale).
- **À faire.**
  - Consigne de JG (24/12 à 2 h 13) : le projet HumanKind-Rising-Studio crée lui-même les vidéos. Ni l'autre IA ni un fil Actu-Basics ne produit FB08 ou la suite. Le fil Diffusion surveille le dépôt et programme chaque épisode livré, à raison d'un par jour. Dépôt : `JohnGAB7/HumanKind-Rising-Studio`.
  - La miniature YouTube de FB01 est à refaire par JG, après la vérification de son téléphone.
- **Fini quand** FB08 est rendue dans les deux formats et annoncée sur #88.

## 5. Site Actu-Basics : second compte (fil « Intégrer les Labs dans le site Actu-Basics »), priorité 2

- **En ligne (PR #282 et #283)** : le parcours Excel (6 niveaux, 29 leçons), la page Parcours restructurée et la première séance interactive des parcours Statistique, Probabilités, Mathématiques et Excel.
- **À faire.**
  - Écrire les séances suivantes de chaque parcours, dans l'ordre des vidéos. Lire d'abord `labs/README.md`, DEC-113 et DEC-114.
  - Ajouter les liens YouTube des vidéos déjà publiées aux séances Probabilités, Mathématiques et Excel. Les liens sont dans le registre `contenus/registre-publications.yaml` et dans les états des lots.
  - Sur le site, seules les vidéos longues sont intégrées ; les Shorts n'y figurent qu'en simples liens (DEC-098).
- **Fini quand** chaque séance publiée a sa vidéo YouTube intégrée et que la séance 2 de chaque parcours est en ligne.

## 6. Diffusion (pour information, géré par ce compte)

- **Programmé** : voir la passation et `contenus/calendrier-publication.md`.
- **Vide après le 25/12** : vidéos longues FR/EN, anglais. Après le 26/12 : HumanKind.
- **Dès qu'une vidéo est annoncée sur #88**, le fil Diffusion :
  - l'ajoute au calendrier ;
  - écrit son lot (YouTube et Facebook pour les vidéos longues, TikTok et Instagram pour les Shorts) ;
  - prévient JG dans le mail du matin.
