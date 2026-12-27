# Parcours mathématiques : programme détaillé, leçon par leçon

**Statut (27/12/2026)** : programme détaillé des 71 vidéos du plan `docs/parcours/parcours-mathematiques.md`, dans l'ordre où on les regarde (colonnes « Place » du plan). Les vidéos 1 à 23 sont validées par JG (DEC-121) ; les vidéos 59 à 71 et les notions ajoutées aux vidéos 2 à 23 sont **proposées, à valider par JG**. Les vidéos produites (1, 5 et 7) ne changent pas. Le numéro de chaque vidéo ne change jamais, même quand l'ordre de visionnage s'en écarte.

**Comment lire chaque fiche.** *Compétence visée* : ce que l'élève sait faire à la fin. *Notions et formules* : définitions, formules et théorèmes nommés, dans l'ordre du cours (chaque concept est d'abord défini formellement, puis expliqué simplement). *Démonstrations à écrire* : écrites à la main au tableau, ligne par ligne au rythme de la voix (DEC-119, DEC-124). *Animation vectorielle* : ce qui se construit trait par trait en vectoriel ; pour tout domaine à deux ou trois variables, la région se construit à l'écran, une bande ou une tranche la balaie, une région à trois variables tourne en perspective, et chaque calcul double est fait dans les deux ordres (DEC-133). *Sert à* : les leçons et examens qui s'en servent. Proba = Parcours probabilités, Stat = Parcours statistique, Act = Parcours actuariel.

Ordre de visionnage :

- **Volet baccalauréat** (première année et outils des examens) : Stat 4, Stat 12, 1, 2, 59, 3, 4, 5, 6, 7, Stat 31, 8, 56, 60, 9, 24, 25, 10, 11, 61, 12, 26, 13, 14, 62, 51, 52, 53, 63, 54, 55, 15, 16, 17, 64, 57, 58, 18, 19, 65, 20, 21, 22, 23.
- **Volet licence** (baccalauréat en mathématiques) : 27, 28, 29, 30, 66, 67, 31, 32, 33, 68, 69, 34, 35, 70, 36, 37, 38, 71, 39, 40.
- **Volet master** : 41 à 50.

## Volet baccalauréat

Avant la vidéo 1, l'élève regarde les vidéos Statistique 4 (« Outils de calcul 1 » : fractions, règle de trois, puissances de 10, notation Σ) et Statistique 12 (« Outils de calcul 2 » : repère et droites, puissances et racines, suites géométriques, factorielle, exponentielle et logarithme). Elles ne sont pas refaites.

### 1. Équations, inéquations et second degré

- **Compétence visée** : résoudre une équation ou une inéquation du premier et du second degré, et dresser un tableau de signes.
- **Notions et formules** : équation produit nul ; discriminant Δ = b² − 4 × a × c ; racines (−b ± √Δ) / (2 × a) ; forme factorisée a × (x − x₁) × (x − x₂) ; somme et produit des racines ; signe d'un trinôme ; tableau de signes d'un produit et d'un quotient.
- **Démonstrations à écrire** : formule du second degré en complétant le carré.
- **Animation vectorielle** : parabole qui glisse selon a, b et c, racines qui apparaissent et disparaissent quand Δ change de signe.
- **Prérequis** : Statistique 4, Statistique 12.
- **Sert à** : toutes les vidéos ; intervalles de confiance, équations de valeur de l'examen FM.
- **État** : produite.

### 2. Fonctions : domaine, composée et fonction réciproque

- **Compétence visée** : trouver le domaine et l'image d'une fonction, composer, inverser une bijection.
- **Notions et formules** : fonction, domaine, image, graphe ; injective, surjective, bijective ; composée g ∘ f ; réciproque f⁻¹ ; réciproque de 1 − exp(−x/θ) ; ajout à valider par JG : fonctions définies par morceaux, indicatrice 1_A(x), max, min, partie positive (x − d)₊ = max(x − d, 0).
- **Démonstrations à écrire** : calcul de la réciproque de F(x) = 1 − exp(−x/θ) ; (x − d)₊ − (x − u)₊ = min(x, u) − min(x, d) pour d < u.
- **Animation vectorielle** : domaine qui se colorie sur l'axe ; graphe reflété par rapport à y = x ; graphe de (x − d)₊ qui se plie au point d.
- **Prérequis** : 1, Statistique 12.
- **Sert à** : Proba 14 (quantiles, simulation par inversion), Proba 19 (franchise, plafond), examen P.
- **État** : prévue (validée, DEC-121).

### 59. Trigonométrie : cercle trigonométrique, identités et fonctions réciproques

- **Compétence visée** : calculer avec sin, cos et tan, résoudre une équation trigonométrique, utiliser arcsin, arccos et arctan.
- **Notions et formules** : radian, longueur d'arc θ × r ; cercle trigonométrique ; cos θ et sin θ comme coordonnées ; tan θ = sin θ / cos θ ; valeurs remarquables ; période 2π ; cos² θ + sin² θ = 1 ; cos(a + b) = cos a × cos b − sin a × sin b ; sin(a + b) = sin a × cos b + cos a × sin b ; angle double ; arcsin, arccos, arctan : domaines restreints, images, graphes.
- **Démonstrations à écrire** : cos² θ + sin² θ = 1 par Pythagore ; formule de l'angle double à partir de l'addition.
- **Animation vectorielle** : point qui tourne sur le cercle et trace en même temps les courbes de sin et cos ; restriction du domaine puis reflet qui donne arctan.
- **Prérequis** : 1, 2.
- **Sert à** : 24 (forme trigonométrique), 53 et 60 (polaires), 56 (substitution trigonométrique), 34 (Fourier), Proba 65 (polaires, Box-Muller).
- **État** : prévue (proposée, à valider par JG).

### 3. Suites et raisonnement par récurrence

- **Compétence visée** : définir une suite, démontrer par récurrence, résoudre u(n + 1) = a × u(n) + b.
- **Notions et formules** : suites explicites et récurrentes ; suites arithmétiques et géométriques ; principe de récurrence (initialisation, hérédité) ; Σ k = n × (n + 1) / 2 ; Σ k² = n × (n + 1) × (2 × n + 1) / 6 ; point fixe ℓ = b / (1 − a) et u(n) = ℓ + aⁿ × (u(0) − ℓ).
- **Démonstrations à écrire** : les deux sommes par récurrence ; solution de la récurrence affine.
- **Animation vectorielle** : diagramme en escalier (toile d'araignée) qui converge vers le point fixe.
- **Prérequis** : 1, Statistique 12.
- **Sert à** : 9, 19, 25 ; annuités (Act), réserves récurrentes, Proba 36 (ruine).
- **État** : prévue (validée, DEC-121).

### 4. Limites et continuité

- **Compétence visée** : calculer une limite, lever une forme indéterminée, prouver l'existence d'une solution.
- **Notions et formules** : limite finie et infinie, à gauche et à droite ; opérations ; formes indéterminées ; croissances comparées (xⁿ, exp, ln) ; limite de (exp(x) − 1)/x ; continuité ; théorème des valeurs intermédiaires.
- **Démonstrations à écrire** : limite de (exp(x) − 1)/x ; existence d'une racine par les valeurs intermédiaires.
- **Animation vectorielle** : zoom continu sur la courbe près du point ; flèches qui se rapprochent de la limite.
- **Prérequis** : 2, 3.
- **Sert à** : 5, 8, 9, 20 ; queues des lois (Proba 10, 25).
- **État** : prévue (validée, DEC-121).

### 5. Dérivée : définition, tangente et règles de calcul

- **Compétence visée** : dériver par la définition et par les règles, écrire une tangente.
- **Notions et formules** : taux d'accroissement (f(a + h) − f(a)) / h ; nombre dérivé ; tangente y = f(a) + f'(a) × (x − a) ; dérivées usuelles ; (u + v)' ; (u × v)' = u' × v + u × v' ; (u / v)' ; (g ∘ f)' = (g' ∘ f) × f'.
- **Démonstrations à écrire** : dérivée de x² par la définition ; règle du produit ; règle de la composée.
- **Animation vectorielle** : corde qui pivote et devient tangente quand h tend vers 0.
- **Prérequis** : 4.
- **Sert à** : toutes les vidéos d'analyse ; densité comme dérivée de la répartition (Proba 9), vraisemblance (Stat).
- **État** : produite.

### 6. Étudier une fonction : variations, extremums et convexité

- **Compétence visée** : dresser un tableau de variations, trouver un extremum, lire la convexité.
- **Notions et formules** : signe de f' et sens de variation ; point critique ; extremum local et global ; dérivée seconde, convexité, point d'inflexion ; maximum de x × (1 − x) et de x × exp(−x).
- **Démonstrations à écrire** : les deux maximums, avec le tableau de variations complet.
- **Animation vectorielle** : tangente qui roule sur la courbe et change de sens de rotation au point d'inflexion.
- **Prérequis** : 1, 5.
- **Sert à** : 15 ; maximum de vraisemblance (Stat, examen ASTAM) ; inégalité de Jensen (Proba 28).
- **État** : prévue (validée, DEC-121).

### 7. Intégrale, primitive et théorème fondamental de l'analyse

- **Compétence visée** : relier intégrale et aire, calculer une primitive, une intégrale et une valeur moyenne.
- **Notions et formules** : somme de Riemann avec Δx = (b − a) / n ; intégrale ; propriétés (Chasles, linéarité) ; primitives usuelles ; théorème fondamental A'(x) = f(x) et ∫ₐᵇ f(x) dx = F(b) − F(a) ; valeur moyenne ; aire entre deux courbes.
- **Démonstrations à écrire** : théorème fondamental par l'encadrement de la tranche d'aire.
- **Animation vectorielle** : rectangles qui s'affinent sous la courbe ; aire accumulée qui trace sa propre courbe.
- **Prérequis** : 5, 6.
- **Sert à** : toutes les leçons d'intégration ; espérance d'une loi continue (Proba 9), force d'intérêt (examen FM).
- **État** : produite.

Entre les vidéos 7 et 8, l'élève regarde la vidéo Statistique 31 (« Outils de calcul 4 » : Taylor, intégration par parties, changement de variable, intégrales doubles et jacobien), qui reste l'outil rapide.

### 8. Intégrales impropres et fonction gamma

- **Compétence visée** : décider si une intégrale impropre converge, calculer celles des lois usuelles, utiliser Γ.
- **Notions et formules** : intégrale sur [a ; +∞[ et intégrale d'une fonction non bornée ; intégrales de Riemann ∫ 1/x^p ; ∫₀^∞ λ × exp(−λ × x) dx = 1 ; queue de la loi de Pareto ; Γ(x) = ∫₀^∞ t^{x − 1} × exp(−t) dt ; Γ(x + 1) = x × Γ(x) ; Γ(n + 1) = n!.
- **Démonstrations à écrire** : Γ(x + 1) = x × Γ(x) par parties.
- **Animation vectorielle** : aire finie sous une courbe infinie, qui se remplit tranche par tranche et se stabilise.
- **Prérequis** : 4, 7, Statistique 31.
- **Sert à** : 56, 58, 63 ; lois gamma et Pareto (Proba 10, 22) ; examen P.
- **État** : prévue (validée, DEC-121).

### 56. Calcul à une variable approfondi : L'Hôpital, théorème du sandwich, notations o et O et fractions partielles

- **Compétence visée** : prouver une limite, utiliser L'Hôpital et les notations o et O, intégrer une fraction rationnelle.
- **Notions et formules** : valeur absolue, |x − a| < r comme intervalle, inégalité triangulaire |a + b| ≤ |a| + |b| ; définition (ε, δ) de la limite ; théorème du sandwich ; limite de sin(x)/x ; dérivées de sin, cos, tan, arcsin, arctan ; règle de L'Hôpital et ses conditions ; o() et O() ; dérivation implicite ; parties, substitution, fractions partielles (facteurs linéaires, répétés, quadratiques) ; substitution trigonométrique, ∫ 1/(1 + x²) dx = arctan x ; tests de comparaison pour les intégrales impropres ; accroissements finis.
- **Démonstrations à écrire** : une preuve (ε, δ) ; sin(x)/x → 1 par le sandwich ; (arctan x)' = 1/(1 + x²).
- **Animation vectorielle** : bande ε autour de la limite et fenêtre δ qui se resserre ; secteur, triangle et tangente emboîtés pour le sandwich.
- **Prérequis** : 4, 5, 7, 8, 59.
- **Sert à** : 51 (preuves de limites), 58 (inverse par fractions partielles), 60, 63 ; Proba 15 (moments).
- **État** : prévue.

### 60. Courbes paramétrées et coordonnées polaires : aire, longueur d'arc et volumes de révolution

- **Compétence visée** : tracer une courbe paramétrée ou polaire, calculer une aire, une longueur et un volume de révolution.
- **Notions et formules** : courbe (x(t), y(t)), vecteur vitesse (x'(t), y'(t)), tangente ; coordonnées polaires x = r × cos θ, y = r × sin θ, r = √(x² + y²) ; cercle, cardioïde, rosace ; aire ½ × ∫ r(θ)² dθ ; longueur ∫ √(x'(t)² + y'(t)²) dt et ∫ √(1 + f'(x)²) dx ; aire entre courbes ; volume par disques π × ∫ f(x)² dx, anneaux et coquilles 2π × ∫ x × f(x) dx.
- **Démonstrations à écrire** : aire d'un secteur polaire ½ × r² × dθ ; longueur d'arc par Pythagore sur un petit segment.
- **Animation vectorielle** : point mobile qui trace la courbe avec son vecteur vitesse ; secteurs polaires qui balaient la cardioïde ; solide de révolution qui tourne en perspective, découpé en disques puis en coquilles.
- **Prérequis** : 7, 56, 59.
- **Sert à** : 53 (polaires comme coordonnées), 28 (intégrales curvilignes) ; standard de première année (Waterloo MATH 118, 138).
- **État** : prévue (proposée, à valider par JG).

### 9. Séries numériques et séries entières

- **Compétence visée** : étudier la convergence d'une série, trouver un rayon de convergence, sommer par dérivation terme à terme.
- **Notions et formules** : sommes partielles ; série géométrique Σ qⁿ = 1/(1 − q) pour |q| < 1 ; comparaison, critère du rapport ; séries entières et rayon R ; dérivation terme à terme ; Σ n × qⁿ = q / (1 − q)² ; séries de exp, ln(1 + x) ; ajouts à valider par JG : reste de Taylor de Lagrange et bornes d'erreur, notation O, série binomiale (1 + x)^α.
- **Démonstrations à écrire** : somme des n × qⁿ ; borne d'erreur de Taylor pour exp(x).
- **Animation vectorielle** : sommes partielles qui se stabilisent ; polynômes de Taylor qui épousent la courbe de plus en plus loin.
- **Prérequis** : 3, 4, 5, Statistique 31.
- **Sert à** : 18, 24, 25, 69 ; espérance de la loi géométrique (Proba 8), fonctions génératrices (Proba 15, 33), binomiale négative (Proba 21) ; examen P.
- **État** : prévue (validée, DEC-121).

### 24. Nombres complexes et exponentielle complexe

- **Compétence visée** : calculer avec les complexes, passer en forme exponentielle, trouver les racines d'un polynôme.
- **Notions et formules** : i² = −1 ; forme algébrique a + i × b ; conjugué, module ; forme trigonométrique r × (cos θ + i × sin θ) ; formule d'Euler e^{iθ} = cos θ + i × sin θ ; formule de Moivre ; racines n-ièmes ; racines complexes d'un trinôme à Δ < 0.
- **Démonstrations à écrire** : formule d'Euler par les séries entières de la vidéo 9.
- **Animation vectorielle** : multiplication par un complexe vue comme rotation et homothétie du plan ; racines n-ièmes sur un cercle.
- **Prérequis** : 9, 59.
- **Sert à** : 25, 36, 57 (racines complexes), 34 ; Proba 30 (fonction caractéristique) ; valeurs propres complexes.
- **État** : prévue.

### 25. Récurrences linéaires d'ordre deux et fonctions génératrices

- **Compétence visée** : résoudre une récurrence linéaire d'ordre deux, utiliser une série génératrice.
- **Notions et formules** : u(n + 2) = a × u(n + 1) + b × u(n) ; équation caractéristique r² = a × r + b ; racines distinctes, double, complexes ; conditions aux bords ; série génératrice G(x) = Σ u(n) × xⁿ ; résolution par fractions partielles.
- **Démonstrations à écrire** : forme générale des solutions dans le cas de racines distinctes ; probabilité de ruine du joueur.
- **Animation vectorielle** : termes de la suite en bâtons, enveloppe géométrique qui se dessine.
- **Prérequis** : 3, 9, 24.
- **Sert à** : Proba 33, 34 et 36 (génératrice des probabilités, branchement, ruine) ; 69.
- **État** : prévue.

### 10. Fonctions de plusieurs variables : dérivées partielles, gradient et hessienne

- **Compétence visée** : calculer des dérivées partielles, interpréter le gradient, classer un point critique.
- **Notions et formules** : f(x, y) ; dérivées partielles ∂f/∂x, ∂f/∂y ; gradient ∇f ; lignes de niveau ; point critique ; hessienne et son déterminant f_xx × f_yy − f_xy² ; minimum, maximum, col.
- **Démonstrations à écrire** : le gradient est perpendiculaire aux lignes de niveau.
- **Animation vectorielle** : surface qui tourne en perspective, ses lignes de niveau projetées au sol, gradient tracé en flèches.
- **Prérequis** : 6.
- **Sert à** : 15, 51 à 55 ; vraisemblance à plusieurs paramètres (Stat, ASTAM), examen SRM.
- **État** : prévue (validée, DEC-121).

### 11. Vecteurs, matrices et produit matriciel

- **Compétence visée** : calculer avec vecteurs et matrices, lire une matrice comme une transformation.
- **Notions et formules** : vecteurs, combinaison linéaire ; produit scalaire u · v et norme ; matrice, somme, produit ligne par colonne ; non-commutativité ; transposée ; matrice identité ; matrice comme transformation du plan (rotation, étirement, cisaillement).
- **Démonstrations à écrire** : règle ligne par colonne à partir de la composition de deux transformations.
- **Animation vectorielle** : quadrillage du plan transformé par la matrice, vecteurs de base qui se déplacent.
- **Prérequis** : Statistique 4, Statistique 12.
- **Sert à** : 12 à 14, 61 ; matrices de transition (Proba 37), covariance (Proba 32).
- **État** : prévue (validée, DEC-121).

### 61. Géométrie de l'espace : droites, plans et produit vectoriel

- **Compétence visée** : écrire et croiser des droites et des plans de R³, calculer un produit vectoriel et une distance.
- **Notions et formules** : repère de R³, distance ; angle par le produit scalaire ; produit vectoriel u ∧ v, ‖u ∧ v‖ = ‖u‖ × ‖v‖ × sin θ, aire du parallélogramme, règle de la main droite ; produit mixte et volume ; droite M = A + t × u ; plan a × x + b × y + c × z = d de vecteur normal (a, b, c) ; intersections ; distance d'un point à un plan |a × x₀ + b × y₀ + c × z₀ − d| / √(a² + b² + c²).
- **Démonstrations à écrire** : formule de la distance point-plan par projection sur la normale.
- **Animation vectorielle** : repère 3D qui tourne ; parallélogramme dont l'aire grandit avec u ∧ v ; plan qui se construit à partir de sa normale.
- **Prérequis** : 11, 59.
- **Sert à** : 62, 51 à 54 (plan tangent, domaines à trois variables), 28.
- **État** : prévue (proposée, à valider par JG).

### 12. Systèmes linéaires, déterminant, rang et matrice inverse

- **Compétence visée** : résoudre un système par le pivot de Gauss, calculer un déterminant, une inverse, un rang.
- **Notions et formules** : système A × x = b ; pivot de Gauss, forme échelonnée ; rang ; zéro, une ou une infinité de solutions ; déterminant 2 × 2 et 3 × 3, développement par une ligne ; inverse et A × A⁻¹ = I ; ajouts à valider par JG : matrices élémentaires, décomposition A = L × U, coût du calcul.
- **Démonstrations à écrire** : pivot de Gauss ligne par ligne ; une décomposition LU 3 × 3.
- **Animation vectorielle** : aire du carré unité multipliée par le déterminant ; plans qui se coupent en un point, une droite ou jamais.
- **Prérequis** : 1, 11.
- **Sert à** : 13, 26, 53 (jacobien), 64 ; régression (Stat), examen SRM.
- **État** : prévue (validée, DEC-121).

### 26. Espaces vectoriels, bases, applications linéaires et orthogonalisation de Gram-Schmidt

- **Compétence visée** : reconnaître un sous-espace, trouver une base et une dimension, construire une base orthonormée.
- **Notions et formules** : espace vectoriel, sous-espace ; famille libre, génératrice, base, dimension ; application linéaire, noyau, image ; théorème du rang ; base orthonormée ; procédé de Gram-Schmidt.
- **Démonstrations à écrire** : théorème du rang ; une étape de Gram-Schmidt.
- **Animation vectorielle** : vecteur qui perd sa composante sur le premier vecteur et se redresse à angle droit.
- **Prérequis** : 12.
- **Sert à** : 13, 14, 31 ; Stat 101 à 103, Proba 35.
- **État** : prévue.

### 13. Valeurs propres, diagonalisation et puissances d'une matrice

- **Compétence visée** : trouver valeurs et vecteurs propres, diagonaliser, calculer Aⁿ et un état limite.
- **Notions et formules** : A × v = λ × v ; polynôme caractéristique det(A − λ × I) ; espaces propres ; diagonalisation A = P × D × P⁻¹ ; Aⁿ = P × Dⁿ × P⁻¹ ; état limite d'un bonus-malus ; ajout à valider par JG : changement de base, matrices semblables P⁻¹ × A × P.
- **Démonstrations à écrire** : polynôme caractéristique d'une matrice 2 × 2 ; Aⁿ par la diagonalisation.
- **Animation vectorielle** : directions propres qui ne tournent pas pendant que le reste du plan tourne ; changement de base vu comme nouveau quadrillage.
- **Prérequis** : 1, 12.
- **Sert à** : 14, 18, 54 ; chaînes de Markov (Proba 37, 38), composantes principales (examen SRM).
- **État** : prévue (validée, DEC-121).

### 14. Projections, moindres carrés, matrices définies positives et décomposition en valeurs singulières

- **Compétence visée** : projeter, établir les équations normales, reconnaître une matrice définie positive, lire une SVD.
- **Notions et formules** : projection orthogonale ; équations normales Xᵀ × X × β = Xᵀ × y ; matrice définie positive (xᵀ × A × x > 0) ; décomposition en valeurs singulières A = U × Σ × Vᵀ ; ajout à valider par JG : décomposition de Cholesky A = L × Lᵀ et simulation de normales corrélées.
- **Démonstrations à écrire** : équations normales par l'orthogonalité du résidu.
- **Animation vectorielle** : vecteur projeté sur un plan qui tourne en perspective ; cercle transformé en ellipse par la SVD.
- **Prérequis** : 12, 13.
- **Sert à** : 15, 31, 46 ; régression et composantes principales (Stat, examen SRM), Proba 32.
- **État** : prévue (validée, DEC-121).

### 62. Surfaces quadriques et régions de l'espace : lire et dessiner un domaine à trois variables

- **Compétence visée** : reconnaître une quadrique, dessiner une région de R³ définie par des inégalités et lire ses bornes.
- **Notions et formules** : traces dans les plans x = k, y = k, z = k ; cylindre, sphère, ellipsoïde, cône, paraboloïdes elliptique et hyperbolique, hyperboloïdes à une et deux nappes, équations réduites ; région définie par un système d'inégalités (tétraèdre x, y, z ≥ 0 et x + y + z ≤ 1, région sous z = 4 − x² − y², boule, région entre un cône et une sphère) ; projection (ombre) sur un plan de coordonnées ; domaine d'une fonction de trois variables.
- **Démonstrations à écrire** : reconnaître une quadrique en complétant les carrés.
- **Animation vectorielle** : surfaces construites trace par trace, plans de coupe qui glissent ; région qui tourne en perspective, puis ombre portée au sol qui donne les bornes. C'est la base visuelle de DEC-133.
- **Prérequis** : 1, 10, 61.
- **Sert à** : 51, 52, 53 ; Proba 64 (lois jointes sur un domaine à trois variables).
- **État** : prévue (proposée, à valider par JG).

### 51. Fonctions de plusieurs variables : domaine, image, limites et continuité

- **Compétence visée** : trouver et tracer le domaine d'une fonction de deux ou trois variables, prouver une limite ou son absence.
- **Notions et formules** : domaine et image (disque, demi-plan, région sous une parabole, boule, demi-espace) ; graphe, courbes et surfaces de niveau ; distance √((x − a)² + (y − b)²) ; définition (ε, δ) de la limite ; majoration et polaires ; non-existence par deux chemins (droites y = m × x, paraboles y = k × x²) ; continuité, prolongement.
- **Démonstrations à écrire** : x² × y / (x² + y²) → 0 par majoration ; x × y / (x² + y²) n'a pas de limite en (0, 0).
- **Animation vectorielle** : domaine construit inégalité par inégalité (chaque condition hachure son demi-plan, l'intersection reste colorée) ; disque δ qui rétrécit autour du point ; deux chemins qui arrivent à des hauteurs différentes sur la surface en rotation.
- **Prérequis** : 4, 10, 56, 62.
- **Sert à** : 52 à 55 ; supports des lois jointes (Proba 11, 16, 64).
- **État** : prévue.

### 52. Domaines et intégrales multiples : intégrales doubles et triples, deux ordres d'intégration et sommes doubles

- **Compétence visée** : calculer une intégrale double ou triple sur une région quelconque, dans les deux ordres, et intervertir une somme double.
- **Notions et formules** : somme de Riemann double ; régions de type I (a ≤ x ≤ b, g₁(x) ≤ y ≤ g₂(x)) et de type II ; théorème de Fubini ; intervertir l'ordre en redessinant la région ; intégrale triple par projection ; aire, volume, valeur moyenne ; Σᵢ Σⱼ aᵢⱼ et changement de région de sommation, Σ_{i=0}^{n} Σ_{j=0}^{i} = Σ_{j=0}^{n} Σ_{i=j}^{n}.
- **Démonstrations à écrire** : un même exemple calculé dans les deux ordres ; interversion d'une somme triangulaire.
- **Animation vectorielle** : région construite courbe par courbe ; bande verticale qui balaie la région, puis bande horizontale ; tétraèdre en rotation, tranché par des plans ; points du réseau triangulaire regroupés par lignes puis par colonnes.
- **Prérequis** : 7, 51.
- **Sert à** : 53, 55, 63 ; Proba 11, 16, 17, 23 et 64 (P(X < Y), marginales, convolution) ; examen P.
- **État** : prévue.

### 53. Changement de variables dans les intégrales multiples : polaires, cylindriques, sphériques et jacobien

- **Compétence visée** : choisir des coordonnées adaptées, calculer un jacobien, transformer une région.
- **Notions et formules** : matrice jacobienne, déterminant |J| ; dx dy = r × dr dθ ; dV = r × dr dθ dz ; dV = ρ² × sin φ × dρ dθ dφ ; changement linéaire puis quelconque ; image d'un domaine ; ∫ exp(−x²) dx = √π ; aires, volumes et valeurs moyennes.
- **Démonstrations à écrire** : r × dr dθ par le petit rectangle polaire déformé ; ∫ exp(−x²) dx = √π par le carré de l'intégrale.
- **Animation vectorielle** : quadrillage (r, θ) qui se déforme en secteurs ; petit élément de volume sphérique qui se construit ; région de départ qui se transforme en région d'arrivée ; calcul aussi fait en cartésiennes pour comparer.
- **Prérequis** : 12, 52, 60.
- **Sert à** : 63 ; Proba 65 (jacobien, Box-Muller), constante de la loi normale (Proba 10).
- **État** : prévue.

### 63. Fonction bêta : définition, lien avec la fonction gamma et intégrales de type bêta

- **Compétence visée** : reconnaître et calculer une intégrale de type bêta, relier B et Γ.
- **Notions et formules** : B(a, b) = ∫₀¹ t^{a − 1} × (1 − t)^{b − 1} dt, a > 0, b > 0 ; B(a, b) = B(b, a) ; B(a, b) = Γ(a) × Γ(b) / Γ(a + b) ; forme 2 × ∫₀^{π/2} sin^{2a − 1} θ × cos^{2b − 1} θ dθ ; Γ(1/2) = √π ; ∫₀¹ x^m × (1 − x)^n dx = m! × n! / (m + n + 1)! ; moments E(X^k) de la loi bêta.
- **Démonstrations à écrire** : Γ(a) × Γ(b) écrit comme intégrale double, changement x = u × v, y = u × (1 − v) et son jacobien, puis Fubini.
- **Animation vectorielle** : quart de plan balayé, puis transformé en bande (u, v) ; courbes t^{a − 1} × (1 − t)^{b − 1} qui changent de forme avec a et b.
- **Prérequis** : 8, 53, 59.
- **Sert à** : Proba 22 (loi bêta), Proba 17 (statistiques d'ordre de l'uniforme), lois a priori bêta (Stat bayésien) ; examen P.
- **État** : prévue (proposée, à valider par JG).

### 54. Dérivées directionnelles, dérivation en chaîne et développement de Taylor à plusieurs variables

- **Compétence visée** : calculer une dérivée directionnelle et un plan tangent, dériver en chaîne, écrire Taylor d'ordre deux.
- **Notions et formules** : dérivée partielle comme limite ; théorème de Schwarz ; différentiabilité (approximation linéaire), distincte de l'existence des dérivées partielles ; D_u f = ∇f · u, plus forte pente ; plan tangent z = f(a, b) + f_x × (x − a) + f_y × (y − b) ; dérivation en chaîne pour f(x(t), y(t)) et f(x(u, v), y(u, v)) ; dérivation implicite ; Taylor d'ordre deux avec la hessienne ; descente de gradient.
- **Démonstrations à écrire** : D_u f = ∇f · u ; contre-exemple de dérivées partielles sans continuité.
- **Animation vectorielle** : flèche qui tourne autour du point et pente qui varie, maximale le long du gradient ; plan tangent qui se pose sur la surface ; pas de descente sur les lignes de niveau.
- **Prérequis** : 10, 13.
- **Sert à** : 15, 66 ; méthode delta (Proba 29, examen ASTAM), optimisation de la vraisemblance (Stat).
- **État** : prévue.

### 55. Dériver une intégrale : la règle de Leibniz

- **Compétence visée** : dériver une intégrale dont l'intégrande et les bornes dépendent d'un paramètre.
- **Notions et formules** : d/dt ∫_{a(t)}^{b(t)} f(x, t) dx = f(b(t), t) × b'(t) − f(a(t), t) × a'(t) + ∫ ∂f/∂t dx ; conditions de validité ; cas des seules bornes variables ; dérivée de E((X − d)₊) = −(1 − F(d)) ; dérivée de la répartition d'une somme ; ∫ x² × exp(−t × x) dx en dérivant par rapport à t.
- **Démonstrations à écrire** : la règle à partir du théorème fondamental et de la dérivation en chaîne ; dérivée de la perte excédentaire.
- **Animation vectorielle** : région sous la surface dont le bord et la hauteur bougent ensemble ; les trois contributions colorées séparément.
- **Prérequis** : 7, 10, 52.
- **Sert à** : Proba 19 et 67 (perte excédentaire), Proba 23 (convolution), franchise optimale (Act).
- **État** : prévue.

### 15. Optimisation : convexité et multiplicateurs de Lagrange

- **Compétence visée** : reconnaître un problème convexe, optimiser sous contrainte, interpréter le multiplicateur.
- **Notions et formules** : ensemble et fonction convexes ; minimum global d'une fonction convexe ; contrainte g(x, y) = c ; ∇f = λ × ∇g ; lagrangien L = f − λ × (g − c) ; λ comme sensibilité de l'optimum à c.
- **Démonstrations à écrire** : condition de Lagrange par la tangence des lignes de niveau.
- **Animation vectorielle** : lignes de niveau qui se dilatent jusqu'à toucher la contrainte ; gradients alignés au point de contact.
- **Prérequis** : 10, 14.
- **Sert à** : 47, 66 ; estimation sous contrainte (Stat), allocation de portefeuille (Act), examen ASTAM.
- **État** : prévue (validée, DEC-121).

### 16. Calcul numérique : virgule flottante, Newton-Raphson, trapèzes et Simpson

- **Compétence visée** : estimer une erreur d'arrondi, résoudre une équation et approcher une intégrale numériquement.
- **Notions et formules** : virgule flottante, erreur relative ; dichotomie ; Newton-Raphson xₙ₊₁ = xₙ − f(xₙ) / f'(xₙ), convergence quadratique ; méthode des trapèzes et de Simpson, ordres d'erreur.
- **Démonstrations à écrire** : formule de Newton par la tangente ; formule des trapèzes.
- **Animation vectorielle** : tangentes successives qui convergent vers la racine ; trapèzes puis paraboles sous la courbe.
- **Prérequis** : 5, 7, Statistique 31.
- **Sert à** : 17, 64 ; taux de rendement interne (examen FM), maximum de vraisemblance numérique (ASTAM).
- **État** : prévue (validée, DEC-121).

### 17. Équations différentielles du premier ordre et méthode d'Euler

- **Compétence visée** : résoudre une équation séparable ou linéaire, relier taux instantané et survie, approcher une solution.
- **Notions et formules** : équation y' = f(t, y) ; séparable ; linéaire y' + a(t) × y = b(t), facteur intégrant ; condition initiale ; S'(x) = −μ(x) × S(x) et S(x) = exp(−∫₀ˣ μ(t) dt) ; méthode d'Euler yₙ₊₁ = yₙ + h × f(tₙ, yₙ).
- **Démonstrations à écrire** : survie à partir du taux instantané de mortalité.
- **Animation vectorielle** : champ de pentes, pas d'Euler qui suivent les flèches, solution exacte superposée.
- **Prérequis** : 7, 16.
- **Sert à** : 18, 57, 64 ; Proba 25 (taux de panne), force d'intérêt (FM), Thiele (ALTAM).
- **État** : prévue (validée, DEC-121).

### 64. Interpolation et analyse numérique : Lagrange, Newton, splines, point fixe, méthodes itératives et Runge-Kutta

- **Compétence visée** : interpoler une table, résoudre par itération, intégrer une équation différentielle par Runge-Kutta.
- **Notions et formules** : interpolation linéaire et répartition uniforme des décès ; polynôme de Lagrange Σ yᵢ × Lᵢ(x) ; différences divisées de Newton ; erreur d'interpolation, phénomène de Runge ; splines cubiques ; dérivation numérique ; point fixe xₙ₊₁ = g(xₙ), contraction |g'| < 1 ; Jacobi et Gauss-Seidel ; propagation des erreurs ; Runge-Kutta d'ordres 2 et 4, erreurs locale et globale, stabilité.
- **Démonstrations à écrire** : erreur d'interpolation linéaire ; convergence du point fixe pour une contraction.
- **Animation vectorielle** : polynôme qui passe par les points et oscille aux bords (Runge) ; spline qui reste lisse ; quatre pentes de Runge-Kutta tracées sur un pas, comparées au pas d'Euler.
- **Prérequis** : 9, 12, 16, 17.
- **Sert à** : 18 ; tables de mortalité (examens FAM et ALTAM), Thiele et Kolmogorov numériques (ALTAM), 45 et 46.
- **État** : prévue (proposée, à valider par JG).

### 57. Équations différentielles : substitution homogène, équation de Bernoulli et ordre deux à coefficients constants

- **Compétence visée** : classer une équation différentielle et résoudre les types homogène, Bernoulli et ordre deux à coefficients constants.
- **Notions et formules** : ordre, linéarité, ordinaire ou aux dérivées partielles ; rappel séparable et linéaire ; substitution y = v × x ; Bernoulli z = y^{1 − n} ; a × y'' + b × y' + c × y = 0, équation caractéristique, racines distinctes, double, complexes ; coefficients indéterminés ; conditions initiales ; ordres supérieurs.
- **Démonstrations à écrire** : pourquoi z = y^{1 − n} rend Bernoulli linéaire ; solution t × e^{rt} pour une racine double.
- **Animation vectorielle** : courbes solutions pour les trois cas de racines (exponentielles, amortissement, oscillation amortie).
- **Prérequis** : 17, 24.
- **Sert à** : 33, 58 ; modèles de croissance (Act), ACT-1003.
- **État** : prévue.

### 58. Transformée de Laplace : propriétés, inverse, convolution et équations différentielles

- **Compétence visée** : calculer une transformée et son inverse, résoudre une équation différentielle avec conditions initiales.
- **Notions et formules** : L{f}(s) = ∫₀^∞ e^{−st} × f(t) dt ; ordre exponentiel et existence ; transformées usuelles ; linéarité, translation, dérivée de la transformée ; L{f'} = s × F(s) − f(0) ; inverse par fractions partielles ; L{f ∗ g} = F(s) × G(s) ; M_X(−s) transformée de Laplace de la densité.
- **Démonstrations à écrire** : L{f'} par parties ; théorème de convolution par Fubini dans les deux ordres.
- **Animation vectorielle** : région triangulaire 0 ≤ τ ≤ t balayée par bandes verticales puis horizontales pour la convolution.
- **Prérequis** : 8, 56, 57.
- **Sert à** : Proba 15 et 23 (génératrice des moments, convolution), modèles de ruine (Act), ACT-1003.
- **État** : prévue.

### 18. Systèmes différentiels et exponentielle de matrice : les équations de Kolmogorov

- **Compétence visée** : écrire un modèle à plusieurs états, établir et résoudre les équations de Kolmogorov.
- **Notions et formules** : intensités de transition μᵢⱼ ; probabilités ₜpᵢⱼ ; équation progressive d/dt P(t) = P(t) × Q ; exponentielle de matrice exp(t × Q) = Σ tⁿ × Qⁿ / n! ; résolution par Euler, par Runge-Kutta (64) et par diagonalisation.
- **Démonstrations à écrire** : équation progressive sur un petit intervalle h.
- **Animation vectorielle** : probabilités qui circulent entre les états d'un diagramme valide, malade, décédé.
- **Prérequis** : 9, 13, 17.
- **Sert à** : examen ALTAM (Kolmogorov, Thiele), Proba 40 (chaînes à temps continu), 32.
- **État** : prévue (validée, DEC-121).

### 19. Lire et écrire une démonstration : logique, ensembles, contraposée et absurde

- **Compétence visée** : nier un énoncé, choisir le type de preuve, trouver un contre-exemple.
- **Notions et formules** : propositions, connecteurs, implication et équivalence ; quantificateurs ∀ et ∃, négation ; ensembles, inclusion, union, intersection, complémentaire, lois de De Morgan ; produit cartésien ; preuve directe, contraposée, absurde, récurrence ; contre-exemple.
- **Démonstrations à écrire** : toute la vidéo ; irrationalité de √2.
- **Animation vectorielle** : diagrammes de Venn qui se colorient pour De Morgan.
- **Prérequis** : 3.
- **Sert à** : 20, 21, 27, 65 ; Proba 1 et 63 (événements), examen P (ensembles).
- **État** : prévue (validée, DEC-121).

### 65. Nombres réels : borne supérieure, dénombrabilité et argument diagonal de Cantor

- **Compétence visée** : manipuler borne supérieure et inférieure, prouver qu'un ensemble est dénombrable ou non.
- **Notions et formules** : majorant, minorant ; sup A et inf A, caractérisation : pour tout ε > 0, il existe a dans A avec a > sup A − ε ; axiome de la borne supérieure ; propriété d'Archimède ; densité de Q ; ensembles finis et dénombrables ; N × N et Q dénombrables ; R non dénombrable ; réunion dénombrable d'ensembles dénombrables.
- **Démonstrations à écrire** : argument diagonal de Cantor ; dénombrabilité de N × N.
- **Animation vectorielle** : chemin en zigzag qui parcourt la grille N × N ; diagonale de développements décimaux qui se modifie chiffre par chiffre.
- **Prérequis** : 3, 19.
- **Sert à** : 20 (suites monotones bornées), 21 (unions dénombrables dans une tribu), 29.
- **État** : prévue (proposée, à valider par JG).

### 20. Convergence rigoureuse : epsilon, bornes et convergence uniforme

- **Compétence visée** : écrire une preuve de convergence avec ε, utiliser les suites monotones, distinguer convergence simple et uniforme.
- **Notions et formules** : définition |uₙ − ℓ| < ε à partir d'un rang ; unicité de la limite ; suite croissante majorée ; suites de Cauchy ; convergence simple et uniforme de fonctions, sup |fₙ − f| → 0 ; ajout à valider par JG : dérivation et intégration terme à terme justifiées par la convergence uniforme (vidéo 9).
- **Démonstrations à écrire** : une suite croissante majorée converge (par la borne supérieure, 65).
- **Animation vectorielle** : bande d'epsilon autour de la limite ; bande uniforme autour d'une courbe que les fₙ finissent par ne plus quitter.
- **Prérequis** : 4, 9, 19.
- **Sert à** : 21, 22, 29 ; Proba 29 (modes de convergence).
- **État** : prévue (validée, DEC-121).

### 21. Tribus, mesures et espace probabilisé

- **Compétence visée** : vérifier qu'une famille est une tribu, utiliser une mesure, définir une variable aléatoire mesurable.
- **Notions et formules** : tribu (contient Ω, stable par complémentaire et union dénombrable) ; tribu engendrée, tribu borélienne ; mesure, additivité dénombrable ; continuité croissante et décroissante ; espace probabilisé (Ω, F, P) ; fonction mesurable, variable aléatoire.
- **Démonstrations à écrire** : continuité croissante d'une mesure.
- **Animation vectorielle** : tribu engendrée par une partition, qui se remplit par unions successives.
- **Prérequis** : 19, 20, Probabilités 1.
- **Sert à** : 22, 43 ; Proba 35 et 63.
- **État** : prévue (validée, DEC-121).

### 22. Intégrale de Lebesgue et espérance

- **Compétence visée** : construire l'intégrale par fonctions étagées, écrire l'espérance comme une intégrale, appliquer les théorèmes de convergence.
- **Notions et formules** : fonctions étagées ; intégrale d'une fonction positive comme borne supérieure ; intégrable ; E(X) = ∫ X dP ; E(X) = ∫₀^∞ P(X > t) dt pour X ≥ 0 ; convergence monotone ; convergence dominée ; lemme de Fatou.
- **Démonstrations à écrire** : espérance comme intégrale de la survie (Fubini sur la région 0 ≤ t ≤ x).
- **Animation vectorielle** : tranches verticales (Riemann) contre tranches horizontales (Lebesgue) ; même région balayée dans les deux ordres pour la formule de la survie.
- **Prérequis** : 7, 20, 21.
- **Sert à** : 67, 39, 43 ; Proba 35, examen P (espérance par la survie).
- **État** : prévue (validée, DEC-121).

### 23. Problèmes de synthèse : les mathématiques des examens d'actuariat

- **Compétence visée** : choisir la bonne méthode et résoudre des problèmes chronométrés à choix multiples.
- **Notions et formules** : toutes celles des vidéos 1 à 18 et des leçons du volet baccalauréat qui s'y rattachent (56, 59, 60, 63, 64) ; pièges classiques (bornes oubliées, ordre d'intégration, signe du jacobien).
- **Démonstrations à écrire** : corrections complètes, chaque étape justifiée sur place ou rattachée à la vidéo qui l'a montrée.
- **Animation vectorielle** : une figure par problème, région d'intégration construite et balayée dans les deux ordres quand il y en a une.
- **Prérequis** : 1 à 18.
- **Sert à** : examens P, FM, SRM, FAM, ALTAM et ASTAM.
- **État** : prévue (validée, DEC-121).

## Volet licence

### 27. Mathématiques discrètes : relations, dénombrement avancé et graphes

- **Compétence visée** : utiliser relations d'équivalence et inclusion-exclusion, raisonner sur des graphes et des arbres.
- **Notions et formules** : relation d'équivalence, classes, ordre ; inclusion-exclusion |A ∪ B ∪ C| ; principe des tiroirs ; graphes, degrés, Σ deg = 2 × |E| ; chemins, cycles, connexité ; arbres, |E| = |V| − 1 ; parcours en largeur et en profondeur.
- **Démonstrations à écrire** : lemme des poignées de main ; un arbre à n sommets a n − 1 arêtes.
- **Animation vectorielle** : graphe qui se construit arête par arête, parcours coloré en largeur.
- **Prérequis** : 19.
- **Sert à** : 37 ; Proba 62 ; chaînes de Markov (Proba 37).
- **État** : prévue.

### 28. Intégrales multiples et calcul vectoriel : intégrales curvilignes, théorèmes de Green et de Stokes

- **Compétence visée** : calculer une intégrale curviligne et de surface, appliquer Green, Stokes et la divergence.
- **Notions et formules** : champ de vecteurs ; divergence, rotationnel, laplacien ; intégrale curviligne ∫ F · dr ; champ conservatif et potentiel ; théorème de Green ; intégrale de surface et flux ; théorème de Stokes ; théorème de la divergence (Fubini et coordonnées : renvoi aux vidéos 52 et 53).
- **Démonstrations à écrire** : Green sur un rectangle.
- **Animation vectorielle** : champ de flèches, petites circulations qui s'annulent à l'intérieur et laissent le bord ; surface qui tourne avec son flux.
- **Prérequis** : 10, 52, 53, 60, Statistique 31.
- **Sert à** : 36, 70, 49 ; finance continue.
- **État** : prévue.

### 29. Espaces métriques : ouverts, fermés, compacts et continuité

- **Compétence visée** : travailler avec une distance, des ouverts, des fermés et des compacts.
- **Notions et formules** : distance, boules ; ouverts, fermés, adhérence ; suites de Cauchy, espace complet ; compacité séquentielle ; Bolzano-Weierstrass ; continuité, continuité uniforme ; théorème des bornes atteintes ; théorème du point fixe de Banach.
- **Démonstrations à écrire** : une fonction continue sur un compact atteint ses bornes.
- **Animation vectorielle** : boules pour plusieurs distances (ronde, carrée, losange) ; suite extraite qui converge.
- **Prérequis** : 20, 65.
- **Sert à** : 30, 41, 66, 68.
- **État** : prévue.

### 30. Analyse réelle : intégrale de Riemann, accroissements finis et Taylor avec reste

- **Compétence visée** : construire l'intégrale de Riemann et démontrer les grands théorèmes de l'analyse.
- **Notions et formules** : subdivisions, sommes de Darboux inférieures et supérieures, intégrabilité ; intégrabilité des fonctions continues ; théorème de Rolle ; accroissements finis ; Taylor-Lagrange ; Taylor avec reste intégral.
- **Démonstrations à écrire** : Rolle, puis accroissements finis ; Taylor avec reste intégral par parties répétées.
- **Animation vectorielle** : sommes de Darboux qui se resserrent ; corde parallèle à une tangente.
- **Prérequis** : 29.
- **Sert à** : 22, 66, 67.
- **État** : prévue.

### 66. Théorèmes des fonctions implicites et des fonctions inverses

- **Compétence visée** : décider quand une équation définit localement une fonction et calculer ses dérivées.
- **Notions et formules** : différentielle, jacobienne ; théorème des fonctions inverses (jacobien non nul, inverse local de classe C¹, J_{f⁻¹} = (J_f)⁻¹) ; théorème des fonctions implicites pour F(x, y) = 0, dy/dx = −(∂F/∂x) / (∂F/∂y), puis pour un système ; contre-exemples quand le jacobien s'annule ; lien avec Lagrange.
- **Démonstrations à écrire** : idée de la preuve par le point fixe de Banach (vidéo 29).
- **Animation vectorielle** : courbe de niveau F = 0 qui, vue de près, devient le graphe d'une fonction, sauf au point où la tangente est verticale.
- **Prérequis** : 29, 30, 54.
- **Sert à** : 15 (justification de Lagrange), 49 ; Proba 65 (changement de variables inverse).
- **État** : prévue (proposée, à valider par JG).

### 67. Intégrale de Stieltjes et lois mixtes

- **Compétence visée** : écrire et calculer une espérance pour une loi discrète, continue ou mixte avec une seule formule.
- **Notions et formules** : sommes de Riemann-Stieltjes Σ g(ξᵢ) × (F(xᵢ) − F(xᵢ₋₁)) ; fonctions à variation bornée ; F dérivable : dF = f(x) dx ; F en escalier : somme des sauts ; loi mixte, masse en 0 et densité ; E(g(X)) = ∫ g dF ; intégration par parties ∫ g dF = [g × F] − ∫ F dg ; Lebesgue-Stieltjes et continuité absolue.
- **Démonstrations à écrire** : espérance d'un paiement avec franchise et plafond pour une loi mixte.
- **Animation vectorielle** : répartition mixte avec un saut en 0 ; rectangles de Stieltjes qui épousent le saut puis la partie continue.
- **Prérequis** : 22, 30, Probabilités 14.
- **Sert à** : Proba 19 et 67 (paiements avec franchise et plafond), lois mixtes de l'examen P, modèles de sinistres (Act).
- **État** : prévue (proposée, à valider par JG).

### 31. Produit scalaire, théorème spectral et formes quadratiques

- **Compétence visée** : diagonaliser orthogonalement une matrice symétrique et étudier une forme quadratique.
- **Notions et formules** : produit scalaire général, Cauchy-Schwarz ; matrices orthogonales ; théorème spectral A = Q × D × Qᵀ ; forme quadratique xᵀ × A × x ; signature ; quotient de Rayleigh.
- **Démonstrations à écrire** : les valeurs propres d'une matrice symétrique réelle sont réelles ; vecteurs propres orthogonaux.
- **Animation vectorielle** : ellipse de niveau dont les axes s'alignent sur les vecteurs propres.
- **Prérequis** : 14, 26.
- **Sert à** : 32, 39, 46, 47 ; Stat 72 et 73, Proba 32.
- **État** : prévue.

### 32. Réduction de Jordan et exponentielle d'une matrice quelconque

- **Compétence visée** : réduire une matrice non diagonalisable et calculer exp(t × A).
- **Notions et formules** : polynôme minimal ; théorème de Cayley-Hamilton ; blocs de Jordan ; décomposition A = D + N avec D × N = N × D ; exp(t × A) = exp(t × D) × exp(t × N) ; N nilpotente.
- **Démonstrations à écrire** : exponentielle d'un bloc de Jordan 2 × 2.
- **Animation vectorielle** : cisaillement qui s'ajoute à un étirement, trajectoires d'un système 2 × 2.
- **Prérequis** : 18, 31.
- **Sert à** : 33, 68.
- **État** : prévue.

### 33. Équations différentielles linéaires d'ordre deux et systèmes linéaires

- **Compétence visée** : résoudre une équation d'ordre deux et un système linéaire, lire un portrait de phase.
- **Notions et formules** : espace des solutions, wronskien ; variation des constantes ; système X' = A × X, solution exp(t × A) × X₀ ; portrait de phase selon les valeurs propres (ordre deux à coefficients constants : renvoi à 57).
- **Démonstrations à écrire** : formule de variation des constantes.
- **Animation vectorielle** : portraits de phase qui se dessinent trajectoire par trajectoire.
- **Prérequis** : 32, 57.
- **Sert à** : 68, 69, 35.
- **État** : prévue.

### 68. Équations différentielles : existence et unicité, systèmes non linéaires et stabilité

- **Compétence visée** : garantir l'existence et l'unicité d'une solution, étudier la stabilité d'un équilibre.
- **Notions et formules** : problème de Cauchy ; condition de Lipschitz ; théorème de Cauchy-Lipschitz (Picard-Lindelöf), itérées de Picard ; lemme de Grönwall ; dépendance continue aux conditions initiales ; solution maximale, explosion (y' = y²), non-unicité (y' = √|y|) ; systèmes autonomes, équilibres, linéarisation par la jacobienne ; nœud, col, foyer, centre ; fonction de Lyapunov ; modèles logistique et proie-prédateur.
- **Démonstrations à écrire** : existence par les itérées de Picard et le point fixe ; unicité par Grönwall.
- **Animation vectorielle** : itérées de Picard qui se rapprochent de la solution ; champ de vecteurs proie-prédateur avec orbites fermées.
- **Prérequis** : 20, 29, 33.
- **Sert à** : 45 ; Proba 55 (existence et unicité pour les équations différentielles stochastiques).
- **État** : prévue (proposée, à valider par JG).

### 69. Solutions en séries entières des équations différentielles

- **Compétence visée** : résoudre une équation à coefficients variables par une série entière ou par Frobenius.
- **Notions et formules** : point ordinaire, point singulier régulier ; y = Σ aₙ × xⁿ, relation de récurrence sur les aₙ ; rayon de convergence ; équations d'Airy, d'Hermite, de Legendre ; Frobenius y = x^r × Σ aₙ × xⁿ, équation indicielle ; Bessel (aperçu).
- **Démonstrations à écrire** : récurrence des coefficients pour l'équation d'Airy.
- **Animation vectorielle** : sommes partielles de la série qui suivent la solution sur un intervalle de plus en plus grand.
- **Prérequis** : 9, 25, 33.
- **Sert à** : 34, 70 ; polynômes d'Hermite (Proba 44, mouvement brownien).
- **État** : prévue (proposée, à valider par JG).

### 34. Séries de Fourier et transformée de Fourier

- **Compétence visée** : calculer des coefficients de Fourier, discuter la convergence, utiliser la transformée et la convolution.
- **Notions et formules** : fonctions périodiques ; aₙ et bₙ, forme complexe cₙ ; théorème de Dirichlet ; égalité de Parseval ; transformée de Fourier, inverse ; transformée d'une convolution = produit des transformées.
- **Démonstrations à écrire** : orthogonalité des sin et cos ; coefficients d'un créneau.
- **Animation vectorielle** : somme de sinusoïdes qui construit le créneau, phénomène de Gibbs ; cercles tournants (épicycles).
- **Prérequis** : 24, 30.
- **Sert à** : 35, 39, 70 ; Proba 30 (fonction caractéristique), signal.
- **État** : prévue.

### 35. Introduction aux équations aux dérivées partielles : équation de la chaleur et équation de Black-Scholes

- **Compétence visée** : résoudre l'équation de la chaleur par séparation des variables et la relier au mouvement brownien.
- **Notions et formules** : ∂u/∂t = k × ∂²u/∂x² ; conditions initiales et aux limites ; séparation u = X(x) × T(t) ; série de Fourier de la solution ; noyau de la chaleur, densité normale ; équation de Black-Scholes et changement de variables vers la chaleur.
- **Démonstrations à écrire** : séparation des variables sur une barre.
- **Animation vectorielle** : profil de température qui s'aplatit ; cloche gaussienne qui s'étale.
- **Prérequis** : 34.
- **Sert à** : 70, 45 ; Proba 46, Act 62.
- **État** : prévue.

### 70. Équations aux dérivées partielles : classification, ondes, Laplace, Poisson et fonctions de Green

- **Compétence visée** : classer une équation d'ordre deux et résoudre les équations des ondes et de Laplace.
- **Notions et formules** : équations du premier ordre, méthode des caractéristiques ; classification par B² − 4 × A × C ; équation des ondes, formule de d'Alembert u = F(x − c × t) + G(x + c × t) ; Laplace Δu = 0 et Poisson Δu = f ; fonctions harmoniques, principe du maximum ; Dirichlet et Neumann sur un rectangle et un disque ; fonction de Green d'un problème aux limites.
- **Démonstrations à écrire** : formule de d'Alembert par les variables ξ = x − c × t et η = x + c × t.
- **Animation vectorielle** : deux ondes qui partent en sens opposés ; droites caractéristiques dans le plan (x, t) ; surface harmonique tendue sur son bord.
- **Prérequis** : 28, 34, 35.
- **Sert à** : 44, 45 ; finance continue.
- **État** : prévue (proposée, à valider par JG).

### 36. Analyse complexe : fonctions holomorphes, intégrales de contour et résidus

- **Compétence visée** : reconnaître une fonction holomorphe et calculer des intégrales par les résidus.
- **Notions et formules** : dérivabilité complexe, conditions de Cauchy-Riemann ; intégrale de contour ; théorème et formule de Cauchy ; séries de Laurent et classification des singularités ; résidus ; théorème des résidus ; intégrales réelles par les résidus.
- **Démonstrations à écrire** : calcul de ∫ 1/(1 + x²) dx = π par un demi-cercle.
- **Animation vectorielle** : contour qui se déforme sans franchir les pôles ; demi-cercle qui grandit.
- **Prérequis** : 24, 28.
- **Sert à** : 39 ; inversion de fonctions caractéristiques (Proba 30).
- **État** : prévue.

### 37. Structures algébriques 1 : groupes, sous-groupes, quotients et actions

- **Compétence visée** : reconnaître un groupe, ses sous-groupes et ses quotients, utiliser une action de groupe.
- **Notions et formules** : groupe, sous-groupe, ordre ; morphismes, noyau, image ; théorème de Lagrange ; sous-groupe distingué, groupe quotient, théorèmes d'isomorphisme ; groupe symétrique, signature ; actions, orbites, stabilisateurs ; théorèmes de Sylow (énoncé et usage).
- **Démonstrations à écrire** : théorème de Lagrange par les classes à gauche.
- **Animation vectorielle** : symétries d'un triangle qui se composent ; classes qui pavent le groupe.
- **Prérequis** : 19, 27.
- **Sert à** : 38, 71 ; culture mathématique.
- **État** : prévue (seconde moitié de l'ancien contenu déplacée en 71).

### 38. Arithmétique : divisibilité, congruences et cryptographie à clé publique

- **Compétence visée** : calculer un PGCD, résoudre des congruences, expliquer le chiffrement RSA.
- **Notions et formules** : division euclidienne ; algorithme d'Euclide, identité de Bézout ; nombres premiers, théorème fondamental de l'arithmétique ; congruences, inverse modulo n ; petit théorème de Fermat, théorème d'Euler ; restes chinois ; RSA.
- **Démonstrations à écrire** : petit théorème de Fermat ; correction du déchiffrement RSA.
- **Animation vectorielle** : horloge modulo n ; étapes d'Euclide en rectangles emboîtés.
- **Prérequis** : 37.
- **Sert à** : 71 ; générateurs de nombres pseudo-aléatoires (Stat, simulation).
- **État** : prévue.

### 71. Structures algébriques 2 : anneaux, idéaux, corps et polynômes

- **Compétence visée** : travailler dans un anneau, un quotient et un anneau de polynômes, construire un corps fini.
- **Notions et formules** : anneau, sous-anneau, morphisme ; idéal, anneau quotient, Z/nZ ; théorèmes d'isomorphisme ; anneaux intègres, principaux, euclidiens ; K[X], division euclidienne, polynômes irréductibles ; corps de rupture ; corps finis F_p et F_{p^n} ; modules (aperçu).
- **Démonstrations à écrire** : Z/nZ est un corps si et seulement si n est premier.
- **Animation vectorielle** : tables d'addition et de multiplication modulo n qui se colorient ; construction de F₄.
- **Prérequis** : 37, 38.
- **Sert à** : codes correcteurs, cryptographie ; culture mathématique.
- **État** : prévue (proposée, à valider par JG).

### 39. Espaces de Hilbert et projections : introduction à l'analyse fonctionnelle

- **Compétence visée** : travailler dans un espace de Hilbert et projeter sur un sous-espace fermé.
- **Notions et formules** : normes, espaces complets ; produit scalaire, espace de Hilbert ; L² ; théorème de projection ; bases hilbertiennes, Parseval ; séries de Fourier comme bases.
- **Démonstrations à écrire** : théorème de projection par l'identité du parallélogramme.
- **Animation vectorielle** : projection d'une fonction sur les premiers vecteurs de Fourier, erreur qui diminue.
- **Prérequis** : 22, 31, 34.
- **Sert à** : 42 ; Proba 35 (espérance conditionnelle comme projection), Stat 101.
- **État** : prévue.

### 40. Problèmes de synthèse : niveau licence de mathématiques

- **Compétence visée** : démontrer et calculer sur l'ensemble de la licence.
- **Notions et formules** : toutes celles du volet licence (27 à 39 et 66 à 71).
- **Démonstrations à écrire** : corrections complètes, chaque étape justifiée sur place ou rattachée à sa vidéo.
- **Animation vectorielle** : une figure par problème.
- **Prérequis** : volet licence.
- **Sert à** : entrée au master, concours et examens de mathématiques.
- **État** : prévue.

## Volet master

### 41. Topologie générale : espaces topologiques, connexité et compacité

- **Compétence visée** : manipuler topologies, bases, connexité et compacité.
- **Notions et formules** : topologie, ouverts, base ; continuité topologique ; topologies produit et quotient ; séparation de Hausdorff ; connexité et connexité par arcs ; compacité par recouvrements, théorème de Tychonoff (énoncé).
- **Démonstrations à écrire** : image continue d'un compact est compacte.
- **Animation vectorielle** : recouvrement ouvert dont on extrait un sous-recouvrement fini.
- **Prérequis** : 29.
- **Sert à** : 42, 49.
- **État** : prévue.

### 42. Analyse fonctionnelle : espaces de Banach, opérateurs et théorème de Hahn-Banach

- **Compétence visée** : utiliser les grands théorèmes de l'analyse fonctionnelle.
- **Notions et formules** : espaces de Banach, opérateurs bornés, norme d'opérateur ; dual ; Hahn-Banach ; représentation de Riesz ; application ouverte, graphe fermé, Banach-Steinhaus ; opérateurs compacts et théorème spectral compact.
- **Démonstrations à écrire** : Banach-Steinhaus par le lemme de Baire.
- **Animation vectorielle** : boules unité de plusieurs normes et hyperplan d'appui (Hahn-Banach).
- **Prérequis** : 39, 41.
- **Sert à** : 44 ; volets master de la Statistique et des Probabilités.
- **État** : prévue.

### 43. Mesure et intégration avancées : Radon-Nikodym, Fubini-Tonelli et espaces Lp

- **Compétence visée** : changer de mesure, intervertir des intégrales, travailler dans Lp.
- **Notions et formules** : mesures produits, Fubini-Tonelli ; mesures signées, décompositions de Hahn et de Jordan ; continuité absolue ; théorème de Radon-Nikodym, densité dν/dμ ; régularité des mesures ; espaces Lp, inégalités de Hölder et de Minkowski, complétude.
- **Démonstrations à écrire** : inégalité de Hölder ; Fubini-Tonelli sur une région, dans les deux ordres.
- **Animation vectorielle** : mesure signée séparée en parties positive et négative ; région du produit balayée dans les deux ordres.
- **Prérequis** : 22, 30.
- **Sert à** : 44 ; Proba 54 (Girsanov), changement de probabilité en finance (Act).
- **État** : prévue.

### 44. Distributions et espaces de Sobolev

- **Compétence visée** : dériver au sens des distributions et utiliser les espaces de Sobolev.
- **Notions et formules** : fonctions test ; distributions, Dirac δ ; dérivée faible ; convolution et régularisation ; espaces H¹ et W^{k,p} ; inégalité de Poincaré.
- **Démonstrations à écrire** : la dérivée de la fonction de Heaviside est δ.
- **Animation vectorielle** : suite de cloches qui se resserrent vers le Dirac.
- **Prérequis** : 42, 43.
- **Sert à** : 45.
- **État** : prévue.

### 45. Équations aux dérivées partielles : problèmes elliptiques et paraboliques, différences finies et éléments finis

- **Compétence visée** : poser un problème variationnel et le résoudre numériquement.
- **Notions et formules** : formulation faible ; théorème de Lax-Milgram ; problèmes elliptiques et paraboliques ; différences finies, schémas explicite et implicite, stabilité (condition de CFL) ; éléments finis.
- **Démonstrations à écrire** : stabilité du schéma explicite pour la chaleur.
- **Animation vectorielle** : maillage qui s'affine et solution approchée qui converge.
- **Prérequis** : 16, 35, 44 (et 70 pour la classification).
- **Sert à** : évaluation numérique d'options (Act), Proba 55 (Feynman-Kac).
- **État** : prévue.

### 46. Algèbre linéaire numérique : factorisations QR et SVD, stabilité et conditionnement

- **Compétence visée** : choisir une factorisation stable et mesurer le conditionnement d'un problème.
- **Notions et formules** : conditionnement κ(A) = ‖A‖ × ‖A⁻¹‖ ; stabilité ; factorisation QR par Householder et Givens ; SVD numérique ; moindres carrés par QR ; Cholesky ; méthodes itératives de Krylov (aperçu).
- **Démonstrations à écrire** : borne de l'erreur relative par le conditionnement.
- **Animation vectorielle** : réflexions de Householder qui annulent une colonne.
- **Prérequis** : 14, 16, 31 (et 64 pour les méthodes itératives).
- **Sert à** : régression numérique (Stat), apprentissage.
- **État** : prévue.

### 47. Optimisation convexe : dualité, conditions de Karush-Kuhn-Tucker et méthodes de points intérieurs

- **Compétence visée** : écrire un problème dual et les conditions de Karush-Kuhn-Tucker.
- **Notions et formules** : ensembles et fonctions convexes ; lagrangien, dual, dualité faible et forte, condition de Slater ; conditions de Karush-Kuhn-Tucker ; méthodes de barrière et de points intérieurs.
- **Démonstrations à écrire** : dualité faible.
- **Animation vectorielle** : région admissible et lignes de niveau ; chemin central des points intérieurs.
- **Prérequis** : 15, 31.
- **Sert à** : 48 ; volets master de la Statistique (lasso) et des Probabilités.
- **État** : prévue.

### 48. Optimisation stochastique et algorithmes pour l'apprentissage

- **Compétence visée** : analyser la descente de gradient stochastique et ses variantes.
- **Notions et formules** : gradient stochastique ; pas décroissants, conditions de Robbins-Monro ; vitesse de convergence en cas convexe ; moment, Adam ; mini-lots.
- **Démonstrations à écrire** : convergence en espérance pour une fonction fortement convexe.
- **Animation vectorielle** : trajectoires bruitées sur des lignes de niveau.
- **Prérequis** : 47, Probabilités 29.
- **Sert à** : apprentissage statistique (Stat), métiers quantitatifs.
- **État** : prévue.

### 49. Géométrie différentielle : variétés, formes différentielles et courbure

- **Compétence visée** : travailler sur une variété et intégrer une forme différentielle.
- **Notions et formules** : courbes de R³, courbure et torsion ; variétés, cartes, espace tangent ; formes différentielles, produit extérieur, dérivée extérieure ; théorème de Stokes général ; courbure de Gauss.
- **Démonstrations à écrire** : Green et la divergence comme cas de Stokes général.
- **Animation vectorielle** : repère de Frenet le long d'une hélice ; surface qui tourne avec ses courbures.
- **Prérequis** : 28, 41 (et 66 pour les cartes locales).
- **Sert à** : géométrie de l'information (Stat), culture mathématique.
- **État** : prévue.

### 50. Problèmes de synthèse : mathématiques de niveau master

- **Compétence visée** : démontrer et calculer sur l'ensemble du volet master.
- **Notions et formules** : toutes celles des vidéos 41 à 49.
- **Démonstrations à écrire** : corrections complètes.
- **Animation vectorielle** : une figure par problème.
- **Prérequis** : 41 à 49.
- **Sert à** : doctorat, métiers quantitatifs.
- **État** : prévue.
