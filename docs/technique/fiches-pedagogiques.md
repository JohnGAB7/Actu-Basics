# Fiches pédagogiques et formats SHORT, EDUCATIONAL, YOUTUBE_LESSON

Vision éditoriale : [`00_STRATEGY/ARCHITECTURE_EDITORIALE.md`](../../00_STRATEGY/ARCHITECTURE_EDITORIALE.md). Modèle : [`modeles/fiche-pedagogique.yaml`](../../modeles/fiche-pedagogique.yaml). Exemple complet : la vidéo de lancement, [`contenus/fiches/2026-11-lancement-actu-basics.yaml`](../../contenus/fiches/2026-11-lancement-actu-basics.yaml).

L'architecture est inchangée : même commande (`python production/produire.py <fiche>`), même charte, mêmes voix, même rapport qualité. Une fiche sans `type_fiche` reste une fiche d'actualité et produit exactement les mêmes fichiers qu'avant.

## En-tête

| Champ | Valeurs | Effet |
|---|---|---|
| `type_fiche` | `actualite` (défaut), `pedagogique` | Structure et contrôles qualité |
| `famille` | `comprendre_le_monde`, `apprendre_les_statistiques`, `comprendre_les_probabilites`, `statistiques_en_pratique`, `presentation` | Classement, métadonnées |
| `format` | `short` (défaut), `educational`, `youtube_lesson` | `short` et `educational` : vertical 1080 × 1920 ; `youtube_lesson` : 16:9 1920 × 1080. Carrousel seulement en `short` |
| `habillage_sonore` | `true`, `false` (défaut) | Signature sonore et nappe sous la voix (`lmec/son.py`, réglages `charte.yaml` → `son`) |
| `pedagogie` | `niveau`, `objectifs` (FR, EN), `prerequis`, `hypotheses` | Obligatoire pour une fiche pédagogique |

**Déclinaisons par plateforme** (demande de JG, 2026-11-03) : une même fiche `educational` donne la version verticale 9:16 (TikTok, Instagram Reels, YouTube Shorts) et, avec `--horizontal`, la version 16:9 1920 × 1080 pour YouTube, rangée dans `sortie/<id>-16x9/`. La voix, les sous-titres et les durées sont les mêmes ; seule la mise en page change (deux colonnes, comme `youtube_lesson`). Un SHORT reste vertical. Le workflow « Validation finale » produit les deux versions.

**Fiche en une seule langue** (demande de JG, 2026-11-11, parcours Actuariat en anglais d'abord) : `langues: [en]` dans l'en-tête. Seule l'édition `en` est alors exigée, ainsi que les objectifs `en`. Les contrôles de cohérence FR/EN sont sautés, `--langues fr` est refusé, et le mode final produit les langues de la fiche. Sans ce champ, FR et EN restent obligatoires.

**Chapitres YouTube** : en 16:9 (`youtube_lesson` ou `--horizontal`), chaque carte `titre` devient un chapitre. Le fichier `chapitres.txt` (« 0:00 Intro », « 1:12 1. … ») est écrit à côté de la vidéo, et repris dans `metadonnees.json`, à coller dans la description. YouTube exige au moins trois chapitres d'au moins 10 secondes : sinon, aucun fichier n'est écrit.

Une fiche pédagogique n'a pas besoin de `chiffre_cle`, de `contexte` ni de `sources`, sauf si elle cite un fait extérieur.

## Scènes

Les scènes d'actualité restent disponibles (`accroche`, `chiffre`, `texte`, `graphique`, `source`, `fin`). Une scène `chiffre` peut porter sa propre `valeur`. Scènes propres aux fiches pédagogiques :

| Type | Champs | À l'écran |
|---|---|---|
| `titre` | `texte`, `numero` | Carte de chapitre |
| `formule` | `formule` (texte ou liste de lignes, notation LaTeX), `voix_off` obligatoire | Lignes de formule à la même taille, qui apparaissent une à une |
| `etapes` | `texte` (titre), `etapes` (liste), `disposition: liste` (défaut) ou `cartes` | Lignes numérotées qui apparaissent quand la voix les annonce ; `cartes` : cartes arrondies sur deux colonnes, utiles pour des notions distinctes (les quatre piliers de la conclusion) |
| `courbe` | `courbe` : `expression` + `variable` + `de` + `a` (calculée) ou `points`, `format_y: pourcent`, `axe_x`, `reperes`, `seuil` (ex. 0.9), `seuils` (liste de `{valeur, label}`), `style: points`, `axe_y`, `guide_y` (dans un repère), `style: barres` + `etiquettes`, `style: histogramme` + `largeur_classe`, `valeurs`, `mis_en_avant`, `style: boites` + `boites`, `x_min`, `x_max` | Courbe tracée progressivement, ou points posés un à un avec `style: points` (valeurs individuelles, sans continuité) ; chaque repère apparaît sur sa phrase de voix ; `seuil` trace une ligne pointillée ; `seuils` en trace plusieurs, étiquetées (moyenne et médiane ensemble), étiquettes alternées à gauche et à droite ; au-delà de deux repères, les étiquettes passent dans une légende en haut à gauche. `style: barres` : une barre séparée par catégorie (points `[rang, valeur]`, une étiquette par barre). `style: histogramme` : points `[début de classe, hauteur]`, barres collées ; une classe s'arrête au début de la suivante (classes inégales possibles), la dernière a la largeur `largeur_classe`. Avec des classes inégales, la hauteur doit être une densité. `valeurs: true` écrit chaque valeur au-dessus de sa barre ; `etiquettes_valeurs` (un texte par barre, ex. `["70 €", "7 €", "0,70 €"]`) remplace alors la valeur formatée par ce texte, écrit tel quel (unité, décimales imposées) ; `mis_en_avant` (liste de rangs) colore seulement ces barres, ou ces points avec `style: points`. `style: boites` : 1 à 6 boîtes à moustaches côte à côte, `boites: [{etiquette, valeurs: [min, Q1, médiane, Q3, max], atypiques: [...]}]` (valeurs croissantes) ; chaque boîte pousse à son tour, moustaches puis boîte puis médiane, et les atypiques sont des cercles vides ; avec `valeurs: true` et une seule boîte, les cinq valeurs sont écrites à sa droite. `x_min` et `x_max` fixent les bornes de l'axe horizontal (nuages de points). `serie_2: {points, y_min, y_max, axe_y}` : seconde courbe (blanche) sur un axe vertical de droite, pour montrer le piège de la double échelle |
| `exercice` | `texte`, `pause` (s), `etiquette`, `questions`, `formes`, `choix` (true : questions repérées A à E, pour un QCM de type examen) | Badge « À VOUS », énoncé, questions numérotées (une ligne chacune, écrites quand la voix les pose : les dernières phrases de la voix), petites formes à comparer, compte à rebours après la voix |
| `correction` | `reponse` et/ou `etapes` | Badge « CORRECTION », démarche, réponse dans un encadré mesuré sur son texte |
| `animation` | `texte` (titre), `animation: {modele, n, phases, …}`, `etapes` (une légende par phase) | Animation découpée en **phases**, chacune calée sur une phrase de la voix, avec une seule légende à la fois en bas. Durée minimale 5 s |

Modèles d'animation et leurs phases :

| Modèle | Paramètres | Phases possibles | Ce qu'on voit |
|---|---|---|---|
| `foule` | `n` (≤ 60) | `apparition` | n silhouettes qui apparaissent |
| `paires` | `n` (≤ 60), `depuis` (facultatif) | `apparition`, `personne` (répétable), `vous`, `reste`, `total` | Personnes sur un cercle ; avec n ≤ 6, lettres A, B, C… et liste des paires à droite ; `personne` relie la personne suivante à toutes les autres (3 + 2 + 1) ; `vous` montre seulement vos 22 paires ; `total` colore toutes les paires |
| `doublon` | — | `aller`, `retour`, `fusion`, `legende` | A → B puis B → A, les deux flèches fusionnent : « A–B = B–A », d'où la division par 2 |
| `calendrier` | `n` (≤ 365), `jours` | `personne` (répétable), `reste` | Grille de 365 jours ; chaque personne prend un jour libre ; ligne « Tous différents : xx,x % » |
| `complement` | `valeur` (entre 0 et 1) | `gauche`, `droite`, `total` | Barre coupée en deux : P₀ et 1 − P₀, avec leurs pourcentages, puis une accolade sur l'ensemble |
| `selection` | `n` (≤ 12), `restants` (< n), `icone` : `avion` (défaut) ou `entreprise` | `depart`, `selection`, `echantillon`, `filtre` | Biais du survivant : n pictogrammes (« 8 au départ ») ; les absents s'estompent (« 5 revenus · 3 absents ») ; les survivants descendent dans le cadre « Données observées » ; une flèche « sélection par la survie » relie les deux. Pictogrammes génériques dessinés par le moteur |
| `surface` | — | `petit`, `grand`, `decoupe` | Un carré de côté 1, un carré de côté 2, puis le grand carré découpé en quatre : doubler hauteur et largeur multiplie l'aire par 4 |
| `grille` | `n` (≤ 400 cases), `personnes`, `colonnes`, `graine` | `cases`, `remplissage`, `isoles` | Les personnes tombent au hasard dans les cases (répartition reproductible par la graine) ; `isoles` colore les cases à une seule personne |
| `capitalisation` | `capital`, `taux` (décimal, 0,025 pour 2,5 %), `annees` (2 à 40), `unite` | `capital`, `simple`, `compose` | Une barre par année. Le capital est posé sur un axe coupé (zigzag, signalé sous l'axe) ; au-dessus, les intérêts du capital (une marche égale par an), puis les intérêts des intérêts en or, qui font boule de neige ; l'écart est écrit dans la légende |
| `echeancier` | `montants` et `dates` (1 à 12 versements, dates entières croissantes de 0 à 40), `taux`, `unite`, `decimales` | `flux`, `actualisation`, `somme` | Les versements sur une frise du temps ; chacun glisse vers « aujourd'hui » en rétrécissant (× vᵗ, le fantôme reste à sa date), les valeurs actuelles s'empilent, puis « Valeur actuelle : … ». Montants écrits jusqu'à 4 versements |
| `escompte` | `nominal`, `taux` (taux d'intérêt i), `unite` | `facture`, `retenue`, `interet` | Une facture payable dans un an ramenée à aujourd'hui : la banque coupe l'escompte (d = i ÷ (1 + i)) ; puis d = escompte ÷ nominal (payé au début) et i = escompte ÷ montant versé (payé à la fin) |
| `frequences` | `taux` (effectif annuel), `m` (2 à 24, 12 par défaut), `capital`, `unite` | `annuel`, `mensuel`, `egalite` | Un an : un seul saut au taux annuel, puis m petits sauts au taux équivalent ; même arrivée, et le piège du taux proportionnel (m × j < i) |
| `mystere` | `cartes` : 2 à 4 cartes `{valeur, libelle}` (texte, ou `{fr, en}`) | `revele` (une par carte) | Curiosité : toutes les cartes face cachée avec un « ? » dès le début ; chaque carte se retourne quand la voix l'annonce. Le spectateur devine avant de voir |
| `barre_cachee` | `barres` : exactement 2 `{valeur > 0, libelle}`, `unite`, `decimales` | `reference`, `cachee`, `revele` | Curiosité : la première barre, puis la place vide de la seconde en pointillés avec un « ? », puis elle se remplit et le rapport s'affiche (× k) |
| `arbre` | `branches` : 2 ou 3 branches `{libelle, p, sous}`, chaque `sous` = 2 branches `{libelle, p, cible?}` (probabilités de chaque niveau de total 1) ; `effectif` (facultatif), `bayes` (rang d'une branche qui a une sous-branche `cible`), `decimales` (rapport de Bayes, 3 par défaut) | `racine`, `branches`, `produits`, puis `total` (si une `cible`) et `bayes` (si `bayes`) : les phases sont déduites | Arbre de probabilités tracé niveau par niveau : probabilités sur chaque branche, effectifs attendus sous chaque nœud avec `effectif` (fréquences naturelles), produit le long de chaque chemin, chemins « cible » en couleur et additionnés (probabilités totales), puis rapport de Bayes |

Le contrôle refuse une animation dont le nombre de légendes (`etapes`) diffère du nombre de phases.

**Champ commun `note`** (toutes les scènes pédagogiques sauf `fin`) : une mention courte et discrète en bas de l'image, non lue par la voix, 140 caractères au plus. Usage : hypothèse de calcul (« 365 jours équiprobables »), détail d'un calcul (« 23 × 22 ÷ 2 = 253 »), ordre de grandeur. Elle allège l'écran principal sans perdre la rigueur.

**Exercices lisibles à l'arrêt sur image** (JG, 22/11/2026) : l'apprenant met la vidéo en pause pour répondre. Le `texte` ne garde que les données ; chaque question va dans `questions`, et la voix les pose dans ses dernières phrases, une phrase par question. Tout ce qu'il faut pour répondre (formes, valeurs) doit être sur l'écran de l'exercice.

**Réponse d'un test par un chiffre** : un exercice peut être résolu par une scène `chiffre` qui le suit, à condition qu'elle ait un bloc `verifier`. C'est le cas du test d'ouverture de la vidéo de lancement (réponse : 50,7 %).

**Synchronisation avec la voix** (étapes, phases d'animation, repères de courbe) : si la voix off a une phrase de plus que d'étapes, la première phrase introduit et chaque phrase suivante fait apparaître une étape. Avec autant de phrases que d'étapes, chacune en fait apparaître une. Sinon, les étapes se répartissent sur les phrases. Pour une correction avec `etapes` et `reponse`, la dernière phrase fait apparaître la réponse. **Règle d'écriture : une phrase d'introduction, puis une phrase par étape ou par phase.** Seuls « . ! ? … » comptent : un deux-points ou un point-virgule marque une courte pause sans faire apparaître d’étape.

**Formules** : notation LaTeX rendue par `mathtext` (matplotlib), sans installation de LaTeX : fractions, exposants, indices, `\sum`, `\binom`, `\approx`, lettres grecques, `\mathrm{…}`. En vertical, une formule longue doit être coupée en plusieurs lignes : le rapport signale une formule trop petite.

## Calculs vérifiés : `verifier`

Toute scène peut déclarer les nombres qu'elle annonce :

```yaml
verifier:
  - {expression: "100 * (1 - prod((365 - k) / 365 for k in range(23)))", attendu: 50.7, libelle: "P(23 personnes), en %"}
```

La machine recalcule l'expression. Si l'écart dépasse la tolérance, c'est **bloquant**. Par défaut, la tolérance vaut la moitié de la dernière décimale écrite : 0,05 pour 50,7. On peut aussi la fixer avec `tolerance`. Une courbe donnée par `expression` est elle aussi calculée, jamais recopiée à la main.

Expressions acceptées : nombres, `+ - * / // % **`, comparaisons, `sum`, `prod`, `range`, `comb`, `perm`, `factorial`, `sqrt`, `exp`, `log`, `log10`, `erf`, `min`, `max`, `abs`, `round`, `floor`, `ceil`, `int`, `pi`, `e`, et les générateurs (`… for k in range(n)`). Tout le reste est refusé : texte, attributs, modules, fichiers. Les calculs démesurés le sont aussi (`10**10**10`, `range` de plus d'un million de valeurs).

## Contrôles qualité propres aux fiches pédagogiques

| Contrôle | Gravité |
|---|---|
| Bloc `pedagogie` incomplet (niveau, objectifs FR et EN) | ❌ fiche refusée |
| Formule sans voix off | ❌ fiche refusée |
| Scène pédagogique dans une fiche d'actualité | ❌ fiche refusée |
| Nombre annoncé ≠ nombre recalculé | ❌ |
| Exercice sans correction (ni chiffre vérifié qui y répond) | ❌ |
| Formule illisible par le moteur | ❌ |
| Durée hors de la plage du format (SHORT 15–90 s, EDUCATIONAL 90–600 s, YOUTUBE_LESSON 300–3 600 s) | ⚠️ |
| Aucun nombre recalculé dans la fiche | ⚠️ |
| Formule trop petite sur mobile | ⚠️ |
| Nombres différents entre FR et EN | ⚠️ |
| Exactitude des définitions et des raisonnements | Humain |
| Fait extérieur cité sans source | Humain |

Les plafonds des plateformes (TikTok, Reels, Shorts) ne sont contrôlés que pour le format `short`.

## Format YOUTUBE_LESSON (16:9) : état actuel

Première mise en page dédiée (novembre 2026), **à ne pas considérer comme terminée** : elle passe les tests techniques mais n'a pas encore été jugée sur un vrai cours.
- **Deux colonnes** pour les scènes pédagogiques : titre à gauche (36 % de la largeur, centré verticalement, filet d'accent), visuel à droite (formule, courbe, animation, étapes, compte à rebours).
- **Cartes de chapitre** : grand numéro à gauche, titre à droite.
- **Corrections** sur une seule colonne centrée, car les étapes ont besoin de largeur.
- Marges de confort `zones_securite_lecon`, logo de fin `logo.lecon`.

Reste à faire avant le premier vrai cours : sommaire et chapitres YouTube (horodatage dans la description), écrans plus denses autorisés en 16:9 (un cours se regarde sur grand écran), relecture visuelle sur une leçon de 10 minutes au moins.

## Habillage sonore (prototype)

`lmec/son.py` synthétise tout, sans fichier ni service extérieur ni droits à payer :
- une **signature** de quatre notes de cloche ascendantes (la, do#, mi, la) : un souffle monte avant la dernière note, qui s'ouvre sur un accord tenu, avec une réverbération légère. Début de la signature à l'ouverture, signature complète sur le logo de fin ;
- une **nappe** : un accord tenu très bas, qui baisse encore quand la voix parle ;
- des **repères** : un tic discret à chaque seconde d'un compte à rebours, un carillon de deux notes quand un chiffre s'arrête ou qu'une réponse apparaît.

Les niveaux se règlent dans `charte.yaml`, section `son` (`signature_db`, `nappe_db`, `tic_db`, `revele_db`, `reperes: false` pour couper les repères). C'est un prototype : une identité sonore composée devra le remplacer avant publication.

Voix de la vidéo de lancement : voir [voix-video-lancement.md](voix-video-lancement.md).
