# Passation du fil Diffusion — 21/12/2026 (mise à jour du 29/12 au soir)

Fait suite à `passation-diffusion-2026-12-19.md`. Résume tout ce que JG et le fil Diffusion (deuxième compte Claude) ont fait depuis la reprise du 19/12, pour la session qui reprend **jeudi 24/12 à 14 h 01** : elle relance la **production des vidéos** pour refaire du stock (DEC-115, DEC-118). Guide technique : `docs/technique/publication-automatique.md`.

## 1. Règles de JG en vigueur (dernières d'abord)

- **Carrousels (JG, 29/12)** : on évite les tâches manuelles ; chaque carrousel devient une vidéo verticale envoyée par le robot.
  - Elle défile au rythme de quelqu'un qui lit pour apprendre, avec une voix (Kokoro af_heart, gratuite, en anglais seulement), et chaque image dure le temps de la voix plus 5 s. L'exercice garde 15 s avant le corrigé.
  - La dernière page invite à s'abonner. La légende est courte, avec le lien de la fiche écrit en entier.
  - Rythme : un par jour et par chaîne, qui reprend les Shorts du jour. Anglais et Excel passent à deux par jour pendant le rattrapage, à 12 h (rattrapage) et 19 h (leçon du jour, toujours après sa vidéo longue).
  - Facebook : vidéo classique, car le Reel est limité à 90 s, et au plus une par page et par jour. Pour Actu-Basics et Excel, brouillons TikTok seulement tant que JG n'a pas validé Instagram et Facebook.
  - HumanKind Rising n'est pas concerné. Production : fil « Créer les carrousels des autres chaînes » ; outil : `/mnt/project-files/anglais/carrousels/outils/`.
- **Invitation à s'abonner (JG, 29/12)** : sur les vidéos et Shorts pas encore programmés. Pour ce qui est déjà rendu, on colle une séquence de fin de 3,5 s : dernière image floutée, carte « ABONNE-TOI ! / SUBSCRIBE! », slogan et jingle. Ce qui est déjà programmé ne change pas.
- **Heures par chaîne (JG, 28/12, 14 h 45 et 14 h 46)** : vidéos longues comme courtes le matin quand il n'y a qu'une publication. Par chaîne et par jour : 1 publication à 8 h, 2 à 8 h et 16 h, 3 à 8 h, 12 h et 16 h. Excel : FR 8 h, EN 16 h. HumanKind Rising garde ses heures du matin (DEC-127), et les brouillons TikTok suivent DEC-128. Anglais dès le 29/12, autres chaînes dès le 30/12. Ne jamais toucher une heure déjà passée. Quota YouTube dans cet ordre : sorties programmées, anglais du lendemain, changements d'heure les plus proches, puis inventaire, suppressions et pages.dev.
- **Anciennes versions YouTube privées (JG, 28/12)** : « quand leur équivalent sortira ou si je les ai déjà téléchargé tu peux les supprimer du compte ». On supprime une ancienne version seulement quand sa nouvelle version est publique dans la même langue, en vérifiant chaque identifiant juste avant. Actuariat 13 EN est gardé. Liste : `/mnt/project-files/actu-basics/pilotage/youtube-videos-privees-28-12.md`.
- **TikTok non livré (JG, 28/12)** : quand un brouillon n'arrive pas, envoyer à JG le MP4 et la légende. Le robot le fait seul depuis la PR #468 (statut `a_la_main`, MP4 dans la version brouillon `tiktok-a-publier`, légende sur l'issue #232). Le 28/12 au soir, JG veut aussi recevoir la veille les vidéos TikTok du lendemain, pour publier à l'heure de son choix : dossier `/mnt/project-files/actu-basics/diffusion/tiktok-<jour>/`.
- **DEC-129 (JG, 26/12, précisée à 18 h)** : les prochaines vidéos longues YouTube et Facebook sortent à 8 h ou 16 h (Bruxelles), FR et EN ensemble, jamais après leur premier Short. Celles déjà programmées gardent leur heure. Le robot lit les lots Actu-Basics pas encore envoyés à la nouvelle heure (FR 10 h → 8 h, 15 h → 16 h ; EN 16 h → 8 h, 21 h → 16 h) : Probabilités 8 à 20 sortent donc à 16 h FR et EN. Tout nouveau lot s'écrit directement à 8 h ou 16 h.
- **DEC-128 (JG, 26/12, corrigée à 21 h 06, PR #430)** : les brouillons TikTok restent déposés à 6 h 30 et 14 h 15 ; JG les publie à 8 h et 16 h. Un Short qui suit une vidéo longue du soir garde son heure.
- **DEC-127 (JG, 26/12)** : HumanKind Rising le matin. YouTube, Facebook et brouillon TikTok à 7 h, Instagram à 8 h, aux mêmes dates.
- **Point du 26/12 (JG, 11 h UTC)** : ne pas relancer le retrait YouTube fait par l'autre compte (37 vidéos privées) ; aucune suppression sans son accord, y compris les 26 anciens posts Facebook repoussés au 20/01 ; annoncer sur #88 chaque lancement du robot et vérifier que l'autre compte ne fait pas la même chose.
- **Informer et lire les autres IA (JG, 25/12)** : chaque évolution sur #88 et aux fils concernés ; lire aussi ce qu'elles y écrivent.
- **Informer les autres (JG, 25/12, 22 h 34)** : « informe toujours les autres les évolutions ». Chaque évolution utile est annoncée sur l'issue #88 et aux fils concernés.
- **Sauvegarde permanente (JG, 25/12, 22 h 28)** : « Oui il faut sauvegarder toutes les videos sur le dépot de facon permanente ». Dans le dépôt JG-s-Learning-English, c'est la seule exception à la règle « aucun workflow sauf render-videos.yml » : le workflow `sauvegarde.yml` (PR #141 de ce dépôt).
- **Sans craie (DEC-123, JG, 25/12, 9 h 21 et 9 h 23)** : plus aucun son de craie ; « celle déjà publiée reste ainsi ». Une version avec craie pas encore sortie est retirée de son créneau, sans être supprimée : privée sans date sur YouTube, repoussée au 20/01 sur Facebook. La version sans craie reprend le même créneau. Si elle n'est pas prête à temps, on décale d'un jour (consigne relayée par le coordinateur) ; on ne publie jamais avec la craie pour remplacer ensuite.
- **Statistique 8 à 14 refaites (JG, 25/12, 8 h 58)** : aucune ancienne version ne sort, rien n'est supprimé. Statistique 16 vient après la 15 ; la 15 n'est pas refaite.
- **HumanKind Rising (JG, 25/12, 8 h 55)** : « Corriger et échanger les deux dates » : « Tu es une possibilité » (épisode 10) le 28/12, « Ta vie n'est pas un calcul » (épisode 11, nouveau fichier) le 29/12.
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

## 3 ter. Journée du 25/12

**Robot (fusionné dans `main`)**
- PR #356 : `tiktok.py` lit toutes les pages des versions. Le coffre « robot-tiktok » est à la position 112 environ : il était introuvable, d'où le faux « pas encore relié ». Un nouveau lien n'était pas nécessaire.
- PR #357 : la page de retour TikTok `docs/tiktok/index.html` est rétablie.
- PR #374 : les compléments (miniature, sous-titres, playlist) ne sont refaits que pour une sortie à moins de 3 jours, et le robot s'arrête au premier `quotaExceeded`.
- PR #380 et suivante : les validations de lots se lisent sur toutes les pages, sans le filtre `status=success`, dont l'index avait du retard. Plus aucun lot « pas approuvé » à tort.
- PR #392 : `plateformes_en_pause` accepte aussi un compte. `facebook_anglais` est en pause, car Meta répond « We limit how often you can post ». À reprendre doucement.
- PR #406 : les listes de suppression portent les titres exacts. Le robot refusait « titre différent ».

**Programmé sans craie, aux mêmes créneaux** (lots sur `claude/project-thread-bo3wq9`, fichiers sur `claude/project-thread-bo3wq9-anglais` ou dans les artefacts)
- 10 h / 16 h : Statistique 7 (`stat-07-v2`, 26/12), 8 à 14 refaites (`stat-NN-v2`, 28/12 → 3/01), 15 (`stat-15-v2`, 4/01). Ensuite : Statistique 16 (5/01), 31 (6/01) et 32 à 36 (7 → 11/01), lots `2026-12-stat-16` et `-31` à `-36`, validés, envoi YouTube le 26/12.
- 15 h / 21 h : Probabilités 2 (26/12), Probabilités 3 et Actuariel 8 (27/12), Actuariel 9 (28/12), Probabilités 4 à 7 (29/12 → 1/01), Actuariel 10 (2/01), Actuariel 11 (3/01), Actuariel 12 silencieux (`act-12-v2`, 4/01), Actuariel 13 (5/01) et 14 (6/01).
- Réservé : Actuariel 15 à 18 du 7 au 10/01, 19 le 11/01, 20 le 12/01 ; Probabilités 8 à 20 du 13 au 25/01 (rendu run 51755518226, artefacts jusqu'au 08/01 : envoyer avant).
- Facebook : versions sans craie des 26 et 27/12 programmées (`2026-12-26-27-facebook-sans-craie`). Celles du 28/12 au 11/01 restent à écrire le 26/12 (tâches planifiées).
- HumanKind Rising : épisode 11 le 29/12 (`2026-12-29-humankind-fb11`), TikTok et Instagram de l'épisode 10 le 28/12.
- Excel : exercice 4 (lot `excel-ex4-bis`) et exercice 5 en brouillon TikTok, publiés sur Instagram.
- Liens envoyés au fil du site, qui les a mis en ligne (PR 394, 396, 398, 399).

**Retraits** (`publication/suppressions/2026-12-25-sans-craie.yaml`, `-reprise-statistique-08-14.yaml`, `-humankind-echange.yaml`)
- Facebook : tous les anciens posts sont repoussés au 20/01, et l'épisode 10 d'HumanKind Rising est au 28/12. Fait le 25/12 au soir. **JG doit décider avant le 20/01** s'il faut supprimer ces posts.
- YouTube : refusé le 25/12 (quota épuisé, 403). À refaire le 26/12 à 9 h 02, avant Statistique 7 à 10 h, puis à 9 h 25 et à 9 h 40 (tâches planifiées). On relance aussi `2026-12-21-anglais-a2-en-attente` : A2-041 à 045 doivent rester privées et sans date avant A2-041 à 18 h.

**Sauvegarde de l'anglais**
- Les 290 leçons sont rendues (artefacts `video-<code>` du dépôt JG-s-Learning-English). A2-046 à C1-290 expirent le 7 ou le 8/01.
- Workflow `sauvegarde.yml` (PR #141 de ce dépôt) : il copie chaque artefact dans la version brouillon de son niveau (`sauvegarde-a1` … `sauvegarde-c1`) et contrôle la taille et le SHA-256. Essai réussi sur A2-046 à 048. Copie complète lancée le 25/12 à 22 h 33, bilan le 26/12 vers 9 h 55.
- PR #408 (autre fil) : sauvegarde d'Actu-Basics et d'Excel. Elle ne couvre ni l'anglais ni HumanKind Rising.

**Manqué** : rien. Les brouillons TikTok d'Excel de 11 h 30 sont arrivés vers 12 h 50, à cause du bogue des validations, aujourd'hui corrigé.

## 3 quater. Journée du 26/12

**Pourquoi les passages de 9 h 02, 9 h 25 et 9 h 40 n'ont pas eu lieu** : la session Diffusion était bloquée par la limite d'usage de Claude (25/12, 22 h 39 → 26/12 vers 13 h), et le cron GitHub n'a lancé aucun passage du robot entre 4 h 26 et 10 h 54. Le mail du matin n'est pas parti pour la même raison.

**Robot (fusionné dans `main`)**
- PR #421 : retraits planifiés (`publication/suppressions/planifiees.yaml`), appliqués en premier à chaque passage dans leur fenêtre, une seule fois chacun (état dans la version `etat-suppressions-planifiees`). Workflow `publication-relance.yml` (toutes les 15 min, relance le robot si aucun passage depuis 25 min ; dépend lui aussi du planificateur GitHub). La tâche Claude horaire reste un filet hors GitHub.
- PR #423 : erreurs passagères (`quotaExceeded`, `uploadLimitExceeded`, `rateLimitExceeded`, 429, Meta 368) retentées toutes les heures, sans consommer d'essai. Le Short A1-020 n'est plus bloqué.
- PR #424 : les lots sont traités dans l'ordre de leur nom (date d'abord) : les envois les plus proches partent d'abord.
- PR #425 : HumanKind Rising le matin (fichier `2026-12-26-humankind-matin-v2.yaml`) ; lots du soir des épisodes 12 à 14 annulés.
- PR #431 (autre session) : champ `video_longue` sur chaque Short ; un Short est retenu tant que sa vidéo longue n'est pas programmée.
- PR #432 : fin de la pause `facebook_anglais` ; les 11 posts d'anglais à partir du 1/01 en erreur 368 sont retentés chaque heure.
- PR #433 : lot Probabilités 17 (premier rendu, jamais envoyé) annulé.

**Programmé ou en file**
- Facebook : 28 posts sans craie du 28/12 au 3/01 (`2026-12-28-01-03-facebook-sans-craie`), 21 posts du 4 au 11/01 (`2027-01-04-11-facebook`) : Statistique 15, 16, 31 à 36, Actuariel 12, 13 (FR seul) et 14. Tous programmés chez Meta.
- HumanKind Rising, épisodes 12 à 15, du 30/12 au 2/01 à 7 h (`…-humankind-fb12-matin` … `fb15-matin`) : Facebook programmé, YouTube attend le quota.
- Probabilités 8 à 20 (13 → 25/01, 16 h), Probabilités 17 corrigé (`2027-01-proba-17-v2`, 22/01, FR et EN), Probabilités 21 à 26 (`2027-01-proba-21` … `-26`, 26 → 31/01, 16 h FR et EN) : lots préparés et validés, envoi YouTube selon le quota.
- Retraits YouTube restants (quota épuisé le 26/12) : 10 originaux (Probabilités 4 à 7 et Actuariel 10, FR et EN), Actuariel 10 v2 `a6N9afl_VvA`, épisodes 9, 10 et 11 d'HumanKind Rising. Le robot les applique dès le 27/12 à 9 h 05.
- Sauvegarde de l'anglais : `sauvegarde-a1` à `sauvegarde-c1` complètes (290 leçons).

**Manqué** : les passages du matin (voir plus haut). Les Shorts TikTok et Facebook des épisodes 6 et 7 d'HumanKind Rising sont sortis alors que leur vidéo YouTube n'est pas programmée (lots jamais préparés) : d'où la PR #431.

**Attend JG**
- Dates YouTube des épisodes 6 et 7 d'HumanKind Rising : 3/01 et 4/01 à 7 h, proposées par le studio. Lots `2027-01-03-youtube-humankind-fb06` et `2027-01-04-youtube-humankind-fb07` écrits, **pas validés**.
- Faut-il supprimer les 26 anciens posts Facebook avant le 20/01 ?
- Playlist « Parcours mathématiques » à créer pour Mathématiques 1.

## 3 quinquies. Journée du 27/12

**Règles et choix de JG**
- 7 h 56 : plan de publication en PDF (`/mnt/project-files/actu-basics/pilotage/plan-publication-27-decembre.pdf`, 451 publications).
- 8 h 41 : « Oui corrige et les shorts d'anglais et Humankind rising passe aussi le matin plutôt que le soir » : liens github.io → pages.dev dans les descriptions, y compris les vidéos publiques, et Shorts d'anglais et d'HumanKind Rising le matin dès le 28/12 (ce soir inchangé).
- 8 h 43 : la nouvelle adresse pages.dev s'ouvre bien.
- 15 h 56 (carte) : Reels Facebook gardés, nouveau bilan le 10/01 (tous sous 10 vues au 27/12).

**Robot et lots (fusionnés dans `main` ou validés)**
- PR #460 : option `publiques: true` dans une liste de suppression (remplacer le lien aussi sur une vidéo publique). Listes `2026-12-27-shorts-anglais-matin.yaml` (55 Shorts YouTube et Reels A1-013 à A1-040 reprogrammés le lendemain à 8 h) et `2026-12-27-liens-pages-dev-publiques.yaml` ; 61 envois du soir annulés.
- PR #461 : fenêtre de `planifiees.yaml` pour les Shorts d'anglais (27/12 10 h → 28/12 19 h). Les 28 Reels Facebook sont reprogrammés ; les Shorts YouTube attendent le quota.
- Lots validés : `2026-12-28-anglais-shorts-matin` (Instagram 8 h, TikTok 6 h 30, du 29/12 au 25/01), Excel Niveaux 4 à 8 (YouTube FR et EN 16 h, 2, 5, 8, 11 et 14/01) et leurs fusions TikTok/Instagram (PR #462, #463), Parcours actuariel 21 à 26 (YouTube FR et EN 8 h, 13 → 18/01).
- Autre compte (HumanKind Rising Studio, PR #464) : extraits du matin E09, E10, E06, E07, E02, E04 du 28/12 au 2/01 ; mes verticales des épisodes 10 à 14 annulées. Les alertes « fb10 à fb12 absents de TikTok/Instagram » du contrôle sont sans objet.

**Publications** : relances horaires de 10 h 21 à 22 h 21, aucune erreur, seulement des attentes de quota YouTube. **Manqué** : rien.

**Reste à faire**
- 28/12 9 h 10 : vérifier les Shorts YouTube d'anglais reprogrammés, puis essai pages.dev sur A2-041, puis les listes pages.dev (32 privées, publiques, A1-012).
- 29/12 : lots Facebook Excel N4 à N8 à 16 h dès les identifiants YouTube ; vérifier les 10 playlists Excel créées par JG.
- Lots Facebook et Shorts à écrire dès les identifiants YouTube : Probabilités 8 à 26, Actuariel 13 EN et 15 à 26 (artefacts des Shorts jusqu'au 25/01).
- Attend JG : identifiants d'A1-001 et A1-002 ; suppression des 26 anciens posts Facebook ; playlists « Parcours mathématiques » et « Speak English in Real Life ».

## 3 sexies. Journée du 28/12

**Incidents**
- Brouillons TikTok restés « en traitement » chez TikTok toute la matinée, sur tous les comptes. Deux passages du robot bloqués ont été annulés (le premier avec l'accord de JG). Les 7 vidéos du jour (HumanKind Rising E09, Excel N2-4 et N2-5, Actuariel 2 L1 et L2 FR et EN) ont été envoyées à JG avec leurs légendes (`diffusion/tiktok-28-12/`). Le robot ne les redépose pas (PR #466 et #467).
- Le mail du matin avait oublié les Shorts TikTok FR et EN : `jour.py` ne lisait que 2 pages de versions. C'est corrigé (4 pages).
- Inventaire (`verifier=true`) impossible : le quota YouTube était épuisé dès 9 h 37 par les envois Excel N4 à N8. Reporté au 29/12.
- 52 vidéos YouTube privées : ce sont d'anciennes versions jamais sorties. Aucune vidéo publique n'est passée en privé.

**Robot et lots (fusionnés dans `main`)**
- PR #465 : passation du 27/12.
- PR #468 : TikTok non livré → statut `a_la_main`, MP4 et légende envoyés à JG via l'issue #232. Attente du brouillon réduite à 30 × 10 s.
- PR #469 : anglais, vidéos longues YouTube et Facebook passées de 18 h et 19 h à 16 h, du 29/12 au 24/01.
- PR #470 : `publication/horaires.yaml`, qui remplace l'heure du manifeste pour un envoi pas encore parti. Ajout de 33 listes `2026-12-28-horaires-8-16-<jour>.yaml` : 133 envois YouTube et Facebook à 8 h et 16 h, du 30/12 au 31/01. Le Short d'anglais A1-020 en double (OhyULf89VD0) est passé en privé sans date.
- PR #471 : exceptions de la veille HumanKind Rising (TikTok et Instagram des épisodes 10 à 14 remplacés par les extraits). Fausse alerte du 28/12 à 19 h 28.

**Publications**
- Publiées : Instagram HumanKind E09, FR et EN 28-1 et 28-2, Excel N2-4 et N2-5 ; Short YouTube E09. Tout Facebook a été reprogrammé à 8 h et 16 h.
- Relances horaires de 10 h 21 à 22 h, sans erreur. Les 234 changements YouTube attendent le quota du 29/12. **Manqué** : rien.
- Fichiers pour JG : `diffusion/anglais-28-12/` (Short A1-013), `diffusion/tiktok-29-12/` (6 MP4 et `publication-tiktok-29-12.md`).
- Les 7 brouillons robot du 29/12 font doublon avec ces fichiers. Ils sont gardés.
- Plan : `/mnt/project-files/actu-basics/pilotage/plan-publication-28-decembre.pdf` (507 publications, nouvelles heures).

**Reste à faire**
- 29/12 après 9 h : anglais (environ 1 400 unités), puis changements d'heure jour par jour (environ 4 500 unités, un ou deux jours), puis inventaire, suppressions des anciennes versions et pages.dev.
- 29/12 : lots Facebook Excel N4 à N8 (FR 8 h, EN 16 h).
- Envoyer chaque soir à JG les vidéos TikTok du lendemain.
- Lots Shorts Actuariel 8 à 13, Probabilités 2 à 7 et Statistique 7 (version `bibliotheque-2026-12-24`) ; lots Facebook et Shorts Probabilités 8 à 26, Actuariel 13 EN et 15 à 26.
- Attend JG : identifiants A1-001 et A1-002 ; 26 anciens posts Facebook ; playlists Mathématiques et « Speak English in Real Life ».

## 3 septies. Journée du 29/12

- **Matin** : les brouillons TikTok ont été déposés à 7 h 18 après une relance. Les 234 changements d'heure YouTube sont tous appliqués, mais ils ont épuisé le quota. L'inventaire et les liens pages.dev sont reportés au 30/12 à 9 h 01 et 9 h 25.
- **Excel** : les lots Facebook de N4 à N8 sont programmés, FR à 8 h et EN à 16 h, les 2, 5, 8, 11 et 14/01.
- **« I'm 25 » (A1-001)**
  - La version rapide de 53 s a été retirée : Reel Facebook supprimé, Instagram annulé.
  - La version lente sans voix est sortie sur Instagram à 19 h 03.
  - La version avec voix est en brouillon TikTok (légende « 🔊 With voice »). JG supprime les deux anciens brouillons.
  - Facebook a été refusé 5 fois par Meta (limite anti-spam sur la page anglaise depuis 16 h 45). Il passe le 1/01 à 12 h (lot `2027-01-01-anglais-carrousel-a1-001-facebook`).
- **A1-012 « advice »**
  - Version avec voix, 3 min 22, validée par JG.
  - Brouillon TikTok déposé ce soir.
  - Instagram et Facebook le 30/12 à 12 h, avec la légende courte et le lien des fiches (lots `-court` pour Facebook, `-lien` pour Instagram). Les anciens éléments sont annulés.
- **Page Facebook anglaise** : mise en pause (`plateformes_en_pause: ["facebook_anglais"]`, PR #484) pour la nuit. Reprise le 30/12 vers 10 h, avant A1-012.
- **Shorts Actu-Basics FR/EN avec « Abonne-toi »**
  - 52 Shorts : Probabilités 2 à 7, Actuariat 8 à 13 et Statistique 7. Ce sont les rendus du 25/12 des versions de sauvegarde, avec la fin collée.
  - Fichiers sur la branche orpheline `claude/project-thread-bo3wq9-shorts`, qu'il ne faut jamais fusionner.
  - 26 lots `2027-01-DD-shorts-abonne`, du 4/01 au 29/01, à 8 h et 16 h : TikTok, Instagram, et Reel Facebook (vidéo classique au-delà de 90 s).
  - Lots du 4 et du 5/01 programmés. La relance horaire de 10 h 20 UTC prépare ensuite un lot par jour, pour ménager Meta.
- **Carrousels des autres chaînes** : lots vérifiés et préparés pour le fil des carrousels (31/12 et 1/01 ; anglais, Actu-Basics FR/EN et Excel en TikTok).
- **Quota YouTube du 30/12** : environ 8 800 unités sont prévues pour le robot et nos tâches, dont environ 2 600 pour les compléments ratés. Le fil des miniatures ne pose que 3 miniatures d'essai à 9 h 10, puis le reste selon ce qui reste après 9 h 25.

## 4. Stock et production (au 29/12 au soir)

- **YouTube Actu-Basics** : inchangé. Programmé jusqu'au 31/01, à 8 h et 16 h dès le 30/12.
- **Anglais** : A1 jusqu'au 24/01. Short à 8 h, vidéo longue à 16 h dès le 29/12.
- **Excel** : N4 à N8 du 2 au 14/01, FR 8 h et EN 16 h.
- **HumanKind Rising** : épisodes jusqu'au 1/01 (le 15 au 7/02), extraits jusqu'au 2/01.
- **Shorts Actu-Basics FR/EN** : jusqu'au 29/01 avec la fin « Abonne-toi ».
- **Carrousels** : anglais jusqu'au 1/01, Actu-Basics et Excel en TikTok le 31/12 et le 1/01.
- Bibliothèque : 9,1 Go sur 10.

## 4 a0. Stock au 27/12 au soir (pour mémoire)

- **YouTube Actu-Basics** : 8 h programmé jusqu'au 18/01 (Actuariel 21 à 26 du 13 au 18/01) ; 16 h jusqu'au 31/01 (Probabilités 8 à 26), Excel N4 à N8 à 16 h du 2 au 14/01.
- **Anglais** : A1 jusqu'au 24/01, Shorts le matin.
- **HumanKind Rising** : extraits jusqu'au 2/01 ; épisodes 12 à 15 jusqu'au 2/01.

## 4 a. Stock au 26/12 au soir (pour mémoire)

- **YouTube Actu-Basics** : programmé jusqu'au 11/01 sur le créneau Statistique, puis Actuariel 15 à 20 (7 → 12/01, en attente du rendu anglais corrigé) et Probabilités 8 à 26 jusqu'au 31/01.
- **À faire** : lots Facebook de Probabilités 8 à 26 (16 h) une fois leurs identifiants YouTube connus ; Shorts de Probabilités 8 à 26 (sauvegardés dans `sauvegarde-probabilites`, à préparer avant le 25/01), avec `video_longue` ; Excel Niveaux 4 à 7 (DEC-126, à 8 h ou 16 h) ; Actuariel 13 EN à remplacer avant le 5/01 par son nouveau rendu.

## 4 bis. Stock au 25/12 au soir (pour mémoire)

- **Actu-Basics, 10 h / 16 h** : programmé jusqu'au 11/01. Mathématiques 1 est livrée mais attend une playlist « Parcours mathématiques » / « Mathematics path », que le robot ne crée pas. Mathématiques 5 et 7 attendent les vidéos 2 à 4 et 6.
- **Actu-Basics, 15 h / 21 h** : programmé jusqu'au 6/01, puis réservé jusqu'au 25/01 (Actuariel 15 à 20, Probabilités 8 à 20).
- **Shorts** des 18 vidéos du compte principal (inventaire du 25/12 sur #88) : rien n'est encore programmé, jamais avant la vidéo longue.
- **Anglais** : A1 programmé jusqu'au 24/01. A2-041 à 045 sortent en premier dès le 25/01, puis A2-046 et la suite, une leçon par jour, jusqu'à fin septembre 2027.
- **Excel** : Niveau 3 le 4/01. Niveaux 4, 5 et 6 les 11, 18 et 25/01, lots à écrire vers le 8/01 (tâche planifiée). Le zip FR du Niveau 5 a été refait le 25/12.
- **HumanKind Rising** : programmé jusqu'au 29/12. Rien n'est livré après.

## 5. Points de vigilance

- Une tâche planifiée du fil Diffusion relance le robot chaque heure à h 20 (UTC 5 h à 21 h), car le cron de `publication.yml` saute des passages. Avant cela, le cron ne passait que toutes les 3 à 5 h (rien entre 11 h 13 et 17 h 11 le 20/12). Il faut relancer le robot à la main (ref `main`, `essai=false`) après chaque créneau Instagram et TikTok, sinon le Reel est « manqué » au-delà de 2 h.
- Quota YouTube (vérifié le 24/12 sur la page officielle) : l'envoi d'une vidéo a son propre compteur (100 par jour) ; les 10 000 unités servent au reste (sous-titres 400, miniature 50, playlist 50, mise à jour 50). Remise à zéro à 9 h (Bruxelles). Pas besoin de demander plus de quota à Google. Le 20/12, c'est le robot lui-même qui l'a épuisé : il a refait 32 fois les sous-titres des Shorts Excel (« compléments refaits », jusqu'à 20 essais par vidéo). Ces Shorts sont retirés, mais la règle de reprise peut recommencer sur d'autres vidéos. Il faut envoyer au plus 2 à 3 vidéos par jour, après 9 h.
- Chaque vidéo longue doit partir sur YouTube avec une miniature captivante, si cela ne coûte pas trop en crédits, en quota et en temps (JG, 21/12).
- Avant tout nouveau lot, lancer l'inventaire (`verifier=true`) et `/mnt/project-files/actu-basics/outils/jour.py <dates>`, qui liste tout ce qui est prévu à une date en tenant compte des annulations et des suppressions.
