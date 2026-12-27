---
name: concevoir-une-video
description: Conçoit une vidéo d'enseignement Actu-Basics (parcours statistique, probabilités, actuariat, mathématiques, Excel) de la compétence au storyboard, avec la grammaire visuelle vectorielle et manuscrite du projet. À utiliser dès qu'on écrit, refait, découpe ou relit une vidéo, une fiche manga, un storyboard, une page `vecto` ou `demonstration`, un Short tiré d'une leçon, ou qu'on situe un cours universitaire dans un parcours, même si le mot « conception » n'est pas prononcé.
---

# Concevoir une vidéo Actu-Basics

Méthode adoptée par JG le 27/12/2026 (DEC-134), à condition que le style reste original et propre à Actu-Basics.

Cette compétence dit **comment penser** une vidéo avant de l'écrire. Les règles détaillées restent dans les
fichiers du dépôt (ils font foi et évoluent) : `CLAUDE.md`, `00_STRATEGY/FORMAT_ETUDIANT.md`,
`docs/technique/style-manga.md`, `docs/parcours/*.md`. Ici, on donne la méthode qui les relie, pour que chaque
vidéo soit meilleure que la précédente (DEC-122) et que le site et la chaîne se démarquent par la qualité de leurs
images mathématiques.

Le public est JG et tout étudiant comme lui : départ au niveau baccalauréat, arrivée aux examens SOA et CAS et à un
baccalauréat universitaire complet (DEC-131). Un étudiant doit pouvoir tout comprendre depuis la chaîne, sans aller
lire ailleurs. C'est le critère final de chaque décision ci-dessous.

## 0. Avant d'écrire quoi que ce soit

1. Lire l'issue #88 (dernières annonces) et `TRAVAUX_EN_COURS.md`, réserver la vidéo sur #88. Une autre session a
   peut-être déjà une animation ou une page qui sert : l'améliorer plutôt que la refaire (DEC-068, DEC-069).
2. Compter le stock de vidéos prêtes de la chaîne (DEC-115) : on ne produit que sous le seuil, sauf demande de JG.
3. Fusionner `main` dans sa branche (moteur à jour, DEC-123).

## 1. Ancrer la vidéo dans un programme réel

Une vidéo n'existe que pour une compétence qu'on peut évaluer. Avant le storyboard, écrire en tête de fiche :

- **La compétence** : « À la fin, tu sais … » (un verbe d'action : calculer, démontrer, déterminer, interpréter).
- **Ses ancrages** : l'objectif du cours universitaire qu'elle couvre (par exemple ACT-1002 ch. 6 « lois conjointes,
  marginales et conditionnelles ») et le résultat d'apprentissage SOA ou CAS. La table
  `docs/parcours/couverture-cours-session-1.md` fait ce lien pour la première session de baccalauréat (DEC-133) ; la compléter si un objectif manque.
- **Les prérequis**, chacun rattaché à la vidéo qui l'enseigne. Rien n'est utilisé s'il n'a pas été enseigné avant.
  Si un outil manque (une intégrale double, une dérivée partielle), le dire et renvoyer à la vidéo du Parcours
  mathématiques, ou le démontrer sur place.
- **La question d'examen finale** : celle que l'élève saura résoudre. Elle sert d'accroche dans les 30 premières
  secondes et revient dans l'exercice de synthèse (DEC-067).

Pourquoi : sans ancrage, une vidéo devient une jolie histoire dont on ne ressort pas capable de réussir un examen.
L'ancrage permet aussi de vérifier que chaque parcours couvre tout le programme.

## 2. La carte de conception de chaque notion

Pour chaque notion de la vidéo, remplir mentalement (ou dans le storyboard) ces sept cases, dans cet ordre. L'ordre
compte : la définition formelle vient d'abord, puis l'intuition (décision de JG du 29/11).

| Case | Question à se poser | Outil à l'écran |
|---|---|---|
| 1. Définition formelle | Quelle est la phrase exacte du cours, avec ses notations (FR, et terme anglais) ? | tableau à la craie (`definition`, `style: tableau`) |
| 2. Intuition | Comment le dire simplement, en une phrase ? | bulle de Lina ou Cubo |
| 3. **Signature visuelle** | Quelle image géométrique rend la notion évidente ? (section 3) | animation vectorielle (`vecto`) |
| 4. Démonstration | D'où vient la formule ? Chaque ligne est-elle justifiée sur place ou rattachée à une vidéo précédente ? | craie, ligne par ligne au rythme de la voix (`demonstration` avec `but`, `termes`, `barre`, `note`) |
| 5. Exemples résolus | Deux ou trois, du plus simple au type examen, chaque ligne de calcul écrite quand elle est dite | crayon (`ecriture: main`) ; le graphique chiffré en vectoriel |
| 6. Erreurs fréquentes | Quel mauvais raisonnement un étudiant fait-il vraiment ? | tampon FAUX !, puis correction |
| 7. Exercices gradués | Application, intermédiaire, type examen ; énoncé complet d'abord, puis seule la partie manquante (DEC-058) | À TOI !, pause, correction |

Le principe qui relie les cases 3 et 4 : **l'animation montre le phénomène, la craie démontre la formule, et le même
exemple chiffré sert aux deux**. L'étudiant voit le résultat avant de le prouver, puis le prouve sur l'objet qu'il a
vu. C'est ce qui donne la compréhension « en profondeur » demandée par JG.

## 3. La grammaire visuelle commune

Le même objet mathématique a la même apparence dans toutes les vidéos et sur le site. Un étudiant qui a vu un
domaine bleu en probabilités le reconnaît aussitôt en mathématiques. C'est notre style propre, original et haut de
gamme (DEC-061) : on ne copie pas l'apparence d'une autre chaîne.

**Couleurs par rôle** (charte `style-manga.md` §3) :

| Rôle | Couleur | Exemples |
|---|---|---|
| Support, domaine, données, ensemble de départ | BLEU `#3E7CB1`, rempli à environ 45 % | domaine D d'une loi jointe, domaine de définition, nuage de points |
| Objet étudié, événement, résultat, tranche qui fabrique une marginale | OR `#F2B134` | région {X + Y < 1}, aire sous la courbe, résultat encadré |
| Frontière exclue, erreur, piège | ALERTE `#E66000`, en pointillé pour une frontière | droite y = x d'une inégalité stricte, tampon FAUX ! |
| Traits, axes, frontière incluse, bande d'intégration d'un événement | ENCRE `#0B1526`, trait plein | axes, bord inclus, bande « x fixé » |
| Page | blanc cassé `#F5F3EE` (fond sombre accepté sur le site, mêmes rôles) | |

Une démonstration n'emploie que deux ou trois couleurs de termes (DEC-124) ; ces couleurs reprennent les rôles
ci-dessus quand le terme désigne un objet déjà vu à l'écran.

**Règles de tracé** :

- On lit une condition à la fois : chaque inégalité ou contrainte se dessine quand la voix la lit, puis on remplit
  la région. Jamais une région qui apparaît d'un coup.
- Pointillé = frontière exclue (inégalité stricte, valeur interdite) ; trait plein = frontière incluse.
- Un point test montre l'appartenance : BLEU s'il est dans la région, ALERTE sinon, avec le calcul qui le prouve.
- Les bornes d'une intégrale se lisent sur une tranche (« x fixé : y va de … à … ») avant d'écrire l'intégrale.
- Chaque formule naît de la précédente par transformation ; le terme clé garde sa couleur ; ce qui s'annule est barré.
- Un graphique chiffré est toujours exact (vectoriel) ; le croquis à main levée sert l'intuition, jamais la mesure.
- Une animation sert la compréhension, ou rend mieux qu'une image fixe (DEC-061, DEC-062). Pas de décoration.

**Catalogue des signatures visuelles** (à réutiliser et enrichir ; chercher d'abord dans
`production/lmec/manga/vectoriel/` si l'animation existe) :

| Notion | Signature visuelle |
|---|---|
| Domaine d'une fonction d'une variable | droite réelle, valeurs interdites en ALERTE évidées, intervalles en BLEU qui se remplissent condition par condition |
| Domaine d'une fonction de deux variables | plan : chaque condition trace sa courbe frontière (pointillé si stricte), le côté valide se colore, l'intersection reste en BLEU ; point test |
| Domaine d'une fonction de trois variables | solide en perspective qui tourne lentement : chaque surface frontière apparaît, puis la région solide ; coupe par un plan z = c qui ramène au cas à deux variables |
| Limite en plusieurs variables | des chemins (droites, paraboles) qui convergent vers le point, la valeur suivie sur chacun ; deux chemins aux limites différentes = non-existence |
| Dérivée partielle, dérivée directionnelle, gradient | tranche de la surface par un plan, tangente dans ce plan ; flèche du gradient perpendiculaire aux lignes de niveau |
| Intégrale double, changement d'ordre | tranches verticales qui balaient la région, puis tranches horizontales ; la coupure de la région quand l'ordre change (`loi_jointe` pour une région quelconque, `domaine_tranches` pour le triangle générique) |
| Coordonnées polaires, cylindriques, sphériques ; jacobien | grille qui se déforme, petit rectangle qui devient secteur, facteur r (ou r² sin φ) lu sur l'aire du morceau |
| Loi jointe, marginale | support D, surface z = f(x, y) qui se lève (volume 1), tranche OR qui donne f_X(x), courbe de la marginale tracée par la tranche ; animation du moteur `loi_jointe` (support, points tests, marginale, événement, deux ordres) |
| Loi conditionnelle | la même tranche, renormalisée : sa hauteur divisée par f_X(x), l'aire repasse à 1 |
| Indépendance | support rectangulaire et surface « produit » ; contre-exemple : support triangulaire, donc dépendance |
| Somme X + Y, convolution | droite x + y = s qui glisse sur le support ; la masse sur la droite donne la densité de la somme |
| Minimum, maximum | coins {X > t et Y > t} ou {X ≤ t et Y ≤ t} qui se colorent quand t avance |
| Probabilité conditionnelle, Bayes | univers qui rétrécit à B ; arbre qui se construit branche par branche (`arbre_bayes`) |
| Espérance | point d'équilibre d'une tige lestée ; aire sous la fonction de survie |
| Loi des grands nombres, théorème central limite | entonnoir σ/√n ; histogramme des sommes qui prend la forme normale |
| Fonction génératrice, transformée de Laplace | la fonction de t construite point par point à partir de la loi ; produit de transformées = convolution |
| Intérêt, rentes, prêt | frise des flux, flèches d'actualisation ; tableau d'amortissement qui se remplit ligne à ligne |
| Duration, convexité, immunisation | balance des valeurs actuelles (`balance_duration`) ; tangente puis parabole (`approx_convexite`) ; surplus (`surplus_redington`) |

Exigence de JG (DEC-133) : toute région d'intégration ou de sommation à deux ou trois variables se construit à
l'écran, balayée par bandes ou tranches, et chaque calcul double est fait dans les deux ordres (l'un en vectoriel,
l'autre à la craie par exemple) ; chaque leçon de ce type a son animation interactive sur le site (section 6).

Quand une notion n'a pas encore de signature, en inventer une selon ces règles, l'ajouter au moteur par une PR
(une animation de catalogue, documentée dans `style-manga.md`), et compléter ce tableau.

## 4. Le rythme

- Découper la voix en **battements** de 8 à 20 secondes ; chaque battement a son mouvement à l'écran. Plus d'une
  vingtaine de secondes sans mouvement est un défaut.
- Chaque étape vectorielle démarre sur sa phrase de voix (`debuts` du moteur) ; chaque ligne de calcul s'écrit quand
  elle est dite.
- Varier la mise en scène d'une vidéo à l'autre (ouverture, décor, type de démonstration) : c'est aussi une exigence
  de YouTube pour le contenu authentique (DEC-067).

## 5. Le squelette de l'épisode

Salutations (« Bonjour et bienvenue dans le parcours … d'Actu-Basics ! ») → accroche : la question d'examen →
prérequis et plan → chapitres (carte de conception de la section 2) → exercice de synthèse type examen → résumé →
appel à l'action au tutoiement avec une question au public → titre de la vidéo suivante → mot de fin. Détails :
`FORMAT_ETUDIANT.md`, « Structure d'un épisode ». L'entreprise des exemples est l'assureur fictif Actu-Basics
Assurance (EN Actu-Basics Insurance), toujours annoncé comme fictif.

## 6. Le jumeau interactif sur le site

JG a validé l'animation interactive du domaine d'une loi jointe (séance P16 du site) et demande d'étendre cette
approche à tout (DEC-135, 27/12/2026). Chaque leçon qui a une signature visuelle a donc son jumeau interactif dans le
module du parcours sur le site (`labs/`) : même exemple chiffré, mêmes couleurs par rôle, mêmes règles de tracé, et
l'étudiant manipule (déplacer la tranche, changer l'ordre d'intégration, bouger un point test, faire varier un
paramètre). Fixer l'exemple de la vidéo avant d'écrire la fiche, puis le transmettre au fil du site sur #88 pour que
les deux supports avancent ensemble. La vidéo explique et démontre ; le site laisse l'étudiant vérifier par lui-même.

## 7. Contrôles avant rendu

Relire le storyboard avec cette liste ; corriger avant de lancer le rendu.

- Compétence, ancrages, prérequis et question d'examen écrits en tête de fiche.
- Chaque notion : définition formelle avant l'intuition, une signature visuelle, une démonstration à la main si elle
  est à la portée du niveau (sinon « admis », avec son origine).
- Aucune étape supposée connue : chaque ligne justifiée sur place ou rattachée à une vidéo citée à la voix (DEC-120).
- Signe × (ou ·) entre deux expressions ; jamais de produit implicite entre expressions.
- Tous les nombres recalculés par le moteur (`--verifier`) ; formules longues coupées en rangées lisibles sur téléphone.
- Couleurs par rôle et règles de tracé de la section 3 respectées ; pas plus de 20 s sans mouvement.
- Voix : aucun sigle prononcé ; morceaux d'au moins quatre mots commençant par une majuscule ; débit 0,9 ; Qwen3 en
  français, Chatterbox en anglais ; aucun son de craie ni de crayon.
- Salutations, résumé, appel à l'action, vidéo suivante et mot de fin présents ; versions FR et EN ensemble.
- Images demandées avant le montage (Pixabay d'abord, sinon prompt ChatGPT complet par image) ; logos officiels seulement.

## 8. Après le rendu

Livraison rangée selon DEC-075 et DEC-091 (dossier unique, zips par langue, Shorts zippés), fiche de mise en ligne,
inscription au calendrier global, annonce sur #88 (où sont les Shorts, numéro du rendu). Signaler sur #88 ce que la
vidéo a appris de nouveau (signature visuelle ajoutée, piège découvert) pour que la suivante soit meilleure.

## Exemple : le domaine d'une loi jointe

Compétence : déterminer le support d'un couple, une marginale et une probabilité sur une région. Ancrages : ACT-1002
ch. 6 ; SOA examen P, distributions multivariées. Exemple commun à la vidéo et au site : f(x, y) = 6x sur
0 < x < y < 1.

1. Définition au tableau : densité jointe, f ≥ 0 et intégrale double égale à 1.
2. Battement « support » : les axes, le carré 0 < x, y < 1 en pointillé, la droite y = x en ALERTE pointillée
   (inégalité stricte), le triangle D se remplit en BLEU ; point test (0,25 ; 0,65) dans D, (0,7 ; 0,3) hors de D.
3. Battement « marginale » : tranche OR à x fixé, « y va de x à 1 », f_X(x) = ∫ de x à 1 de 6x dy = 6x × (1 − x) ;
   la courbe de f_X se trace en même temps que la tranche balaie D ; contrôle : son intégrale vaut 1.
4. Battement « événement » : droite x + y = 1, la partie de D en dessous devient OR ; bande « y va de x à 1 − x » ;
   P(X + Y < 1) = ∫ de 0 à 1/2 de 6x × (1 − 2x) dx = 1/4 ; puis, à la craie, le même calcul dans l'ordre dx dy, avec
   la coupure à y = 1/2.
5. Battement « surface » : z = 6x se lève au-dessus de D, la caméra tourne, volume = 1.
6. Erreur fréquente : intégrer x de 0 à 1 et y de 0 à 1 (oublier le support) ; le tampon FAUX ! montre la région du
   carré coloriée à tort.

Extrait de style (sans voix) : `extraits/loi-jointe-domaine/` dans la bibliothèque du projet.
