# Parcours probabilités : programme détaillé de chaque leçon

**Statut : document de travail du 27/12/2026, à valider par JG.** Plan de référence : `docs/parcours/parcours-probabilites.md` (numéros, titres, place et prérequis). Contrôle des programmes et sources : `docs/parcours/controle-programmes-2026-12-27.md`. Couverture du cours « Session 1 » de JG : `docs/parcours/couverture-cours-session-1.md`.

## Comment lire ce document

- Les leçons sont rangées **dans l'ordre de visionnage**, volet baccalauréat puis volet master. Les numéros ne changent jamais : une leçon ajoutée (62 à 71, 72 à 78) se regarde à la place que donne le plan.
- Pour une leçon **produite**, le contenu vient de sa fiche-résumé (bibliothèque `actu-basics/parcours-probabilites/`) ; rien n'est refait. Pour une leçon **prévue**, c'est le programme à suivre au moment de l'écrire.
- **Format étudiant** (`00_STRATEGY/FORMAT_ETUDIANT.md`) pour toutes les leçons prévues : définition formelle d'abord, puis explication simple ; deux ou trois exemples résolus pas à pas ; erreurs fréquentes ; exercices gradués jusqu'au type examen ; fiche-résumé. Toujours un signe × entre deux expressions (DEC-120) ; aucune étape de démonstration supposée connue.
- **Animation vectorielle** (DEC-059, DEC-061, DEC-133) : seulement là où elle fait comprendre. Pour toute loi jointe ou somme double : la région se dessine trait par trait, des bandes la balaient au rythme de la voix, **le calcul est fait dans les deux ordres**, et une région à trois variables tourne en perspective. Démonstrations écrites à la craie, ligne par ligne (DEC-119, DEC-124). Sur le site, chaque leçon de ce type a une animation interactive (curseur de la bande, bouton qui change l'ordre).
- **Examens et cours visés.** « P 2e » renvoie à l'objectif e du thème 2 de l'examen P de la Society of Actuaries (programmes de juillet 2026 et de mars 2027) : thème 1, probabilités générales (a à g) ; thème 2, variables univariées (a à f) ; thème 3, variables multivariées (a à i). ACT-1002 « Analyse probabiliste des risques actuariels » (Université Laval) : ch. 1 dénombrement et ensembles, ch. 2 probabilité, ch. 3 conditionnement, ch. 4 variables discrètes, ch. 5 variables continues, ch. 6 vecteurs aléatoires, ch. 7 espérance conditionnelle, ch. 8 théorèmes limites. Cours universitaires : Waterloo STAT 230, 330, 333, 433, 340 ; UQAM MAT2720 ; McGill MATH 587 et 589 (master).
- Étiquette **« université et ACT-1002 »** : notion hors de l'examen P de 2026-2027 (multivarié continu), mais exigée par ACT-1002 et par les cours universitaires.

# Volet baccalauréat

## Niveau 1 · Le langage du hasard

### 1. Expérience aléatoire, univers, événements et définition d'une probabilité

- **Compétence visée** : décrire une expérience aléatoire par son univers et ses événements, puis calculer une probabilité sur un univers fini.
- **Notions et formules** : issue, univers Ω, événement, événement certain et impossible ; contraire Ā, intersection A ∩ B, union A ∪ B, incompatibles ; loi de probabilité sur un univers fini (pᵢ ≥ 0, p₁ + … + pₙ = 1) ; trois lectures (symétrie, fréquence, degré de confiance) ; P(Ā) = 1 − P(A) ; équiprobabilité : P(A) = card(A) / card(Ω).
- **Démonstrations à écrire** : règle du contraire (A ∩ Ā = ∅ et A ∪ Ā = Ω) ; formule de l'équiprobabilité (n × p = 1).
- **Animation vectorielle** : diagrammes de Venn tracés trait par trait ; fréquence de 1 000 lancers simulés qui se stabilise vers 0,5 ; grille 6 × 6 des deux dés, cases coloriées.
- **Prérequis** : Parcours statistique 4 et 5 (fractions, pourcentages).
- **Examens et cours visés** : P 1a ; ACT-1002 ch. 2 ; Waterloo STAT 230.
- **État** : produite.

### 2. Dénombrer : principe multiplicatif, arrangements et combinaisons

- **Compétence visée** : choisir la bonne formule de dénombrement en se demandant si l'ordre compte et si la répétition est permise.
- **Notions et formules** : principe multiplicatif N = n₁ × n₂ × … × n_k et principe additif ; listes avec répétition nᵏ ; factorielle, 0! = 1 ; permutations n! ; arrangements A(n, k) = n! / (n − k)! ; combinaisons C(n, k) = n! / (k! × (n − k)!), C(n, k) = C(n, n − k) ; tableau « ordre ? répétition ? ».
- **Démonstrations à écrire** : A(n, k) = n! / (n − k)! (multiplier et diviser par (n − k)!) ; C(n, k) = A(n, k) / k! (chaque groupe compté k! fois).
- **Animation vectorielle** : arbre de choix dont les chemins se multiplient ; podium qui se remplit place par place ; regroupement des listes ordonnées en paquets de k!.
- **Prérequis** : 1.
- **Examens et cours visés** : P 1b ; ACT-1002 ch. 1 ; STAT 230.
- **État** : produite.

### 3. Formule de l'union, règle du complément et paradoxe des anniversaires

- **Compétence visée** : calculer la probabilité d'une union et passer par le complément pour « au moins un ».
- **Notions et formules** : P(A ∪ B) = P(A) + P(B) − P(A ∩ B) ; cas incompatible ; formule à trois événements ; P(au moins un) = 1 − P(aucun) ; problème du chevalier de Méré ; paradoxe des anniversaires : 1 − 365 × 364 × … × (365 − n + 1) / 365ⁿ (0,507 pour n = 23).
- **Démonstrations à écrire** : formule de l'union par A ∪ B = (A \ B) ∪ B ; formule des anniversaires par les arrangements de la vidéo 2.
- **Animation vectorielle** : intersection comptée deux fois puis retirée sur le diagramme de Venn ; courbe de la probabilité des anniversaires en fonction de n, qui franchit 0,5 à n = 23.
- **Prérequis** : 1, 2.
- **Examens et cours visés** : P 1a, 1d, 1e ; ACT-1002 ch. 1 et 2.
- **État** : produite.

### 62. Dénombrement avancé : coefficients multinomiaux, étoiles et barres, inclusion-exclusion et principe des tiroirs

- **Compétence visée** : dénombrer des répartitions, des anagrammes et des unions de nombreux événements.
- **Notions et formules** : binôme de Newton (a + b)ⁿ = Σ C(n, k) × aᵏ × bⁿ⁻ᵏ et triangle de Pascal, C(n, k) = C(n − 1, k − 1) + C(n − 1, k) ; coefficient multinomial n! / (n₁! × … × n_k!) ; étoiles et barres : C(n + k − 1, k − 1) répartitions de n objets identiques en k cases, C(n − 1, k − 1) sans case vide ; inclusion-exclusion à n événements ; dérangements, proportion qui tend vers 1/e ; principe des tiroirs.
- **Démonstrations à écrire** : binôme par le choix des k facteurs « a » ; formule de Pascal ; étoiles et barres ; inclusion-exclusion par récurrence.
- **Animation vectorielle** : triangle de Pascal construit case par case ; étoiles et barres qui se déplacent ; diagramme de Venn à trois puis quatre ensembles, régions coloriées selon le nombre de fois qu'elles sont comptées.
- **Prérequis** : 2, 3.
- **Examens et cours visés** : P 1b ; ACT-1002 ch. 1.
- **État** : prévue (ajoutée le 27/12/2026).

### 4. Probabilité conditionnelle et indépendance

- **Compétence visée** : calculer une probabilité sachant une information et tester l'indépendance de deux événements.
- **Notions et formules** : P(A | B) = P(A ∩ B) / P(B) ; cas équiprobable card(A ∩ B) / card(B) ; probabilités composées P(A ∩ B) = P(B) × P(A | B) ; indépendance P(A ∩ B) = P(A) × P(B) ; indépendance des contraires ; épreuves indépendantes ; indépendance deux à deux contre mutuelle (question au public).
- **Démonstrations à écrire** : cas équiprobable ; si A et B sont indépendants, Ā et B le sont : P(Ā ∩ B) = (1 − P(A)) × P(B).
- **Animation vectorielle** : l'univers qui se réduit à B (nouvel univers) ; tableau croisé de 1 000 conducteurs dont la ligne « jeune » s'isole.
- **Prérequis** : 3 ; Parcours statistique 11 (tableaux croisés).
- **Examens et cours visés** : P 1c, 1f ; ACT-1002 ch. 3.
- **État** : produite.

### 5. Arbres, probabilités totales et formule de Bayes

- **Compétence visée** : construire un arbre pondéré, calculer une probabilité totale et inverser une condition avec Bayes.
- **Notions et formules** : règles de l'arbre (somme 1 par nœud, branches conditionnelles, produit le long d'un chemin) ; partition ; P(A) = Σ P(Bᵢ) × P(A | Bᵢ) ; P(B_k | A) = P(B_k) × P(A | B_k) / P(A) ; test de dépistage, signalement de fraude, second test.
- **Démonstrations à écrire** : probabilités totales (A découpé par la partition) ; Bayes (définition, puis probabilités composées et totales).
- **Animation vectorielle** : arbre qui pousse branche par branche ; chemins vers A surlignés puis additionnés ; carré de 10 000 personnes découpé en malades et sains (référence Bayes consolidée, DEC-038).
- **Prérequis** : 4.
- **Examens et cours visés** : P 1g ; ACT-1002 ch. 3 ; ACT-1000 (sélection des risques).
- **État** : produite.

### 63. Axiomes de Kolmogorov, continuité de la probabilité et indépendance mutuelle

- **Compétence visée** : déduire toutes les règles de calcul de trois axiomes et distinguer indépendance deux à deux et mutuelle.
- **Notions et formules** : espace échantillonnal, événements, lois de De Morgan, partitions, produit cartésien ; axiomes P(A) ≥ 0, P(Ω) = 1, additivité dénombrable ; conséquences P(∅) = 0, complément, monotonie, union ; continuité : P(∪ Aₙ) = lim P(Aₙ) pour une suite croissante, P(∩ Aₙ) = lim P(Aₙ) pour une suite décroissante ; règle de multiplication en chaîne P(A₁ ∩ … ∩ Aₙ) = P(A₁) × P(A₂ | A₁) × … ; indépendance mutuelle.
- **Démonstrations à écrire** : chaque conséquence, une par une, à partir des axiomes ; continuité croissante par les anneaux Bₙ = Aₙ \ Aₙ₋₁ ; contre-exemple des deux pièces.
- **Animation vectorielle** : suite croissante d'événements emboîtés dont l'aire tend vers celle de l'union ; anneaux disjoints qui s'empilent.
- **Prérequis** : 1, 3, 4, 5 ; Mathématiques 19.
- **Examens et cours visés** : P 1a, 1c, 1e ; ACT-1002 ch. 1 et 2.
- **État** : prévue (ajoutée le 27/12/2026).

## Niveau 2 · Variables aléatoires

### 6. Variable aléatoire, loi de probabilité et espérance

- **Compétence visée** : écrire la loi d'une variable discrète et calculer son espérance.
- **Notions et formules** : variable aléatoire X : Ω → ℝ ; loi pᵢ = P(X = xᵢ), somme 1 ; espérance E(X) = Σ xᵢ × pᵢ (moyenne pondérée, point d'équilibre du diagramme en bâtons) ; linéarité E(a × X + b) = a × E(X) + b ; prime pure E(X) ; uniforme discrète.
- **Démonstrations à écrire** : linéarité, à partir de Σ pᵢ = 1.
- **Animation vectorielle** : issues de trois pièces envoyées sur l'axe des réels ; diagramme en bâtons posé sur un fléau qui s'équilibre à l'espérance.
- **Prérequis** : 5.
- **Examens et cours visés** : P 2 (uniforme discrète), 2c ; ACT-1002 ch. 4.
- **État** : produite.

### 7. Variance d'une variable aléatoire et loi binomiale

- **Compétence visée** : mesurer la dispersion d'une variable et reconnaître une loi binomiale.
- **Notions et formules** : V(X) = E((X − μ)²), écart-type ; Kœnig-Huygens V(X) = E(X²) − E(X)² ; V(a × X + b) = a² × V(X) ; épreuve et schéma de Bernoulli ; B(n, p) : P(X = k) = C(n, k) × pᵏ × (1 − p)ⁿ⁻ᵏ ; E(X) = n × p, V(X) = n × p × (1 − p).
- **Démonstrations à écrire** : Kœnig-Huygens ; formule binomiale (nombre de chemins × probabilité d'un chemin).
- **Animation vectorielle** : deux jeux de même espérance et d'écarts différents ; arbre de trois tirs au but dont les chemins à deux succès s'allument.
- **Prérequis** : 6, 2.
- **Examens et cours visés** : P 2c, 2d (binomiale) ; ACT-1002 ch. 4.
- **État** : produite.

### 8. Lois géométrique et de Poisson

- **Compétence visée** : modéliser l'attente d'un premier succès et le nombre d'événements rares.
- **Notions et formules** : G(p) : P(X = k) = (1 − p)ᵏ⁻¹ × p ; queue P(X > k) = (1 − p)ᵏ ; E(X) = 1/p, V(X) = (1 − p)/p² ; absence de mémoire ; convention « nombre d'échecs » Y = X − 1 ; Poisson P(λ) : P(X = k) = e^(−λ) × λᵏ / k!, E(X) = V(X) = λ ; λ proportionnel à la durée ; Poisson limite de B(n, p).
- **Démonstrations à écrire** : queue géométrique ; absence de mémoire.
- **Animation vectorielle** : diagrammes en bâtons de B(100 ; 0,02) et de P(2) superposés ; frise du temps où λ s'ajuste à la durée.
- **Prérequis** : 7.
- **Examens et cours visés** : P 2 (géométrique, Poisson), 2b, 2c ; ACT-1002 ch. 4.
- **État** : produite.

### 9. Variables continues, densité et loi exponentielle

- **Compétence visée** : calculer une probabilité comme une aire sous une densité et utiliser la loi exponentielle.
- **Notions et formules** : densité f ≥ 0, ∫ f = 1, P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx ; P(X = a) = 0 ; E(X) = ∫ x × f(x) dx ; E(λ) : f(x) = λ × e^(−λ × x), P(X > t) = e^(−λ × t), E = 1/λ, V = 1/λ² ; absence de mémoire ; lien avec Poisson ; médiane ln 2 / λ.
- **Démonstrations à écrire** : queue exponentielle ; absence de mémoire ; P(T > t) = P(N_t = 0).
- **Animation vectorielle** : aire sous la courbe qui se remplit entre a et b ; histogramme qui s'affine en densité.
- **Prérequis** : 8 ; Outils de calcul 3 (dérivées et intégrales).
- **Examens et cours visés** : P 2a, 2c (exponentielle) ; ACT-1002 ch. 5.
- **État** : produite.

### 10. Loi normale, loi uniforme, log-normale et Pareto

- **Compétence visée** : calculer avec les lois continues usuelles, y compris les lois de gros sinistres.
- **Notions et formules** : U([a ; b]) : E = (a + b)/2, V = (b − a)²/12 ; N(μ ; σ²), centrer-réduire Z = (X − μ)/σ, Φ(−z) = 1 − Φ(z), règle 68-95-99,7, quantiles 1,645 et 1,96 ; log-normale : P(X ≤ x) = Φ((ln x − μ)/σ), médiane e^μ, E(X) = e^(μ + σ²/2) ; Pareto de l'examen P : P(X > x) = (θ/(x + θ))^α, E(X) = θ/(α − 1).
- **Démonstrations à écrire** : espérance et variance de la loi uniforme ; survie de la loi de Pareto.
- **Animation vectorielle** : cloche qui se déplace avec μ et s'aplatit avec σ ; queues de la log-normale et de la Pareto comparées à l'exponentielle.
- **Prérequis** : 9.
- **Examens et cours visés** : P 2 (uniforme, normale), 2c ; ACT-1002 ch. 5.
- **État** : produite.

### 11. Couples de variables, covariance et somme de variables aléatoires

- **Compétence visée** : lire un tableau de loi jointe, tester l'indépendance, calculer covariance, corrélation et variance d'une somme.
- **Notions et formules** : p(x, y) ; marges par lignes et colonnes ; indépendance case par case ; Cov(X, Y) = E(X × Y) − E(X) × E(Y) ; ρ = Cov(X, Y) / (σ(X) × σ(Y)) ; covariance nulle sans indépendance (Y = X²) ; V(X + Y) = V(X) + V(Y) + 2 × Cov(X, Y) ; V(a × X + b × Y) ; mutualisation σ × √n.
- **Démonstrations à écrire** : variance d'une somme.
- **Animation vectorielle** : tableau dont les lignes et les colonnes se replient en marges ; loi de S = X + Y lue en regroupant les cases de même somme. Site : double somme Σ_x Σ_y puis Σ_y Σ_x sur le même tableau.
- **Prérequis** : 10.
- **Examens et cours visés** : P 3a, 3c, 3e, 3h ; ACT-1002 ch. 6.
- **État** : produite.

### 12. Loi des grands nombres et théorème central limite

- **Compétence visée** : majorer un écart à la moyenne et approcher la loi d'une somme par une loi normale.
- **Notions et formules** : moyenne empirique, E(X̄ₙ) = μ, V(X̄ₙ) = σ²/n ; Bienaymé-Tchebychev P(|X − μ| ≥ a) ≤ σ²/a² ; loi faible des grands nombres ; théorème central limite Sₙ ≈ N(n × μ ; n × σ²) ; correction de continuité ; approximation normale de la binomiale ; prime totale avec chargement 1,645 × σ(S).
- **Démonstrations à écrire** : espérance et variance de la moyenne ; inégalité de Bienaymé-Tchebychev ; loi faible.
- **Animation vectorielle** : somme de 1, 2, 5 puis 30 dés dont l'histogramme devient une cloche.
- **Prérequis** : 11.
- **Examens et cours visés** : P 3i ; ACT-1002 ch. 8 ; Actuariat 11 (mutualisation).
- **État** : produite.

### 13. Espérance conditionnelle et loi de l'espérance totale

- **Compétence visée** : calculer une espérance sachant une autre variable et retrouver une moyenne globale par les moyennes de groupes.
- **Notions et formules** : P(Y = y | X = x) = p(x, y) / P(X = x) ; E(Y | X = x) = Σ y × P(Y = y | X = x) ; E(Y | X) variable aléatoire ; E(X) = Σ P(Bᵢ) × E(X | Bᵢ) ; E(X) = E(E(X | Y)).
- **Démonstrations à écrire** : loi de l'espérance totale (double somme réordonnée).
- **Animation vectorielle** : ligne du tableau divisée par sa marge ; moyennes de groupes pondérées qui convergent vers la moyenne globale. Site : la même double somme lue par lignes puis par colonnes.
- **Prérequis** : 11.
- **Examens et cours visés** : P 3b, 3c ; ACT-1002 ch. 7.
- **État** : produite.

## Niveau 3 · Vers l'examen P

### 14. Fonction de répartition, quantiles et changement de variable

- **Compétence visée** : passer de la densité à la fonction de répartition, calculer un quantile et la loi de g(X).
- **Notions et formules** : F(x) = P(X ≤ x), P(a < X ≤ b) = F(b) − F(a) ; escalier discret ; F′ = f ; quantile : plus petit x_q tel que F(x_q) ≥ q (cas discret sans interpolation) ; centiles d'une exponentielle et d'une Pareto ; méthode de la fonction de répartition pour Y = g(X), cas croissant et décroissant ; f_Y(y) = f_X(g⁻¹(y)) × |d g⁻¹(y)/dy|.
- **Démonstrations à écrire** : formule de la densité de g(X) par dérivation de F_Y.
- **Animation vectorielle** : escalier qui se construit marche par marche ; lecture inverse d'un quantile sur la courbe de F ; graphe de g qui transporte un intervalle.
- **Prérequis** : 6, 9, 10.
- **Examens et cours visés** : P 2a, 2c ; ACT-1002 ch. 5.
- **État** : produite.

### 15. Fonctions génératrices des moments

- **Compétence visée** : calculer des moments par dérivation et identifier la loi d'une somme indépendante.
- **Notions et formules** : M_X(t) = E(e^(t × X)), M(0) = 1 ; Bernoulli, binomiale, Poisson e^(λ × (e^t − 1)), exponentielle λ/(λ − t), normale e^(μ × t + σ² × t²/2) ; M^(k)(0) = E(Xᵏ), V(X) = M″(0) − M′(0)² ; unicité (admise) ; M_{X+Y} = M_X × M_Y ; M_{aX+b}(t) = e^(b × t) × M_X(a × t) ; Poisson + Poisson.
- **Démonstrations à écrire** : M^(k)(0) = E(Xᵏ) par la série de l'exponentielle ; produit pour une somme indépendante.
- **Animation vectorielle** : série de l'exponentielle qui se déroule terme par terme ; dérivées successives en 0 qui font tomber les moments.
- **Prérequis** : 7, 8, 9, 10, 11.
- **Examens et cours visés** : P 2c, 3g ; ACT-1002 ch. 4 ; STAT 330.
- **État** : produite.

### 70. Fonction génératrice des probabilités et moments factoriels

- **Compétence visée** : utiliser G(s) = E(s^X) pour retrouver une loi, ses moments et la loi d'une somme indépendante.
- **Notions et formules** : G_X(s) = Σ P(X = k) × sᵏ ; G(1) = 1 ; P(X = k) = G^(k)(0) / k! ; G′(1) = E(X), G″(1) = E(X × (X − 1)), V(X) = G″(1) + G′(1) − G′(1)² ; M_X(t) = G_X(e^t) ; Bernoulli 1 − p + p × s, binomiale (1 − p + p × s)ⁿ, Poisson e^(λ × (s − 1)), géométrique p × s / (1 − (1 − p) × s) ; unicité ; G_{X+Y} = G_X × G_Y.
- **Démonstrations à écrire** : P(X = k) = G^(k)(0) / k! par dérivation terme à terme ; moments factoriels ; produit pour une somme indépendante.
- **Animation vectorielle** : polynôme en s dont les coefficients sont les bâtons du diagramme de la loi ; dérivées en 0 qui isolent un bâton ; produit de deux polynômes dont les coefficients se combinent.
- **Prérequis** : 7, 8, 15.
- **Examens et cours visés** : ACT-1002 ch. 4 ; Waterloo STAT 333 ; préparation au modèle collectif (FAM, Actuariat 39).
- **État** : prévue (ajoutée le 27/12/2026).

### 16. Lois jointes continues, lois marginales et conditionnelles

- **Compétence visée** : calculer une probabilité, une marge et une loi conditionnelle à partir d'une densité jointe.
- **Notions et formules** : f(x, y) ≥ 0, ∬ f = 1, P((X, Y) ∈ A) = ∬_A f(x, y) dy dx ; constante de normalisation ; f_X(x) = ∫ f(x, y) dy ; indépendance f = f_X × f_Y (support rectangle) ; f_{Y|X}(y | x) = f(x, y) / f_X(x) ; E(Y | X = x) ; pièges : bornes de l'événement contre bornes du support, triangle 0 < y < x < 1.
- **Démonstrations à écrire** : aucune nouvelle (définitions et calculs pas à pas).
- **Animation vectorielle** : vidéo : carré et triangle balayés par des bandes verticales, un seul ordre. Site (PR 447) : support tracé inégalité par inégalité, événement x + y < 1, bandes dans les deux ordres avec coupure en y = 1/2, volume en 3D.
- **Prérequis** : 9, 11, 13 ; Outils de calcul 4.
- **Examens et cours visés** : **université et ACT-1002** (ch. 6) ; STAT 330 ; à l'examen P, seulement par analogie avec le discret (P 3a à 3e).
- **État** : produite.

### 64. Lois jointes sur un domaine : régions courbes, trois variables et les deux ordres d'intégration

- **Compétence visée** : lire les bornes d'une intégrale double ou triple sur n'importe quelle région, dans les deux ordres.
- **Notions et formules** : dessiner le support puis l'événement ; bornes en bandes verticales (∫ dx ∫ dy) puis horizontales (∫ dy ∫ dx) ; régions courbes x ≤ y², y ≤ √x, sous une exponentielle ; région qu'un ordre oblige à couper en deux ; constante, marges et lois conditionnelles sur ces régions ; densité de trois variables, marges à une et deux variables ; P(X + Y + Z ≤ 1) sur le tétraèdre, volume 1/6 ; doubles sommes discrètes dans les deux ordres.
- **Démonstrations à écrire** : égalité des deux ordres (Fubini, énoncé et vérifié) ; volume du tétraèdre par tranches.
- **Animation vectorielle** : chaque région se trace inégalité par inégalité ; une bande verticale la balaie, puis une bande horizontale, et les deux résultats s'affichent côte à côte ; région coupée en deux morceaux colorés ; tétraèdre qui tourne en perspective, balayé par des tranches z = constante, chaque tranche triangulaire elle-même balayée par des bandes.
- **Prérequis** : 16 ; Mathématiques 52.
- **Examens et cours visés** : **université et ACT-1002** (ch. 6) ; STAT 330.
- **État** : prévue (ajoutée le 27/12/2026).

### 17. Minimum, maximum et statistiques d'ordre

- **Compétence visée** : trouver la loi du minimum, du maximum et de la k-ième plus petite valeur de variables indépendantes.
- **Notions et formules** : F_M(x) = F(x)ⁿ, f_M(x) = n × F(x)ⁿ⁻¹ × f(x) ; P(m > x) = (1 − F(x))ⁿ ; minimum d'exponentielles : taux λ₁ + … + λₙ ; X₍k₎ ≤ x si au moins k valeurs ≤ x : P(X₍k₎ ≤ x) = Σ_{j ≥ k} C(n, j) × F(x)ʲ × (1 − F(x))ⁿ⁻ʲ ; uniformes : E(X₍k₎) = k/(n + 1).
- **Démonstrations à écrire** : lois du maximum et du minimum ; loi de X₍k₎ par la binomiale.
- **Animation vectorielle** : points aléatoires sur [0 ; 1] qui se trient ; pour deux variables, le carré découpé par max ≤ x (petit carré) et min > x (carré du haut). Site : P(X₍₁₎ ≤ a, X₍₂₎ ≤ b) sur le triangle x < y, dans les deux ordres.
- **Prérequis** : 7, 9, 10, 14, 16.
- **Examens et cours visés** : P 3f ; ACT-1002 ch. 6 ; Laval ACT-2000.
- **État** : produite.

### 18. Variance conditionnelle et mélanges de lois

- **Compétence visée** : décomposer une variance en dispersion dans les groupes et entre les groupes, et calculer avec un mélange.
- **Notions et formules** : V(Y | X = x) = E(Y² | X = x) − E(Y | X = x)² ; V(X) = E(V(X | Y)) + V(E(X | Y)) ; mélange F = Σ pᵢ × Fᵢ, E(Xᵏ) = Σ pᵢ × Eᵢ(Xᵏ) ; Poisson mélangée : V(N) = E(Λ) + V(Λ), surdispersion.
- **Démonstrations à écrire** : loi de la variance totale, à partir de l'espérance totale.
- **Animation vectorielle** : nuages de deux groupes, écarts intra et inter qui s'additionnent en barres ; densité du mélange construite comme somme pondérée de deux exponentielles.
- **Prérequis** : 7, 8, 13.
- **Examens et cours visés** : P 3d ; ACT-1002 ch. 7 ; Actuariat 12 (hétérogénéité).
- **État** : produite.

### 19. Probabilités et assurance : franchise, plafond et coassurance

- **Compétence visée** : calculer le paiement moyen de l'assureur par sinistre et par paiement.
- **Notions et formules** : E(X) = ∫₀^∞ S(x) dx ; franchise : Y_L = (X − d)₊, E(Y_L) = ∫_d^∞ S(x) dx ; E(Y_P) = E(Y_L) / S(d) ; perte maximale couverte u, plafond de paiement u − d, E(Y_L) = ∫_d^u S(x) dx ; coassurance c × (min(X, u) − d)₊ ; ordre des opérations.
- **Démonstrations à écrire** : E(X) = aire sous la survie (intégration par parties ou échange des intégrales).
- **Animation vectorielle** : aire sous la survie découpée entre d et u ; fonction de paiement en « rampe plafonnée » tracée à partir de la perte.
- **Prérequis** : 6, 9, 10, 14.
- **Examens et cours visés** : P 2e, 2f ; ACT-1002 ch. 4 et 5 ; Actuariat 10 et 13.
- **État** : produite.

### 20. Problèmes de synthèse type examen P

- **Compétence visée** : résoudre en environ six minutes une question mêlant plusieurs chapitres.
- **Notions et formules** : méthode en quatre étapes (nommer les variables et leurs lois, écrire en symboles, choisir l'outil, vérifier l'ordre de grandeur) ; huit problèmes : Bayes, union, Poisson, théorème central limite, loi jointe, minimum, franchise, mélange avec franchise.
- **Démonstrations à écrire** : aucune ; chaque calcul écrit en entier.
- **Animation vectorielle** : minuteur de six minutes ; mauvaises réponses barrées une à une avec l'erreur qui les produit.
- **Prérequis** : 1 à 19.
- **Examens et cours visés** : examen P, tous les thèmes.
- **État** : produite.

### 21. Loi binomiale négative et loi hypergéométrique

- **Compétence visée** : modéliser le rang du r-ième succès et un tirage sans remise.
- **Notions et formules** : P(X = k) = C(k − 1, r − 1) × pʳ × (1 − p)ᵏ⁻ʳ ; E(X) = r/p, V(X) = r × (1 − p)/p² ; convention en échecs Y = X − r ; hypergéométrique P(X = k) = C(K, k) × C(N − K, n − k) / C(N, n) ; E(X) = n × K/N ; V(X) = n × p × (1 − p) × (N − n)/(N − 1).
- **Démonstrations à écrire** : formule de la binomiale négative ({X = k} = A ∩ B indépendants) ; E(G) = 1/p par le premier essai ; X somme de r géométriques ; E(X) hypergéométrique par les indicatrices.
- **Animation vectorielle** : frise d'essais où le dernier succès est imposé ; urne qui se vide sans remise.
- **Prérequis** : 2, 4, 7, 8, 13.
- **Examens et cours visés** : P 2 (binomiale négative, hypergéométrique) ; ACT-1002 ch. 4.
- **État** : produite.

### 69. Somme de variables discrètes : convolution discrète et méthode des indicatrices

- **Compétence visée** : calculer la loi d'une somme de variables discrètes indépendantes et l'espérance et la variance d'un nombre d'événements.
- **Notions et formules** : P(X + Y = k) = Σ_j P(X = j) × P(Y = k − j) ; P(a × X + b × Y ≤ c) par double somme ; Poisson + Poisson, binomiales de même p, géométriques donnant une binomiale négative ; indicatrice : E(1_A) = P(A), V(1_A) = P(A) × (1 − P(A)), Cov(1_A, 1_B) = P(A ∩ B) − P(A) × P(B) ; N = Σ 1_{Aᵢ}, E(N) = Σ P(Aᵢ), V(N) = Σ V(1_{Aᵢ}) + 2 × Σ_{i<j} Cov(1_{Aᵢ}, 1_{Aⱼ}) ; problème des rencontres (E(N) = V(N) = 1).
- **Démonstrations à écrire** : formule de convolution par la partition {X = j} ; Poisson + Poisson par le binôme de Newton ; variance de l'hypergéométrique par les covariances d'indicatrices.
- **Animation vectorielle** : grille des couples (j, k − j) ; l'antidiagonale x + y = k s'allume et ses cases se somment ; région {a × x + b × y ≤ c} coloriée sur la grille, sommée par colonnes puis par lignes, mêmes totaux.
- **Prérequis** : 11, 15, 21.
- **Examens et cours visés** : P 3g, 3h ; ACT-1002 ch. 4 et 6 ; Ross ch. 7 ; STAT 230.
- **État** : prévue (ajoutée le 27/12/2026).

### 22. Loi gamma et loi bêta

- **Compétence visée** : reconnaître et utiliser les lois gamma et bêta et la fonction gamma.
- **Notions et formules** : Γ(α) = ∫₀^∞ x^(α−1) × e^(−x) dx, Γ(α + 1) = α × Γ(α), Γ(n) = (n − 1)!, Γ(1/2) = √π ; gamma (α ; θ) : E = α × θ, V = α × θ² ; somme de n exponentielles ; survie pour α entier e^(−u) × (1 + u + … + u^(α−1)/(α − 1)!) ; bêta (a ; b) : constante Γ(a + b) / (Γ(a) × Γ(b)), E = a/(a + b), V = a × b / ((a + b)² × (a + b + 1)).
- **Démonstrations à écrire** : Γ(α + 1) = α × Γ(α) par parties ; aire totale de la gamma (x = θ × u) ; survie pour α entier.
- **Animation vectorielle** : famille gamma qui se déforme quand α grandit ; densités bêta en U, en cloche, en pente sur [0 ; 1].
- **Prérequis** : 6, 7, 9, 10, 14, 15.
- **Examens et cours visés** : P 2 (gamma, bêta) ; ACT-1002 ch. 5.
- **État** : produite.

### 67. Espérance tronquée, perte excédentaire, approximation de Poisson et loi du khi-deux

- **Compétence visée** : calculer une espérance limitée et une perte excédentaire, approcher une binomiale par une Poisson et reconnaître un khi-deux.
- **Notions et formules** : E(X ∧ d) = ∫₀^d S(x) dx ; E((X − d)₊) = ∫_d^∞ S(x) dx et sa version discrète Σ_{k ≥ d} S(k) ; E(X) = E(X ∧ d) + E((X − d)₊) ; e(d) = E(X − d | X > d) ; calculs pour Poisson, géométrique, binomiale ; B(n, p) → P(n × p) ; χ²(k) = gamma (k/2 ; 2), somme de k carrés de N(0 ; 1) ; réassurance en excédent de sinistre.
- **Démonstrations à écrire** : limite C(n, k) × pᵏ × (1 − p)ⁿ⁻ᵏ → e^(−λ) × λᵏ / k! ; loi de Z² par la fonction de répartition ; somme de carrés par les fonctions génératrices.
- **Animation vectorielle** : aire sous la survie coupée en d, les deux morceaux qui font E(X) ; bâtons de la binomiale qui glissent vers ceux de la Poisson quand n grandit.
- **Prérequis** : 8, 19, 21, 22 ; Mathématiques 4.
- **Examens et cours visés** : P 2e, 2f ; ACT-1002 ch. 4 et 5 ; FAM.
- **État** : prévue (ajoutée le 27/12/2026).

### 68. Le paiement de l'assureur (2) : variables mixtes, variance du paiement et inflation

- **Compétence visée** : décrire la loi complète du paiement de l'assureur, avec ses masses, calculer sa variance et l'effet de l'inflation.
- **Notions et formules** : variable mixte ; E(X) = Σ x × P(X = x) + ∫ x × f(x) dx ; Y_L a une masse F(d) en 0 et S(u) en u − d ; Y_P = Y_L | Y_L > 0 ; E(Y_L²), V(Y_L) = E(Y_L²) − E(Y_L)², V(Y_P) ; inflation r : E(((1 + r) × X − d)₊) = (1 + r) × E((X − d/(1 + r))₊), plafond u/(1 + r), coassurance c × (1 + r) × (min(X, u/(1 + r)) − d/(1 + r))₊ ; probabilité de paiement S(d/(1 + r)) ; perte discrète.
- **Démonstrations à écrire** : formule de l'inflation par factorisation de (1 + r) ; E(Y_P) = E(Y_L) / S(d) ; E(Y_L²) = 2 × ∫_d^u (x − d) × S(x) dx.
- **Animation vectorielle** : fonction de répartition de Y_L avec ses deux sauts ; axe des pertes étiré de 1 + r, la franchise qui recule à d/(1 + r).
- **Prérequis** : 14, 19, 67.
- **Examens et cours visés** : P 2e, 2f ; ACT-1002 ch. 5 ; renvoi aux principes de prime (Actuariat 11 et 30).
- **État** : prévue (ajoutée le 27/12/2026).

### 23. Somme de deux variables continues : la convolution

- **Compétence visée** : trouver la densité de X + Y et, plus largement, d'une fonction de deux variables.
- **Notions et formules** : f_S(s) = ∫ f_X(x) × f_Y(s − x) dx ; bornes max(0 ; s − 1) ≤ x ≤ min(1 ; s) ; deux uniformes : triangle ; deux exponentielles de moyenne 1 : s × e^(−s) ; méthode de la fonction de répartition pour Z = g(X, Y) ; W = Y/X, région qui change de forme en w = 1.
- **Démonstrations à écrire** : convolution par dérivation de F_S(s) = ∫ f_X(x) × F_Y(s − x) dx.
- **Animation vectorielle** : vidéo : la région {x + y ≤ s} sous la droite qui monte, et {y ≤ w × x} qui pivote. Site : même région balayée en x puis en y, dans les deux ordres, avec la coupure en s = 1.
- **Prérequis** : 9, 14, 16, 22.
- **Examens et cours visés** : **université et ACT-1002** (ch. 6, produits de convolution) ; STAT 330 ; P 3g pour le cas normal seulement.
- **État** : produite.

### 65. Changement de variables pour un vecteur aléatoire : jacobien, produit, quotient et coordonnées polaires

- **Compétence visée** : trouver la loi jointe de (U, V) = g(X, Y) par le jacobien et en déduire des lois de produits et de quotients.
- **Notions et formules** : f_{U,V}(u, v) = f_{X,Y}(x(u, v), y(u, v)) × |J| ; image du domaine ; lois de X + Y, X − Y, X × Y, X / Y ; deux exponentielles : X/(X + Y) uniforme et indépendant de X + Y ; deux gammas : X/(X + Y) suit une loi bêta ; normale en polaires (Box-Muller) ; méthode des fonctions génératrices pour une somme.
- **Démonstrations à écrire** : formule du jacobien (aire d'un petit parallélogramme) ; théorème gamma-bêta.
- **Animation vectorielle** : quadrillage du plan (x, y) déformé en quadrillage de (u, v), un petit carré devenant parallélogramme d'aire |J| ; domaine d'arrivée tracé bord par bord ; intégrale de la marge faite dans les deux ordres sur le nouveau domaine.
- **Prérequis** : 22, 23 ; Mathématiques 53.
- **Examens et cours visés** : **université et ACT-1002** (ch. 6) ; STAT 330.
- **État** : prévue (ajoutée le 27/12/2026).

### 24. Combinaisons linéaires et loi normale à deux dimensions

- **Compétence visée** : trouver la loi d'une combinaison linéaire de normales et calculer avec la loi normale à deux dimensions.
- **Notions et formules** : a × X + b × Y + c ~ N(a × μ₁ + b × μ₂ + c ; a² × σ₁² + b² × σ₂²) pour X, Y normales indépendantes ; Cov(a × X + b × Y, c × X + d × Y) = a × c × V(X) + (a × d + b × c) × Cov(X, Y) + b × d × V(Y) ; normale bivariée construite par Y = μ_Y + σ_Y × (ρ × (X − μ_X)/σ_X + √(1 − ρ²) × Z) ; E(Y | X = x) = μ_Y + ρ × (σ_Y/σ_X) × (x − μ_X) ; V(Y | X = x) = σ_Y² × (1 − ρ²).
- **Démonstrations à écrire** : combinaison de normales par les fonctions génératrices ; bilinéarité de la covariance ; propriétés de la loi bivariée.
- **Animation vectorielle** : nuage de points qui s'étire en ellipse quand ρ grandit ; tranche verticale du nuage en X = x, cloche conditionnelle plus étroite.
- **Prérequis** : 6, 7, 10, 11, 13, 15.
- **Examens et cours visés** : P 3g, 3h ; ACT-1002 ch. 6.
- **État** : produite.

### 66. Loi multinomiale et fonction génératrice des moments conjointe

- **Compétence visée** : calculer avec la loi multinomiale et utiliser la fonction génératrice conjointe pour les moments croisés et l'indépendance.
- **Notions et formules** : P(N₁ = n₁, …, N_k = n_k) = n! / (n₁! × … × n_k!) × p₁^n₁ × … × p_k^n_k ; marges binomiales, lois conditionnelles ; Cov(Nᵢ, Nⱼ) = −n × pᵢ × pⱼ ; matrices de covariance et de corrélation, symétriques et semi-définies positives ; M(s, t) = E(e^(s × X + t × Y)) ; E(X × Y) = ∂²M/∂s∂t en (0, 0) ; indépendance si et seulement si M(s, t) = M_X(s) × M_Y(t) ; fonctions génératrices multinomiale et normale multivariée.
- **Démonstrations à écrire** : covariance multinomiale par les indicatrices (vidéo 69) ; moments croisés par dérivées partielles.
- **Animation vectorielle** : simplexe n₁ + n₂ + n₃ = n en 3D, qui tourne, ses points pondérés par la loi ; la double somme de la marge faite dans les deux ordres sur le triangle des (n₁, n₂).
- **Prérequis** : 11, 15, 24, 69 ; Mathématiques 10.
- **Examens et cours visés** : **université et ACT-1002** (ch. 6) ; STAT 230 et 330.
- **État** : prévue (ajoutée le 27/12/2026).

### 25. Taux de panne et fonction de survie : la loi de Weibull et l'âge

- **Compétence visée** : passer du taux de panne à la survie et calculer une survie conditionnelle à un âge atteint.
- **Notions et formules** : h(t) = f(t)/S(t) ; P(panne dans D | T > t) ≈ h(t) × D ; S(t) = e^(−H(t)), H(t) = ∫₀ᵗ h(u) du ; f = h × S ; P(T > t + s | T > t) = e^(−∫ₜ^(t+s) h(u) du) ; taux constant : exponentielle ; Weibull S(t) = e^(−(t/θ)^τ), h(t) = τ × t^(τ−1) / θ^τ, usure et rodage.
- **Démonstrations à écrire** : sens du taux (limite du quotient) ; S = e^(−H) par h = −(ln S)′ ; survie conditionnelle.
- **Animation vectorielle** : taux par paliers, linéaire, Weibull ; aire sous le taux qui devient exposant de la survie.
- **Prérequis** : 4, 9, 14, 19.
- **Examens et cours visés** : P 2a, 2b ; ACT-1002 ch. 5 ; FAM et Actuariat (force de mortalité).
- **État** : produite.

### 26. Problèmes de synthèse type examen P (2)

- **Compétence visée** : appliquer la méthode de la vidéo 20 aux lois des vidéos 21 à 25.
- **Notions et formules** : sept problèmes : binomiale négative, hypergéométrique, survie gamma, taux de panne, bêta, somme de deux uniformes, normale bivariée conditionnelle ; question d'ouverture : deux réparations exponentielles, gamma (2 ; 2).
- **Démonstrations à écrire** : aucune ; pièges démontés un par un.
- **Animation vectorielle** : minuteur ; réponse piège barrée avec son erreur.
- **Prérequis** : 1 à 25.
- **Examens et cours visés** : examen P, tous les thèmes.
- **État** : produite.

## Niveau 4 · Probabilité avancée

### 27. Mode, médiane et coefficient de variation : compléments pour l'examen P

- **Compétence visée** : trouver le mode et la médiane d'une loi, discrète, continue ou mixte, et comparer des risques par le coefficient de variation.
- **Notions et formules** : mode discret par le rapport P(X = k + 1) / P(X = k) (binomiale : ⌊(n + 1) × p⌋ ; Poisson : ⌊λ⌋) ; mode continu par f′(x) = 0 ; inverse généralisée F⁻¹(u) = inf{x : F(x) ≥ u}, quantile d'une loi discrète et d'une loi mixte ; médiane ; coefficient de variation CV = σ / μ, sans unité ; CV d'une exponentielle (1) et d'une gamma (1/√α).
- **Démonstrations à écrire** : mode de la binomiale par le rapport des probabilités ; CV invariant par changement d'échelle.
- **Animation vectorielle** : sommet de la densité repéré par la tangente horizontale ; lecture inverse sur une fonction de répartition à palier et à saut.
- **Prérequis** : 14 (et 68 pour le cas mixte).
- **Examens et cours visés** : P 2c, 2d ; ACT-1002 ch. 5.
- **État** : prévue.

### 28. Inégalités de Markov, Tchebychev, Jensen et Chernoff

- **Compétence visée** : majorer une probabilité ou une espérance sans connaître toute la loi.
- **Notions et formules** : Markov P(X ≥ a) ≤ E(X)/a pour X ≥ 0 ; Tchebychev P(|X − μ| ≥ a) ≤ σ²/a² ; Jensen φ(E(X)) ≤ E(φ(X)) pour φ convexe (E(X)² ≤ E(X²), utilité et aversion au risque) ; Chernoff P(X ≥ a) ≤ e^(−t × a) × M_X(t), optimisé en t ; Cauchy-Schwarz (E(X × Y))² ≤ E(X²) × E(Y²), d'où |ρ| ≤ 1, avec égalité si Y = a × X + b.
- **Démonstrations à écrire** : Markov par a × 1_{X ≥ a} ≤ X ; Tchebychev par Markov appliquée à (X − μ)² ; Jensen par la tangente ; Cauchy-Schwarz par le discriminant de E((X + t × Y)²) ≥ 0.
- **Animation vectorielle** : fonction en escalier a × 1_{x ≥ a} sous la droite y = x ; corde et tangente d'une fonction convexe ; parabole en t qui reste positive.
- **Prérequis** : 12, 15 ; Mathématiques 6.
- **Examens et cours visés** : ACT-1002 ch. 6 et 8 ; STAT 330 ; ACT-1000 (aversion au risque).
- **État** : prévue.

### 29. Modes de convergence, théorème de Slutsky et méthode delta

- **Compétence visée** : distinguer les convergences de suites de variables aléatoires et approcher la loi d'une fonction d'un estimateur.
- **Notions et formules** : convergence presque sûre, en probabilité, en moyenne quadratique (L²), en loi ; implications et contre-exemples ; théorème de l'application continue ; Slutsky : Xₙ → X en loi et Yₙ → c en probabilité donnent Xₙ + Yₙ → X + c et Xₙ × Yₙ → c × X ; méthode delta : √n × (g(X̄ₙ) − g(μ)) → N(0 ; g′(μ)² × σ²).
- **Démonstrations à écrire** : L² implique probabilité (Tchebychev) ; méthode delta par le développement de Taylor à l'ordre 1.
- **Animation vectorielle** : trajectoires de Xₙ qui entrent dans un tube autour de la limite ; fonctions de répartition qui se rapprochent ; tangente de g qui transforme une cloche en cloche.
- **Prérequis** : 28 ; Mathématiques 20.
- **Examens et cours visés** : ACT-1002 ch. 8 ; STAT 330 ; Parcours statistique (inférence asymptotique).
- **État** : prévue.

### 30. Fonction caractéristique et démonstration du théorème central limite

- **Compétence visée** : utiliser la fonction caractéristique pour identifier une loi et démontrer le théorème central limite.
- **Notions et formules** : φ_X(t) = E(e^(i × t × X)), |φ| ≤ 1, toujours définie ; lois usuelles ; φ_{X+Y} = φ_X × φ_Y ; moments par dérivation ; théorème de continuité de Lévy ; théorème central limite pour des variables i.i.d. de variance finie ; énoncé du théorème de Lyapunov pour des lois différentes.
- **Démonstrations à écrire** : φ(t) = 1 − σ² × t²/2 + o(t²) ; (1 − t²/(2 × n) + o(1/n))ⁿ → e^(−t²/2) ; conclusion par Lévy.
- **Animation vectorielle** : e^(i × t × x) qui tourne sur le cercle unité ; courbes de φ de la moyenne normalisée qui se superposent à e^(−t²/2).
- **Prérequis** : 15, 29 ; Mathématiques 24.
- **Examens et cours visés** : STAT 330 ; second cours de probabilités du baccalauréat.
- **État** : prévue.

### 31. Loi forte des grands nombres et lemmes de Borel-Cantelli

- **Compétence visée** : démontrer qu'un événement se produit une infinité de fois ou non, et établir la loi forte.
- **Notions et formules** : limsup d'événements ; premier lemme : Σ P(Aₙ) < ∞ entraîne P(Aₙ infiniment souvent) = 0 ; second lemme pour des événements indépendants ; loi forte X̄ₙ → μ presque sûrement ; démonstration avec un moment d'ordre 4 ; applications : fréquences, ruine, simulation.
- **Démonstrations à écrire** : les deux lemmes ; loi forte sous E(X⁴) < ∞ par Markov et Borel-Cantelli.
- **Animation vectorielle** : trajectoires de X̄ₙ qui sortent de moins en moins souvent d'une bande ε.
- **Prérequis** : 29 ; Mathématiques 21.
- **Examens et cours visés** : ACT-1002 ch. 8 (convergence presque sûre) ; second cours de probabilités.
- **État** : prévue.

### 32. Vecteurs gaussiens : matrice de covariance, transformations linéaires et lois conditionnelles

- **Compétence visée** : calculer avec un vecteur gaussien en notation matricielle.
- **Notions et formules** : X ~ N(μ ; Σ) ; densité (2π)^(−n/2) × det(Σ)^(−1/2) × e^(−(x − μ)ᵀ × Σ⁻¹ × (x − μ)/2) ; A × X + b ~ N(A × μ + b ; A × Σ × Aᵀ) ; covariance nulle équivaut à indépendance ; loi conditionnelle : μ₁ + Σ₁₂ × Σ₂₂⁻¹ × (x₂ − μ₂), Σ₁₁ − Σ₁₂ × Σ₂₂⁻¹ × Σ₂₁ ; décomposition de Cholesky ; forme quadratique et khi-deux.
- **Démonstrations à écrire** : loi d'une transformation linéaire par la fonction génératrice conjointe (vidéo 66) ; loi conditionnelle par complétion du carré.
- **Animation vectorielle** : ellipses de niveau en 2D, puis ellipsoïdes en 3D qui tournent ; transformation linéaire qui déforme le cercle en ellipse ; plan de conditionnement qui coupe l'ellipsoïde.
- **Prérequis** : 24, 66 ; Mathématiques 13.
- **Examens et cours visés** : ACT-1002 ch. 6 (normale multivariée) ; STAT 330.
- **État** : prévue.

### 33. Sommes aléatoires : identité de Wald, lois composées et fonction génératrice des probabilités

- **Compétence visée** : calculer la moyenne, la variance et la loi d'une somme d'un nombre aléatoire de sinistres.
- **Notions et formules** : S = X₁ + … + X_N, N indépendant des Xᵢ ; E(S) = E(N) × E(X) (identité de Wald) ; V(S) = E(N) × V(X) + V(N) × E(X)² ; G_S(s) = G_N(G_X(s)) et M_S(t) = M_N(ln M_X(t)) ; Poisson composée : E(S) = λ × E(X), V(S) = λ × E(X²) ; somme de Poisson composées ; fonction génératrice des probabilités reprise de la vidéo 70.
- **Démonstrations à écrire** : E(S) et V(S) par l'espérance et la variance totales ; G_S par conditionnement sur N.
- **Animation vectorielle** : tirage de N, puis empilement de N barres de sinistres ; arbre à deux étages N puis Xᵢ.
- **Prérequis** : 13, 15, 18, 70.
- **Examens et cours visés** : ACT-1002 (sommes aléatoires) ; STAT 333 ; FAM ; Actuariat 39 (modèle collectif).
- **État** : prévue.

### 34. Processus de branchement de Galton-Watson et probabilité d'extinction

- **Compétence visée** : calculer la taille moyenne des générations et la probabilité d'extinction.
- **Notions et formules** : Zₙ₊₁ = somme de Zₙ copies de la loi de descendance ; E(Zₙ) = mⁿ ; Gₙ = G ∘ … ∘ G ; probabilité d'extinction q = plus petite solution de G(s) = s dans [0 ; 1] ; cas sous-critique, critique, surcritique ; variance de Zₙ.
- **Démonstrations à écrire** : E(Zₙ) = mⁿ par l'identité de Wald ; q est un point fixe et le plus petit.
- **Animation vectorielle** : arbre généalogique qui pousse génération par génération ; graphe de G(s) et de la diagonale, itérations en escalier vers q.
- **Prérequis** : 33.
- **Examens et cours visés** : STAT 333 ; UQAM MAT2720.
- **État** : prévue.

### 35. Espérance conditionnelle par rapport à une tribu

- **Compétence visée** : définir E(X | 𝒢) et utiliser ses propriétés comme outil de calcul.
- **Notions et formules** : tribu engendrée par une partition puis par une variable ; définition : variable 𝒢-mesurable telle que E(X × 1_G) = E(E(X | 𝒢) × 1_G) pour tout G de 𝒢 ; linéarité, positivité, tour E(E(X | 𝒢) | ℋ) = E(X | ℋ) si ℋ ⊂ 𝒢, « sortir ce qui est connu », indépendance ; Jensen conditionnelle ; projection orthogonale dans L².
- **Démonstrations à écrire** : cas d'une partition finie ; propriété de la tour ; meilleure approximation en moyenne quadratique.
- **Animation vectorielle** : univers découpé en blocs d'une partition, X aplatie en sa moyenne sur chaque bloc ; projection d'un vecteur sur un plan.
- **Prérequis** : 13 ; Mathématiques 21, 22.
- **Examens et cours visés** : ACT-1002 ch. 7 ; préparation aux martingales et au volet master.
- **État** : prévue.

## Niveau 5 · Processus stochastiques

### 36. Marche aléatoire et ruine du joueur

- **Compétence visée** : calculer une probabilité de ruine et la durée moyenne d'un jeu.
- **Notions et formules** : marche simple Sₙ = S₀ + ξ₁ + … + ξₙ, P(ξ = 1) = p ; ruine du joueur entre 0 et N : pₖ = (1 − (q/p)ᵏ) / (1 − (q/p)ᴺ) si p ≠ q, k/N si p = q ; durée moyenne k × (N − k) dans le cas symétrique ; récurrence et transience en dimension 1.
- **Démonstrations à écrire** : équation de récurrence pₖ = p × pₖ₊₁ + q × pₖ₋₁ par conditionnement sur le premier pas ; résolution par l'équation caractéristique.
- **Animation vectorielle** : trajectoire en zigzag entre deux barrières ; courbe de pₖ en fonction de k pour plusieurs p.
- **Prérequis** : 13 ; Mathématiques 25.
- **Examens et cours visés** : STAT 333 ; UQAM MAT2720 ; Actuariat 50 (ruine).
- **État** : prévue.

### 37. Chaînes de Markov : transitions, Chapman-Kolmogorov et classification des états

- **Compétence visée** : écrire la matrice de transition d'une chaîne, calculer ses puissances et classer ses états.
- **Notions et formules** : propriété de Markov ; matrice P, lignes de somme 1 ; Chapman-Kolmogorov P^(m+n) = P^m × P^n ; loi au temps n : π₀ × Pⁿ ; états accessibles et communicants ; classes communicantes, classes fermées ; chaîne réductible et forme canonique ; récurrence, transience, période.
- **Démonstrations à écrire** : Chapman-Kolmogorov par les probabilités totales ; la récurrence est une propriété de classe.
- **Animation vectorielle** : graphe des états dont les flèches portent les probabilités ; produit matriciel qui se remplit case par case ; classes qui se colorient, classes fermées entourées.
- **Prérequis** : 36 ; Mathématiques 13.
- **Examens et cours visés** : UQAM MAT2720 ; STAT 333 ; CAS MAS-I (processus) ; Actuariat (bonus-malus).
- **État** : prévue.

### 38. Loi stationnaire, convergence et temps d'absorption

- **Compétence visée** : trouver la loi stationnaire, les lois limites et les probabilités et temps d'absorption.
- **Notions et formules** : π × P = π, Σ πᵢ = 1 ; chaîne irréductible apériodique : Pⁿ → matrice aux lignes π ; théorème ergodique, πᵢ = 1 / E(temps de retour en i) ; analyse au premier pas : hᵢ = Σⱼ pᵢⱼ × hⱼ, mᵢ = 1 + Σⱼ pᵢⱼ × mⱼ ; matrice fondamentale (I − Q)⁻¹ ; lois limites d'une chaîne réductible ; système bonus-malus.
- **Démonstrations à écrire** : équations du premier pas par conditionnement sur la première transition ; calcul matriciel de (I − Q)⁻¹.
- **Animation vectorielle** : histogramme de la loi au temps n qui se fige sur π ; premier pas dessiné comme une fourche sur le graphe des états.
- **Prérequis** : 37.
- **Examens et cours visés** : UQAM MAT2720 ; STAT 333 et 433 ; CAS MAS-I.
- **État** : prévue.

### 39. Processus de Poisson : arrivées, amincissement, superposition, processus composé et non homogène

- **Compétence visée** : modéliser des arrivées dans le temps et en déduire des lois de comptage et d'attente.
- **Notions et formules** : N(t) ~ P(λ × t), accroissements indépendants et stationnaires ; temps entre arrivées exponentiels ; loi d'Erlang : le n-ième instant suit la gamma (n ; 1/λ) ; sachant N(t) = n, instants uniformes ordonnés ; amincissement (taux λ × p), superposition (λ₁ + λ₂) ; processus composé ; intensité λ(t), N(t) ~ P(∫₀ᵗ λ(u) du).
- **Démonstrations à écrire** : temps entre arrivées exponentiels ; amincissement par les fonctions génératrices des probabilités.
- **Animation vectorielle** : frise d'arrivées, compteur en escalier ; tri des arrivées en deux couleurs (amincissement) ; intensité variable sous laquelle les arrivées se densifient.
- **Prérequis** : 9, 22, 33.
- **Examens et cours visés** : UQAM MAT2720 ; STAT 333 ; CAS MAS-I ; FAM.
- **État** : prévue.

### 40. Chaînes de Markov à temps continu et processus de naissance et de mort

- **Compétence visée** : décrire une chaîne à temps continu par son générateur et trouver sa loi stationnaire.
- **Notions et formules** : temps de séjour exponentiels ; générateur Q, lignes de somme 0 ; P(t) = e^(Q × t) ; équations de Kolmogorov P′(t) = P(t) × Q = Q × P(t) ; loi stationnaire π × Q = 0 ; naissance et mort, équations d'équilibre local ; modèle d'invalidité à trois états.
- **Démonstrations à écrire** : équations de Kolmogorov par Chapman-Kolmogorov sur [t ; t + h] ; formule produit de la loi stationnaire d'un processus de naissance et de mort.
- **Animation vectorielle** : graphe des états avec taux sur les flèches ; flux entrants et sortants équilibrés à la coupure entre deux états.
- **Prérequis** : 38, 39 ; Mathématiques 18.
- **Examens et cours visés** : UQAM MAT2720 ; STAT 433 ; LTAM (modèles à plusieurs états).
- **État** : prévue.

### 71. Lois de type phase : le temps d'absorption d'une chaîne de Markov

- **Compétence visée** : écrire la loi d'un temps d'absorption sous forme matricielle et reconnaître les lois usuelles comme des lois de type phase.
- **Notions et formules** : discret : vecteur initial α, sous-matrice Q, q = 𝟏 − Q × 𝟏 ; P(T > n) = α × Qⁿ × 𝟏 ; P(T = n) = α × Q^(n−1) × q ; E(T) = α × (I − Q)⁻¹ × 𝟏 ; continu : sous-générateur S, s₀ = −S × 𝟏, P(T > t) = α × e^(S × t) × 𝟏, f(t) = α × e^(S × t) × s₀, E(T) = −α × S⁻¹ × 𝟏 ; géométrique, binomiale négative, exponentielle, Erlang, hyperexponentielle, loi de Cox ; somme, mélange, minimum.
- **Démonstrations à écrire** : P(T > n) par Chapman-Kolmogorov restreint aux états transitoires ; Erlang comme chaîne de phases en série.
- **Animation vectorielle** : jeton qui traverse des phases en série puis en parallèle avant l'état absorbant ; densités qui se construisent phase par phase.
- **Prérequis** : 38, 40 ; Mathématiques 13, 18.
- **Examens et cours visés** : Waterloo STAT 433 ; LTAM et modèles de sévérité (Actuariat).
- **État** : prévue (ajoutée le 27/12/2026).

### 41. Files d'attente : M/M/1, M/M/c et formule de Little

- **Compétence visée** : calculer longueurs et temps d'attente moyens d'une file.
- **Notions et formules** : notation de Kendall ; M/M/1 : ρ = λ/μ < 1, πₙ = (1 − ρ) × ρⁿ, L = ρ / (1 − ρ), W = 1 / (μ − λ) ; M/M/c et formule d'Erlang C ; formule de Little L = λ × W, Lq = λ × Wq ; M/M/∞.
- **Démonstrations à écrire** : loi stationnaire de M/M/1 par la vidéo 40 ; formule de Little par l'argument des aires.
- **Animation vectorielle** : clients qui arrivent et repartent d'un guichet ; courbe du nombre dans le système, aire sous la courbe qui donne L × T et W × nombre de clients.
- **Prérequis** : 40.
- **Examens et cours visés** : STAT 433 ; UQAM MAT2720 (M/M/n).
- **État** : prévue.

### 42. Processus de renouvellement et théorème du renouvellement

- **Compétence visée** : analyser des remplacements successifs et des récompenses à long terme.
- **Notions et formules** : durées i.i.d., N(t), fonction de renouvellement m(t) = E(N(t)) ; équation de renouvellement ; théorème élémentaire m(t)/t → 1/μ ; processus avec récompenses : récompense moyenne par unité de temps E(R)/E(X) ; âge et durée résiduelle, paradoxe de l'inspection ; processus alterné.
- **Démonstrations à écrire** : N(t)/t → 1/μ par la loi forte ; théorème des récompenses.
- **Animation vectorielle** : frise de cycles de longueurs aléatoires ; point d'inspection qui tombe plus souvent dans les longs cycles.
- **Prérequis** : 39 (et 31).
- **Examens et cours visés** : STAT 433 ; CAS MAS-I.
- **État** : prévue.

### 43. Martingales et théorème d'arrêt

- **Compétence visée** : reconnaître une martingale et l'utiliser avec un temps d'arrêt pour calculer une probabilité ou une durée.
- **Notions et formules** : filtration ; martingale E(Mₙ₊₁ | ℱₙ) = Mₙ ; sous- et surmartingale ; exemples : marche symétrique, Sₙ² − n, (q/p)^Sₙ, martingale de Wald ; temps d'arrêt ; théorème d'arrêt de Doob (temps borné, ou conditions d'intégrabilité) ; ruine du joueur et durée du jeu retrouvées.
- **Démonstrations à écrire** : théorème d'arrêt pour un temps borné ; ruine du joueur par (q/p)^Sₙ.
- **Animation vectorielle** : trajectoires arrêtées aux barrières, moyenne des valeurs finales égale à la valeur de départ.
- **Prérequis** : 35, 36.
- **Examens et cours visés** : second cours de processus ; préparation à QFI et au volet master.
- **État** : prévue.

### 44. Mouvement brownien : propriétés, principe de réflexion et temps d'atteinte

- **Compétence visée** : calculer avec le mouvement brownien, son maximum et ses temps d'atteinte.
- **Notions et formules** : B₀ = 0, accroissements indépendants, B_t − B_s ~ N(0 ; t − s), trajectoires continues ; limite de marches aléatoires renormalisées ; Cov(B_s, B_t) = min(s, t) ; principe de réflexion P(max_{s ≤ t} B_s ≥ a) = 2 × P(B_t ≥ a) ; temps d'atteinte T_a ; pont brownien B_t − t × B₁, covariance s × (1 − t) ; brownien avec dérive ; brownien géométrique S_t = S₀ × e^((μ − σ²/2) × t + σ × B_t).
- **Démonstrations à écrire** : principe de réflexion ; loi de T_a ; covariance du pont.
- **Animation vectorielle** : marches qui s'affinent en trajectoire brownienne ; trajectoire réfléchie au premier passage en a ; pont épinglé en 0 et en 1.
- **Prérequis** : 30, 43.
- **Examens et cours visés** : UQAM MAT2720 ; QFI ; Actuariat (modèles financiers).
- **État** : prévue.

### 45. Intégrale d'Itô et lemme d'Itô

- **Compétence visée** : calculer une intégrale stochastique simple et appliquer le lemme d'Itô.
- **Notions et formules** : variation quadratique [B]_t = t ; intégrale d'Itô de processus simples puis adaptés ; isométrie d'Itô E((∫ H dB)²) = E(∫ H² dt) ; ∫ B dB = (B_t² − t)/2 ; lemme d'Itô df(t, X_t) = ∂f/∂t × dt + ∂f/∂x × dX_t + (1/2) × ∂²f/∂x² × d[X]_t ; règles dB × dB = dt, dt × dB = 0.
- **Démonstrations à écrire** : variation quadratique comme limite en L² ; ∫ B dB ; lemme d'Itô par Taylor à l'ordre 2.
- **Animation vectorielle** : somme de Riemann évaluée au point gauche contre point milieu ; carrés des accroissements qui s'empilent jusqu'à t.
- **Prérequis** : 44 ; Mathématiques 22.
- **Examens et cours visés** : QFI ; métiers quantitatifs.
- **État** : prévue.

### 46. Équations différentielles stochastiques : Black-Scholes, Vasicek et simulation

- **Compétence visée** : résoudre une équation différentielle stochastique linéaire et la simuler.
- **Notions et formules** : dX_t = a(t, X_t) dt + b(t, X_t) dB_t ; brownien géométrique dS = μ × S dt + σ × S dB et sa solution ; Vasicek dr = κ × (θ − r) dt + σ dB, solution par facteur intégrant, loi normale de r_t ; Ornstein-Uhlenbeck ; schéma d'Euler-Maruyama et erreur ; formule de Black-Scholes énoncée.
- **Démonstrations à écrire** : solution du brownien géométrique par le lemme d'Itô sur ln S ; solution de Vasicek.
- **Animation vectorielle** : faisceau de trajectoires simulées ; moyenne et bandes de confiance qui se rapprochent de θ.
- **Prérequis** : 45 ; Mathématiques 17.
- **Examens et cours visés** : QFI ; Actuariat 80 et 83 (taux d'intérêt, passifs).
- **État** : prévue.

### 47. Simuler des processus : chaînes de Markov, processus de Poisson et mouvement brownien

- **Compétence visée** : écrire et vérifier un algorithme de simulation pour chaque processus du niveau 5.
- **Notions et formules** : inverse de la fonction de répartition (U uniforme, F⁻¹(U)) ; simulation d'une chaîne par lignes cumulées ; Poisson par sommes d'exponentielles et par uniformes ordonnées ; amincissement de Lewis-Shedler pour une intensité variable ; brownien par accroissements gaussiens et construction par ponts ; vérifications par moyennes, variances et tests d'ajustement.
- **Démonstrations à écrire** : F⁻¹(U) suit la loi F (inverse généralisée) ; validité de l'amincissement.
- **Animation vectorielle** : uniformes renvoyées sur l'axe par la courbe F⁻¹ ; trajectoires simulées superposées aux lois théoriques.
- **Prérequis** : 38, 39, 44 ; Statistique 96.
- **Examens et cours visés** : Waterloo STAT 340 ; ASTAM et métiers quantitatifs.
- **État** : prévue.

### 48. Problèmes de synthèse : probabilité avancée et processus stochastiques

- **Compétence visée** : résoudre des problèmes de niveau examen universitaire mêlant les niveaux 4 et 5.
- **Notions et formules** : inégalités, convergences, fonctions caractéristiques, vecteurs gaussiens, sommes aléatoires, chaînes de Markov, Poisson, files, renouvellement, martingales, brownien, Itô ; partie probabilités de CAS MAS-I.
- **Démonstrations à écrire** : une démonstration courte par problème, écrite en entier.
- **Animation vectorielle** : carte des notions qui s'allume à chaque problème.
- **Prérequis** : 27 à 47, 71.
- **Examens et cours visés** : examens finaux STAT 333, 433 et MAT2720 ; CAS MAS-I.
- **État** : prévue.

# Volet master : probabilités avancées

Ordre de visionnage : 72, 73, 49, 74, 75, 76, 50, 77, 51 à 58, 78, 59, 60, 61. Cours visés : McGill MATH 587 et MATH 589 (« Advanced Probability Theory 1 et 2 »), masters français « Probabilités et modèles aléatoires » et « Probabilités et finance », cours de probabilités des maîtrises canadiennes ; examens SOA QFI et métiers quantitatifs pour le calcul stochastique.

### 72. Théorèmes d'extension de Carathéodory et de Kolmogorov : construire une suite indépendante et un processus

- **Compétence visée** : justifier l'existence d'une loi sur ℝ, d'une suite i.i.d. et d'un processus à partir de lois fini-dimensionnelles.
- **Notions et formules** : algèbre, semi-algèbre, mesure extérieure, ensembles mesurables au sens de Carathéodory ; théorème d'extension et unicité (π-λ de Dynkin) ; mesures de Lebesgue-Stieltjes : toute fonction de répartition définit une loi ; espaces produits ; cohérence des lois fini-dimensionnelles ; théorème d'extension de Kolmogorov ; existence d'une suite i.i.d. et d'un processus gaussien.
- **Démonstrations à écrire** : unicité par le théorème π-λ ; construction de la mesure de Lebesgue-Stieltjes.
- **Animation vectorielle** : rectangles qui recouvrent un ensemble et se raffinent ; cylindres de ℝ^ℕ qui fixent les premières coordonnées.
- **Prérequis** : 35 ; Mathématiques 21, 22, 43.
- **Examens et cours visés** : McGill MATH 587.
- **État** : prévue (ajoutée le 27/12/2026).

### 73. Lois du 0-1 de Kolmogorov et de Hewitt-Savage, théorème des trois séries

- **Compétence visée** : montrer qu'un événement asymptotique a une probabilité 0 ou 1 et décider de la convergence d'une série aléatoire.
- **Notions et formules** : tribu asymptotique ; loi du 0-1 de Kolmogorov ; événements échangeables, loi de Hewitt-Savage ; inégalité maximale de Kolmogorov P(max_{k ≤ n} |S_k| ≥ a) ≤ V(Sₙ)/a² ; théorème des deux séries, théorème des trois séries ; lemme de Kronecker et loi forte de Kolmogorov sous E(|X|) < ∞.
- **Démonstrations à écrire** : loi du 0-1 (l'événement est indépendant de lui-même) ; inégalité maximale ; sens direct des trois séries.
- **Animation vectorielle** : sommes partielles de séries aléatoires à signes, qui convergent ou divergent selon les trois séries.
- **Prérequis** : 31, 72.
- **Examens et cours visés** : McGill MATH 587 ; manuels de Billingsley et de Durrett.
- **État** : prévue (ajoutée le 27/12/2026).

### 49. Martingales à temps discret : inégalités de Doob, convergence et uniforme intégrabilité

- **Compétence visée** : établir la convergence d'une martingale et contrôler son maximum.
- **Notions et formules** : inégalité maximale de Doob P(max_{k ≤ n} M_k ≥ a) ≤ E(Mₙ⁺)/a ; inégalité Lᵖ de Doob ; nombre de montées et théorème de convergence presque sûre ; uniforme intégrabilité et convergence L¹ ; martingales fermées E(X | ℱₙ) ; théorème d'arrêt général ; martingales rétrogrades, application à la loi forte.
- **Démonstrations à écrire** : lemme des montées ; inégalité maximale ; convergence presque sûre.
- **Animation vectorielle** : trajectoire qui traverse une bande [a ; b], montées comptées une à une.
- **Prérequis** : 43 ; Mathématiques 43.
- **Examens et cours visés** : McGill MATH 587 ; masters de probabilités ; QFI.
- **État** : prévue.

### 74. Convergence faible des mesures : théorème de Portmanteau, tension, Prokhorov et représentation de Skorokhod

- **Compétence visée** : démontrer une convergence en loi sur un espace métrique et extraire une sous-suite convergente.
- **Notions et formules** : μₙ ⇒ μ si ∫ f dμₙ → ∫ f dμ pour toute f continue bornée ; théorème de Portmanteau (fonctions lipschitziennes, fermés, ouverts, ensembles de frontière nulle) ; théorème de l'application continue ; tension ; théorème de Prokhorov sur un espace polonais ; représentation de Skorokhod ; théorème de Lévy revu.
- **Démonstrations à écrire** : équivalences de Portmanteau ; théorème de Helly sur ℝ ; représentation de Skorokhod sur ℝ par F⁻¹(U).
- **Animation vectorielle** : masses qui glissent vers un point (δ_{1/n} ⇒ δ₀) ; masse qui s'échappe à l'infini, puis compact qui la retient (tension).
- **Prérequis** : 29, 30, 49 ; Mathématiques 29, 43.
- **Examens et cours visés** : McGill MATH 589.
- **État** : prévue (ajoutée le 27/12/2026).

### 75. Théorèmes centraux limites de Lindeberg-Feller et de Lyapunov

- **Compétence visée** : appliquer le théorème central limite à des variables indépendantes de lois différentes.
- **Notions et formules** : tableau triangulaire X_{n,k}, sₙ² = Σ V(X_{n,k}) ; condition de Lindeberg : (1/sₙ²) × Σ E(X_{n,k}² × 1_{|X_{n,k}| > ε × sₙ}) → 0 ; théorème de Lindeberg-Feller ; condition de Lyapunov avec un moment d'ordre 2 + δ ; réciproque de Feller ; applications : sommes de risques hétérogènes, statistiques de rang.
- **Démonstrations à écrire** : Lindeberg par les fonctions caractéristiques et la majoration |e^(i × x) − 1 − i × x + x²/2| ≤ min(|x|³/6, x²) ; Lyapunov implique Lindeberg.
- **Animation vectorielle** : sommes de lois différentes qui deviennent une cloche, sauf quand un terme domine.
- **Prérequis** : 30, 74.
- **Examens et cours visés** : McGill MATH 589.
- **État** : prévue (ajoutée le 27/12/2026).

### 76. Lois infiniment divisibles, formule de Lévy-Khintchine et lois stables

- **Compétence visée** : reconnaître une loi infiniment divisible et décrire les lois limites de sommes normalisées.
- **Notions et formules** : X infiniment divisible si, pour tout n, X a la loi d'une somme de n variables i.i.d. ; normale, Poisson, Poisson composée, gamma, Cauchy ; triplet de Lévy (b, σ², ν) et formule de Lévy-Khintchine ψ(t) = i × b × t − σ² × t²/2 + ∫ (e^(i × t × x) − 1 − i × t × x × 1_{|x| < 1}) ν(dx) ; lois stables d'indice α ∈ ]0 ; 2] ; domaines d'attraction, queues de Pareto.
- **Démonstrations à écrire** : la Poisson composée est infiniment divisible ; lois limites de Poisson composées.
- **Animation vectorielle** : sommes de Pareto normalisées qui convergent vers une loi stable aux queues lourdes, comparées à la normale.
- **Prérequis** : 30, 33, 75.
- **Examens et cours visés** : McGill MATH 589 ; préparation à la vidéo 52 (processus de Lévy).
- **État** : prévue (ajoutée le 27/12/2026).

### 50. Chaînes de Markov sur un espace général et temps de mélange

- **Compétence visée** : établir la convergence d'une chaîne vers sa loi stationnaire et mesurer sa vitesse.
- **Notions et formules** : noyau de transition ; distance en variation totale ; couplage et inégalité de couplage ; temps de mélange t_mix(ε) ; trou spectral d'une chaîne réversible ; condition de dérive et de minoration (Doeblin, Harris) ; chaîne réversible et équilibre détaillé.
- **Démonstrations à écrire** : inégalité de couplage ; convergence géométrique sous la condition de Doeblin.
- **Animation vectorielle** : deux chaînes couplées qui se rejoignent ; distance en variation totale qui décroît.
- **Prérequis** : 38, 49.
- **Examens et cours visés** : masters de probabilités ; bases des méthodes de Monte-Carlo par chaînes de Markov.
- **État** : prévue.

### 77. Théorème ergodique de Birkhoff et processus stationnaires (facultative)

- **Compétence visée** : justifier qu'une moyenne temporelle converge vers une moyenne d'ensemble.
- **Notions et formules** : processus stationnaire ; transformation qui préserve la mesure ; ensembles invariants ; ergodicité et mélange ; théorème ergodique maximal ; théorème de Birkhoff (1/n) × Σ f(T^k × ω) → E(f | ℐ) ; application aux chaînes de Markov ergodiques et aux séries chronologiques.
- **Démonstrations à écrire** : lemme ergodique maximal ; théorème de Birkhoff.
- **Animation vectorielle** : rotation du cercle d'angle irrationnel dont l'orbite remplit le cercle.
- **Prérequis** : 31, 50.
- **Examens et cours visés** : masters de probabilités (Durrett, chapitre 7).
- **État** : prévue (ajoutée le 27/12/2026, facultative).

### 51. Grandes déviations : théorème de Cramér

- **Compétence visée** : estimer la vitesse exponentielle de décroissance de P(X̄ₙ ≥ a) pour a > μ.
- **Notions et formules** : fonction génératrice des cumulants Λ(t) = ln M(t) ; transformée de Legendre I(a) = sup_t (t × a − Λ(t)) ; théorème de Cramér (1/n) × ln P(X̄ₙ ≥ a) → −I(a) ; changement de loi exponentiel ; principe de contraction ; applications aux probabilités de ruine et à l'échantillonnage préférentiel.
- **Démonstrations à écrire** : borne supérieure par Chernoff ; borne inférieure par changement de loi.
- **Animation vectorielle** : tangentes à Λ qui construisent la transformée de Legendre ; queue de X̄ₙ en échelle logarithmique.
- **Prérequis** : 28, 31.
- **Examens et cours visés** : masters de probabilités ; gestion des risques.
- **État** : prévue.

### 52. Processus de Lévy et processus à sauts

- **Compétence visée** : décrire un processus de Lévy par son triplet et le décomposer en parties continue et à sauts.
- **Notions et formules** : accroissements indépendants et stationnaires ; exposant caractéristique (vidéo 76) ; décomposition de Lévy-Itô ; mesure de Poisson aléatoire ; Poisson composé, gamma, subordinateurs ; processus stables ; modèle de risque avec sauts.
- **Démonstrations à écrire** : exposant caractéristique du Poisson composé ; martingales exponentielles d'un processus de Lévy.
- **Animation vectorielle** : trajectoire continue plus sauts superposés ; mesure de Lévy dessinée comme densité de sauts.
- **Prérequis** : 39, 44, 76.
- **Examens et cours visés** : masters « Probabilités et finance » ; QFI.
- **État** : prévue.

### 53. Calcul stochastique : semimartingales et formule d'Itô à plusieurs dimensions

- **Compétence visée** : appliquer la formule d'Itô à plusieurs processus corrélés.
- **Notions et formules** : martingales locales, semimartingales ; covariation quadratique [X, Y] ; formule d'Itô multidimensionnelle df(X_t) = Σ ∂ᵢf × dXⁱ + (1/2) × Σ ∂ᵢⱼf × d[Xⁱ, Xʲ] ; intégration par parties d(X × Y) = X dY + Y dX + d[X, Y] ; browniens corrélés.
- **Démonstrations à écrire** : formule d'intégration par parties ; formule d'Itô à deux dimensions.
- **Animation vectorielle** : deux trajectoires corrélées et le nuage de leurs accroissements.
- **Prérequis** : 45, 49.
- **Examens et cours visés** : QFI ; masters « Probabilités et finance ».
- **État** : prévue.

### 54. Théorème de Girsanov et changement de probabilité

- **Compétence visée** : changer de probabilité pour retirer une dérive et évaluer un produit dérivé.
- **Notions et formules** : densité de Radon-Nikodym ; exponentielle stochastique Z_t = e^(∫ θ dB − (1/2) × ∫ θ² dt) ; critère de Novikov ; théorème de Girsanov : B_t − ∫ θ ds est un brownien sous Q ; probabilité risque neutre ; formule de Black-Scholes démontrée.
- **Démonstrations à écrire** : Girsanov pour une dérive constante par les fonctions génératrices ; prix de Black-Scholes.
- **Animation vectorielle** : faisceau de trajectoires dont les poids se recalculent et dont la dérive disparaît.
- **Prérequis** : 53 ; Mathématiques 43.
- **Examens et cours visés** : QFI ; Actuariat 80 et 83.
- **État** : prévue.

### 55. Équations différentielles stochastiques : existence, unicité et formule de Feynman-Kac

- **Compétence visée** : garantir l'existence d'une solution et relier une espérance à une équation aux dérivées partielles.
- **Notions et formules** : conditions de Lipschitz et de croissance linéaire ; existence et unicité forte par itérations de Picard ; lemme de Grönwall ; solutions faibles ; propriété de Markov ; formule de Feynman-Kac u(t, x) = E(e^(−∫ r ds) × g(X_T) | X_t = x).
- **Démonstrations à écrire** : unicité par Grönwall ; Feynman-Kac par la formule d'Itô appliquée à u.
- **Animation vectorielle** : itérations de Picard qui convergent ; surface u(t, x) et trajectoires qui en partent.
- **Prérequis** : 46, 53 ; Mathématiques 45.
- **Examens et cours visés** : masters « Probabilités et finance » ; QFI.
- **État** : prévue.

### 56. Diffusions, générateur infinitésimal et problèmes de martingale

- **Compétence visée** : associer une diffusion à son générateur et calculer des probabilités de sortie.
- **Notions et formules** : générateur L f = b × f′ + (σ²/2) × f″ ; formule de Dynkin ; problème de martingale de Stroock-Varadhan ; fonction d'échelle et mesure de vitesse ; probabilités de sortie d'un intervalle ; loi stationnaire d'une diffusion.
- **Démonstrations à écrire** : formule de Dynkin ; probabilité de sortie par la fonction d'échelle.
- **Animation vectorielle** : diffusion dans un intervalle, sorties comptées à chaque bord ; densité stationnaire qui se stabilise.
- **Prérequis** : 40, 55.
- **Examens et cours visés** : masters de probabilités.
- **État** : prévue.

### 57. Contrôle stochastique et équation de Hamilton-Jacobi-Bellman

- **Compétence visée** : écrire l'équation de Hamilton-Jacobi-Bellman d'un problème de contrôle et la résoudre dans le cas de Merton.
- **Notions et formules** : processus contrôlé, fonction valeur ; principe de programmation dynamique ; équation de Hamilton-Jacobi-Bellman ; théorème de vérification ; problème de portefeuille de Merton ; arrêt optimal et options américaines (énoncé).
- **Démonstrations à écrire** : dérivation heuristique de l'équation ; théorème de vérification ; solution de Merton.
- **Animation vectorielle** : surface de la fonction valeur et commande optimale tracée par-dessus.
- **Prérequis** : 56 ; Mathématiques 47.
- **Examens et cours visés** : masters « Probabilités et finance ».
- **État** : prévue.

### 58. Mouvement brownien approfondi : caractérisation de Lévy et temps local

- **Compétence visée** : reconnaître un brownien par sa variation quadratique et décrire son temps passé en un point.
- **Notions et formules** : caractérisation de Lévy (martingale continue, [M]_t = t) ; théorème de Dambis-Dubins-Schwarz ; propriété de Markov forte ; temps local et formule de Tanaka |B_t| = ∫ sgn(B_s) dB_s + L_t ; régularité des trajectoires (nulle part dérivables, Hölder d'ordre < 1/2).
- **Démonstrations à écrire** : caractérisation de Lévy par la formule d'Itô appliquée à e^(i × u × M_t) ; formule de Tanaka.
- **Animation vectorielle** : zoom sur une trajectoire qui reste aussi rugueuse ; temps local comme histogramme d'occupation.
- **Prérequis** : 53.
- **Examens et cours visés** : masters de probabilités.
- **État** : prévue.

### 78. Loi du logarithme itéré (facultative)

- **Compétence visée** : décrire l'amplitude exacte des oscillations d'une marche aléatoire et du brownien.
- **Notions et formules** : limsup Sₙ / √(2 × n × ln ln n) = σ presque sûrement (Hartman-Wintner) ; version brownienne de Khintchine ; comparaison avec la loi forte (Sₙ / n → μ) et le théorème central limite (Sₙ / √n en loi) ; loi de Chung pour le liminf.
- **Démonstrations à écrire** : borne supérieure pour le brownien par le principe de réflexion et Borel-Cantelli sur des temps géométriques.
- **Animation vectorielle** : trajectoire normalisée entre les deux courbes ±√(2 × t × ln ln t), qui les touche une infinité de fois.
- **Prérequis** : 31, 44, 58, 73.
- **Examens et cours visés** : masters de probabilités.
- **État** : prévue (ajoutée le 27/12/2026, facultative).

### 59. Concentration de la mesure et probabilités en grande dimension

- **Compétence visée** : majorer les écarts d'une fonction de nombreuses variables à sa moyenne.
- **Notions et formules** : inégalités de Hoeffding, de Bernstein et de McDiarmid ; variables sous-gaussiennes ; concentration gaussienne des fonctions lipschitziennes ; norme d'une matrice aléatoire ; lemme de Johnson-Lindenstrauss ; applications à l'apprentissage statistique.
- **Démonstrations à écrire** : Hoeffding par Chernoff et le lemme de Hoeffding ; McDiarmid par les martingales de Doob.
- **Animation vectorielle** : masse de la boule en grande dimension concentrée près de la sphère ; projection aléatoire qui préserve les distances.
- **Prérequis** : 28, 32.
- **Examens et cours visés** : masters de probabilités et de science des données.
- **État** : prévue.

### 60. Théorie des méthodes de Monte-Carlo par chaînes de Markov : convergence et couplage

- **Compétence visée** : justifier la convergence d'un algorithme de Metropolis-Hastings ou de Gibbs et estimer son erreur.
- **Notions et formules** : algorithme de Metropolis-Hastings et équilibre détaillé ; échantillonneur de Gibbs ; ergodicité géométrique ; théorème central limite pour les chaînes et variance asymptotique ; taille d'échantillon efficace ; couplage et temps de mélange.
- **Démonstrations à écrire** : équilibre détaillé de Metropolis-Hastings ; borne par couplage.
- **Animation vectorielle** : marche de Metropolis sur une densité à deux bosses, histogramme qui se remplit.
- **Prérequis** : 50.
- **Examens et cours visés** : masters de probabilités et de statistique bayésienne.
- **État** : prévue.

### 61. Problèmes de synthèse : probabilités de niveau master

- **Compétence visée** : résoudre des problèmes d'examen de master mêlant mesure, convergence, martingales et calcul stochastique.
- **Notions et formules** : extension et lois du 0-1, convergence faible et Lindeberg, lois infiniment divisibles, martingales, mélange, grandes déviations, Lévy, Itô, Girsanov, Feynman-Kac, contrôle, concentration, Monte-Carlo par chaînes de Markov.
- **Démonstrations à écrire** : une démonstration complète par problème.
- **Animation vectorielle** : carte des notions du volet master qui s'allume à chaque problème.
- **Prérequis** : 49 à 60, 72 à 76 (77 et 78 facultatives).
- **Examens et cours visés** : examens de McGill MATH 587 et 589 et des masters de probabilités ; QFI.
- **État** : prévue.

## Bilan

- Volet baccalauréat : **58 leçons** (1 à 48 et 62 à 71), dont 26 produites.
- Volet master : **20 leçons** (49 à 61 et 72 à 78), dont 2 facultatives.
- Total du parcours : **78 leçons**.
