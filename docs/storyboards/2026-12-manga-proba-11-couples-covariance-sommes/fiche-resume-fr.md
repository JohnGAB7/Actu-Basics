# Fiche-résumé · Parcours probabilités, vidéo 11

**Couples de variables, covariance et somme de variables aléatoires**

Prérequis : vidéos 6 et 7 (espérance, linéarité, variance, Kœnig-Huygens, V(aX + b)), vidéo 4 (indépendance de deux événements). Actu-Basics Assurance est une entreprise fictive.

## 1. Loi d'un couple, indépendance

- **Loi du couple.** p(x, y) = P(X = x et Y = y) pour toutes les paires, de somme 1 (un tableau).
- **Lois marginales.** **P(X = x) = Σ_y p(x, y)** (somme d'une ligne), **P(Y = y) = Σ_x p(x, y)** (somme d'une colonne).
- **Indépendance.** X et Y sont indépendantes si **p(x, y) = P(X = x) × P(Y = y) pour toutes les cases**. Une seule case fausse suffit : dépendantes.
- **Exemple 1.1.** X ∈ {0, 1, 2}, Y ∈ {0, 1}, lignes (0,3 ; 0,2), (0,2 ; 0,1), (0,1 ; 0,1) : marges X : 0,5 ; 0,3 ; 0,2 et Y : 0,6 ; 0,4. p(1, 0) = 0,2 ≠ 0,3 × 0,6 = 0,18 : dépendantes.

## 2. Covariance et corrélation

- **Covariance.** **Cov(X, Y) = E[(X − E(X))(Y − E(Y))] = E(XY) − E(X) × E(Y)**, avec E(XY) = Σ x y p(x, y). Cov(X, X) = V(X).
- **Exemple 2.1.** E(X) = 0,7 ; E(Y) = 0,4 ; E(XY) = 0,1 + 2 × 0,1 = 0,3 ; Cov = 0,3 − 0,28 = 0,02.
- **Indépendance ⇒ Cov = 0**, mais la réciproque est fausse : X ∈ {−1, 0, 1} (¼, ½, ¼) et Y = X² ont une covariance nulle et sont dépendantes.
- **Corrélation.** **ρ = Cov(X, Y) / (σ(X) × σ(Y))**, sans unité, entre −1 et 1 : mesure le lien linéaire.

## 3. Somme de variables aléatoires

- **Toujours.** **E(X + Y) = E(X) + E(Y)**.
- **Variance (démontrée).** **V(X + Y) = V(X) + V(Y) + 2 Cov(X, Y)** ; indépendantes : V(X + Y) = V(X) + V(Y).
- **Exemple 3.1-3.2.** V(X) = 1,1 − 0,49 = 0,61 ; V(Y) = 0,24 ; V(X + Y) = 0,61 + 0,24 + 0,04 = 0,89 ; loi de S = X + Y : 0,3 ; 0,4 ; 0,2 ; 0,1, E(S²) = 2,1, V(S) = 2,1 − 1,21 = 0,89.
- **Généralisation.** **V(aX + bY) = a²V(X) + b²V(Y) + 2ab Cov(X, Y)** ; n variables indépendantes de variance σ² : **V(somme) = nσ²**, écart-type σ√n (mutualisation).

## Erreurs fréquentes

- Tester l'indépendance sur une ou deux cases seulement : il faut toutes les cases.
- Croire qu'une covariance nulle prouve l'indépendance.
- Soustraire les variances : V(X − Y) = V(X) + V(Y) − 2 Cov(X, Y) (indépendantes : 9 + 4 = 13, pas 5).
- Diviser par les variances au lieu des écarts-types dans ρ.

## Exercices (réponses)

1. **1.1** Indépendantes, P(X = 1) = 0,4, P(Y = 1) = 0,3 : p(1,1) = 0,12 ; p(1,0) = 0,28 ; p(0,1) = 0,18 ; p(0,0) = 0,42.
2. **2.1 (QCM)** Cov = 6, V(X) = 9, V(Y) = 16 : ρ = 6 / (3 × 4) = 0,5 (réponse B).
3. **3.1** 100 contrats indépendants, moyenne 500 €, écart-type 300 € : E(S) = 50 000 ; V(S) = 9 000 000 ; σ(S) = 3 000 (et non 30 000).
4. **3.2 (type examen)** V(X) = 4, V(Y) = 9, Cov = −2 : V(X + Y) = 9 ; V(2X − Y) = 16 + 9 + 8 = 33 ; ρ = −1/3.
5. **Synthèse** Lignes (0,4 ; 0,2 ; 0,1) et (0,1 ; 0,1 ; 0,1) : E(X) = 0,3, V(X) = 0,21, E(Y) = 0,7, V(Y) = 0,61 ; Cov = 0,3 − 0,21 = 0,09 ; V(X + Y) = 1.
6. **Question au public** ρ = 0,09 / √(0,21 × 0,61) ≈ 0,251.

**À retenir.** Les espérances s'additionnent toujours ; V(X + Y) = V(X) + V(Y) + 2 Cov(X, Y).
