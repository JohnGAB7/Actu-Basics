# Format étudiant des supports d'enseignement ACTU-BASICS

> Décision de JG, 07/12/2026 : « Format étudiant pour tout ». Elle vaut pour toutes les vidéos à venir, des deux fils (statistiques et probabilités, parcours actuariel). Les vidéos déjà livrées ne sont pas reprises, sauf demande de JG.

## Champ d'application (précision de JG, 07/12/2026)

« Tous les artefacts concernés par l'enseignement doivent avoir ces visions gravées et appliquées. » Ces règles valent donc pour **tout support d'enseignement**, quel que soit son format : vidéos longues et courtes, carrousels, fiches-résumés et fiches téléchargeables, pages de cours du site, séances, notebooks et exercices de code, documents et présentations. Partout : une compétence évaluable, le niveau de départ du baccalauréat, des animations ou des schémas qui font comprendre, tous les détails de calcul, les démonstrations utiles, des exercices gradués corrigés jusqu'au type examen. Pour un support fixe (fiche, page), « animé » se traduit par des schémas pas à pas, et par une animation interactive quand le support le permet.

## Pour qui (précision de JG, 07/12/2026)

Les vidéos doivent d'abord servir à JG. Point de départ : le niveau **baccalauréat**. Objectif : atteindre **les sommets de l'actuariat ou d'un métier quantitatif, au Canada ou aux États-Unis**. Cela vaut pour les deux fils, et en particulier pour le parcours actuariel :
- la progression part de ce qu'un bachelier sait, et n'utilise rien qui n'a pas été enseigné avant ;
- elle vise ce qu'on exige en Amérique du Nord : les examens professionnels d'actuariat (Society of Actuaries, Casualty Actuarial Society, reconnus par l'Institut canadien des actuaires) et les compétences des métiers quantitatifs ;
- les exercices de type examen suivent le style de ces examens (questions à choix multiples, énoncés en anglais dans la version anglaise) ;
- la voix dit le nom complet de chaque organisme, jamais son sigle.

## Pourquoi

Les épisodes précédents racontaient surtout des histoires (le sondage de 1936, le bus, Galton). Ils éveillaient la curiosité, mais un étudiant n'en ressortait pas capable de résoudre un exercice de cours ou d'examen. Le format étudiant part de ce que l'étudiant doit **savoir faire** à la fin.

## La règle en une phrase

Chaque chapitre enseigne **une compétence** du cours, qu'on peut évaluer par un exercice d'examen ; l'histoire ou l'exemple réel ne sert qu'à motiver la compétence, jamais à la remplacer.

## Animation, calculs et démonstrations (précision de JG, 07/12/2026)

- Les vidéos sont **extrêmement animées**, pour faire comprendre en profondeur : chaque idée, chaque étape de calcul et chaque démonstration a son animation (objets qui bougent, arbres qui se construisent, aires qui se remplissent, formules qui se transforment terme à terme). Un écran de texte fixe est l'exception.
- **Les détails de calcul sont toujours donnés** : aucune étape sautée, chaque ligne de calcul à l'écran et dite, du premier terme au résultat.
- **Les démonstrations** sont faites chaque fois qu'elles servent l'intuition ou la compréhension : d'où vient la formule, pourquoi elle marche, sur un cas simple d'abord, puis en général.
- Quand le moteur n'a pas l'animation nécessaire, on l'ajoute au moteur (par une PR soumise à JG) plutôt que de remplacer l'animation par du texte.

## Écrire à la main ou animer en vectoriel (DEC-119, JG, 24/12/2026)

Consigne de JG : « la vectorisation est appliquée pour embellir, les démonstrations écrites à la main y sont faites quand c'est nécessaire afin de parfaire la compréhension […] des écritures ou dessins à la main peuvent souvent être plus parlants, mais l'un ne remplace pas l'autre. Chacun à sa place selon la situation. »

**Principe.** Aucune vidéo statique. L'écran suit la voix : ce que la voix démontre ou calcule s'écrit à l'écran au même moment, ligne par ligne. On choisit l'outil selon ce qu'il faut faire comprendre :

| Situation | Outil | Dans le moteur | Exemples tirés des parcours |
|---|---|---|---|
| Démonstration : d'où vient une formule, pourquoi elle marche | **Écrit à la main, à la craie**, ligne après ligne, synchronisé avec la voix ; résultat encadré | page `demonstration` | quantile de la loi exponentielle q = −θ ln(1 − p) (Actuariat 10) ; écart-type de la moyenne σ/√n à partir de Var(Sₙ) = nσ² (Actuariat 11) ; formule de Bayes à partir de la définition de la probabilité conditionnelle (Actuariat 8, Probabilités) ; espérance de la binomiale (Actuariat 9) |
| Calcul pas à pas d'un exemple ou correction d'un exercice | **Écrit à la main, au crayon**, chaque ligne au moment où elle est dite | `ecriture: main` sur une page `calcul` ou `exercice` | variance corrélée 5 095 000 puis 2 257,21 € (Actuariat 11) ; écart-type et score z (Statistique 9) |
| Définition, propriété, théorème | **Tableau à la craie** : hypothèses, puis formule | `definition` avec `style: tableau` | loi des grands nombres, théorème central limite (Actuariat 11) |
| Intuition rapide : une flèche, un pointillé, une allure de courbe, un point à entourer | **Croquis à main levée** sur l'ardoise, à côté de la démonstration | `croquis` d'une page `demonstration` | lire le quantile sur la fonction de répartition (Actuariat 10) |
| Graphique chiffré exact, courbe qui se construit, aire qui se remplit, figure ou formule qui se transforme, simulation | **Animation vectorielle** (Manim), nette et précise | page `vecto` | coût moyen qui se stabilise dans l'entonnoir σ/√n (`grands_nombres`, Actuariat 11) ; queue exponentielle contre Pareto (`densite_survie`, Actuariat 10) ; binomiale et Poisson (`binomiale_poisson`, Actuariat 9) ; arbre de Bayes (`arbre_bayes`, Actuariat 8) |
| Décor, objet, ambiance | Tracé trait par trait, crayon visible | `decor_trace`, `anim: trace` | ouvertures de vidéo et de chapitre seulement (DEC-061) |

**Combiner les deux.** Les deux se complètent dans un même chapitre : l'animation vectorielle montre le phénomène (la moyenne qui se stabilise), la démonstration à la main explique pourquoi (σ/√n), ou l'inverse (la démonstration donne la formule, l'animation la vérifie sur un exemple chiffré).

**À éviter.** Une démonstration dite par la voix alors que l'écran n'affiche que l'énoncé ; des lignes de calcul qui apparaissent toutes d'un coup ; un graphique chiffré dessiné à main levée (il doit être exact : vectoriel) ; la main levée par décoration.

**Sans bruit (DEC-123, JG, 25/12/2026).** L'écriture à la craie ou au crayon est silencieuse : aucun son de craie ni de crayon. « Juste écrire, c'est bon. »

**Facile à suivre (DEC-124, JG, 25/12/2026, prochaines vidéos seulement).** Dans une démonstration au tableau : le but est visible dès le début ; un terme clé garde sa couleur de ligne en ligne (deux ou trois couleurs au plus) ; il est barré quand il s'annule ou se simplifie ; la justification est écrite à côté de la ligne (« vidéo 7 », « carré d'une différence ») ; une formule trop longue est coupée en rangées lisibles sur téléphone (`--verifier` les signale). Options de la page `demonstration` : `docs/technique/style-manga.md`.

**Contrôle avant rendu.** Chaque formule importante d'une vidéo est démontrée à la main au moins une fois, quand la démonstration est à la portée du niveau visé (sinon la formule est « admise » et dite comme telle) ; chaque ligne de calcul s'écrit au moment où la voix la dit ; chaque chapitre a au moins une animation (vectorielle ou écrite à la main). Détails techniques : `docs/technique/style-manga.md`, section « Écrit à la main ».

### Écrire les produits et ne rien supposer connu dans une démonstration (DEC-120, JG, 24/12/2026)

Consigne de JG, après l'extrait de la vidéo 12 du Parcours actuariel : « Bien mettre le signe multiplicateur entre les expressions […] j'espère aussi que dans les démonstrations aucune étape n'est supposée connue, sauf si elle a été montrée dans une précédente séance ; sinon explique la raison, l'origine de l'écriture (par exemple E(E(X|Y)) = E(X) et bien d'autres). À partir de la chaîne, l'étudiant doit comprendre sans devoir encore aller lire ailleurs un même concept déjà évoqué dans la vidéo. »

1. **Signe ×.** Entre deux expressions, on écrit le signe × : `E[N] × E[X]`, `P(A | B) × P(B)`, `λ × E[X²]`, `Var(N) × (E[X])²`, à l'écran comme dans les fiches-résumé, les Shorts et les miniatures. Un coefficient numérique devant une lettre garde l'écriture usuelle (2θ, 3x), de même qu'un séparateur de milliers. Dans le moteur, `\times` et jamais `\,` entre deux facteurs. Le vérificateur (`produire.py FICHE --verifier`) signale les produits implicites qu'il repère.
   *Précision de JG (24/12/2026) :* « à défaut du fois, c'est le point ; utiliser ce qui est plus approprié ». Le signe reste obligatoire ; le point · (`\cdot`) est accepté quand il se lit mieux que le ×. Le × reste le choix par défaut : entre deux espérances, probabilités, variances ou parenthèses, et dans les calculs chiffrés. Le point convient aux produits de lettres courtes ou de vecteurs, et aux écritures où l'usage du cours le préfère (par exemple n · p, λ · t, a · X). Pas de mélange des deux dans une même ligne.
2. **Aucune étape supposée connue.** Chaque passage d'une démonstration est soit **justifié sur place** (la voix dit d'où vient l'écriture, et l'écran montre la ligne intermédiaire si elle n'est pas évidente), soit **rattaché à la séance du même parcours qui l'a montrée** (« vu dans la vidéo 9 », à la voix et, si possible, à l'écran). Exemples : la moyenne pondérée des moyennes par cas (espérance totale, E[E[S | N]] = E[S]) se déduit des probabilités totales et de la définition de l'espérance, ligne à l'appui ; « l'espérance d'une somme est la somme des espérances » renvoie à la séance qui l'a montrée. Un résultat qui dépasse le niveau visé est dit « admis » avec son origine (par exemple « vient d'un calcul d'intégrale ») et, quand c'est possible, une intuition ; il n'est jamais utilisé sans être annoncé.
3. **Contrôle.** Avant le rendu, relire chaque démonstration ligne à ligne en se demandant : « l'étudiant qui n'a vu que les séances précédentes comprend-il d'où vient cette ligne ? ». Sinon, ajouter la justification ou la ligne manquante.

## Illustrations d'abord (décisions de JG DEC-048 et DEC-052, 12/12/2026)

Avant de construire une vidéo, lister les images dont elle a besoin (objets, décors, designs, accessoires de personnages) et les demander d'abord à JG, avec un prompt ChatGPT prêt à coller (gabarit dans `docs/technique/style-manga.md`). JG renvoie les images ; Claude les détoure et les intègre. Aucune vidéo n'est produite sans ses illustrations et ses animations, et jamais de version « nue » en attendant les images. Les nombres, formules et graphiques restent dessinés par le moteur.

Source complémentaire (DEC-060, 13/12/2026) : les images de Pixabay sont autorisées, récupérées par son interface de programmation (clé en secret GitHub `PIXABAY_API_KEY`), téléchargées dans `assets/` avec leur provenance (page, auteur, licence). Illustrations et images vectorielles de préférence, accordées au style manga ; jamais de logo ni de marque reconnaissable.

## Structure d'un chapitre

1. **Compétence visée**, dite et affichée : « À la fin de ce chapitre, tu sais calculer… ».
2. **Pourquoi c'est utile** : une situation concrète, en 20 à 30 secondes au plus.
3. **Définition formelle**, puis **formule ou méthode** à l'écran, avec sa **démonstration animée** quand elle aide à comprendre, avec les notations du cours (en français, et le terme anglais à côté).
4. **Explication simple** de la formule (règle de JG du 29/11).
5. **Deux ou trois exemples résolus pas à pas**, du plus simple au plus proche de l'examen. Chaque étape de calcul est à l'écran et dite.
6. **Erreurs fréquentes** : deux ou trois pièges classiques, avec le mauvais raisonnement et la correction.
7. **Exercices gradués**, chacun avec une pause et une correction détaillée :
   - un exercice d'**application directe** ;
   - un exercice **intermédiaire** ;
   - un exercice **de type examen** (énoncé en plusieurs questions).
8. **À retenir** : la formule et la méthode, en trois lignes.

## Structure d'un épisode

- **Salutations** dès les premiers mots (DEC-057) : « Bonjour et bienvenue dans le parcours … d'Actu-Basics ! » (EN « Hello and welcome to the Actu-Basics … path! »), avec le sujet de l'épisode en une phrase.
- Ouverture courte (cartes mystère ou histoire) et accueil.
- **Prérequis** dits clairement, avec le lien vers l'épisode qui les enseigne.
- **Plan** : les compétences de l'épisode.
- Les chapitres, au format ci-dessus, avec des animations (règle du 29/11).
- **Exercice de synthèse** de type examen, qui mélange les chapitres.
- **Résumé** juste avant la clôture (règle du 29/11).
- **Exercices : énoncé complet d'abord** (DEC-058). Tout l'énoncé est à l'écran avant la pause (pour un tableau : toutes les lignes, colonnes de réponse vides) ; la correction ne remplit ensuite que la partie manquante, sur laquelle porte l'exercice. Un apprenant qui a décroché retrouve toujours la question. Moteur manga : champs `reponses` et `a_reponses` du type `tableau`.
- **Débit de la voix posé** (DEC-058) : la voix ne doit jamais paraître pressée. Réglage `debit` de `production/tts.yaml` (0,9 par défaut, en français et en anglais), appliqué à toutes les voix après la synthèse.
- **Animations vectorielles en mode manga** (DEC-059) : les formules, courbes, graphiques et figures se construisent à l'écran trait par trait et se transforment l'une en l'autre, comme sur la chaîne 3Blue1Brown, à l'intérieur des pages manga (personnages, cases, bandeaux). Outil envisagé : Manim, intégré au moteur `production/lmec/` ; généralisation après validation d'un essai par JG. Seulement là où elles servent la compréhension, jamais par décoration ; mais si le rendu vectoriel est meilleur, il est privilégié (DEC-062). Style original et haut de gamme, propre à ACTU-BASICS (DEC-061).
- Clôture : question au public, appel à liker, commenter, partager et s'abonner (règle du 01/12), au tutoiement en français (règle du 02/12).
- **Orientation et mot de fin** (DEC-057), en dernier : le titre de la vidéo suivante et ce qu'elle apporte, puis un mot de fin (« Merci de m'avoir suivi, et à très bientôt ! », EN « Thank you for watching, and see you very soon! »). Pour la dernière vidéo d'un parcours : le parcours qui suit.

## Chaîne commercialisable (DEC-067, JG, 13/12/2026)

Chaque vidéo doit pouvoir être monétisée et trouvée. Ces règles s'ajoutent à la structure d'un épisode.

- **Contenu authentique.** YouTube ne monétise pas le contenu « inauthentique » : produit en série sur un gabarit, sans apport propre ([règles de monétisation](https://support.google.com/youtube/answer/1311392), politique renommée le 15/07/2025). Notre apport doit se voir : cours construit, exercices neufs, progression, situations originales. La mise en scène varie d'une vidéo à l'autre (ouverture, décors, type de démonstration). Chaque description contient une phrase d'auteur (pourquoi ce cours, pour qui). La voix de JG viendra plus tard, seulement pour les concepts vraiment complexes. Jamais de photo de JG.
- **Volume.** La piste finale est à -14 LUFS, la référence de YouTube, avec une crête à -1,5 dBTP. YouTube baisse les vidéos plus fortes mais ne monte jamais les plus faibles. Réglage `CIBLE_LUFS` de `production/lmec/narration.py`, appliqué aussi au moteur manga.
- **Accroche des 30 premières secondes.** Juste après la salutation, montrer la question de type examen que l'élève saura résoudre à la fin : « À la fin de cette vidéo, tu sauras résoudre ceci. » La même question revient dans l'exercice de synthèse.
- **Miniature et titre.** Miniature-type : Lina ou Cubo, trois mots au plus, un gros chiffre ou une formule, aux couleurs de la charte. Trois variantes par vidéo, testées avec « Tester et comparer » de YouTube Studio. Le titre part de ce que les élèves tapent vraiment (FR « cours », « exercice corrigé », « bac » ; EN « SOA Exam P », « explained »), puis le nom du parcours.
- **Shorts.** Trois à cinq Shorts verticaux (9:16, moins de 60 s) par vidéo longue, tirés de ses exemples et erreurs fréquentes, chacun relié à la vidéo longue (« vidéo associée »). Pour TikTok (DEC-071) : jamais de logo, le nom « Actu-Basics » seulement en petit et discret, ni mention de YouTube ; la carte de fin renvoie au « lien dans la bio ». Rythme (DEC-072) : vidéo longue le dimanche (FR 10 h, EN 16 h, heure de Bruxelles), Shorts du mardi au vendredi (FR 18 h, EN minuit), dans l'ordre.
- **Fiche de mise en ligne** (modèle : `docs/technique/mise-en-ligne-youtube.md`). Elle ajoute : les trois miniatures à tester, l'écran de fin vers la vidéo suivante, le commentaire épinglé (l'exercice de la vidéo), le lien vers la fiche-résumé en PDF sur le site.
- **Site et fiches.** Les fiches-résumé sont publiées en PDF gratuit sur le site (`docs/fiches/`, générées par `python outils/fiches_pdf/generer.py` à partir des `fiche-resume-<langue>.md` des storyboards), première étape d'une liste de contacts pour de futurs packs de préparation aux examens.
- **Deux langues.** Vérifié le 14/12 : YouTube permet des pistes audio doublées, mais nos vidéos portent aussi leur texte à l'écran dans chaque langue ; une seule vidéo montrerait le texte français à l'auditeur anglophone. Recommandation : garder deux chaînes (décision du 11/11). Rien ne change sans JG.

## Fiche-résumé

Chaque épisode est livré avec une **fiche-résumé d'une page** (définitions, formules, méthode, erreurs fréquentes, énoncés des exercices avec leurs réponses), en français et en anglais, rangée avec la vidéo dans la bibliothèque du projet. La description YouTube la mentionne.

## Ce qui ne change pas

- Aucun sigle prononcé par la voix (02/12).
- Actu-Basics Insurance, assureur fictif, toujours annoncé comme tel.
- Chaque nombre est recalculé par le moteur (`verifier`) ; chaque exercice a sa correction.
- Chatterbox seul, en français et en anglais, sortis ensemble.

## Durée

Un épisode compte deux ou trois chapitres et dure de 15 à 25 minutes. Mieux vaut un épisode de plus qu'un chapitre sans exercices.
