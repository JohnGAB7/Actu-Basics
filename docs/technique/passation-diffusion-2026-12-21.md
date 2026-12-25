# Passation du fil Diffusion — 21/12/2026 (mise à jour du 24/12 au soir)

Fait suite à `passation-diffusion-2026-12-19.md`. Résume tout ce que JG et le fil Diffusion (deuxième compte Claude) ont fait depuis la reprise du 19/12, pour la session qui reprend **jeudi 24/12 à 14 h 01** : elle relance la **production des vidéos** pour refaire du stock (DEC-115, DEC-118). Guide technique : `docs/technique/publication-automatique.md`.

## 1. Règles de JG en vigueur (dernières d'abord)

- **Excel sur TikTok et Instagram (JG, 24/12 au soir, via le fil Excel)** : dès le Niveau 2, une vidéo fusionnée par compétence (leçon, exercice corrigé, « À retenir », 3 à 6 min), 6 par niveau, deux par jour à partir du lendemain de la vidéo longue YouTube du niveau. Le Niveau 1 finit avec ses Shorts actuels. Fichiers dans `actu-basics-excel/fusions-tiktok/niveau-2/` (le fil Excel prévient quand ils sont prêts). Aucun Short Excel sur YouTube depuis le plan v4.
- **Excel en anglais sur TikTok et Instagram (JG, 24/12, 23 h 51)** : les versions anglaises des vidéos fusionnées restent en réserve. Elles sortiront sur les mêmes comptes que le français (`tiktok_excel`, `instagram_excel`) une fois toutes les vidéos françaises publiées. Ne pas les programmer avant. Rien ne change pour YouTube.
- **Site (JG, 24/12)** : le fil « Améliorer le site web Actu-Basics » insère les vidéos sur le site. Lui envoyer les liens YouTube FR/EN de chaque vidéo programmée (parcours, séance, date) et chaque changement.
- **Reprise de six vidéos (JG, 24/12, « oui vas y alors »)** : Parcours actuariel 9 et 10, Parcours probabilités 4 à 7 sont refaits (DEC-119/120) avant leur sortie. Les anciennes versions sont retirées sans être supprimées ; chaque nouvelle version reprend le même créneau YouTube et Facebook, avec miniature, sous-titres et playlist.
- **HumanKind Rising (JG, 24/12)** : le fil Diffusion ne produit aucun épisode ; il programme seulement ceux que livre le projet HumanKind Rising Studio, un par jour.
- **Anglais (JG, 24/12, 21 h 21)** : lots des leçons A1-012 à A1-040 à partir du 27/12.
- **Exercices dans l'ordre (JG, 23/12 au soir)** : les Shorts d'exercices sortent toujours dans l'ordre des numéros (1, 2, 3, 4, 5…), après les leçons du niveau, sans jamais sauter un numéro sans le dire. Quand un exercice n'a pas de Short, la légende du Short précédent précise qu'il est à voir dans la vidéo complète sur YouTube (exemple : la légende de l'exercice 5 d'Excel N1 renvoie vers l'exercice 6). L'exercice 2 d'Excel N1 sorti trop tôt le 23/12 est retiré par JG lui-même et republié après le 1.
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

## 3. Plan v4 : validé par JG le 21/12 à 2 h 28 et appliqué le 21/12

JG a choisi « Oui, programme tout » sur la carte du plan v4 (`/mnt/project-files/actu-basics/pilotage/plan-publication-21-27-decembre-v4.pdf`).

- **Robot** : il sait maintenant changer la date d'une vidéo déjà programmée sans la renvoyer, sur YouTube et sur Facebook (clé `reprogrammer` dans une liste de `publication/suppressions/`, PR #272 et #273). Pour Facebook, Meta n'accepte pas d'attente sans date.
- **Facebook** (`2026-12-21-facebook-plan-v4.yaml` et `…-reste.yaml`) :
  - 26 vidéos déplacées : FR/EN à 2 vidéos longues par jour du 21 au 25/12 (FR 12 h 30 et 17 h, EN 14 h et 19 h 30), Excel Niveau 2 le 28/12 (FR 13 h, EN 18 h), Shorts d'anglais à 20 h le jour de leur vidéo longue ;
  - 47 retraits : doublons (lots `*-fb`) et Reels FR/EN/Excel. Le premier passage a buté sur la limite passagère de Meta « (#4) Application request limit reached » ; le reste est passé une heure plus tard.
- **YouTube** (`2026-12-21-youtube-plan-v4.yaml`) : 18 vidéos FR/EN déplacées (FR 10 h et 15 h, EN 16 h et 21 h, du 21 au 25/12) ; Excel Niveau 2 le 28/12 ; les 38 Shorts Excel sont retirés. Les leçons A2-041 à 045 sont remises en attente, privées et sans date (`2026-12-21-anglais-a2-en-attente.yaml`).
- **Lots** (branche `claude/project-thread-bo3wq9`) :
  - `2026-12-21-plan-v4-excel-anglais` : Instagram Excel rattrape les leçons 3 à 7 (21-23/12), puis TikTok et Instagram ensemble pour les 4 exercices (23-25/12) ; Shorts d'anglais A1-006 à 010 à 20 h sur TikTok (brouillon pour JG) et Instagram, du 21 au 25/12 ;
  - `2026-12-23-shorts-longs-statistique` : Shorts longs des Parcours statistique 3 à 6, du 23 au 26/12 (TikTok 11 h 30 et 17 h 30, Instagram 12 h 15 et 18 h 15). Il reste à écrire les lots suivants : Actuariel 1 à 3 et Probabilités 1, à partir du 27/12 (fichiers sur `claude/project-thread-ewyrj3-fichiers`, `lot/shorts-longs/`) ;
  - `2026-12-2N-youtube-hkr-anglais` (21 à 26/12) : un lot par jour, préparé à 9 h 17, pour ménager le quota. Chacun contient HumanKind Rising à 19 h (FB02 à FB07) et le Short d'anglais à 20 h (A1-006 à 010).
- **Annulations** : Excel Instagram de l'ancien lot de reprise, anglais de 11 h 30 et 12 h 45, Instagram HumanKind de 18 h 15.
- **HumanKind Rising sur YouTube** : le jeton marche (chaîne @humankind.rising). JG a publié FB01 « Ton destin a un prix » lui-même (https://youtu.be/lcTyCyq5oh0), sans miniature personnalisée : la chaîne doit encore être vérifiée par téléphone, et JG s'en charge. FB02 est programmée (https://youtu.be/_5i0-o-SX0E).
- **Publié le 21/12** :
  - Instagram FR/EN : Parcours statistique 2, Shorts 1 et 2 ;
  - Instagram Excel : leçons 3 et 4 ;
  - Instagram anglais : A1-006 ;
  - Instagram HumanKind : FB02 ;
  - TikTok : brouillons HumanKind FB02 et anglais A1-006 déposés pour JG.
  - Rien n'a été manqué.

### Mardi 22/12

- Tout est parti, sans rien de manqué :
  - Instagram FR/EN : Parcours statistique 2, Shorts 3 et 4 (Instagram est au niveau de TikTok) ;
  - Instagram Excel : leçons 5 et 6 ;
  - Instagram anglais : A1-007 ;
  - Instagram HumanKind : FB03 ;
  - TikTok : brouillons HumanKind FB03 et anglais A1-007 ;
  - YouTube : FB03 (https://youtu.be/7FTJK5yX5yI) et Short A1-007 (https://youtu.be/F0BWN7HY_Uw), envoyés par le lot du jour à 9 h 17.
- Une erreur réseau passagère (« Remote end closed connection ») est survenue à la lecture d'un lot à 18 h 20 ; le passage suivant a tout fait.
- Il n'y a pas de nouvelle règle de JG.
- Reste à faire : écrire les lots des Shorts longs Actuariel 1 à 3 et Probabilités 1 (TikTok et Instagram FR/EN, à partir du 27/12).

### Mercredi 23/12

- Les **Shorts longs** ont commencé : Parcours statistique 3, Shorts longs 1 et 2, sur Instagram FR/EN (publiés) et TikTok FR/EN (brouillons).
- **Oubli corrigé le matin** : les anciens Shorts TikTok et Instagram FR/EN (4 par leçon) étaient encore programmés à partir du 23/12 ; 54 envois annulés. Un ancien brouillon (« Two fair dice… ») était déjà dans le TikTok EN : JG est prévenu de ne pas le publier.
- Lot `2026-12-27-shorts-longs-actuariel-probas` écrit et validé : Parcours actuariel 1 à 3 puis probabilités 1, du 27 au 30/12 (TikTok 11 h 30 / 17 h 30, Instagram 12 h 15 / 18 h 15). Légendes reprises des anciens Shorts.
- **Excel N1, exercices** : la file sortait les exercices dans l'ordre 2, 5, 3, 1. Sur consigne de JG : exercice 1 publié le soir même (Instagram, brouillon TikTok), puis 2 et 3 le 24/12, 4 et 5 le 25/12 (lots `2026-12-23-excel-exercices-1-2-3-5` et `2026-12-25-excel-exercices-4-5`). Les Shorts des exercices 4 et 6 ont été produits par le fil Excel ; le 6 reste en réserve.
- YouTube : HumanKind FB04 (https://youtu.be/b0XF0feMfN4) et Short A1-008 (https://youtu.be/qwdWb-1I3w0).
- Un envoi TikTok (Excel) a échoué une fois (404 d'envoi) et est passé au passage suivant ; un Reel Instagram a demandé deux passages (traitement trop long). Rien de manqué.
- Reste à faire : lot TikTok et Instagram du **Niveau 2 d'Excel** (vidéo longue le 28/12), leçons 1 à 6 puis exercices 1 à 6 dans l'ordre (les exercices 2 et 4 viennent d'être produits, dossier `actu-basics-excel/niveau-2-formules-essentielles/shorts/` de la bibliothèque).

## 3 bis. Journée du 24/12

**Programmé**
- Vidéos longues YouTube et Facebook jusqu'au 3/01, deux par jour (statistique 7 à 14, probabilités 2 et 3, actuariel 8 et 11). Liste avec liens envoyée au fil du site.
- Facebook d'Actuariel 11 le 3/01 (FR 17 h, EN 21 h 30), lot `2027-01-03-act-11-facebook`.
- HumanKind Rising : « Ce que tu refuses te gouverne » (version B) le 27/12, « Ta vie n'est pas un calcul » le 28/12, « Tu es une possibilité » le 29/12. Le Studio a refait « Ta vie n'est pas un calcul » (épisode 11) et demande à JG s'il faut remplacer le fichier et échanger les dates 28 et 29/12 : ne rien changer avant sa réponse sur #88.
- Anglais : A1-012 à A1-016 programmées sur YouTube (27 au 31/12, 18 h ; d214UfXhMvE, Mym-kkm7GBE, gRRzWE9OsSk, PBWSG_Ut3gk, QT1SkS0jQ1c). Leurs lots « suite » (Facebook 19 h, Short 20 h sur YouTube, Reel, Instagram, TikTok) sont en préparation. A1-017 à A1-040 (1/01 au 24/01) sont en préparation ; leurs lots « suite » s'écrivent une fois les liens YouTube connus (`/tmp/gen/en.py suite`, à recréer depuis `outils/publication/generateurs/` si la machine change).

**Reprise des six vidéos**
- PR #329 et suivante : `publication/suppressions/2026-12-24-reprise-six-videos.yaml` et 24 annulations.
- Facebook : les 12 anciens posts sont reprogrammés au **20/01/2027** (Meta refuse le 1/06/2027 : « scheduled publish time is invalid »). Avant le 20/01 : les supprimer avec l'accord de JG, ou les repousser encore.
- YouTube : les 12 anciennes versions repassent en privé sans date le **25/12 à 9 h 25** (quota du 24/12 épuisé) ; tâche planifiée en place.
- Nouvelles versions : à programmer dans les créneaux 28/12 → 2/01 à 15 h (FR) et 21 h (EN) dès leur livraison, sous un nouveau nom de lot (par exemple `act-09-v2`), puis leur Facebook avec les nouveaux liens, et prévenir le fil du site.

**Excel** : l'exercice 2 du Niveau 1 est ressorti le 24/12 dans l'ordre ; exercices 4 et 5 le 25/12 (TikTok 11 h 30 et 17 h 30, Instagram 13 h et 19 h).

**Manqué** : rien. Le quota YouTube du 24/12 est épuisé ; le robot refait les miniatures, sous-titres et playlists après 9 h.

## 4. Stock et production (au 24/12 au soir)

- **Actu-Basics FR/EN** : vidéos longues programmées jusqu'au 3/01. Prêtes non programmées : Parcours statistique 16 (signalée pour DEC-120, sans date). En attente de nouvelles versions : actuariel 9 et 10, probabilités 4 à 7. Le contrôle du 24/12 signale aussi des défauts DEC-120 dans statistique 8 à 14 : JG décide, aucune date ne change sans lui. Les probabilités 11, 12, 13, 15, 18 et 19 ne se programment pas avant leurs nouvelles versions.
- **Anglais** : A1-011 à A1-040 en file (26/12 → 24/01), B2-151 à B2-220 rendus par le second compte. L'A2 (A2-041 à 045 en attente depuis le 21/12) suit l'A1.
- **Excel** : Niveau 2 le lundi 28/12 sur YouTube et Facebook ; ses 6 vidéos fusionnées TikTok et Instagram dès le 29/12 quand les fichiers seront prêts. Niveau 3 le 4/01, Niveau 4 le 11/01.
- **HumanKind Rising** : programmé jusqu'au 29/12 ; la suite vient du Studio.

## 5. Points de vigilance

- Une tâche planifiée du fil Diffusion relance le robot chaque heure à h 20 (UTC 5 h à 21 h), car le cron de `publication.yml` saute des passages. Avant cela, le cron ne passait que toutes les 3 à 5 h (rien entre 11 h 13 et 17 h 11 le 20/12). Il faut relancer le robot à la main (ref `main`, `essai=false`) après chaque créneau Instagram et TikTok, sinon le Reel est « manqué » au-delà de 2 h.
- Quota YouTube (vérifié le 24/12 sur la page officielle) : l'envoi d'une vidéo a son propre compteur (100 par jour) ; les 10 000 unités servent au reste (sous-titres 400, miniature 50, playlist 50, mise à jour 50). Remise à zéro à 9 h (Bruxelles). Pas besoin de demander plus de quota à Google. Le 20/12, c'est le robot lui-même qui l'a épuisé : il a refait 32 fois les sous-titres des Shorts Excel (« compléments refaits », jusqu'à 20 essais par vidéo). Ces Shorts sont retirés, mais la règle de reprise peut recommencer sur d'autres vidéos. Il faut envoyer au plus 2 à 3 vidéos par jour, après 9 h.
- Chaque vidéo longue doit partir sur YouTube avec une miniature captivante, si cela ne coûte pas trop en crédits, en quota et en temps (JG, 21/12).
- Avant tout nouveau lot, lancer l'inventaire (`verifier=true`) et `/mnt/project-files/actu-basics/outils/jour.py <dates>`, qui liste tout ce qui est prévu à une date en tenant compte des annulations et des suppressions.
