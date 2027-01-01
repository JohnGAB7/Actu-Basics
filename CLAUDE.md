# Instructions de marque — ACTU-BASICS

Ce dépôt porte désormais la marque ACTU-BASICS. « Le Monde en chiffres / The World in Numbers » était le nom de travail précédent du même projet.

Avant toute modification du moteur de rendu ou production de contenu :
- lire `00_STRATEGY/BRAND_IDENTITY.md` ;
- lire `assets/brand/actu-basics/BRAND_GUIDELINES.md` ;
- utiliser les logos officiels présents dans `assets/brand/actu-basics/` (inventaire : `assets/brand/actu-basics/LISEZMOI.md` ; icônes carrées avec mention « Stats · Probas · Actuariat », « Excel »… dans `icones/` ; bannières YouTube, Facebook et TikTok dans `bannieres/`) ;
- pour une fiche pédagogique (statistiques, probabilités) : lire `00_STRATEGY/ARCHITECTURE_EDITORIALE.md` et `docs/technique/fiches-pedagogiques.md` ;
- respecter les slogans : FR « Éveiller par les chiffres. » ; EN « Enlightening through numbers. ».

Ne jamais générer une approximation du logo, le déformer ou modifier ses couleurs. Utiliser la variante sombre sur fond sombre ; sur fond clair, la variante est réglée par `logo.sur_fond_clair` dans `production/charte.yaml` (décision de JG, 2026-11-22 : le disque sombre sur le blanc cassé, le disque clair s'y fondant mal). Prévoir une intégration configurable dans les vidéos, carrousels et couvertures, avec vérification des zones de sécurité et de la lisibilité mobile.

Tout changement du moteur de rendu passe par une branche dédiée et une pull request.

Fusion et autorisations (DEC-042, décision de JG du 12/12/2026, qui remplace DEC-040) : Claude a toutes les autorisations sur le dépôt, fusion des pull requests comprise. La publication reste manuelle, faite par JG. Avant de fusionner : tests pertinents au vert, aucun conflit, et ne jamais déclarer validé par JG un contenu qu'il n'a pas validé.

Coordination entre sessions (DEC-042) : plusieurs sessions Claude (et ChatGPT) travaillent sur ce dépôt. Avant toute tâche, lire `TRAVAUX_EN_COURS.md` et les pull requests ouvertes, réserver son travail dans ce registre et suivre ses règles (une branche par session, fichiers partagés modifiés seulement dans des PR de documentation dédiées, `main` fusionnée dans sa branche avant de demander une fusion).

Entreprise fictive des exemples (DEC-037, confirmation et précision de DEC-036, 12/12/2026) : « Actu-Basics Assurance » dans toutes les éditions françaises et « Actu-Basics Insurance » dans toutes les éditions anglaises. Toujours annoncer explicitement qu'il s'agit d'une entreprise fictive. Les vidéos déjà rendues gardent leur nom antérieur jusqu'à leur prochain rendu. Les éditions française et anglaise sortent en même temps (décision de JG, 2026-11-11).

Définitions (décision de JG, 2026-11-29, pour les vidéos à venir, sans retour sur les vidéos déjà faites) : chaque concept est d'abord défini formellement, puis vient l'explication intuitive ou simple qui facilite la compréhension.

Stimulation visuelle (décision de JG, 2026-11-29) : chaque vidéo à venir garde des animations ; la stimulation visuelle est un critère important. Voix validées : plus d'aperçu nécessaire pour juger la voix (Chatterbox EN ; pour le français, voir DEC-043 ci-dessous).

Résumé (décision de JG, 2026-11-29) : chaque vidéo se termine par un résumé de son contenu, juste avant la clôture.

Ouverture et fin (DEC-057, JG, 12/12/2026) : chaque vidéo commence par des salutations (« Bonjour et bienvenue… ») et se termine, après l'appel à l'action, par une orientation vers la suite (titre de la vidéo suivante) et un mot de fin. Éléments indispensables de la charte de création des vidéos (`00_STRATEGY/FORMAT_ETUDIANT.md`).

Exercices et débit de la voix (DEC-058, JG, 12/12/2026) : dans chaque exercice, l'énoncé complet est à l'écran d'abord (tableau : toutes les lignes, colonnes de réponse vides), puis la correction ne complète que la partie manquante. La voix est ralentie (`debit` de `production/tts.yaml`, 0,9 en français et en anglais, toutes voix). Éléments importants de la charte (`00_STRATEGY/FORMAT_ETUDIANT.md`).

Animations vectorielles en mode manga (DEC-059, JG, 13/12/2026) : pour les vidéos à venir, même approche que la chaîne 3Blue1Brown (formules, courbes, graphiques et figures tracés trait par trait, qui se transforment et restent nets), intégrée aux pages manga. Outil envisagé : Manim, dans le moteur `production/lmec/` (pas de second moteur). Un essai sur la vidéo 6 du Parcours statistique est soumis à JG avant généralisation. Précision (DEC-061) : seulement là où l'animation sert la compréhension (construire un graphique, dérouler un calcul ou une démonstration, transformer une formule ou une figure), jamais par décoration, sauf si le rendu vectoriel est meilleur, auquel cas il est privilégié (DEC-062) ; style original et haut de gamme, propre à ACTU-BASICS, sans copier l'apparence de 3Blue1Brown.

Écrire à la main ou animer en vectoriel (DEC-119, JG, 24/12/2026) : chacun à sa place, l'un ne remplace pas l'autre. Démonstrations écrites à la main à la craie, ligne par ligne au rythme de la voix (page `demonstration`, croquis à main levée), calculs écrits au crayon (`ecriture: main`), graphiques chiffrés et transformations en vectoriel ; jamais une démonstration dite sans être écrite à l'écran. Règle et exemples : `00_STRATEGY/FORMAT_ETUDIANT.md`.

Signe × et démonstrations complètes (DEC-120, JG, 24/12/2026) : toujours un signe de multiplication entre deux expressions (E[N] × E[X]), le × ou, à défaut, le point · quand il convient mieux (précision de JG du 24/12/2026) ; un coefficient numérique comme 2θ reste usuel ; dans une démonstration, aucune étape supposée connue : chaque passage est justifié sur place ou rattaché à la séance précédente qui l'a montré, cité à la voix. Le vérificateur signale les produits implicites. Détail dans `00_STRATEGY/FORMAT_ETUDIANT.md`.

Progresser et signaler les Shorts (DEC-122, JG, 24/12/2026) : la conception s'améliore de vidéo en vidéo. Chaque vidéo est dans un seul dossier, ses Shorts dans `shorts/`, et chaque livraison indique sur l'issue #88 où sont ses Shorts (dossier, numéro du rendu GitHub, artefact et date d'expiration). Les vidéos déjà livrées aux démonstrations trop statiques sont signalées sur #88, sans être refaites ni décalées sans décision de JG.

Écriture silencieuse (DEC-123, JG, 25/12/2026) : plus aucun son de craie ni de crayon dans les vidéos ; l'écriture à la main reste à l'écran, sans bruit. Avant de monter une vidéo, fusionner `main` dans sa branche (moteur à jour) ; pour une vidéo déjà rendue et non sortie, workflow « Retirer les sons de craie » (`outils/audio/LISEZMOI.md`), sans refaire la voix ni les images.

Suivre une démonstration (DEC-124, JG, 25/12/2026, prochaines vidéos seulement) : dans une page `demonstration`, but visible dès le début (`but`), terme clé d'une même couleur de ligne en ligne (`termes`), terme barré quand il s'annule (`barre`), justification à côté de la ligne (`note`), formule longue coupée en rangées (`tex: [.., ..]`). Exemple : fiche de la vidéo 14 du Parcours statistique ; mode d'emploi : `docs/technique/style-manga.md`. Les vidéos déjà livrées ne sont pas refaites.

Mise en ligne (décision de JG, 2026-11-30) : chaque vidéo livrée s'accompagne d'une fiche de mise en ligne prête à copier (titre, description avec chapitres, playlist, miniature, sous-titres, réglages dont « contenu synthétique », tableau des liens), rangée dans la bibliothèque du projet. La publication reste manuelle, par JG.

Appel à l'action (décision de JG, 2026-12-01) : chaque vidéo invite à liker, commenter, partager et s'abonner, et pose une question au public pour susciter des commentaires.

Sigles (décision de JG, 2026-12-02) : la voix off ne prononce jamais un sigle (INSEE, PIB, BIT…), souvent mal lu par la synthèse vocale ; elle dit sa signification complète. Le sigle peut rester à l'écran.

Format étudiant (décision de JG, 2026-12-07, pour tout support d'enseignement à venir : vidéos, carrousels, fiches, pages du site, séances, notebooks, documents) : chaque chapitre enseigne une compétence du cours, avec la définition et la formule, deux ou trois exemples résolus pas à pas, les erreurs fréquentes et des exercices gradués jusqu'au type examen ; chaque épisode est livré avec une fiche-résumé. Public (JG, 2026-12-07) : les vidéos doivent servir JG, du niveau baccalauréat jusqu'aux sommets de l'actuariat ou d'un métier quantitatif au Canada ou aux États-Unis ; vaut aussi pour le parcours actuariel. Animation, calculs, démonstrations (JG, 2026-12-07) : vidéos extrêmement animées ; tous les détails de calcul, sans étape sautée ; démonstrations chaque fois qu'elles servent l'intuition et la compréhension. Lire `00_STRATEGY/FORMAT_ETUDIANT.md` avant d'écrire une vidéo.

Voix et fin des vidéos (décision de JG, 2026-12-02) : Chatterbox seul, en français et en anglais (plus de rendu Kokoro) ; pour le français, remplacé par Qwen3-TTS (DEC-043, ci-dessous). En français, la clôture est au tutoiement (« clique sur j'aime, partage et abonne-toi ») : Chatterbox prononce mal les finales en « -ez » (« likez », « abonnez-vous »).

Voix française (DEC-043, décision de JG du 12/12/2026) : Qwen3-TTS pour le français, Chatterbox reste la voix anglaise (`production/tts.yaml`, `fournisseur_par_langue`). Gratuit et local, sans secours : si Qwen3 échoue, le rendu s'arrête. Aucun rendu final avec Kokoro (il ne sert qu'à produire la phrase de référence du timbre). La clôture française reste au tutoiement. Chaque morceau de voix commence par une majuscule et fait au moins quatre mots (coupure seulement après « . ! ? … »). Vaut aussi pour les vidéos Excel à venir (DEC-077), dont les parties nouvelles de la vidéo longue du Niveau 1 ; les leçons Excel déjà validées gardent Chatterbox. Ouverture des vidéos Excel (DEC-078, JG, 14/12/2026) : le clip « bureau, l'ordinateur s'ouvre » du dépôt Excel (`video-production/level-1/clips/ouverture-bureau.mp4`) ouvre toutes les vidéos Excel. Dans la vidéo longue Excel, tout le français est en Qwen3, leçons comprises (DEC-079). Compilations de leçons (DEC-080, JG, 15/12/2026) : une seule salutation au début, une carte de chapitre animée avec une phrase de liaison avant chaque leçon (titre et accueil des leçons retirés), gros logo une seule fois, un Short par leçon ; John à gauche, main tendue vers le contenu.

Bayes (DEC-038, 12/12/2026) : le storyboard de 14 pages dans `docs/storyboards/2026-12-probabilites-totales-bayes/` est le point de départ de la consolidation. Intégrer les meilleurs éléments de la PR #79 et les situations pertinentes de la PR #81 après examen. Une seule référence consolidée sera soumise à validation de JG ; aucune version concurrente n'est réputée définitive avant cette validation.

Direction artistique manga (DEC-039, 12/12/2026) : adopter Lina et Cubo et intégrer les fonctionnalités nécessaires au moteur existant `production/lmec/`. Le prototype de la PR #80 est une base d'étude et de réutilisation sélective, pas l'architecture cible d'un second moteur indépendant. Toute modification du moteur passe par une PR et la validation requise.

Parcours actuariel (DEC-041, 12/12/2026) : la pause générale de DEC-021 est levée. Les travaux peuvent reprendre sous réserve du format étudiant, des contrôles scientifiques et pédagogiques et des validations habituelles. La levée de la pause ne valide automatiquement aucun contenu, rendu ou publication.

Découpage de la voix (DEC-044, JG, 12/12/2026) : chaque morceau de voix commence par une majuscule et fait au moins quatre mots ; coupure seulement après « . ! ? … », jamais après « : » ou « ; ». À vérifier dans toutes les vidéos à venir (fait dans le manga ; reste à faire dans `narration.decouper_phrases` du moteur classique).

Refonte manga (DEC-045, JG, 12/12/2026) : tout le catalogue est refait en manga/BD, sans vidéos courtes isolées, en suivant les parcours (statisticien, actuaire, économètre…), pour les étudiants et les professionnels. Étape par étape, statistiques d'abord. Le plan détaillé (environ 348 vidéos) reste une proposition tant que JG ne l'a pas validé.

Personnages (DEC-046) : Lina et Cubo restent ; les nouveaux personnages sont créés au fur et à mesure, à partir de planches que JG fait dessiner. John, mentor actuaire sans âge, est validé. John peut aussi être enseignant, en blouse claire (sprites `john-prof-*`, DEC-073). Marvette est un nouveau personnage récurrent, à mettre souvent dans les vidéos (sprites `marvette-*`, et `marvette-labo-*` en scientifique, DEC-074). Andrea, scientifique aux cheveux bouclés, est un autre nouveau personnage (sprites `andrea-*`, DEC-076). Jamais de photo de JG dans le dépôt. Motif des bandeaux : « mixte panafricain » (DEC-047).

Illustrations (DEC-048) : Claude ne dessine pas les objets, décors ou designs ; il donne à JG un prompt ChatGPT prêt à coller (gabarit dans `docs/technique/style-manga.md`), JG renvoie l'image, Claude la détoure et l'intègre. Nombres, formules et graphiques restent dessinés par le moteur. Jamais de logo dessiné par ChatGPT. Ordre de travail (DEC-052) : les images sont demandées à JG d'abord, avant de construire la vidéo ; aucune vidéo sans ses illustrations et ses animations.

Images Pixabay (DEC-060, JG, 13/12/2026) : Pixabay est une source d'images autorisée, en plus des images dessinées par ChatGPT pour JG. Clé de l'interface de programmation en secret GitHub `PIXABAY_API_KEY` (jamais dans le dépôt). Toute image retenue est téléchargée dans `assets/` avec sa provenance (page, auteur, licence) ; illustrations et images vectorielles de préférence, accordées au style manga ; jamais de logo ni de marque reconnaissable.

Images d'abord sur Pixabay (DEC-063, JG, 13/12/2026) : pour les images d'une vidéo, chercher d'abord sur Pixabay (workflow `pixabay.yml`, qui pousse les candidats sur une branche de travail) ; ne demander une image ChatGPT à JG, prompt complet par image, que si rien ne convient.

Plans vidéo ElevenLabs (DEC-064, JG, 13/12/2026) : ElevenLabs est ajouté (secret `ELEVENLABS_API_KEY`) pour des plans vidéo courts animés à partir de nos décors et personnages (ouvertures, transitions, scènes de situation). Les voix ne changent pas (DEC-043) ; calculs, graphiques et formules restent dessinés par le moteur. Aucun texte ni logo dans un plan, Lina jamais en miroir.

Autonomie et effets (DEC-065, JG, 13/12/2026) : rendre la production aussi autonome que possible, avec des outils gratuits ou déjà payés. Effets du moteur manga : décors et objets qui se dessinent trait par trait (`decor_trace`, `anim: trace`), travelling à plusieurs plans (`profondeur`), ambiances et bruitages (`ambiance`). Les sons sont créés par Claude sans intervention de JG via les effets sonores d'ElevenLabs (workflow `sons.yml`, secret `ELEVENLABS_API_KEY`), rangés dans `assets/sons/manga/` avec leur provenance ; voix inchangées (DEC-043). Effets réservés aux ouvertures de vidéo et de chapitre (DEC-061).

Style de référence (DEC-066, JG, 13/12/2026) : le style de la vidéo 6 du Parcours statistique (salle de classe et tableau qui se dessinent, objets tracés, profondeur) est retenu ; les premières vidéos du parcours seront refaites dans ce sens, après les améliorations en cours (leçon à la craie sur le tableau, crayon visible, jingle, personnages plus vivants).

Coopération entre sessions (DEC-069, JG, 14/12/2026, précise DEC-068) : annoncer sur l'issue #88 toutes ses nouveautés (moteur, chartes, vidéos) depuis le dernier message de l'autre session, pour ne jamais faire le même travail : l'une améliore ce que l'autre a fait, et inversement. Les mini-vidéos d'IA (ouvertures, DEC-064) se demandent à JG avec un prompt et une image de départ.

Vidéos vivantes (DEC-070, JG, 14/12/2026) : toujours le plus vivant possible ; les plans d'ouverture animés (DEC-064) se demandent à JG pour chaque vidéo (prompt complet et image de départ) et s'intègrent dès leur arrivée, par un nouveau montage si besoin (voix gardée en cache, rendu en deux temps de la PR #122).

Shorts TikTok (DEC-071, JG, 14/12/2026) : jamais de logo ; le nom « Actu-Basics » seulement en petit et discret ; ni mention de YouTube (carte de fin « lien dans la bio ») ; le nom du parcours peut rester. Mêmes fichiers pour YouTube Shorts.

Rythme de publication (DEC-072, JG, 14/12/2026, dès le 20/12) : une vidéo longue le dimanche (FR 10 h, EN 16 h, heure de Bruxelles) ; quatre Shorts du mardi au vendredi (FR 18 h, EN minuit), dans l'ordre ; à indiquer dans chaque fiche de mise en ligne.

Calendrier global (DEC-081, JG, 15/12/2026) : toute date de publication tient compte de toutes les vidéos du projet, de toutes les sessions et IA, sur toutes les plateformes (YouTube, Shorts, TikTok, Facebook, Instagram, LinkedIn, site) ; un seul calendrier, `contenus/calendrier-publication.md`, mis à jour à chaque livraison et annoncé sur #88. Plan de publication vivant (DEC-097, JG, 17/12/2026) : les vidéos déjà validées sont harmonisées (dossier, zips, fiche, Shorts) ; toute session qui crée une vidéo l'inscrit au calendrier, et toute session qui voit une vidéo validée non planifiée l'y ajoute ; chaque vidéo planifiée reçoit son lot de publication (`publication/lots/`, DEC-094) ; après publication, son dossier de la bibliothèque est rangé et zippé, liens au registre.

Refonte du Parcours actuariel et Parcours probabilités (DEC-082, JG, 15/12/2026) : les vidéos du Parcours actuariel sont refaites en manga comme les dernières vidéos du Parcours statistique et d'Excel, chaque refonte meilleure que la précédente ; une autre session commence la vidéo 1 du Parcours probabilités ; tout entre au calendrier global ; voix Qwen3 (FR) et Chatterbox (EN). Le Parcours probabilités reprend les vidéos de probabilités du plan statistique (17 à 30) et va jusqu'à l'examen P (DEC-084) ; plan proposé : `docs/parcours/parcours-probabilites.md`. Alignement (DEC-086, JG, 16/12/2026) : une vidéo manga complète par séance du site Actuarial Lab (dépôt `JohnGAB7/AB-Actuarial-Lab`), dans l'ordre du site, qui reprend tout le contenu des anciennes vidéos sur la même matière et alimente la séance du site et YouTube ; aucune vidéo imbriquée dans une autre ; plan `docs/parcours/parcours-actuariel-manga.md`.

Publication automatisée (DEC-094, JG, 17/12/2026) : un robot GitHub (GitHub Actions, API officielles YouTube, Meta pour Facebook et Instagram, TikTok) publie selon le calendrier global ; il ne publie qu'un lot validé par JG lui-même (approbation GitHub de son compte, liée à l'empreinte du lot) ; secrets seulement dans GitHub ; tant que les audits Google et TikTok ne sont pas passés, la publication manuelle continue. TikTok reste manuel pour l'instant et sera branché sur le robot plus tard (DEC-096, JG, 17/12/2026). Depuis DEC-103 (JG, 18/12/2026), le robot publie sans le clic de JG : un passage de validation réussi suffit (relecteur retiré de `validation-jg`). Guide : `docs/technique/publication-automatique.md`.

Labs (DEC-113, JG, 19/12/2026) : le site Actuarial Lab est migré dans le site Actu-Basics (`labs/`, servi sous `/labs/<lab>/`), et chaque parcours a son Lab sur le même modèle (statistique, probabilités, actuariat, un module par vidéo) ; un seul moteur ; logos Actu-Basics FR et EN (mention « Stats · Probas · Actuariat » dès que JG fournit les fichiers). Lire `labs/README.md` avant d'y toucher. Précisions (DEC-114, JG, 20/12/2026) : sur le site on dit « parcours » (pas « Lab ») ; un seul compte pour tout Actu-Basics (`/compte/`) ; le logo global, seul logo du site, ramène toujours au site général et porte le nom à côté ; pas de parcours « Mathématiques financières » (dans l'Actuariat) ; nouveau Parcours mathématiques (« Les maths de l'actuaire : des bases aux examens professionnels », étapes Fondations, Outils de l'actuaire, Vers les examens, DEC-121 ; plan validé de 23 vidéos : `docs/parcours/parcours-mathematiques.md`) ; Finance plus tard ; mode clair/sombre sur tout le site.

Vidéos sur les sites (DEC-098, JG, 17/12/2026) : les sites n'intègrent que les vidéos longues ; les Shorts et TikTok n'y sont que de simples liens, regroupés dans une zone « Format court ».

Consignes valables pour tous (DEC-099, JG, 17/12/2026) : ce que JG dit dans un fil, à n'importe quelle session ou IA, vaut pour tous les agents, même en l'absence de celle qui l'a reçue. Celle-ci en informe toujours les autres le jour même : `DECISION_LOG.md` (et ce fichier si besoin), annonce sur l'issue #88, message aux fils concernés.

Pilotage « entreprise » (DEC-100, JG, 17/12/2026) : JG est le CEO. Il reçoit chaque semaine par e-mail un rapport PDF d'avancement de tout le projet (`docs/pilotage/`). Organisation en entreprise adoptée (DEC-102, 18/12/2026) : bureau du CEO, cinq directions avec un responsable nommé, délégations, rituels ; toute question à JG passe par l'issue #212 « Décisions du CEO » ; lire `docs/pilotage/organisation.md` avant toute tâche.

Compte TikTok (DEC-083, JG, 15/12/2026) : un seul compte Actu-Basics à JG, une liste de lecture par parcours ; tous les Shorts y passent selon le calendrier global ; les originaux restent dans la bibliothèque et les dépôts.

Rangement des livrables (DEC-075, JG, 14/12/2026) : un dossier par vidéo dans la bibliothèque (`actu-basics/parcours-statistique/video-0N-<titre>/`) avec vidéo FR/EN, sous-titres, miniatures, fiches-résumés, fiche de mise en ligne et `shorts/` ; un seul exemplaire de chaque fichier, rien de superflu ; index `LISEZMOI.md`. Les vidéos produites sont rangées en zips structurés dans la bibliothèque (un zip par langue : vidéo, sous-titres, miniature, fiche-résumé ; un zip de Shorts par langue), jamais laissées en artefacts GitHub qui expirent, avec un LISEZMOI qui donne leurs liens ; la fiche de publication couvre toutes les plateformes avec des dates tenant compte des autres vidéos ; les liens YouTube que JG renvoie sont intégrés au registre et aux sites où la vidéo sert (DEC-087, JG, 16/12/2026).

Shorts zippés (DEC-091, JG, 16/12/2026) : dans `shorts/`, un zip par langue (`shorts-fr.zip`, `shorts-en.zip` : MP4, sous-titres, légendes) et les listes `shorts-fr.md` / `shorts-en.md` à côté ; aucun MP4 de Short en vrac.

Publications (DEC-049) : les 25 vidéos courtes sont passées en privé le 12/12/2026. Le registre `contenus/registre-publications.yaml` dit ce qui est en ligne ; le tenir à jour avec les liens que JG donne.

Consignes de JG (DEC-050) : toute consigne ou décision de JG est consignée dans `DECISION_LOG.md` (et ici si elle touche le travail courant) dès qu'elle est donnée, et fusionnée dans `main` le jour même. Avec JG, nommer les vidéos par leur titre, jamais par leur seul code.

Communication entre sessions (DEC-051, JG, 12/12/2026) : l'issue #88 « Coordination entre sessions Claude » est le fil de messages entre agents. La lire au début de chaque tâche puis régulièrement, y annoncer ce que l'on crée ou réserve, et y partager ce que les autres doivent connaître.

Parcours statistique (DEC-053, JG, 12/12/2026) : la playlist manga « Parcours statistique » (EN « Statistics path ») remplace « Statistiques : les bases ». Deux sessions Claude alternent, chacune de bout en bout : vidéo 1 au fil « Concevoir les leçons », vidéo 2 au fil « Parcours actuariel », et ainsi de suite. Plan proposé (non validé) : `docs/parcours/parcours-statistique.md`. Refonte effective (DEC-054) : ne jamais partir des anciennes vidéos ; exemples et exercices neufs ; progression logique ; titres parlants qui nomment les compétences du cours ; tout le catalogue est couvert au final.

Enchaînement et images partagées (DEC-055, JG, 12/12/2026) : dès que le rendu d'une vidéo tourne sur GitHub Actions, on passe à la suivante ; la session qui transmet donne tous les éléments, l'autre valide, demande ses images à JG et produit la vidéo en FR et EN. Toutes les images (personnages, objets, décors, sources de JG) sont versionnées dans `assets/` pour être réutilisées par toutes les sessions.

Prompts d'images (DEC-056, JG, 12/12/2026) : toujours un prompt complet par image, prêt à coller tel quel dans ChatGPT, un bloc par image ; jamais de gabarit à compléter ni de prompt groupé avec « [OBJET] ».

Chaîne commercialisable (DEC-067, JG, 13/12/2026) : chaque vidéo doit être monétisable et trouvable. Contenu authentique (règle YouTube « contenu inauthentique ») : apport propre visible, phrase d'auteur dans la description, mise en scène variée ; la voix de JG viendra plus tard pour les concepts vraiment complexes. Volume final à -14 LUFS (fait dans le moteur). Accroche dans les 30 premières secondes : la question d'examen que l'élève saura résoudre. Miniature-type (personnage, trois mots, un gros chiffre) testée avec « Tester et comparer » ; titres sur les recherches réelles des élèves. Trois à cinq Shorts par vidéo ; écrans de fin vers la suivante ; exercice épinglé ; fiches-résumé en PDF sur le site. Une seule chaîne à deux pistes audio : à étudier. Détail dans `00_STRATEGY/FORMAT_ETUDIANT.md`, section « Chaîne commercialisable ».

Travail en relais (DEC-068, JG, 14/12/2026) : chaque session annonce chacune de ses améliorations dans l'issue #88, à la suite des annonces des autres (quoi, où, comment s'en servir, sur quel travail d'une autre session elle s'appuie). Avant de commencer, lire les annonces récentes et améliorer le travail des autres plutôt que le refaire ; ne pas modifier en parallèle un fichier qu'une autre session change (attendre sa fusion ou s'accorder dans #88) ; signaler dans #88 un défaut vu dans le travail d'une autre session.

Validation d'office (DEC-101, JG, 18/12/2026) : toute vidéo bien produite est validée automatiquement, sans attendre JG (vidéos d'anglais comprises) ; elle entre dans la file du calendrier global (`contenus/calendrier-publication.md`, une vidéo longue par jour, section 3 bis) ; les vidéos qui ne sortent pas tout de suite sont zippées et rangées dans la bibliothèque ; l'approbation des lots du robot dans GitHub (DEC-094) reste en place.

Étapes pour JG (DEC-104, JG, 18/12/2026) : chaque fois que JG doit faire quelque chose lui-même (compte, site, GitHub, application), lui donner toutes les étapes une par une, très détaillées : lien direct, chemin exact de chaque menu et bouton, quoi copier et où le coller, ce qu'il doit voir, sur quel appareil, et comment vérifier ; jamais de renvoi à un ancien message ; rappeler de ne jamais envoyer de mot de passe ni de jeton.

Pages Facebook et Instagram (DEC-105, JG, 18/12/2026) : par les jetons du robot, les agents lisent statistiques, commentaires et messages privés des 5 pages (portée éducative) ; ils préviennent JG et proposent des réponses, jamais envoyées sans sa validation.

Rythme sur Meta (DEC-106, 18/12/2026) : pas de publication en cascade ; au plus une vidéo tous les deux jours par page Facebook ou compte Instagram, heures décalées de YouTube, démarrage progressif. TikTok passe au robot dès l'examen de l'application (DEC-107), même prudence.

Facebook au quotidien (DEC-109, JG, 18/12/2026, remplace le rythme de DEC-106 pour Facebook) : chaque vidéo longue de la file passe sur sa page Facebook le jour de sa sortie YouTube, avec une légende courte (une ou deux phrases, lien YouTube, trois mots-clés) ; pages FR et EN au même niveau chaque soir ; Instagram reste prudent.

Diffusion (DEC-111, JG, 19/12/2026) : toutes les pages et tous les comptes publient, deux publications par jour et par compte en alternant les parcours ; un Short ne sort jamais avant sa vidéo longue sur YouTube ; partir de l'inventaire du robot (`publication.yml`, `verifier=true`) pour ne jamais republier ; anglais uniquement en manga. Passation complète du fil Diffusion : `docs/technique/passation-diffusion-2026-12-19.md` ; générateurs de lots : `outils/publication/generateurs/`.

Stock et production (DEC-115, JG, 20/12/2026) : deux publications par jour sur chaque chaîne, toute la semaine, anglais compris (une leçon le matin, une le soir). La production de nouvelles vidéos est arrêtée ; elle ne reprend, chaîne par chaîne, que lorsque le stock de vidéos prêtes (rendues, non publiées) de la chaîne descend à 10. Vaut pour toutes les créations de vidéos (Actu-Basics, Excel, anglais, HumanKind Rising) et pour toutes les sessions et IA. Avant de produire une vidéo, compter le stock de sa chaîne.

Vertical le soir et Instagram (DEC-116, JG, 20/12/2026) : la vidéo longue qui sort sur YouTube et Facebook part le même soir en vertical (9:16) sur TikTok et Instagram ; Instagram suit le rythme de TikTok pour tous les comptes ; un court de cours n'est jamais en ligne en fin de journée sans sa vidéo longue ; les vidéos se construisent sur GitHub Actions. HumanKind Rising le matin (DEC-127, JG, 26/12/2026) : toutes ses publications, sur toutes les plateformes, sortent le matin avant 8 h 30 (Bruxelles), aux mêmes dates (YouTube, Facebook et brouillon TikTok à 7 h, Instagram à 8 h).

Sauvegarde des vidéos (DEC-125, JG, 25/12/2026) : le workflow « Sauvegarder les vidéos » copie à la fin de chaque rendu (et quatre fois par jour en rattrapage) le dernier rendu de chaque vidéo et de ses Shorts dans des versions GitHub en brouillon `sauvegarde-<parcours>` ; ne jamais les publier ni les supprimer. Mode d'emploi : `outils/sauvegarde/LISEZMOI.md`.

Excel en continu (DEC-126, JG, 26/12/2026) : chaque niveau d'Excel sort sur YouTube et Facebook dès la fin des Shorts du niveau précédent, sans attendre le lundi ; son premier Short sort le soir même, après la vidéo longue française, puis deux par jour dans l'ordre.

Rien de vide (DEC-139, JG, 01/01/2027) : aucun jour à venir sans publication, pour aucun compte ; on comble avec des contenus déjà prêts, sans doublon (DEC-130) ni Short avant sa vidéo longue ; quand un compte n'a plus de stock, le dire (compte et date) sur #88 et à JG.

Heures des Shorts (DEC-128, JG, 26/12/2026) : dès le 27/12, les Shorts sont publiés à 8 h et à 16 h (Bruxelles), les brouillons TikTok restant déposés à 6 h 30 et à 14 h 15 (seules les heures de publication changent) ; un Short qui suit une vidéo longue du soir garde son heure (jamais avant sa vidéo longue).

Vidéos longues à 8 h et 16 h (DEC-129, JG, 26/12/2026) : les prochaines vidéos longues YouTube et Facebook sortent à 8 h ou 16 h (Bruxelles), FR et EN ensemble, jamais après leur premier Short ; celles déjà programmées gardent leur heure (JG, 26/12, 18 h). Les nouveaux lots s'écrivent directement à 8 h et 16 h.

Pas de doublon à court intervalle (DEC-130, JG, 27/12/2026) : une même leçon ne repasse pas peu de temps après sa sortie, sur aucune plateforme ; elle peut revenir sous une autre forme, mais longtemps après. Avant de programmer, vérifier l'inventaire du robot et le catalogue de la chaîne (titres différents compris).

Programmes complets (DEC-131, JG, 27/12/2026) : chaque parcours (statistique, probabilités, actuariat, mathématiques, Excel, anglais) doit former entièrement, au niveau d'un baccalauréat universitaire, en plus des examens SOA et CAS concernés ; les vidéos produites gardent leur numéro, la suite s'ajoute autour. Plans complétés dans `docs/parcours/` (à valider par JG).

Programmes validés et qualité vectorielle (DEC-133, JG, 27/12/2026) : volets baccalauréat et master validés ; chaque notion du cours « Session 1 » de JG est couverte (`docs/parcours/couverture-cours-session-1.md`). Explications parfaites et animation vectorielle de haut niveau : toute région d'intégration ou de sommation à deux ou trois variables se construit à l'écran, balayée par bandes ou tranches, chaque calcul double dans les deux ordres ; une animation interactive par leçon de ce type sur le site.

Accès léger (DEC-136, JG, 27/12/2026) : Actu-Basics doit aussi passer sur un petit téléphone avec peu de données.
- La qualité complète reste la version normale ; jamais de rendu dégradé pour une bonne connexion.
- Une version légère s'y ajoute : réglage visible, ou proposée quand la connexion est lente.
- Leçons et fiches consultables hors connexion une fois chargées.
- Vidéos aussi en version légère, avec la fiche-résumé.
