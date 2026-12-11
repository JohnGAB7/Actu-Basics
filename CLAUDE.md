# Instructions de marque — ACTU-BASICS

Ce dépôt porte désormais la marque ACTU-BASICS. « Le Monde en chiffres / The World in Numbers » était le nom de travail précédent du même projet.

Avant toute modification du moteur de rendu ou production de contenu :
- lire `00_STRATEGY/BRAND_IDENTITY.md` ;
- lire `assets/brand/actu-basics/BRAND_GUIDELINES.md` ;
- utiliser les logos officiels présents dans `assets/brand/actu-basics/` ;
- pour une fiche pédagogique (statistiques, probabilités) : lire `00_STRATEGY/ARCHITECTURE_EDITORIALE.md` et `docs/technique/fiches-pedagogiques.md` ;
- respecter les slogans : FR « Éveiller par les chiffres. » ; EN « Enlightening through numbers. ».

Ne jamais générer une approximation du logo, le déformer ou modifier ses couleurs. Utiliser la variante sombre sur fond sombre ; sur fond clair, la variante est réglée par `logo.sur_fond_clair` dans `production/charte.yaml` (décision de JG, 2026-11-22 : le disque sombre sur le blanc cassé, le disque clair s'y fondant mal). Prévoir une intégration configurable dans les vidéos, carrousels et couvertures, avec vérification des zones de sécurité et de la lisibilité mobile.

Ne pas fusionner automatiquement ces changements. Toute modification du moteur de rendu doit passer par une branche et une pull request.

Fusion (décision de JG, 2026-11-23) : Claude peut fusionner lui-même, tests au vert, ce qui n'est pas critique : petites corrections techniques (délais et réglages des workflows, tests, documentation, coquilles, outils internes). Reste soumis à l'accord explicite de JG : le contenu des vidéos et des fiches, leur validation, tout changement visible dans le rendu, la publication, les secrets et les suppressions. En cas de doute, c'est critique : demander à JG.

Parcours Actuariat (pilier A) : l'entreprise fictive des exemples s'appelle « Actu-Basics Insurance » (décision de JG, 2026-11-28, qui remplace « JG's Holding »), toujours annoncée comme fictive. En français, elle s'appelle « Actu-Basics Assurance » (précision de JG, 2026-12-11) ; « Actu-Basics Insurance » reste le nom de l'édition anglaise. Les vidéos déjà rendues gardent l'ancien nom jusqu'à leur prochain rendu. Les vidéos sortent en français et en anglais en même temps (décision de JG, 2026-11-11, qui remplace « anglais d'abord »).

Définitions (décision de JG, 2026-11-29, pour les vidéos à venir, sans retour sur les vidéos déjà faites) : chaque concept est d'abord défini formellement, puis vient l'explication intuitive ou simple qui facilite la compréhension.

Stimulation visuelle (décision de JG, 2026-11-29) : chaque vidéo à venir garde des animations ; la stimulation visuelle est un critère important. Voix validées (Chatterbox FR et EN) : plus d'aperçu nécessaire pour juger la voix.

Résumé (décision de JG, 2026-11-29) : chaque vidéo se termine par un résumé de son contenu, juste avant la clôture.

Mise en ligne (décision de JG, 2026-11-30) : chaque vidéo livrée s'accompagne d'une fiche de mise en ligne prête à copier (titre, description avec chapitres, playlist, miniature, sous-titres, réglages dont « contenu synthétique », tableau des liens), rangée dans la bibliothèque du projet. La publication reste manuelle, par JG.

Appel à l'action (décision de JG, 2026-12-01) : chaque vidéo invite à liker, commenter, partager et s'abonner, et pose une question au public pour susciter des commentaires.

Sigles (décision de JG, 2026-12-02) : la voix off ne prononce jamais un sigle (INSEE, PIB, BIT…), souvent mal lu par la synthèse vocale ; elle dit sa signification complète. Le sigle peut rester à l'écran.

Format étudiant (décision de JG, 2026-12-07, pour tout support d'enseignement à venir : vidéos, carrousels, fiches, pages du site, séances, notebooks, documents) : chaque chapitre enseigne une compétence du cours, avec la définition et la formule, deux ou trois exemples résolus pas à pas, les erreurs fréquentes et des exercices gradués jusqu'au type examen ; chaque épisode est livré avec une fiche-résumé. Public (JG, 2026-12-07) : les vidéos doivent servir JG, du niveau baccalauréat jusqu'aux sommets de l'actuariat ou d'un métier quantitatif au Canada ou aux États-Unis ; vaut aussi pour le parcours actuariel. Animation, calculs, démonstrations (JG, 2026-12-07) : vidéos extrêmement animées ; tous les détails de calcul, sans étape sautée ; démonstrations chaque fois qu'elles servent l'intuition et la compréhension. Lire `00_STRATEGY/FORMAT_ETUDIANT.md` avant d'écrire une vidéo.

Voix et fin des vidéos (décision de JG, 2026-12-02) : Chatterbox seul, en français et en anglais (plus de rendu Kokoro). En français, la clôture est au tutoiement (« clique sur j'aime, partage et abonne-toi ») : Chatterbox prononce mal les finales en « -ez » (« likez », « abonnez-vous »).
