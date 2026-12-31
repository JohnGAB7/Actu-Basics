# Publication automatique (DEC-094)

Le robot publie les vidéos longues et les Shorts de tous les parcours sur YouTube, la page Facebook,
Instagram et TikTok, aux heures du calendrier global (`contenus/calendrier-publication.md`, DEC-081).
Il ne publie **que ce que JG a approuvé lui-même**.

## 1. Comment ça marche

1. **Claude prépare un lot** (par exemple une semaine, ou une vidéo et ses Shorts) : un manifeste
   `publication/lots/<id>.yaml` (modèle : `outils/publication/modele-lot.yaml`) tiré de la fiche de mise
   en ligne et du calendrier, avec la source de chaque fichier (artefact du rendu, ou branche de travail
   pour les fichiers de la bibliothèque). Le flux « Préparer un lot de publication » rassemble les
   fichiers, les dépose dans une **version GitHub en brouillon** `lot-<id>` (invisible du public, elle
   n'expire pas) et calcule l'**empreinte** du lot (SHA-256 du manifeste, qui contient l'empreinte de
   chaque fichier).
2. **La validation est lancée** dans la foulée (flux « Validation d'un lot de publication »). Le premier travail
   contrôle les fichiers et affiche le tableau des publications (heure, réseau, compte, titre).
3. **JG approuve** : GitHub lui envoie un courriel « Review pending » ; il ouvre le passage, lit le
   tableau, puis « Review deployments » → coche `validation-jg` → **Approve and deploy**
   (possible depuis l'application mobile GitHub). Sans ce clic, rien ne part.
   **Depuis DEC-103 (JG, 18/12/2026)**, le relecteur obligatoire de `validation-jg` est retiré :
   un passage de validation réussi (contrôle du lot au vert) suffit, sans clic. Si JG recoche
   « Required reviewers », son clic redevient nécessaire (le robot exige alors l'approbation de son compte).
4. **Le robot** (flux « Robot de publication », toutes les 15 minutes) :
   - YouTube et Facebook : envoie la vidéo dès l'approbation, en privé avec la date de sortie
     (la plateforme publie elle-même à l'heure) ;
   - Instagram et TikTok (pas de programmation par l'API) : publie à l'heure ;
   - note tout dans `etat.json` (dans la version du lot) : programmée, publiée, lien, erreur.
     Une publication n'est jamais faite deux fois. Plus de 2 h de retard : « manquée », rien n'est publié.

Changer un titre, une heure ou un fichier après l'approbation change l'empreinte : le robot s'arrête
et il faut un nouveau lot et une nouvelle approbation.

## 2. Ce qui reste manuel

- Sous-titres sur Facebook, liste de lecture TikTok, écran de fin et fiches (cartes) YouTube,
  commentaire épinglé, « vidéo associée » des Shorts YouTube : l'API ne les gère pas.
- Tant que **Google** n'a pas audité l'application, toute vidéo envoyée par l'API reste
  **verrouillée en privé pour toujours** : le robot ne touche pas à YouTube tant que la variable
  `YOUTUBE_AUDITE` ne vaut pas `oui`, et la mention « à publier à la main » apparaît dans l'état.
- Même règle pour **TikTok** (`TIKTOK_AUDITE`).
- Facebook et Instagram ne demandent pas d'examen de Meta pour les comptes de JG (accès standard,
  JG administrateur), mais l'application doit être **en mode Live (publiée)** : en mode développement,
  tout ce qu'elle publie n'est visible que des personnes qui ont un rôle sur l'app (documentation Meta
  « App Modes »), même si la publication affiche « Public ». L'app « Actu-Basics Publication » est
  passée en Live le 30/12/2026 vers 0 h 06 (Bruxelles). Vérifier toujours en fenêtre privée.
- Annuler un lot pas encore commencé : flux « Préparer un lot de publication » avec « Supprimer ».

## 3. Mise en place par JG (une seule fois)

Aucun mot de passe n'est donné à Claude. Les jetons se collent dans GitHub, dans
**Settings → Environments → publication → Environment secrets** (secrets) ou
**Environment variables** (variables).

### 3.1 GitHub (5 min)
1. Dépôt Actu-Basics → **Settings → Environments → New environment** `validation-jg` :
   cocher **Required reviewers**, ajouter `JohnGAB7` ; **Deployment branches** : « Selected branches », `main`.
2. **New environment** `publication` : **Deployment branches** : « Selected branches », `main`
   (aucun relecteur : c'est le robot ; les clés ne servent qu'à la branche principale).

### 3.2 YouTube (30 min, puis l'audit)
1. https://console.cloud.google.com → nouveau projet « Actu-Basics Publication ».
2. **API et services → Bibliothèque** → « YouTube Data API v3 » → Activer.
3. **Google Auth Platform** (écran de consentement) : type Externe, nom « Actu-Basics Publication »,
   ton adresse en contact ; accès aux données : `.../auth/youtube.upload` et `.../auth/youtube.force-ssl` ;
   puis **Audience → Publier l'application** (« En production ») : sinon les jetons expirent au bout
   de 7 jours. L'avertissement « application non validée » est normal pour un usage personnel.
4. **Clients → Créer un client** : « Application Web », URI de redirection autorisée
   `https://developers.google.com/oauthplayground`. Noter l'ID client et le code secret →
   secrets `YOUTUBE_CLIENT_ID` et `YOUTUBE_CLIENT_SECRET`.
5. https://developers.google.com/oauthplayground → roue dentée → « Use your own OAuth credentials »
   (coller l'ID et le secret) → à gauche, saisir
   `https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.force-ssl`
   → **Authorize APIs** → choisir la chaîne française **@actu_basics_fr** → **Exchange authorization code for tokens**
   → copier le **Refresh token** → secret `YOUTUBE_FR_REFRESH_TOKEN`.
   Recommencer pour @actu_basics_en (`YOUTUBE_EN_REFRESH_TOKEN`) et la chaîne Excel @actu_basics_excel (`YOUTUBE_EXCEL_REFRESH_TOKEN`), et la chaîne d'anglais de JG @JGsLearningEnglish (`YOUTUBE_ANGLAIS_REFRESH_TOKEN`, compte `youtube_anglais`), et la chaîne HumanKind Rising (`YOUTUBE_HUMANKIND_REFRESH_TOKEN`, compte `youtube_humankind`, 20/12), en cliquant une seule fois sur « Exchange » (un code ne sert qu'une fois). Contrôle : « Robot de publication » → Run workflow → « Vérifier les accès » affiche la chaîne derrière chaque jeton (DEC-095).
6. Vérifier chaque chaîne par téléphone (https://www.youtube.com/verify) : vidéos de plus de 15 min et miniatures.
7. **Audit** : formulaire « YouTube API Services – Audit and Quota Extension »
   (https://support.google.com/youtube/contact/yt_api_form). Réponses types : outil interne qui
   programme les vidéos de nos propres chaînes ; aucun autre utilisateur ; données conservées : aucune.
   Quand Google confirme, créer la variable `YOUTUBE_AUDITE` = `oui`.

### 3.3 Facebook et Instagram (45 min)
1. Passer actu_basics_fr et actu_basics_en en **compte professionnel** (Créateur ou Entreprise).
2. Relier chaque compte Instagram à une **page Facebook** (une page ne peut relier qu'un seul compte
   Instagram) : actu_basics_fr → page « Actu-Basics » ; actu_basics_en → une page anglaise
   (à choisir : nouvelle page « Actu-Basics English », ou la page Excel).
3. https://developers.facebook.com → **Créer une app** → cas d'usage « Gérer tout sur votre Page »
   et « Gérer les messages et le contenu sur Instagram ». Renseigner l'URL de politique de confidentialité (`https://johngab7.github.io/Actu-Basics/confidentialite/`), puis **Publier** l'app (mode Live), sinon les publications restent invisibles du public.
4. **Outils → Explorateur de l'API Graph** : choisir l'app, « Obtenir un jeton d'utilisateur »,
   permissions `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `business_management`,
   `instagram_basic`, `instagram_content_publish` → générer.
5. **Outils → Débogueur de token d'accès** : coller le jeton → « Prolonger le token d'accès ».
6. Dans l'Explorateur, avec ce jeton prolongé : `me/accounts` → pour chaque page, copier `id`
   (variable `META_FACEBOOK_ACTU_BASICS_ID`, …) et `access_token` (secret `META_FACEBOOK_ACTU_BASICS_TOKEN`, …) :
   ce jeton de page n'expire pas. Puis `<id de la page>?fields=instagram_business_account` →
   variable `META_INSTAGRAM_FR_ID` ; secret `META_INSTAGRAM_FR_TOKEN` = le jeton de cette même page.
   Pareil pour l'anglais (`META_INSTAGRAM_EN_ID`, `META_INSTAGRAM_EN_TOKEN`) et la page Excel
   (`META_FACEBOOK_EXCEL_ID`, `META_FACEBOOK_EXCEL_TOKEN`).
7. Noms des comptes (18/12/2026, une page Facebook par compte Instagram) :

   | Page Facebook | Instagram | Variables (ID) et secrets (TOKEN) |
   |---|---|---|
   | Actu-Basics FR | actu.basics.fr | `META_FACEBOOK_ACTU_BASICS_*`, `META_INSTAGRAM_FR_*` |
   | Actu-Basics EN | actu.basics.en | `META_FACEBOOK_ACTU_BASICS_EN_*`, `META_INSTAGRAM_EN_*` |
   | Actu-Basics Excel | actu_basics | `META_FACEBOOK_EXCEL_*`, `META_INSTAGRAM_EXCEL_*` |
   | JG's Learning English | jgsenglish | `META_FACEBOOK_ANGLAIS_*`, `META_INSTAGRAM_ANGLAIS_*` |
   | HumanKind Rising | humankindrising | `META_FACEBOOK_HUMANKIND_*`, `META_INSTAGRAM_HUMANKIND_*` |

   Dans un lot : `compte: facebook_actu_basics_en`, `instagram_anglais`, etc.

### 3.4 TikTok (robot, DEC-107)
App développeur créée par JG (Login Kit + Content Posting API ; scopes `user.info.basic`, `video.publish`,
`video.upload` ; page de retour https://johngab7.github.io/Actu-Basics/tiktok/). Environnement `publication` :
secrets `TIKTOK_CLIENT_KEY`, `TIKTOK_CLIENT_SECRET`, variable `TIKTOK_CLIENT_KEY` (identifiant public, nécessaire
pour afficher le lien d'autorisation : un secret serait masqué dans le journal).

Relier un compte (une fois par compte : `tiktok_fr`, `tiktok_en`, `tiktok_excel`, `tiktok_anglais`,
`tiktok_humankind` ; les @ peuvent changer sans rien casser) : Actions › « TikTok : relier le compte <@> » (un flux par compte) ›
Run workflow, code vide → le résumé donne un lien ; JG l'ouvre, se connecte au compte,
accepte, copie le code de la page de retour, puis relance le flux avec ce code (il expire en quelques minutes).
Le jeton est rangé **chiffré** (clé tirée de `TIKTOK_CLIENT_SECRET`) dans la version brouillon
`robot-tiktok` ; le robot le renouvelle seul. Ne pas supprimer cette version.

Avant l'examen de l'app (`TIKTOK_AUDITE` ≠ `oui`) : la vidéo arrive en **brouillon** dans la boîte de
réception TikTok du compte ; JG colle la légende du lot et publie en public depuis l'appli (demande de JG,
18/12). Après l'examen : `TIKTOK_AUDITE` = `oui`, publication directe. Shorts seulement (JG, 19/12).

## 4. Vérifier sans risque
« Actions → Robot de publication → Run workflow » avec **Essai à blanc** coché : le résumé dit ce qui
serait fait, sans rien publier.

## 5. Limites connues
- Quotas YouTube par défaut : 100 envois par jour et 10 000 unités (sous-titres 400, miniature 50,
  playlist 50) : largement assez.
- Instagram : 100 publications par l'API par 24 h glissantes et par compte.
- GitHub peut retarder un passage programmé de quelques minutes : les heures Instagram et TikTok
  sont donc « à l'heure, à 15 min près ».
- Fichiers d'une version GitHub : 2 Gio au plus chacun.
- Code : `outils/publication/` (tests : `python -m pytest outils/publication/tests`),
  flux `.github/workflows/publication.yml` et `publication-validation.yml`.

## Retraits planifiés et relance (26/12/2026)

- **Retraits planifiés** : `publication/suppressions/planifiees.yaml` liste des fichiers de suppression avec une fenêtre (`a_partir_de`, `jusqu_a`, en UTC). Chaque passage du robot, avant les envois, applique ceux dont la fenêtre est ouverte, jusqu'à réussite, une seule fois par vidéo (état dans la version brouillon `etat-suppressions-planifiees`, à ne jamais publier ni supprimer). Un retrait prévu au retour du quota YouTube (9 h, Bruxelles) ne dépend donc plus d'une session Claude.
- **Relance** : `publication-relance.yml` passe à d'autres minutes (3, 18, 33, 48) et relance le robot si aucun passage n'a commencé depuis 25 minutes (le 26/12, les horaires de GitHub ont sauté le robot de 4 h 26 à 10 h 54).
- **Erreurs passagères** (quota YouTube du jour, limite d'envois, anti-spam Meta 368, 429) : elles ne comptent plus dans les trois essais ; le robot les retente toutes les heures, et n'envoie plus rien sur YouTube pendant un passage dès qu'il a vu le quota épuisé.

## Un Short ne sort jamais avant sa vidéo longue (26/12/2026)

Règle de JG (19/12 et 26/12/2026) : la vidéo longue sort sur YouTube avant ses Shorts, ou en même temps.
Le 25 et le 26/12, les Shorts des épisodes 6 et 7 de HumanKind Rising sont partis sur TikTok et Facebook alors que
leurs envois YouTube n'avaient jamais été préparés. Désormais :

- chaque Short (`tiktok`, `instagram`, `facebook_reel`) porte un champ `video_longue` : `"<lot>:<publication>"`
  (la publication YouTube de sa vidéo longue, dans un lot du robot) ou `"deja_publiee"` (vidéo déjà en ligne) ;
- à l'heure d'envoyer le Short, le robot vérifie que cette publication est `programmee` ou `publiee` et qu'elle sort
  au plus tard à l'heure où le Short devient public (pour TikTok, l'heure de publication par JG, pas celle du dépôt) ;
- sinon le Short est **retenu**, avec une ligne « ALERTE » dans le résumé du passage et **un commentaire sur
  l'issue #88** (une fois par raison, pas à chaque passage) ; il part tout seul dès que la vidéo longue est programmée,
  ou passe en « manquee » deux heures après son heure ;
- un lot dont un Short n'a pas ce champ est accepté, mais la préparation l'écrit en « ATTENTION » : le robot ne peut
  alors rien vérifier. Les générateurs de lots doivent remplir le champ.
- Préparer les envois YouTube **plusieurs jours à l'avance** : le robot envoie d'abord les lots les plus proches,
  et le quota du jour épuisé ne fait que reporter l'envoi au passage suivant.

## Veille des sorties (27/12/2026)

Demande de JG du 27/12/2026 : « ne plus permettre ce decalage à l'avenir ». Le contrôle ci-dessus retient un Short sans sa
vidéo longue ; la veille (`outils/publication/veille.py`) signale en plus une sortie **qui n'a jamais été préparée**, à
l'avance. À la fin de chaque passage complet du robot, pour les séries de `publication/veille.yaml` (HumanKind Rising
au départ), elle cherche dans les lots déjà lus, sur les trois jours passés et les trois jours à venir :

- un épisode présent sur un compte de la série et absent d'un autre ;
- un lot non validé, un envoi en erreur, une sortie manquée, une vidéo YouTube pas encore envoyée 24 h avant l'heure ;
- un jour sans aucun épisode (`un_par_jour`).

Chaque problème nouveau est écrit sur l'issue #88, puis rappelé une fois par jour tant qu'il dure (état dans la version
brouillon `etat-veille-sorties`, à ne jamais publier ni supprimer). Une absence voulue s'inscrit dans `exceptions`.
La veille ne publie et ne modifie aucun lot ; en panne, elle n'arrête pas le robot ; si un lot est illisible, elle passe
son tour. Pour qu'elle voie un épisode, l'identifiant de sa publication doit suivre le motif de la série
(`youtube-humankind-fb16`). Pour surveiller une autre chaîne, ajouter une série.


## Corriger un lien dans une description YouTube (27/12/2026)

Une entrée d'une liste de `publication/suppressions/` peut porter `remplacer: {de: "<ancien texte>", par: "<nouveau>"}` au lieu de `reprogrammer`. Le robot remplace ce texte dans la description, **pour une vidéo privée seulement** (une vidéo publique est signalée « NON MODIFIÉE »), sans toucher au titre, aux étiquettes, au statut ni à la date de sortie. Il relit ensuite la vidéo et signale « ERREUR : écart » si autre chose a changé. Coût : environ 52 unités de quota par vidéo. Premier usage : les leçons d'anglais à venir, de `johngab7.github.io/JG-s-Learning-English/` vers `jg-s-learning-english.pages.dev/` (copie Cloudflare du site, ouverte au Cameroun, décision du 24/12).

Vidéos publiques (27/12/2026) : par défaut, seules les vidéos privées sont corrigées. Une liste qui porte `publiques: true` corrige aussi les vidéos publiques, seulement avec l'accord explicite de JG (exemple : `publication/suppressions/2026-12-27-liens-pages-dev-publiques.yaml`). Le contrôle après modification reste le même.

**Brouillon TikTok non livré (28/12/2026, demande de JG)** : quand TikTok garde un brouillon « en traitement » plus de 5 minutes (ou le refuse), le robot ne réessaie plus. Il dépose la vidéo dans la version brouillon `tiktok-a-publier` (à ne jamais publier) et écrit sur l'issue des légendes (#232) le lien de téléchargement, le compte, l'heure et la légende ; l'envoi passe à l'état `a_la_main`. JG publie la vidéo lui-même ; si le brouillon arrive quand même, il le supprime. Avant, chaque essai bloquait le passage 15 minutes et chaque nouvel essai risquait un doublon.

**Heures 8 h et 16 h (28/12/2026, JG)** : une publication par chaîne et par jour sort à 8 h, deux à 8 h et 16 h, trois à 8 h, 12 h et 16 h (HumanKind Rising garde ses heures du matin ; TikTok suit DEC-128). Les envois déjà programmés se déplacent par les listes `publication/suppressions/2026-12-28-horaires-8-16-<jour>.yaml` (un fichier par jour, retrait planifié fermé à 6 h 30 le jour même). Les envois pas encore partis prennent leur nouvelle heure dans `publication/horaires.yaml` (« <lot>:<publication> » -> « AAAA-MM-JJ HH:MM », Bruxelles), lu par `lot.charger` sans changer le manifeste ni son empreinte.

## Liens Cloudflare dans les légendes (31/12/2026)

Demande de JG : des liens « qui s'ouvrent partout ». Au moment de l'envoi (TikTok, Instagram, Facebook, et la légende publiée sur l'issue #232), le robot remplace les adresses github.io par leurs adresses pages.dev (`LIENS_CLOUDFLARE` dans `robot.py`) : JG's Learning English → `jg-s-learning-english.pages.dev/`, Excel → `actu-basics.pages.dev/excel-site/`, Actu-Basics → `actu-basics.pages.dev/`. Le manifeste et son empreinte ne changent pas. YouTube n'est pas concerné (descriptions corrigées à part, quota).

Liens vers les fiches résumées (JG, 31/12/2026) : après ce remplacement, le lien de la leçon devient celui de sa fiche résumé dans la langue du compte (`FICHES_AB`, fiches Excel `fiche-0N` pour le Niveau 1 et `niveau-0N` ensuite, `fiches/lecons/a1-0NN.pdf` pour l anglais), et l étiquette devient « Fiche résumé : » ou « Summary sheet: ». Sans fiche connue, la page de la leçon reste.
