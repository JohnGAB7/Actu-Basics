# Style « manga scientifique » : charte (11/12/2026, intégrée au moteur le 12/12/2026)

> DEC-039 (12/12/2026) : Lina et Cubo sont adoptés et intégrés au moteur `lmec` (pas de second moteur).
> Chaque vidéo reste un brouillon tant que JG ne l'a pas validée.
> Demande de JG (11/12/2026) : des vidéos tournées vers l'animation manga et BD, **en gardant l'aspect
> scientifique prioritaire** (démonstrations, explications, définitions claires).

Première fiche : `contenus/fiches/2026-12-manga-proba-conditionnelle.yaml` (probabilité conditionnelle sur
un dé, FR et EN), qui reprend le prototype de la PR #80 avec les corrections de la revue.

## 1. Principe : la BD sert la compétence

Le manga est un **habillage pédagogique**, jamais un remplacement du cours. Toutes les règles du
[format étudiant](../../00_STRATEGY/FORMAT_ETUDIANT.md) restent en vigueur : définition formelle puis
intuition, formule, démonstration quand elle aide, exemples résolus pas à pas, erreurs fréquentes,
exercices gradués avec pause et correction, à retenir, fiche-résumé.

Ce que le style apporte :
- **des rôles** : un personnage pose les questions de l'étudiant et commet les erreurs fréquentes,
  l'autre définit et corrige ; l'erreur devient une scène qu'on retient ;
- **un rythme** : la page se construit case par case au fil de la voix (lecture guidée) ;
- **des signaux visuels constants** : chaque type de contenu a son bandeau, sa couleur et son effet,
  le spectateur sait toujours où il en est (définition, calcul, piège, exercice).

Règles de rigueur, non négociables :
1. **Les formules sont des formules** : rendu mathématique (mathtext, police STIX), jamais en police BD,
   jamais déformées, inclinées ou recouvertes par un effet. Une onomatopée ne touche jamais une formule.
2. **Tout ce qui compte est dit par la voix** et écrit à l'écran. Une bulle ne contient jamais une
   information absente de la voix off : elle résume ou exprime une réaction.
3. **Chaque étape de calcul a sa ligne**, révélée au moment où la voix la dit (balayage de gauche à droite).
4. **Le résultat final** est posé sur une carte jaune ; une réponse fausse reçoit le tampon « FAUX ! »
   et sa correction juste en dessous, jamais seule à l'écran.
5. Les notations sont celles du cours ; le terme anglais figure dans le bandeau de définition.

## 2. Personnages (planches de référence de JG, 12/12/2026)

| Personnage | Rôle | Signes distinctifs | Sprites (`assets/personnages/manga/`) |
|---|---|---|---|
| **Lina**, l'étudiante, 18 ans, en mathématiques | Part du niveau bac, pose la question, tente, se trompe (erreurs fréquentes), comprend | Jeune femme noire (choix de JG, 11/12/2026 : le public visé est d'abord africain), cheveux crépus en deux macarons, bandeau jaune à losanges, créoles dorées, sweat bleu brodé d'un Σ doré avec une bande de triangles | bustes : `lina-neutre`, `lina-surprise`, `lina-joie`, `lina-genee`, `lina-determinee`, `lina-reflechie` ; en pied : `lina-lance` (et `lina-lance-sans-de`, le dé étant animé par la vidéo), `lina-salue` |
| **Cubo**, le dé-professeur | Définit, démontre, corrige, lance les exercices | Dé blanc à lunettes rondes, nœud papillon jaune, petits bras, pieds bleus | `cubo-neutre`, `cubo-explique`, `cubo-clin`, `cubo-joyeux`, `cubo-tableau`, `cubo-victoire`, `cubo-montre` (grand format, doigt levé) |
| **John**, actuaire senior chez Actu-Basics Assurance (entreprise fictive), mentor de Lina | Relie chaque formule à un dossier réel du métier ; entre avec A2 Probabilités pour l'assurance | Tiré des photos de JG (planche du 12/12/2026) : crâne rasé court, fine moustache et petit bouc, costume bleu nuit, chemise bleu ciel rayée, cravate bleue à motifs ; aucun âge affiché | `john-neutre`, `john-surprise`, `john-joie`, `john-gene`, `john-determine`, `john-reflechi`, `john-explique`, `john-tablette`, `john-salue`, `john-attend` ; **en enseignant** (blouse claire, planche du 14/12/2026, DEC-073 : à utiliser au besoin, salle de classe et tableau) : en pied `john-prof-salue` ; bustes `john-prof-neutre`, `john-prof-surprise`, `john-prof-joie`, `john-prof-reflechi`, `john-prof-determine`, `john-prof-presente`, `john-prof-montre`, `john-prof-livre`, `john-prof-cahier`, `john-prof-invite`, `john-prof-pouce` |
| **Marvette**, personnage récurrent (planches de JG du 14/12/2026, DEC-074) | Peut intervenir souvent : présente, explique, fait un exercice avec Lina ; rôle à préciser vidéo par vidéo | Tresses relevées en chignon avec perles dorées, créoles dorées ; en présentatrice : chemisier bleu canard, pantalon bleu nuit ; en scientifique : blouse blanche (planche transparente `planche-marvette-labo-transparente.png`) | en pied `marvette-pied` ; bustes `marvette-neutre`, `marvette-joie`, `marvette-reflechie`, `marvette-surprise`, `marvette-presente`, `marvette-montre`, `marvette-livre`, `marvette-ecoute` (casque), `marvette-ecrit`, `marvette-pouce` ; en scientifique `marvette-labo-pied`, `marvette-labo-neutre`, `marvette-labo-sourire`, `marvette-labo-joie`, `marvette-labo-reflechie`, `marvette-labo-presente`, `marvette-labo-cahier`, `marvette-labo-fiole` (lunettes, gants, fiole) |
| **Andrea**, scientifique, nouveau personnage (planche de JG du 14/12/2026, DEC-076) | Rôle à préciser vidéo par vidéo (laboratoire, expérience, mesure) | Cheveux bouclés courts, boucles d'oreilles dorées, blouse blanche, haut et pantalon bleu nuit, baskets blanches ; distincte de Marvette (tresses) | en pied `andrea-pied` ; bustes `andrea-cahier`, `andrea-microscope` (paillasse, tubes, fiole), `andrea-tablette`, `andrea-presente`, `andrea-reflechie`, `andrea-surprise`, `andrea-rire`, `andrea-perplexe`, `andrea-pouce`, `andrea-montre`, `andrea-salue` |

Les dessins viennent des planches fournies par JG le 12/12/2026 (John : `planche-john.png` pour les sprites, `fiche-john.png`, et `planche-john-tenues.png` pour des scènes futures : expressions et tenues supplémentaires), rangées dans
`assets/personnages/manga/sources/` (fiche des personnages, planche de sprites, guide « situations,
décors, motifs et pièges culturels » pour un public panafricain). `python -m lmec.manga.decoupe` (depuis
`production/`, avec `scipy`) les détoure : seul le fond papier devient transparent, le dessin n'est ni
retouché ni recoloré. Cubo peut être retourné (miroir) pour montrer vers la gauche ; Lina jamais (le Σ de
son sweat serait inversé). Les anciens personnages géométriques de `encre.py` ne servent plus aux pages.
Pour le parcours actuariel, un troisième personnage pourra porter Actu-Basics Assurance en français,
Actu-Basics Insurance en anglais (assureur fictif, annoncé comme tel).

Touche africaine (JG, 11/12/2026) : frises de triangles d'inspiration wax dans les bandeaux et sur le sweat, aux couleurs de la marque. Motifs géométriques originaux, sans reprise d'un tissu ou d'un symbole culturel précis.

Frise des bandeaux « mixte panafricain » (choix de JG, 12/12/2026, parmi trois propositions : ndop, toghu, mixte) : triangle à point (motif d'origine), losange ajouré à cœur plein (inspiration ndop des Grassfields camerounais) et double chevron, en alternance, aux couleurs de la marque. Une forme peu visible sur le fond du bandeau (orange sur jaune, par exemple) passe en encre ou en clair. Formes originales : aucun tissu ni symbole royal ou sacré n'est reproduit. Code : `bandeau()` dans `production/lmec/manga/encre.py`.

## 3. Couleurs, encre, polices

| Rôle | Valeur | Origine |
|---|---|---|
| Page | `#F5F3EE` | blanc cassé de `charte.yaml` |
| Encre (traits, texte) | `#0B1526` | bleu nuit de la charte |
| Résultat, surlignage, onomatopées | `#F2B134` | jaune « chiffre » |
| Vêtements, ensemble B, données | `#3E7CB1` | bleu des barres |
| Erreur, tampon « FAUX ! » | `#E66000` | orange de la marque assombri pour le contraste |

- Bandeaux et onomatopées : **Bangers** (licence OFL, `production/polices/`).
- Bulles et cartouches : **Comic Neue Bold** (licence OFL).
- Formules : mathtext STIX (moteur existant, `lmec/formules.py`).
- Espace insécable avant « ! ? : » dans les bulles (la ponctuation ne passe jamais seule à la ligne).

## 4. Grammaire visuelle

| Élément | Usage | Animation |
|---|---|---|
| **Case** (bord d'encre 7 px, ombre) | une idée par case ; 2 à 4 cases par page 16:9 | glisse et apparaît dans l'ordre de lecture |
| **Bandeau** | DÉFINITION (encre), ERREUR FRÉQUENTE (orange), À TOI ! (jaune), À RETENIR (encre) ; à prévoir : DÉMONSTRATION, EXEMPLE 1/2/3, TYPE EXAMEN | balayage |
| **Trame de points** | fond calme des cases de personnages | fixe |
| **Lignes de concentration** | révélation, moment clé (lancer, univers qui rétrécit) | vibrent 12 fois par seconde |
| **Bulle** | réaction ou résumé d'un personnage | saute (léger rebond) + petit « pop » sonore |
| **Cartouche** | énoncé, définition en mots, narration | glisse |
| **Onomatopée** | au plus une par page : TOC !, ZOOM !, TADAM ! | tampon (grossit puis se pose) |
| **Tampon FAUX !** | erreur fréquente, toujours suivi de la correction | tampon + bruit sourd |
| **Carte jaune** | résultat final d'un calcul | tampon + carillon |
| **Transition** | entre deux pages | coup de pinceau oblique encre et or + souffle |
| **Caméra** | léger zoom continu (+1,8 %) sur chaque page | continu |

## 5. Du format étudiant aux pages

| Format étudiant | Page manga |
|---|---|
| Question ou situation (20 à 30 s) | Lina face au problème, lignes de concentration, cartouche de la question |
| Définition formelle | Bandeau DÉFINITION, formule sur carte jaune, lecture en mots, Cubo qui montre |
| Intuition | Animation de l'objet mathématique (ici : l'univers Ω qui rétrécit à B) |
| Démonstration | Bandeau DÉMONSTRATION, une ligne par étape, Cubo justifie chaque passage |
| Exemple résolu | Une ligne de calcul par phrase de la voix, résultat sur carte jaune, vérification par Lina |
| Erreur fréquente | Lina propose la mauvaise réponse, tampon FAUX !, explication, correction |
| Exercice | Bandeau À TOI !, énoncé, Cubo « Pause ! », compte à rebours, correction ligne à ligne |
| À retenir, clôture | Formule encadrée, phrase-méthode, question au public, logo officiel sur la dernière page |

## 6. Technique

- Code : `production/lmec/manga/` dans le moteur `lmec` (DEC-039) : `encre.py` (bulles, cartouches,
  bandeaux, dés, tampons), `scene.py` (plans, animation, audio, sous-titres), `pages.py` (types de pages),
  `production.py` (fiche, voix, sorties), `decoupe.py` (sprites). `produire.py` reconnaît une fiche
  `type_fiche: manga` et lui confie la production ; les autres fiches ne changent pas.
- Voix : `tts.yaml`, `fournisseur_par_langue` (Chatterbox en français et en anglais), comme les autres vidéos ;
  `--voix` ou `LMEC_TTS` pour un essai. Une phrase par synthèse, cache `.cache-tts` partagé. Coupure
  seulement après « . ! ? … », jamais après « : » ou « ; », et un morceau de moins de 4 mots est lu avec le
  suivant : Chatterbox prononçait mal un morceau très court ou commençant en minuscule (« À retenir : » puis
  « la probabilité… », vidéo FR du 12/12/2026, 2 min 39). Le chargement de la fiche refuse un morceau qui
  commencerait en minuscule. `LMEC_CHATTERBOX_DEVICE=cuda` (ou `auto`) fait tourner Chatterbox sur une carte
  graphique NVIDIA ; carnet d'essai Kaggle : `outils/kaggle/rendu-carte-graphique.ipynb`.
- Synchronisation : chaque élément apparaît à un instant exprimé **en répliques de voix** ; la page suit la
  voix quelle que soit la durée réelle de la synthèse.
- Sorties, dans `sortie/<id>/<langue>/` : `video.mp4` 1920 × 1080 à 30 i/s avec voix et bruitages,
  `narration.wav`, `sous-titres.srt`, `script-voix-off.txt`, `miniature.jpg`, `metadonnees.json`,
  `planche-controle.jpg` (une image toutes les 4 s) ; `rapport-qc.md` à la racine de la fiche.
- Contrôles bloquants au chargement : pages construites dans chaque langue avec le même nombre de
  répliques, dernière page « retenir », chaque nombre recalculé (`verifier`), aucun caractère absent des
  polices BD (« ∩ », « ∣ »… vont dans les formules). Mode final : fiche validée par JG et voix publiable.
- Coût : 0 €. Polices libres, voix Chatterbox locale, rendu Pillow + ffmpeg.
- Logo : dernière page seulement, variante sombre sur le fond clair (`logo.sur_fond_clair`), fichier
  officiel de la langue redimensionné proportionnellement.

Limites actuelles : pas de mouvement des lèvres ; une seule voix (narrateur) ; format 16:9 seulement ;
types de pages DÉMONSTRATION et décors (marché, arrêt de bus…) encore à ajouter.

## 7. Fiche manga

```yaml
id: 2026-12-manga-proba-conditionnelle      # = nom du fichier
type_fiche: manga
langues: [fr, en]
validation: {statut: brouillon}             # « valide » + valide_par + date : seulement après JG
editions:
  fr: {titre: "…", miniature: "…", description: "…", hashtags: ["#…"]}
  en: {…}
pages:
  - type: definition                        # question | definition | univers | calcul | erreur | exercice | retenir
    voix: {fr: ["réplique 1", "réplique 2"], en: ["line 1", "line 2"]}
    hypotheses: {fr: "Soient A et B…", en: "Let A and B…"}
    formule: 'P(A\mid B)=\dfrac{P(A\cap B)}{P(B)}'   # neutre, ou {fr: …, en: …} (virgule décimale)
verifier:
  - {expression: "(1/6) / (1/2)", attendu: 0.333333333, tolerance: 0.000001, libelle: "…"}
```

Champs par type de page (les instants `a: [réplique, fraction]` sont facultatifs) :

| Type | Répliques | Champs |
|---|---|---|
| `question` | situation, information, question | `de`, `onomatopee`, `bulle_cubo`, `cartouche` |
| `definition` | hypothèses, formule | `sous_titre`, `hypotheses`, `formule`, `lecture`, `bulle` |
| `univers` | restriction, nouvel univers | `omega`, `garde`, `cible`, `etiquette_omega`, `etiquette_b`, `bulle`, `cartouche` |
| `calcul` | une par ligne, puis vérification | `titre`, `sous_titre`, `cartouche`, `lignes` (`tex`, `a`, `largeur`), `resultat` (`tex`, `a`, `largeur` de la carte, 380 par défaut ; trop large, elle passe sous la dernière ligne), `verification` |
| `erreur` | mauvaise réponse, correction | `titre`, `bulle`, `faux`, `explication`, `cartouche`, `correction` |
| `exercice` | énoncé (suivi de la pause), puis correction | `sous_titre`, `pause`, `enonce`, `donnees`, `lignes`, `resultat` |
| `retenir` | résumé, question au public et appel à l'action | `formule`, `phrase`, `bulle` |
| `tableau` | construction ligne par ligne, puis surlignages | `colonnes`, `lignes`, `surligne` ([{`ligne`, `colonne` ou `cellule`}, `etiquette`, `a`, `fin`]), `somme` ({`colonne`, `tex`, `a`}), `cartouche`, `bulle`, `perso`, `pause` (secondes de compte à rebours après l'énoncé, pour un exercice) |
| `ensembles` | une par disque, puis l'échantillon | `disques` ([{`etiquette`, `a`}], du plus grand au plus petit), `points`, `echantillon`, `exclus`, `a_echantillon`, `a_exclus`, `cartouche`, `bulle` |
| `tri` | réparties entre les cartes | `cases` (2 à 4), `cartes` ([{`texte`, `case`, `a`}]), `bulle`, `perso` |
| `escalier` | 0 présentation, puis une par marche | `marches` ([{`nom`, `operation`, `resume`, `a`}]), `bulle` |
| `regles` | 0 repères, puis une par ligne de calcul | `regles` ([{`nom`, `valeurs`, `a`}], valeurs de même rang alignées), `reperes` ([{`rang`, `a`}]), `lignes`, `resultat`, `bulle` |
| `codage` | 1er codage, puis 2e codage (`a_codage2`) | `groupes` (2, [{`nom`, `valeurs`}]), `codages` (2, croissants) ; moyennes, médianes et inversion calculées par le moteur |
| `qcm` | énoncé (suivi de la pause), une par réponse barrée, puis la bonne | `enonce`, `choix` (2 à 5), `bonne`, `barrer` ([{`choix`, `a`}]), `pause`, `a_bonne`, `taille` (corps des choix, 36 par défaut ; 56 conseillé avec trois choix courts), `lignes` (calcul de la correction, à droite des choix ; `ecriture: main` possible) |
| `vecto` | une par étape de l'animation (ou `etapes`) | `animation`, `donnees` (textes {fr, en} admis), `etapes` ([[réplique, fraction], …]), `perso`, `bulle`, `a_bulle`, `cartouche`, `a_cartouche`, `pleine` ; voir « Pages vectorielles » ci-dessous |
| `demonstration` | énoncé, puis une par ligne | `enonce`, `lignes` ([{`tex` ou `texte`, `a`, `encadre`, `couleur`, `retrait`, `taille`, `largeur`}]), `croquis` ([{`forme`: axes, courbe (`points`), segment ou fleche (`de`, `vers`, `pointille`), cercle (`centre`, `rayon`, `plein`), texte (`texte`, `position`), formule (`tex`, `position`) ; `couleur` blanc, jaune, orange, bleu ; `a`}], coordonnées 0 à 100), `largeur_croquis`, `but`, `termes`, et par ligne `deja`, `note`, `barre` (voir « Suivre le raisonnement »), `pose_finale`, `perso`, `bulle`, `a_bulle` ; voir « Écrit à la main » ci-dessous |

Commande : `python production/produire.py contenus/fiches/<fiche>.yaml` (aperçu), comme toute fiche.

### Pages vectorielles (`vecto`, DEC-059, DEC-061, DEC-062)

Graphiques, formules et figures tracés trait par trait par Manim, à l'intérieur de la grande case d'une page manga
(bandeau, Cubo ou Lina, bulle et cartouche restent dessinés par le moteur). Chaque étape de l'animation démarre
exactement sur son instant de voix. À n'employer que là où le mouvement fait comprendre (DEC-061) ou rend
mieux qu'une image fixe (DEC-062), jamais pour décorer.

| `animation` | Ce qu'elle montre | Étapes | `donnees` |
|---|---|---|---|
| `axe_tronque` | barres sur un axe qui ne part pas de zéro, puis l'axe qui redescend à zéro | 3 (5 avec `vers_zero`) | `abscisses`, `valeurs`, `tronque` {min, max, pas}, `vers_zero` {min: 0, max, pas} |
| `double_echelle` | deux séries sur deux axes, croisement trompeur, puis passage en indice base 100 | 3 (5 avec `indice`) | `abscisses`, `gauche`/`droite` {valeurs, min, max, pas, nom}, `indice` {min, max, pas} |
| `surface` | valeur × k dessinée en carré au côté × k (aire × k²), puis le carré juste (côté × racine de k) | 3 | `valeurs` [v, k·v], `etiquettes`, `unite` |
| `puissances_10` | la virgule saute de chiffre en chiffre, compteur de puissance, zéros inutiles grisés | nombres + 1 | `nombres` (1 ou 2, texte, point décimal) |
| `somme` | Σ développée terme à terme, valeurs, total, moyenne | 4 | `valeurs`, `nom`, `resultat`, `taille` |
| `ecarts_moyenne` | preuve en image : écarts au-dessus et au-dessous de la moyenne empilés, somme nulle | 4 | `valeurs`, `nom` |
| `fraction_grille` | b cases dont a colorées, regroupées par le pgcd, fraction simplifiée, décimal et pourcentage | 4 | `numerateur`, `denominateur` |
| `histogramme` | table de fréquences, axes, barres une à une, polygone, forme de la distribution | 4 | `bornes`, `effectifs`, `forme` |
| `evenements` | univers en jetons, A colorié, B cerclé, puis contraire, intersection, union (parties calculées par le moteur) | 3 + opérations | `issues`, `A`, `B`, `nom_A`, `nom_B`, `operations` (parmi `contraire_A`, `contraire_B`, `inter`, `union`) |
| `deux_des` | les 36 couples de deux dés (somme dans chaque case), les cases de l'événement une à une, P = k/36 simplifiée ; avec `contraire`, les autres cases et 1 − P | 3 (4 avec `contraire`) | `condition` (`somme`, `somme_min`, `somme_max` ou `double`), `nom`, `contraire` |
| `frequence` | fréquence de pile au fil de n lancers simulés (graine fixe, échelle logarithmique) : les 10 premiers lancers, puis la stabilisation près de p | 4 | `p`, `n`, `graine` (164 : 7 piles sur 10, 498 sur 1 000) |
| `quantiles_rangs` | valeurs en désordre qui se rangent, rangs, puis chaque quantile lu à son rang (n × p arrondi au-dessus, ou moyenne de deux voisines si n × p est entier) | 2 + nombre de quantiles | `valeurs` (4 à 15), `quantiles` [{`ordre`, `nom`}] (1 à 3) |
| `quantile_cumule` | polygone des fréquences cumulées, lecture d'un quantile, interpolation dans la classe | 4 | `bornes`, `effectifs`, `ordre`, `nom`, `unite`, `decimales` |
| `dispersion` | étendue et écart interquartile d'une série ; avec `glisse`, la plus grande valeur s'éloigne : l'étendue s'étire, l'écart interquartile ne bouge pas | 3 (4 avec `glisse`) | `valeurs`, `glisse`, `axe` {min, max, pas}, `unite` |
| `nuage_points` | nuage de points tracé un à un (lecture d'un point avec `repere`), puis à la demande : point moyen G, contour du nuage ou courbe avec sa lecture, coefficient de corrélation calculé | 2, plus 1 par option | `points` [[x, y]], `axe_x`, `axe_y`, `nom_x`, `nom_y`, `repere`, `moyen`, `sens` {`forme`: allonge ou courbe, `texte`}, `r` |
| `covariance_rectangles` | quartiers autour du point moyen, rectangles d'aire signée, somme des produits et covariance (division par n) | 4 | `points` (4 à 6), `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `correlation_curseur` | un même nuage se resserre ou bascule quand r change, avec un curseur de −1 à 1 (r exact à chaque instant) | nombre de valeurs (2 à 6) | `valeurs`, `textes` |
| `point_isole` | le dernier point s'éloigne et r est recalculé en direct | 3 | `points`, `vers` [x, y], `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `boite_moustaches` | une série : points, boîte, limites à 1,5 écart interquartile, moustaches et valeurs atypiques ; deux séries : boîtes comparées sur le même axe | 4 (3 avec deux séries) | `series` [{`nom`, `valeurs`}], `axe`, `unite` |
| `masquage` | une valeur s'éloigne : la moyenne et le seuil « moyenne + 3 écarts-types » reculent devant elle, les limites à 1,5 écart interquartile restent fixes ; plafond du score z, racine de n − 1 | 4 | `valeurs`, `depart`, `arrivee`, `axe`, `unite` |
| `correction_valeur` | une valeur fausse revient à sa place : la barre de la moyenne suit, celle de la médiane résiste | 4 | `valeurs` (les autres), `fausse`, `juste`, `axe` (dès 0), `unite` |
| `boites_groupes` | deux à quatre boîtes à moustaches sur le même axe, moyennes en losanges, médianes et écarts interquartiles en colonne | nombre de séries + 1 (+ 1 avec `moyennes`) | `series` [{`nom`, `valeurs`}], `moyennes`, `axe`, `unite` |
| `taylor_approche` | une fonction et ses polynômes de Taylor en 0, qui la suivent de plus en plus loin | nombre d'ordres + 2 | `fonction` (exp ou ln1p), `ordres` croissants, `x`, `loin`, `axe_x`, `axe_y` |
| `aire_rectangles` | aire sous x², de 0 à `b`, par des rectangles de plus en plus fins | nombre de `n` + 2 | `b`, `n` (2 à 4 valeurs, de 2 à 60) |
| `aire_substitution` | changement de variable u = x² : chaque bande d'aire se retrouve, égale, en u | 4 | `b`, `bandes` |
| `domaine_tranches` | triangle 0 ≤ y ≤ x ≤ `c` balayé dans les deux ordres d'intégration | 4 | `c` |
| `loi_jointe` | loi d'un couple (X, Y) : support construit inégalité par inégalité (frontière stricte en pointillé orange, incluse en trait plein), points tests, tranche or qui donne la marginale de X et trace sa courbe, contrôle de la masse, événement en or et sa probabilité, puis l'autre ordre d'intégration avec ses coupures (DEC-133, DEC-134) ; tout est recalculé en fractions exactes (`jointes_calcul.py`), la fiche n'écrit aucun résultat | 3, plus 1 par option (`points`, `evenement`, `deux_ordres`) | `densite` (polynôme en x et y : "6x", "24xy"), `support` ("0 < x < y < 1", ou inégalités séparées par des virgules ; convexe et borné), `points` (au plus 3), `evenement` ("x + y < 1"), `nom_evenement`, `deux_ordres` (vrai par défaut avec un événement), `tex_densite`, `tex_marginale` |
| `jacobien_grille` | grille déformée par une application linéaire ; le carré unité devient un parallélogramme | 4 | `matrice` [[a, b], [c, d]], `axe_x`, `axe_y` |
| `cases_polaires` | cases (r, θ) égales qui deviennent des cases d'aire r dr dθ | 4 | `rayon` |
| `cloche_aire` | aire sous exp(-x²/2), compteur, puis division par √2π | 4 | aucune |
| `carres_ecarts` | chaque écart à la moyenne devient un vrai carré ; le carré moyen est la variance, son côté l'écart-type (division par n) | 5 | `valeurs` (2 à 6), `unite` |
| `bandes_ecart_type` | une ou deux séries sur le même axe, avec la bande « moyenne plus ou moins un écart-type » | 1 + nombre de séries | `series` [{`nom`, `valeurs`}], `axe`, `unite` |
| `changement_unite` | x, x + b et a·x sur le même axe : l'écart-type ne bouge pas, puis est multiplié | 3 | `valeurs`, `plus`, `fois`, `axe`, `unite` |
| `echantillons_n1` | les neuf échantillons de deux valeurs d'une population de trois : diviser par n donne trop petit, par n − 1 redonne la variance | 4 | `population` (3 valeurs) |
| `score_z` | une ou deux valeurs placées sur l'axe de leur série, dont les graduations deviennent des scores z | 2 par série | `series` [{`nom`, `moyenne`, `ecart`, `valeur`, `etiquette`}], `gagnant` |
| `portefeuille` | n contrats en 100 cases, p % de cases sinistrées, n × p sinistres attendus, coût attendu, puis prime pure p × C (ou p × (C − d) avec une franchise) | 4 | `contrats` (multiple de 100), `probabilite` (pour cent entier), `cout`, `franchise` |
| `croissance` | un capital placé n années : barres bleues de l'intérêt simple C(1 + i t), puis barres or de l'intérêt composé C(1 + i)^t à côté, année par année, puis l'écart final (les intérêts des intérêts) | 4 | `capital`, `taux` (pour cent), `annees` (2 à 10) |
| `actualisation` | des montants futurs sur une frise, chacun ramené à la date 0 par une flèche « × v^t » (v = 1/(1 + i)), puis la somme des valeurs actuelles | 4 | `taux` (pour cent), `flux` (1 à 5 couples [date de 0 à 10, montant], dates croissantes) |
| `fractionnement` | un même taux nominal capitalisé m fois par an : un escalier du facteur (1 + i^(m)/m)^k sur un an par valeur de m, le taux effectif obtenu à droite, puis la limite continue e^(i^(m)) en pointillé | 2 + nombre de m | `taux` (nominal, pour cent), `frequences` (1 à 4 entiers croissants de 1 à 365) |
| `perpetuite` | un montant versé chaque année pour toujours (croissant au taux g si donné) : barres des valeurs actuelles cumulées année après année, qui s'approchent de la limite C/(i − g) en pointillé, puis la formule et la valeur | 3 | `montant`, `taux` (pour cent), `annees` (10 à 80 barres), `croissance` (pour cent, facultatif, < taux) |
| `amortissement` | un prêt remboursé par échéances constantes P : chaque barre (hauteur P) se partage entre les intérêts, qui diminuent, et le capital remboursé, qui augmente ; puis le total des intérêts n P − L | 4 | `capital`, `taux` (pour cent), `annees` (2 à 12) |
| `prix_rendement` | le prix d'une obligation en fonction du rendement : courbe décroissante et convexe, ligne du pair, points aux rendements donnés (prime au-dessus, décote en dessous), puis la tangente au premier point (duration) | 4 | `nominal`, `coupon` (pour cent du nominal), `annees`, `rendements` (1 à 3 taux croissants, pour cent) |
| `arbre_bayes` | arbre de probabilités à deux niveaux : branches des classes de risque (poids a priori), puis de l'événement (taux par classe et complément) ; produits sur les feuilles de l'événement, probabilité totale, puis formule de Bayes pour une classe (carte or) | 4 | `classes` (2 ou 3, chacune `nom` traduit, `court` une lettre, `poids` et `taux` en pour cent ; poids de somme 100), `evenement` (traduit), `cible` (indice de la classe, 0 par défaut) |
| `binomiale_poisson` | `n` (entier), `p` (en %), `kmax` (2 à 8, défaut 5) | 4 : axes ; barres de la binomiale (n, p) et sa formule ; barres de la Poisson de même moyenne λ = n p ; halo sur k = 0 et carte P(au moins 1) des deux lois avec leur écart |
| `densite_survie` | `moyenne` (exponentielle), `seuil`, `xmax` (défaut 4 × moyenne) ; `pareto` {`theta`, `alpha` > 1} et `seuil_queue`, ou `niveau` (quantile, en %) | 4 avec Pareto : axes et densité exponentielle ; aire au-delà du seuil = probabilité de dépassement ; densité de Pareto et sa queue ; carte de comparaison loin dans la queue. 3 sans Pareto : axes ; aire ; ligne et carte du quantile |
| `schema_causal` | X et Y corrélés, flèche directe mise en doute, cause commune Z, flèche barrée | 4 | `x`, `y`, `z` (noms), `lien` |
| `facteur_confusion` | nuage corrélé, puis coloré selon un troisième facteur : r dans chaque groupe | 4 | `groupes` (2, [{`nom`, `x`, `y`}]), `tous`, `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `moindres_carres` | droite d'essai qui pivote autour du point moyen, vrais carrés des résidus, somme tracée en parabole selon la pente, meilleure droite | 5 | `x`, `y`, `essai` (pente), `axe_pente`, `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `droite_prediction` | droite des moindres carrés, prédiction lue sur la droite ; avec `extrapoler`, prédiction hors de la zone des données | 2 (3 avec `extrapoler`) | `x`, `y`, `predire`, `extrapoler`, `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `nettoyer_table` | un tableau brut nettoyé sous les yeux de l'élève : ligne copiée barrée, valeur impossible corrigée, ligne incomplète grisée, avec le compte des lignes à droite | 5 | `colonnes`, `lignes`, `doublon` [rang de l'original, rang de la copie], `corriger` {`ligne`, `colonne`, `valeur`}, `manquante` (rang) |
| `groupes_sur_droite` | deux groupes sur la même droite des moindres carrés : points moyens, écart brut, part liée à x (escalier a × écart des x), puis ce qui reste | 4 | `groupes` (2, [{`nom`, `x`, `y`}]), `titre_part`, `axe_x`, `axe_y`, `nom_x`, `nom_y` |
| `erreur_standard_n` | la cloche des moyennes se resserre quand n grandit, pendant qu'un point descend la courbe σ/√n ; calcul de chaque erreur standard (hauteur de la cloche adoucie par une racine pour rester lisible) | nombre de tailles | `mu`, `sigma`, `tailles` (2 à 4, croissantes), `axe_x`, `axe_n` et `axe_es` (dès 0), `nom_x` |
| `sondages_repetes` | le même sondage recommencé : un intervalle à 95 % par sondage, bleu s'il touche la vraie valeur, orange sinon, puis le décompte | 4 | `p`, `n`, `oui` (5 à 24 nombres de oui), `axe` (en pour cent) ; facultatifs : `nom` (nom de l'axe), `unite` (« portefeuille »… à la place de « sondage ») |
| `marge_sondage` | un résultat et sa marge à 95 % face à un seuil, pour des tailles croissantes : trancher ou non | 1 + nombre de tailles | `p`, `tailles` (2 ou 3), `seuil` (en pour cent), `axe`, `nom` |
| `variance_proportion` | parabole p × (1 − p), lectures, sommet 1/4 en p = 1/2 | 3 | `lectures` (1 à 3 valeurs de p) |
| `redressement` | non-réponse : personnes tirées en points, absents grisés, résultat brut, réponses qui grossissent ou rétrécissent selon leur poids, résultat redressé, puis réponses des absents | 6 | `groupes` (2, [{`nom`, `contactes`, `repondants`, `oui`, `oui_absents`}], en points), `personnes_par_point`, `legende_oui` |
| `calage` | calage itératif (raking) d'un tableau 2 × 2 sur ses deux marges : facteurs, effectifs, totaux, et le plus grand écart à une cible après chaque passage | 5 | `table`, `cibles_lignes`, `cibles_colonnes` (même somme que le tableau), `noms_lignes`, `noms_colonnes`, `cycles` (2 ou 3) |
| `taille_efficace` | n / (1 + (m − 1) ρ) selon la taille m des grappes, lecture d'un point, réponses « perdues » grisées | 4 | `n`, `taille_grappe`, `rho`, `axe_m` {max, pas} |
| `jackknife` | une grappe retirée à la fois : moyenne des autres, écart, carré, puis variance et erreur standard | 4 | `valeurs` (3 à 6 grappes de même taille), `noms`, `axe` (dès 0) |
| `grands_nombres` | `probabilite` (en %), `cout`, `n` (100, 1 000, 10 000 ou 100 000), `graine` (défaut 7) | 4 : axes (abscisse logarithmique) et ligne p c ; coût moyen par contrat observé quand on ajoute les contrats un à un ; entonnoir p c ± 2 sigma / racine de n ; carte des écarts-types de la moyenne |
| `carres_normales` | des valeurs normales centrées réduites, le carré géométrique construit sur chacune, puis leur somme : une valeur du khi-deux | 4 | `valeurs` (2 à 4, entre −2,5 et 2,5) |
| `simulation_loi` | une loi fabriquée à partir de tirages normaux : l'histogramme se remplit, puis la densité exacte se pose dessus | 4 | `loi` (khi2, student, fisher), `ddl` ([k] ou [k1, k2]), `n` (200 à 20 000), `graine`, `axe`, `classes` |
| `famille_lois` | la densité se déforme quand les degrés de liberté changent, avec espérance et variance ; pour Student, la loi normale en gris et l'aire des queues au-delà de c | un par jeu de degrés | `loi`, `ddl` (2 à 6 listes), `axe`, `ymax`, `montrer` (« moments » ou c) |
| `lecture_quantile` | la case de la table s'allume (ligne et colonne), le quantile se place sur la courbe avec l'aire restante, puis la valeur calculée | 3 (4 avec `observe`) | `loi`, `ddl`, `ordre`, `lignes`, `colonnes` (ordres, ou k1 pour Fisher), `axe`, `bilateral`, `observe` {`valeur`, `nom`} |
| `khi2_effectifs` | test du khi-deux : barres observées (grises) et attendues (bleues) par classe, contributions (O − E)² ÷ E une à une et leur somme, puis la décision face au seuil | 4 | `classes` (2 à 6), `observes`, `attendus` (chacun ≥ 5, mêmes totaux), `ddl`, `seuil` ; facultatifs : `nom`, `nom_en` (axe) |
| `ecart_ks` | test de Kolmogorov-Smirnov : courbe de répartition exponentielle, escalier empirique, plus grand écart D marqué, puis la décision | 4 | `valeurs` (3 à 30 montants), `theta`, `seuil` (entre 0 et 1) ; facultatifs : `xmax`, `nom`, `nom_en` |
| `qq_plot` | QQ-plot exponentiel : diagonale et formule des quantiles, points, puis le plus petit et le plus grand points cerclés avec leurs valeurs | 3 | `valeurs` (3 à 30 montants), `theta` ; facultatif : `max` (borne des axes) |
| `table_survie` | courbe des survivants d'une table de Makeham, deux hauteurs l(x) et l(x + t), leur rapport (probabilité de survie), puis l'écart (décès) et la probabilité de décès | 4 | `k`, `s`, `g`, `c` (l(x) = k × s^x × g^(c^x)), `omega`, `age`, `duree` |
| `force_mortalite` | force de mortalité de Makeham A + B × c^x : courbe, constante A en pointillé, trois doublements de la partie de Gompertz (ln 2 ÷ ln c), lectures à des âges donnés | 4 | `A`, `B`, `c`, `xmax` ; facultatif : `xmin` (20 par défaut), `ages` (1 à 3) |
| `esperance_aire` | espérance de vie d'une petite table : probabilités de survie en points, barres d'un an dont la somme est e(x), ligne brisée des décès uniformes et triangles d'un demi-an, carte e̊(x) = e(x) + 1/2 | 4 | `l` (3 à 9 survivants décroissants jusqu'à 0) ; facultatif : `age` |
| `capital_differe` | capital différé sur un groupe : 100 points d'assurés, les décédés grisés, les survivants touchent le capital à la date n, flèche d'actualisation × vⁿ vers aujourd'hui, puis la carte ₙEₓ = vⁿ × ₙpₓ par assuré | 4 | `assures` (multiple de 100), `survie`, `taux` (%), `duree`, `age` ; facultatif : `montant` |
| `flux_deces` | paiements possibles d'une assurance décès sur une petite table : frise des dates, barres ₖ\|qₓ, barres actualisées × vᵏ⁺¹ et lignes de calcul, somme (temporaire ou vie entière) ; avec `mixte`, barre de survie au terme, capital différé et mixte | 4 (5 avec `mixte`) | `l` (3 à 7 survivants décroissants), `taux` (%) ; facultatifs : `duree`, `age`, `mixte` |
| `sensibilite_taux` | vie entière Aₓ selon le taux technique (table de Makeham) : limite 1 à taux nul, courbe décroissante, points aux taux donnés, hausse relative de la prime | 4 | `k`, `s`, `g`, `c`, `omega`, `age`, `taux` (2 ou 3 taux en %) ; facultatif : `tmax` (6 par défaut) |
| `rente_barres` | rente viagère due sur une petite table : frise des dates, barres de survie ₖpₓ (somme 1 + e), barres actualisées × vᵏ et lignes de calcul, somme äₓ ; avec `differe`, les barres à partir de n grisées, accolade « rente différée », äₓ:ₙ et ₙ\|äₓ = ₙEₓ × äₓ₊ₙ | 4 (5 avec `differe`) | `l` (3 à 7 survivants décroissants jusqu'à 0), `taux` (%) ; facultatifs : `age`, `differe` (1 à nombre de paiements − 1) |
| `balance_duration` | duration de Macaulay comme point d'équilibre : frise des dates, barres grises des flux, barres dorées des valeurs actuelles et lignes t × VA, prix P ; pivot qui glisse du milieu des dates à D = Σ t × VA ÷ P ; avec `choc`, le taux monte, les barres lointaines rapetissent davantage et le pivot recule | 3 (4 avec `choc`) | `flux` (1 à 8 paires [date de 1 à 30, montant]), `taux` (%) ; facultatif : `choc` (points, 0 à 5) |
| `approx_convexite` | prix d'une suite de flux selon le taux : courbe exacte, tangente (duration seule) et parabole en tirets (duration + convexité) ; aux taux ± choc, les trois points sur une même verticale et les trois variations (duration seule, + convexité, exact) | 4 | `flux` (1 à 8 paires [date de 1 à 30, montant]), `taux` (%), `choc` (points, 1,6 × choc < taux) |
| `surplus_redington` | immunisation : en haut, valeur des actifs (or) et du passif (bleu) selon le taux, qui se touchent au taux initial ; en bas, surplus S(i) = A − L, nul avec une tangente horizontale au taux initial, positif de part et d'autre ; surplus chiffrés aux deux bords | 3 | `actifs`, `passifs` (1 à 8 paires [date de 1 à 30, montant]), `taux` (%), `ecart` (points, inférieur au taux) |
| `swap_jambes` | swap de taux : taux spot en points gris, taux à terme f(t) en barres bleues, taux du swap R = (1 − vₙ) ÷ Σ vₜ en tirets dorés, puis écarts f(t) − R reçus par le payeur du fixe (rouges s'ils sont négatifs) | 4 | `spots` (2 à 6 taux en %, années 1 à n) |
| `composantes_taux` | ce qui fait un taux : pour 1 à 4 titres, une barre empilée qui se construit composante par composante (taux réel gris, inflation bleue, défaut rouge, liquidité or, prime d'échéance encre), tranches chiffrées, légende à droite, taux total au-dessus de chaque barre à la dernière étape | une par composante présente (2 à 5) | `titres` (1 à 4 : `nom` texte ou {fr, en}, et `reel`, `inflation`, `defaut`, `liquidite`, `terme` en points de %) |
| `degres_liberte` | des écarts de somme nulle : tous libres sauf le dernier, imposé ; n − 1 degrés de liberté | 4 | `ecarts` (3 à 7 entiers de somme nulle) |
| `arbre_lois` | de la loi normale au khi-deux, à Student et à Fisher, puis T² et F(1 ; k) | 5 | aucune |
| `plans_tirage` | une petite ville de 10 blocs rangés par zone ; un même nombre d'individus tiré au hasard partout, puis dans chaque zone (strates), puis par blocs entiers (grappes), avec le compte par zone | 4 | `zones` (2 ou 3, [{`nom`, `blocs`}], 10 blocs en tout), `par_bloc` (8, 10 ou 12), `n`, `graine` |
| `variance_strates` | la variance totale coupée en deux (dans et entre les strates) ; le plan proportionnel efface la seconde part, Neyman réduit la première | 4 | `strates` [{`poids`, `moyenne`, `ecart`}], `n` |
| `effet_grappe` | m grappes colorées selon leur réponse : quand la corrélation intra-grappe change, les couleurs se mélangent ou se regroupent ; taille efficace n / (1 + (b − 1) rho) | 1 + nombre de `rhos` | `m` (6, 8 ou 10), `b` (4 à 25), `rhos` (1 à 4), `graine` |
| `poids_echantillon` | un échantillon déformé reprend la forme de la population grâce aux poids N / n, et la moyenne glisse vers sa vraie place | 4 | `strates` (2 ou 3, [{`nom`, `N`, `n`, `moyenne`}]), `axe`, `unite` |
| `charge_totale` | `frequence` (moyenne de Poisson, 1 à 200), `exponentielle` (moyenne de la sévérité) ou `valeurs` et `probabilites`, `seuil`, `simulations` (défaut 4 000), `graine` (défaut 5) | 4 : histogramme de la charge totale sur des années simulées ; E[S] et écart-type ; courbe normale de même moyenne et variance ; aire au-delà du seuil et carte z, probabilité normale et fréquence simulée |
| `franchise_plafond` | `moyenne` (exponentielle), `franchise`, `plafond` (facultatif, plus grand que la franchise), `frequence` (facultative), `xmax` | 4 avec plafond, 3 sans : courbe de survie et aire totale = E[X] ; franchise : aire payée E[(X − d)+] = θ × e^(−d/θ) et part de l'assuré ; plafond : queue au-delà de u retirée ; carte du taux d'élimination et de la prime pure |
| `ajustement_moments` | `valeurs` (5 à 80 montants), `classe` (largeur des classes), `xmax` | 4 : histogramme en densité, montants posés sur l'axe, moyenne et variance (division par n) ; exponentielle de même moyenne et écart-type qui ne colle pas ; loi gamma par la méthode des moments (θ = variance ÷ moyenne, α = moyenne² ÷ variance) ; carte de contrôle α × θ = moyenne, α × θ² = variance |
| `vraisemblance` | `valeurs` (3 à 200 montants), `theta_min`, `theta_max`, `comparer` (facultatif, 2 à 20) | 3 (4 avec `comparer`) : log-vraisemblance d'une exponentielle ℓ(θ) = −n × ln θ − Σx ÷ θ ; dérivée et tangentes (pente positive, négative) ; tangente horizontale au sommet θ̂ = x̄ et carte ; courbe d'un échantillon `comparer` fois plus grand, ramenée au même sommet, plus pointue (information de Fisher) |
| `secante_tangente` | la corde qui devient tangente : h diminue, une ligne de tableau par pente, puis la limite | 4 | `coefs` (polynôme, terme constant d'abord), `a`, `pas` (2 à 5 valeurs de h décroissantes), `variable`, `nom`, `x`, `y`, `nom_x`, `nom_y` |
| `pente_courbe` | la tangente glisse sur la courbe, sa pente se trace à côté : la fonction dérivée | 4 | `coefs`, `arrets` (3 abscisses), `derivee` (formule), `x`, `y`, `y_pente` |
| `aire_produit` | la règle du produit : un rectangle u × v dont les côtés grandissent, le coin qui disparaît | 4 | aucune |
| `chaine_facteurs` | la composée : un petit écart agrandi deux fois, les facteurs se multiplient | 4 | `etiquettes` (3 formules), `pas`, `facteurs` (2, produit au plus 12), `noms` (2 formules) |
| `approximation_tangente` | prix C(1 + i)^(−n) et sa tangente : très bonne pour un petit écart de taux, mauvaise pour un grand | 4 | `capital`, `annees`, `taux`, `petit`, `grand` (en points de pourcentage), `x`, `y`, `nom_x`, `nom_y` |
| `chaine_evolutions` | une série, le coefficient multiplicateur de chaque période, leur produit, puis le chemin à taux moyen constant (pointillé) qui relie les mêmes extrémités | 4 | `dates`, `valeurs` (3 à 5), `axe` {min, max, pas}, `nom` |
| `indices_base` | deux séries en indice base 100, puis la base glisse vers une autre date : les courbes bougent, l'évolution entre deux dates ne change pas | 4 | `dates`, `series` (2, [{`nom`, `valeurs`}]), `axe`, `nouvelle_base` (rang), `serie_lue` (0 ou 1) |
| `panier_prix` | coût d'un panier en barres empilées : mêmes quantités aux deux prix (Laspeyres), puis quantités récentes (Paasche) | 3 (4 avec `q1`) | `dates` (2), `biens` (2 à 4, [{`nom`, `p0`, `p1`, `q0`, `q1`}]) |
| `moyenne_mobile` | une fenêtre glisse sur la série et laisse un point à chaque arrêt ; ordre pair : moyenne centrée, bords pour moitié ; dates sans moyenne marquées « ? » | 4 | `dates`, `valeurs` (16 au plus), `ordre` (2 à 7), `axe`, `nom`, `fin` (carte finale) |
| `mosaique` | taux de deux groupes en mosaïque (largeur = part du groupe, hauteur = taux), puis mise à niveau de l'aire : le total est la moyenne pondérée ; deux panneaux pour montrer un paradoxe de Simpson | 3 | `groupes` (2), `panneaux` [{`nom`, `effectifs`, `favorables`}] (1 ou 2) |
| `simpson_droites` | taux total selon la part du second groupe : deux segments, un point par série à sa vraie répartition, puis les points glissent à la même répartition | 3 | `groupes` (2), `series` [{`nom`, `effectifs`, `favorables`}] (2), `part_commune`, `axe` {min, max, pas} |
| `droite_repere` | deux points placés, la droite, la pente en triangle, l'ordonnée à l'origine, l'équation | 4 | `points` [[x, y], [x, y]], `x`, `y` {min, max, pas}, `nom_x`, `nom_y` |
| `droites_pentes` | une droite pivote autour de b : pente positive, nulle, négative | nombre de pentes | `b`, `pentes` (2 ou 3), `x`, `y` |
| `croissances_comparees` | ajouter toujours autant (droite) contre multiplier toujours par autant (suite géométrique), points et tableau, premier rang de dépassement | 3 | `lineaire` {u0, r, nom}, `geometrique` {u0, q, nom}, `n`, `y`, `nom_x`, `nom_y`, `indice` |
| `somme_geometrique` | S, q fois S, termes qui s'annulent, résultat et formule générale | 4 | `q`, `n` |
| `factorielle` | arbre des ordres de trois objets, 3! = 6 | 4 | `objets` (3 lettres) |
| `nombre_e` | (1 + 1/n) puissance n en barres, et sa limite e | 4 | `parts` [1, 2, …] |
| `exp_ln` | courbe de l'exponentielle et son reflet, le logarithme népérien | 4 | aucune |
| `echelle_log` | suite géométrique sur échelle ordinaire, puis logarithmique où elle devient une droite | 4 | `u0`, `q`, `n`, `y`, `decades`, `nom_x`, `nom_y` |
| `parametre_statistique` | une population de points (paramètre p fixe), puis 2 ou 3 échantillons entourés tour à tour : la proportion observée bouge sur l'axe, p non | 1 + nombre d'échantillons | `nom`, `legende`, `caractere` (10 à 40 valeurs 0/1), `echantillons` (listes de rangs à partir de 0) |
| `tous_les_echantillons` | tous les échantillons de taille 2, leur moyenne ou leur maximum, puis les résultats empilés : distribution d'échantillonnage, probabilités et espérance | 4 | `valeurs` (3 à 5 entiers), `remise`, `statistique` (`moyenne` ou `maximum`) |
| `trois_distributions` | sur le même axe : la population, un échantillon, la loi exacte de la moyenne | 4 | `probas` (valeurs 0, 1, 2…), `effectifs` de l'échantillon, `nom` de l'axe |
| `taille_echantillon` | la loi exacte de la moyenne pour des tailles croissantes, et la probabilité d'être à `tolerance` près de la vraie moyenne | nombre de tailles | `probas`, `tailles` (2 à 4), `tolerance`, `nom` |
| `carre_complete` | x² + p x = k résolu avec des aires : le carré x², le rectangle p x coupé en deux et replié autour, le coin (p/2)² ajouté des deux côtés, puis l'équation (x + p/2)² = k + (p/2)² | 4 | `p` (entier pair positif), `k` (entier, k + (p/2)² carré parfait) |
| `paraboles_discriminant` | la parabole glisse vers le haut : discriminant positif, nul, négatif, donc deux, une, aucune solution | 3 | `a`, `b`, `c` (trois valeurs), `x` et `y` {min, max, pas} |
| `parabole_signe` | une inéquation du second degré lue sur la parabole : points d'intersection avec le seuil, partie de la courbe qui convient, projection sur l'axe, ensemble des solutions | 4 | `a`, `b`, `c`, `sens` (« >= » ou « <= »), `seuil` (0 par défaut), `x` et `y` {min, max, pas}, `nom_x`, `nom_y` |
| `rectangles_integrale` | l'aire sous une courbe encadrée par des rectangles de plus en plus fins, tableau des deux sommes, puis valeur exacte (f positive et monotone) | nombre de valeurs de `n` + 2 | `coefs` ([c0, c1, c2…] pour c0 + c1 × x + c2 × x²…), `a`, `b`, `n` (1 à 4 nombres de tranches), `tex`, `nom` (f(x) dans l'intégrale), `x` et `y` {min, max, pas} |
| `aire_signee` | l'aire au-dessus de l'axe compte en plus, au-dessous en moins, puis la somme | 4 | `coefs`, `a`, `b`, `zero` (racine de f), `tex`, `x`, `y`, `nom_x`, `nom_y` |
| `famille_primitives` | les primitives F + C décalées verticalement, tangentes parallèles, une condition F(0) fixe C | 4 | `coefs`, `constantes`, `condition` (l'une des constantes), `x_tangente`, `tex`, `tex_primitives`, `x`, `y` |
| `aire_accumulee` | en haut f, en bas l'aire A(x) tracée pendant que la surface se remplit : la pente de A est la hauteur de f | 5 | `coefs`, `a`, `b`, `zero`, `x_tangente`, `tex`, `x`, `y`, `y_aire` |
| `valeur_moyenne` | la surface se nivelle en un rectangle de même aire, dont la hauteur est la valeur moyenne (f positive) | 4 | `coefs`, `a`, `b`, `tex`, `variable` et `nom` (x et f par défaut), `unite`, `x`, `y`, `nom_x`, `nom_y` |

Manim tourne dans son propre environnement (`LMEC_MANIM_PYTHON`, action `.github/actions/manim` sur GitHub
Actions) ; sans LaTeX, les formules passent par le mathtext de matplotlib. Les images sont gardées dans
`.cache-vectoriel/` (empreinte de la demande et du code). Code : `production/lmec/manga/vectoriel/`
(`catalogue.py` contrôle les données sans Manim ; `animations.py` dessine). Une nouvelle animation s'ajoute dans
ces deux fichiers, avec son test dans `production/tests/test_vectoriel.py`.

## 8. Étapes suivantes

1. Pages DÉMONSTRATION et décors simples tirés du guide de JG (salle de classe, marché, arrêt de
   transport, centre de santé, espace d'étude, terrain de football).
2. Option : une seconde voix Chatterbox pour Lina (autre référence de timbre, toujours gratuite).
3. Déclinaison 9:16 pour les shorts (cases empilées verticalement).
4. Fiche-résumé et fiche de mise en ligne de chaque épisode.

## Illustrations d'objets et de décors (règle de JG, 12/12/2026)

**Ordre de travail (DEC-052)** : les images sont demandées à JG d'abord, avant de construire la vidéo ; aucune vidéo sans ses illustrations et ses animations.

Quand une vidéo a besoin d'une image particulière (objet, décor, schéma illustré, accessoire d'un personnage), Claude ne la dessine pas lui-même : il donne à JG un prompt prêt à coller dans ChatGPT, JG renvoie l'image, Claude la détoure (`decoupe.py`) et l'intègre. Les illustrations servent la compréhension, comme dans un manga éducatif.

**Un prompt complet par image (DEC-056)** : Claude donne à JG un bloc de texte entier pour chaque image, avec la description de l'objet ou du décor déjà écrite dans le gabarit ci-dessous. Jamais de gabarit à compléter par JG, jamais de prompt groupé avec « [OBJET] ». Gabarit (pour Claude seulement) :

```text
Dans le style exact de la fiche de référence Lina et Cubo (jointe) : [OBJET OU DÉCOR, ex. une balance de pharmacie vue de face].
Fond blanc cassé parfaitement uni #F5F3EE, aucun texte, aucun logo, trait d'encre net, couleurs plates, une ombre douce.
Palette : bleu nuit #0B1526, bleu #3E7CB1, jaune #F2B134, orange #E66000. Format [carré 1024 x 1024 ou paysage 1536 x 1024].
Si plusieurs objets : chacun isolé, au moins 40 pixels de fond vide autour, sans se toucher.
```

Banque actuelle (`assets/illustrations/manga/`, découpée par `python -m lmec.manga.decoupe` depuis `production/`) :
- objets (`objets/`, fond transparent) : hasard (de, pieces, urne, cartes, roue, sac-billes, gobelet-des, sablier), quotidien (panier-mangues, moto-taxi, taxi-collectif, smartphone, ballon, parapluie, cacaoyer, tirelire), assurance (dossier, contrat, maison, voiture, centre-sante, test-medical, calculatrice, tablette-graphique), statistique (thermometre, fiche-satisfaction, dossiers-sinistres) ;
- décors (`decors/`, cases larges) : salle-de-classe, marche, arret-bus, bureau-assurance, bibliotheque, terrain-foot (noms corrigés le 12/12 : les quatre premiers fichiers étaient permutés).
- Toutes les images sont dans le dépôt (DEC-055) : sources de JG dans `assets/illustrations/manga/sources/`, découpes à côté. Avant de demander une image à JG, chercher dans la banque.
- Type de page `scene` (décor, personnages, objets, bulles, liste, cartouche) : voir `pages_donnees.py`.
- Plans vidéo (DEC-064) : un plan court généré par JG dans une appli de vidéo IA à partir d'un décor de la banque (image de départ seule, 1080p ou plus, 5 s, sans texte ni logo) est rangé dans `assets/videos/manga/<nom>.mp4` avec sa provenance (`<nom>.txt` : appli, date, image de départ, prompt). Dans une page `scene`, `decor_video: <nom>` le joue comme décor de case, une fois, puis le fige sur sa dernière image ; son son est ignoré. Réservé aux ouvertures, là où le mouvement accroche.
- Effets des pages `scene` (essai demandé par JG le 13/12/2026, outils libres, calculés par le moteur dans `effets.py`) :
  `decor_trace: true` (le décor se dessine trait d'encre par trait d'encre en `duree_trace` s, 3 par défaut, puis ses couleurs se posent ; les personnages arrivent ensuite), `anim: trace` sur un objet (même effet, 1,8 s), `profondeur: <px>` (travelling lent à plusieurs plans : le décor glisse de px, personnages et objets 1,6 fois plus ; 24 à 30 conseillé), `ambiance: <nom>` (son d'ambiance de `assets/sons/manga/`, bouclé très bas sous la voix). Un crayon (Pixabay 1555909, `objets/crayon-ecriture.png`) suit la pointe du trait pendant le tracé, sans bruit (DEC-123). Chaque son a sa provenance (`<nom>.txt`) ; les sons sont créés par Claude via `sons.yml` (DEC-065). Sur toute page : `bruitages: [{nom, a, volume}]` (ex. `jingle` à l'ouverture et à la fin), `pauses: {0: 7}` (secondes de réflexion après une réplique, utile aux pages `tri` et `tableau`), `pause_debut` / `pause_fin` (secondes de silence avant la première ou après la dernière réplique, pour laisser passer le jingle). Usage : ouvertures de vidéo et de chapitre, pas sur les pages d'exercice (DEC-061).
- Leçon au tableau (`style: tableau` sur une page `definition`, `craie.py`) : le tableau vert est dessiné par le moteur, les hypothèses s'y écrivent à la craie ligne après ligne, puis la formule (craie jaune) et la phrase de lecture ; John (par défaut, `perso` pour un autre ; Lina jamais en miroir) montre le tableau. Aucun bruit de craie ni de crayon : l'écriture est silencieuse (DEC-123, JG, 25/12/2026). Espace insécable dans le texte = jamais de coupure à cet endroit. Par défaut, toutes les hypothèses s'écrivent pendant la réplique 0 et la formule arrive à la réplique 1 ; si la voix détaille les hypothèses sur plusieurs répliques, `reponse_formule: k` répartit les lignes, dans l'ordre, sur les répliques 0 à k − 1 et écrit la formule à la réplique k (la lecture suit la formule).
- Écrit à la main (règle de JG du 24/12/2026, `00_STRATEGY/FORMAT_ETUDIANT.md`, section « Écrire à la main ou animer en vectoriel ») :
  - page `demonstration` (`pages_demo.py`) : démonstration ou calcul long au tableau ; chaque ligne s'écrit à la craie, trait après trait, de gauche à droite, le bâton de craie visible à la pointe, au moment où la voix la dit (ligne i à la réplique i + 1 s'il y a un énoncé) ; `encadre: true` trace un cadre à main levée autour du résultat ; un croquis à main levée (axes, courbe, flèches, pointillés, cercles, textes, petites formules) se dessine à droite de l'ardoise, chaque élément avec la ligne de même rang ou à son `a` ;
  - Suivre le raisonnement (JG, 25/12/2026 ; tout est facultatif, exemple : les six pages de démonstration de `2026-12-manga-stat-14-causalite-moindres-carres.yaml`) :
    - `but: '...'` : la formule cherchée, en jaune, visible dès le début de la page ;
    - `termes: [{tex, couleur}]` : un terme garde sa couleur de ligne en ligne (orange, bleu, jaune). Le terme s'écrit exactement comme dans la formule ; un terme avec exposant se déclare en entier (`\sigma_x^2` en plus de `\sigma_x`). Deux ou trois couleurs au plus ;
    - `deja: true` sur une ligne : acquis de la page précédente, déjà au tableau, en pâle, sans prendre de réplique ;
    - `note: {fr, en}` sur une ligne : sa justification, en petit et en bleu (« vidéo 7 », « carré d'une différence ») ;
    - `barre: [{tex, rang, a, note}]` sur une ligne : terme barré à la craie orange à l'instant `a` (simplification, terme nul ; `rang: 1` = deuxième occurrence ; `note: '0'` = ce qu'il devient) ;
    - `tex: ['...', '...']` : formule longue écrite sur plusieurs rangées ; `--verifier` signale une formule trop petite pour un téléphone (moins de 50 px) ;
    - la hauteur de l'ardoise est partagée selon la hauteur réelle des formules, et John change de pose avec les étapes, sauf si la fiche fixe `perso` ; `pose_finale: john-joie` pour la fin d'une longue démonstration ;
  - `ecriture: main` sur une page `calcul` ou `exercice` (ou sur une seule ligne) : les lignes de calcul s'écrivent au crayon, trait après trait, crayon visible, au lieu d'apparaître par balayage ;
  - fonctions : `effets.ordre_ecriture` (ordre d'écriture de gauche à droite), `effets.ecriture`, `effets.baton_craie`, `effets.trace(..., ordre=, pinceau=)`.
- Personnages vivants (amélioration 4) : si un dessin a ses variantes `<nom>--parle`, `<nom>--a`, `<nom>--cligne` (planche ChatGPT de JG, mêmes pose et cadrage, seuls bouche et yeux changent), le personnage cligne des yeux, et sa bouche bouge pendant les répliques quand `parle: true` (persos d'une page `scene`) ; John au tableau parle par défaut. Dessins disponibles (planches `sources/expressions-*.png` du 14/12, découpées par `decoupe.expressions()`) : `lina-buste`, `cubo-face` (bouche et clignement), `john-presente` (bouche seulement : la 4e image de sa planche était un clin d'œil, écarté). John au tableau = `john-presente`.
Les formules, arbres et graphiques chiffrés restent dessinés par le moteur (chaque nombre vérifié), jamais par ChatGPT.
- Signe × (DEC-120) : `\times` entre deux facteurs (ou `\cdot` quand le point se lit mieux, précision de JG du 24/12), jamais `\,` ; `--verifier` liste les produits implicites repérés (`controler_produits` dans `production/lmec/manga/production.py`).

**Pixabay d'abord (DEC-063)** : Claude lance le workflow « Recherche Pixabay » (`pixabay.yml`, champ `recherches` : « nom | mots-clés en anglais | type » séparées par « ; », champ `branche` : une branche de travail). Les candidats, leur provenance et une planche numérotée arrivent sur cette branche. Claude choisit ; si rien ne convient, il demande l'image à JG avec un prompt ChatGPT complet.

**Pixabay (DEC-060)** : source d'images autorisée en complément de ChatGPT. Recherche par l'interface de programmation de Pixabay, avec la clé en secret GitHub `PIXABAY_API_KEY`. Pas d'accès direct depuis l'environnement cloud de Claude : la recherche passe par GitHub Actions ou par JG. L'image retenue est téléchargée dans `assets/illustrations/manga/sources/`. Sa provenance (adresse de la page, auteur, licence Pixabay) est notée à côté, dans un fichier `.txt` de même nom. Elle est ensuite détourée par `decoupe.py`. On choisit de préférence des illustrations ou des images vectorielles qui s'accordent au trait manga. Jamais de logo, de marque ni de personne reconnaissable.
