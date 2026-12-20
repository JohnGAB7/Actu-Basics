# Passation du fil Diffusion — 21/12/2026, 0 h 30 (Bruxelles)

Fait suite à `passation-diffusion-2026-12-19.md`. Résume tout ce que JG et le fil Diffusion (deuxième compte Claude) ont fait depuis la reprise du 19/12, pour la session qui reprend **jeudi 24/12 à 14 h 01** : elle relance la **production des vidéos** pour refaire du stock (DEC-115, DEC-118). Guide technique : `docs/technique/publication-automatique.md`.

## 1. Règles de JG en vigueur (dernières d'abord)

- **DEC-118 (20/12 au soir)** : la règle de rythme qui vaut aujourd'hui (détail dans `DECISION_LOG.md`).
  - **YouTube et Facebook Actu-Basics FR/EN** : 2 vidéos longues par jour, plus de Shorts YouTube ni de Reels Facebook.
  - **TikTok et Instagram FR/EN** : 2 Shorts par jour, un parcours fini avant le suivant. À partir du 23/12, ce sont des **Shorts longs** : 2 par leçon, moins de 3 min.
  - **Excel** : une vidéo longue chaque lundi, Shorts dans la semaine, plus de Shorts sur YouTube.
  - **Anglais** : une leçon par jour, A1 fini avant A2, et ainsi de suite jusqu'au C1.
  - **HumanKind Rising** : une seule vidéo longue par jour et par plateforme.
- **DEC-117 (20/12 matin)** : anglais à une leçon par jour. Le compte rendu CEO attendu par JG est le **plan de publication des 7 prochains jours**, renvoyé dès qu'il change.
- **DEC-112 (19/12)** : prudence sur Meta et équilibre FR/EN chaque soir sur YouTube, Facebook et Instagram.
- **Toujours** :
  - Étapes clic par clic pour JG (DEC-104), jamais de jeton ni de mot de passe dans un message.
  - Une suppression chez Meta ou YouTube seulement avec l'accord de JG, jamais de republication.
  - TikTok : le robot dépose un brouillon et JG publie.
  - Un Short ne sort jamais avant sa vidéo longue sur YouTube.

## 2. Ce qui a été fait du 19 au 21/12

**Accès**
- Meta : accès rétabli (5 pages Facebook et 5 Instagram).
- YouTube HumanKind Rising : compte `youtube_humankind` ajouté au robot (PR #266). JG doit encore ajouter le secret `YOUTUBE_HUMANKIND_REFRESH_TOKEN` (étapes données dans le fil).

**Robot** (`outils/publication/`, fusionné dans `main`)
- Stories Facebook : plateforme `facebook_story`, qui garde les 59 premières secondes (`couper_story`).
- Statistiques Facebook dans l'inventaire (`verifier=true`).
- Raison des erreurs d'API dans le journal (PR #268) : le 20/12, toutes les erreurs YouTube étaient `quotaExceeded`. Le quota de l'API revient à 9 h (Bruxelles).
- Nouveau workflow manuel **« Shorts longs »** (`shorts-longs.yml` et `outils/shorts/fusionner.py`, PR #270). Il réunit les Shorts deux par deux : la carte de fin du premier est coupée et le workflow échoue au-delà de 179 s.
  - Premier run (20/12, 23 h 50) : Statistique 3 à 6, FR et EN, vers `lot/stat-shorts-longs/` de la branche `claude/project-thread-bo3wq9-anglais`. Le plan de fusion est `lot/stat-shorts-longs-plan/plan.yaml`.
  - Il reste les Parcours actuariel 1 à 3 et probabilités 1 (dossier `lot/shorts/` de `claude/project-thread-ewyrj3-fichiers`).

**Publications**
- Instagram démarré par le robot le 19/12 (premier Reel : Excel leçon 1).
- Le 20/12, tous les Reels prévus sont sortis : FR, EN, anglais, Excel, et HumanKind « Jamais seul » v2.2, que JG avait mis sur TikTok le matin.

**Facebook**
- Les Reels du créneau B sont supprimés du 20/12 au 3/01 (`publication/suppressions/2026-12-19-facebook-un-reel-par-jour.yaml`).
- Facebook est en pause dans le robot (`plateformes_en_pause` : facebook, facebook_reel, facebook_story). Ce qui est déjà programmé chez Meta sort quand même.

**Lots** (branche `claude/project-thread-bo3wq9`)
- `2026-12-instagram-reprise`, `2026-12-instagram-tous-comptes`, `2026-12-20-anglais-et-humankind`.
- `2026-12-21-instagram-stat-02` : Instagram FR/EN rattrape Statistique 2, Shorts 1 à 4, le 21 et le 22/12 à 12 h 15 et 18 h 15. Il est validé.
- `publication/annulations.yaml` : TikTok et Instagram FR/EN des 21 et 22/12 sont annulés (TikTok au repos jusqu'au 23/12).

**Mail du matin** : tâche planifiée tous les jours à 7 h 12 (Bruxelles) vers l'adresse Gmail de JG, avec le planning du jour et les légendes TikTok.

**Plans envoyés à JG**
- v2 et v3 sont remplacés.
- **v4** (`actu-basics/pilotage/plan-publication-21-27-decembre-v4.pdf` dans la bibliothèque) est **en attente de validation** sur la carte du fil Diffusion.

## 3. Ce que le plan v4 change une fois validé (à faire par le fil Diffusion)

1. YouTube FR/EN : avancer les vidéos déjà programmées pour en mettre 2 par jour. La seule fonction d'envoi du robot accepte `publishAt` ; il faut lui ajouter une fonction « reprogrammer » (`videos.update`, `status.publishAt`).
2. YouTube Excel :
   - retirer les 38 Shorts programmés (lots `2026-12-2x-shorts-excel`) ;
   - Niveau 2 : passer du 22/12 au **lundi 28/12** ;
   - Niveau 3 : **lundi 4/01** (livrables : dépôt Excel, branche `claude/project-thread-huinjc-livrables-n3`).
3. Facebook :
   - retirer les Reels programmés (sauf ceux d'anglais) et les vidéos longues en double ;
   - reprogrammer 2 vidéos longues par jour, avec leur story ;
   - lever la pause dans `annulations.yaml`.
4. TikTok et Instagram FR/EN : Shorts longs à partir du 23/12, à 11 h 30 et 17 h 30 sur TikTok, à 12 h 15 et 18 h 15 sur Instagram : Statistique 3, 4, 5, 6, puis Actuariel 1, 2, 3, puis Probabilités 1.
5. HumanKind Rising : une seule publication par jour. Retirer les Shorts Facebook de 20 h (`2026-12-humankind-fbq`) et Instagram de 18 h 15 (`instagram-tous-comptes`). Garder le lot `2026-12-20-humankind-longues`.
6. Anglais : finir l'A1 avant de passer à la suite. Les leçons A2-041 à 045, programmées sur YouTube du 26 au 30/12, attendent la fin de l'A1 (décision demandée à JG le 21/12).

## 4. Stock et production (pour jeudi 24/12, 14 h 01)

- **Actu-Basics FR/EN** : à 2 par jour, toutes les vidéos longues prêtes sont sur YouTube et Facebook le **25/12**. Le stock est à zéro, donc la production des Parcours statistique (vidéo 7 et suivantes), actuariel (8 et suivantes) et probabilités (2 et suivantes) doit reprendre en priorité (DEC-115). Les Parcours actuariel 4 à 7 n'ont pas encore de Shorts.
- **Anglais** : seules les leçons **A1-001 à A1-010** existent en manga (storyboards `tools/videos/manga/storyboards/` du dépôt anglais). Le Short A1-010 sort le 25/12, donc **A1-011 et la suite sont à produire en premier**, puis le reste de l'A1 jusqu'à A1-040, et ensuite l'A2.
- **Excel** : le Niveau 3 est prêt (le 4/01), le Niveau 4 est à produire pour le lundi 11/01.
- **HumanKind Rising** : vidéos longues FB02 à FB07 programmées jusqu'au 26/12. La suite revient à son fil (dépôt `JohnGAB7/HumanKind-Rising-Studio`).

## 5. Points de vigilance

- Le cron de `publication.yml` ne passe que toutes les 3 à 5 h (rien entre 11 h 13 et 17 h 11 le 20/12). Il faut relancer le robot à la main (ref `main`, `essai=false`) après chaque créneau Instagram et TikTok, sinon le Reel est « manqué » au-delà de 2 h.
- Le quota YouTube (10 000 unités par jour pour l'application) s'épuise vite : un envoi coûte 1 600 unités. Il faut regrouper les envois après 9 h.
- Avant tout nouveau lot, lancer l'inventaire (`verifier=true`) et `/mnt/project-files/actu-basics/outils/jour.py <dates>`, qui liste tout ce qui est prévu à une date en tenant compte des annulations et des suppressions.
