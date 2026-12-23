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

## 0. Qui fait quoi (décision de JG du 24/12 à 0 h 43 : partage en deux, dépôts séparés)

JG veut un seul compte à la fois sur le dépôt et le site Actu-Basics. Il a donc choisi ce partage :

- **L'autre IA (compte principal)** :
  - la production **d'anglais**, dans le dépôt `JohnGAB7/JG-s-Learning-English` : A1-011 à A1-040 sont déjà rendus, donc la suite commence à l'A2 après A2-045 ;
  - la production de **HumanKind Rising**, dans le dépôt `JohnGAB7/HumanKind-Rising-Studio` : FB08 et la suite ;
  - la newsletter et les actualités du site d'anglais.

  Elle ne touche pas au dépôt Actu-Basics. Elle annonce chaque vidéo rendue sur l'issue #88, avec le chemin de ses fichiers.

- **Ce compte (second)** :
  - tout Actu-Basics : les vidéos des sections 1 et 2, Excel et le site ;
  - toute la diffusion, y compris les lots des vidéos d'anglais et de HumanKind que l'autre IA livre.

## 1. Actu-Basics FR/EN : priorité 1, le stock est à zéro après le 25/12

- **État.**
  - À 2 vidéos longues par jour sur YouTube et Facebook (DEC-118), toutes les vidéos prêtes sont publiées ou programmées jusqu'au **25/12**. Il n'y a plus rien pour le 26/12 et après.
  - Les Shorts longs (TikTok et Instagram) couvrent le Parcours statistique 3 à 6 (23 au 26/12), puis le Parcours actuariel 1 à 3 et le Parcours probabilités 1 (27 au 30/12).
- **À produire, dans l'ordre :**
  1. Parcours statistique, vidéo 7 et suivantes. Plan : `docs/parcours/parcours-statistique.md`.
  2. Parcours probabilités, vidéo 2 et suivantes. Plan : `docs/parcours/parcours-probabilites.md`.
  3. Parcours actuariel, vidéo 8 et suivantes. Plan : `docs/parcours/parcours-actuariel-manga.md`.
  4. Les Shorts longs des Parcours actuariel 4 à 7 : 2 par leçon, moins de 3 min, FR et EN. Il n'en existe aucun pour l'instant. Modèle : `lot/shorts-longs/` sur la branche `claude/project-thread-ewyrj3-fichiers`.
- **Règles.**
  - Respecter la charte : `00_STRATEGY/FORMAT_ETUDIANT.md` et les DEC de `CLAUDE.md`.
  - Voix : Qwen3 en français, Chatterbox en anglais.
  - Éditions FR et EN en même temps.
- **Fini quand :**
  - la vidéo FR et EN est rendue ;
  - son dossier est dans la bibliothèque, avec les zips, la fiche de mise en ligne et `shorts/` (DEC-075, DEC-091) ;
  - elle est annoncée sur #88.

  Objectif : remonter le stock à 10 vidéos prêtes par chaîne (DEC-115).

## 2. Excel : priorité 2

- **Nouvelle règle de JG (23/12)** : les Shorts d'exercices sortent toujours dans l'ordre des numéros, après les leçons du niveau, sans jamais sauter un numéro sans le dire. Quand un exercice n'a pas de Short, la légende du Short précédent le renvoie vers la vidéo complète sur YouTube.
- **Niveau 1 (fait).**
  - Exercices 1 à 5 programmés dans l'ordre sur TikTok et Instagram Excel : 1 le 23/12, 2 et 3 le 24/12, 4 et 5 le 25/12.
  - Le Short de l'exercice 6 existe : bibliothèque `actu-basics-excel/niveau-1-cours-complet/shorts-exercices-4-et-6/`. Il reste en réserve. La légende du 5 renvoie vers YouTube.
- **Niveaux 2 et 3 (fait).**
  - Les Shorts manquants sont produits : Niveau 2, exercices 2 et 4 ; Niveau 3, exercices 1 et 4. Ils sont dans `actu-basics-excel/niveau-2-formules-essentielles/shorts/` et `actu-basics-excel/niveau-3-analyse-donnees/shorts/`.
  - La PR #61 du dépôt Excel met l'ordre dans les `shorts.yaml`.
  - Le Niveau 2 sort le lundi 28/12 et le Niveau 3 le lundi 4/01. Le fil Diffusion écrit leurs lots : leçons 1 à 6, puis exercices 1 à 6.
- **À produire : le Niveau 4, pour le lundi 11/01.**
  - Vidéo longue, puis 6 Shorts de leçons et 6 Shorts d'exercices numérotés dans l'ordre.
  - Voix : Qwen3 en français (DEC-077, DEC-079).
  - Ouverture : clip du bureau (DEC-078).
  - Fini quand la vidéo et tous ses Shorts sont rangés dans la bibliothèque et annoncés sur #88 avant le 8/01.

## 3. JG's Learning English (anglais) : autre IA pour la production, ce compte pour la diffusion

- **État.** Les leçons manga existantes vont d'**A1-001 à A1-010**. La dernière, A1-010, sort le 25/12 (vidéo longue à 18 h, Short à 20 h). Les leçons A2-041 à 045 sont prêtes, mais en attente : JG veut l'A1 fini avant l'A2.
- **À produire : A1-011, puis la suite de l'A1 jusqu'à A1-040.**
  - Dépôt `JohnGAB7/JG-s-Learning-English`. Charte : `tools/videos/CHARTE-VIDEOS.md`. Storyboards : `tools/videos/manga/storyboards/`.
  - Rendu avec `render-videos.yml`, `parts=manga`.
- **Fini quand** la vidéo longue et le Short d'A1-011 sont rendus et annoncés sur #88, idéalement avant le 26/12 au matin pour ne pas laisser de trou (une leçon par jour).

## 4. HumanKind Rising : autre IA

- **État.** Les vidéos longues FB02 à FB07 sont programmées jusqu'au 26/12, une par jour et par plateforme (YouTube et Facebook à l'horizontale, TikTok et Instagram à la verticale).
- **À faire.**
  - Produire FB08 et la suite. Dépôt : `JohnGAB7/HumanKind-Rising-Studio`.
  - La miniature YouTube de FB01 est à refaire par JG, après la vérification de son téléphone.
- **Fini quand** FB08 est rendue dans les deux formats et annoncée sur #88.

## 5. Site Actu-Basics : priorité 2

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
