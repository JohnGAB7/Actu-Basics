# Fiche-résumé · Parcours actuariel, vidéo 9

**Nombre de sinistres : binomiale et Poisson** (séance A2 s02 d'Actuarial Lab)

Prérequis : indépendance et probabilité d'au moins un sinistre (vidéo 8 « Probabilités conditionnelles et formule de Bayes »). Portefeuilles fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Loi discrète, espérance et variance

- **Définitions.** Fonction de masse p k = P(X = k), avec p k ≥ 0 et Σ p k = 1. E[X] = Σ k × p k ; Var(X) = E[X²] − (E[X])² ; σ = √Var(X). Transformation : E[a × X + b] = a × E[X] + b ; Var(a × X) = a² × E[X²] − a² × (E[X])² = a² × Var(X).
- **Exemple 1.1.**

| k | P(X = k) | k × P | k² × P |
|---|---|---|---|
| 0 | 0,7 | 0 | 0 |
| 1 | 0,2 | 0,2 | 0,2 |
| 2 | 0,1 | 0,2 | 0,4 |
| Total | 1 | **0,4** | **0,6** |

- **Exemple 1.2.** Var(X) = 0,6 − 0,16 = **0,44** ; σ = 0,6633. Coût de 500 € par sinistre : E = **200 €** ; Var = 500² × 0,44 = 110 000 €² ; σ = **331,66 €**.

## 2. La loi binomiale

- **Définition.** n essais indépendants, même probabilité p : P(X = k) = C(n, k) × p^k × (1 − p)^(n − k), où C(n, k) = n! / (k! × (n − k)!) compte les façons de choisir les k succès. E[X] = n × p ; Var(X) = n × p × (1 − p).
- **Démonstration : somme de variables indépendantes** (indépendance, vidéo 8 : P(X = x et Y = y) = P(X = x) × P(Y = y)). E[X + Y] = E[X] + E[Y] (toujours, par les probabilités totales) ; E[X × Y] = E[X] × E[Y] (indépendance) ; Var(X + Y) = Var(X) + Var(Y) + 2 × (E[X × Y] − E[X] × E[Y]) = **Var(X) + Var(Y)**.
- **Démonstration : binomiale.** Un contrat : Xᵢ = 1 (probabilité p) ou 0. E[Xᵢ] = 0 × (1 − p) + 1 × p = p ; E[Xᵢ²] = p ; Var(Xᵢ) = p − p² = p × (1 − p). Somme de n contrats indépendants : **E[X] = n × p, Var(X) = n × p × (1 − p)**.
- **Exemple 2.1.** 10 contrats à 10 % : P(X = 0) = 0,9¹⁰ = **0,3487** ; P(X = 1) = 10 × 0,1 × 0,9⁹ = **0,3874** ; P(X ≥ 1) = **0,6513** ; E = 1 ; Var = 0,9.

## 3. La loi de Poisson

- **Définition.** P(N = k) = e^(−λ) × λ^k / k!, pour k = 0, 1, 2… ; E[N] = Var(N) = λ. λ est un nombre moyen, pas une probabilité.
- **Démonstration.** Outils : la somme des probabilités vaut 1 et k / k! = 1 / (k − 1)!. E[N] = λ × Σⱼ e^(−λ) × λ^j / j! = λ × 1 = **λ** ; E[N × (N − 1)] = λ² ; E[N²] = E[N × (N − 1)] + E[N] = λ² + λ ; Var(N) = λ² + λ − λ² = **λ**.
- **Exemple 3.1.** λ = 0,3 : P(N = 0) = 0,7408 ; P(N = 1) = 0,2222 ; P(N ≥ 2) = 1 − 0,7408 − 0,2222 = **0,0369**.

## 4. Binomiale ou Poisson ?

- **Approximation.** Binomiale(n, p) ≈ Poisson(λ = n × p) si n est grand et p faible.
- **Exemple 4.1.** 20 contrats à 5 % contre Poisson(1) : P(0) = 0,3585 contre 0,3679 ; P(au moins 1) = 0,6415 contre 0,6321 (moins d'un point d'écart).
- **Surdispersion.** La Poisson impose variance = moyenne. Moyenne observée 0,3 et variance 0,5 : surdispersion, souvent due à des risques différents d'un assuré à l'autre.

## Erreurs fréquentes

- Prendre E[X²] pour la variance (0,6 au lieu de 0,44).
- Confondre exactement un (0,3874) et au moins un (0,6513).
- Oublier un cas dans le complément : P(N ≥ 2) = 1 − P(0) − P(1), pas 1 − P(0).
- Appliquer l'approximation de Poisson sans vérifier : 5 contrats à 30 %, e^(−1,5) = 0,2231 contre 0,7⁵ = 0,1681.

## Exercices (réponses)

1. 0, 1, 2, 3 sinistres avec 0,5 ; 0,3 ; 0,15 ; 0,05 : E = **0,75** ; E[X²] = 1,35 ; Var = 1,35 − 0,5625 = **0,7875**.
2. 5 contrats à 20 % : P(X = 2) = 10 × 0,04 × 0,512 = **0,2048**.
3. λ = 0,5 : P(N = 0) = **0,6065** ; P(N ≥ 1) = **0,3935**.
4. *Type examen.* λ = 2 : P(N ≥ 3) = 1 − e^(−2) × (1 + 2 + 2) = 1 − 5 × 0,1353 = **0,3233** ; E[N] = Var(N) = 2.

**À retenir.** Le nombre de sinistres se décrit par une loi : binomiale pour n contrats, Poisson pour un taux moyen λ.
