# Fiche-résumé · Parcours probabilités, vidéo 14

**Fonction de répartition, quantiles et changement de variable**

Prérequis : vidéo 6 (variables discrètes), vidéo 9 (densité, loi exponentielle), vidéo 10 (lois uniforme et de Pareto). Actu-Basics Assurance est une entreprise fictive.

## 1. Fonction de répartition

- **Définition.** **F(x) = P(X ≤ x)** pour tout réel x. F est croissante, tend vers 0 en −∞ et vers 1 en +∞.
- **Intervalle.** Pour a < b : **P(a < X ≤ b) = F(b) − F(a)**.
- **Cas discret** : F est un escalier ; chaque marche a la hauteur d'une probabilité. Ex. : P(N = 0) = 0,5, P(N = 1) = 0,3, P(N = 2) = 0,2 donne F = 0 ; 0,5 ; 0,8 ; 1 ; F(1,5) = 0,8.
- **Cas continu** : **F(x) = ∫ f(t) dt de −∞ à x** et **F′ = f**. Exponentielle λ = 0,2 : F(t) = 1 − e^(−0,2t) ; P(2 < T ≤ 5) = e^(−0,4) − e^(−1) ≈ 0,3024.

## 2. Quantiles

- **Définition.** Le quantile d'ordre q (0 < q < 1) est **le plus petit x_q tel que F(x_q) ≥ q** ; si F est continue et strictement croissante, **F(x_q) = q**. Médiane : q = 0,5 ; 95e centile : q = 0,95.
- **Pareto α = 3, θ = 2 000** : (2 000/(x + 2 000))³ = 0,1 donne x_0,9 = 2 000 (10^(1/3) − 1) ≈ 2 309 €.
- **Cas discret** : on ne fait pas d'interpolation. Avec F = 0,5 ; 0,8 ; 1 : médiane 0, 90e centile 2.

## 3. Changement de variable Y = g(X)

- **Méthode de la fonction de répartition** : on isole X dans l'événement {g(X) ≤ y}. Si g est strictement croissante : **F_Y(y) = F_X(g⁻¹(y))** et **y_q = g(x_q)** ; si g est décroissante, l'inégalité se retourne : F_Y(y) = 1 − F_X(g⁻¹(y)).
- **Densité** : **f_Y(y) = f_X(g⁻¹(y)) |d g⁻¹(y)/dy|**.
- **Exemple 3.1** : X uniforme sur [0 ; 1], Y = X² : F_Y(y) = √y, f_Y(y) = 1/(2√y), médiane de Y = 0,25.
- **Exemple 3.2** : X exponentielle de paramètre 1, Y = e^(−X) : F_Y(y) = y, Y uniforme sur [0 ; 1].

## Erreurs fréquentes

- Calculer F(0,9) au lieu de résoudre F(x) = 0,9 : un quantile est une valeur de X, pas une probabilité.
- Oublier la dérivée de la réciproque : pour Y = 2X avec X uniforme sur [0 ; 1], la densité vaut 1/2 sur [0 ; 2], pas 1 (l'aire doit valoir 1).

## Exercices (réponses)

1. **1.1** F(x) = x²/9 sur [0 ; 3] : P(1 < X ≤ 2) = 4/9 − 1/9 = 1/3 ; f(x) = 2x/9.
2. **2.1** Exponentielle de moyenne 1 000 € : 95e centile = 1 000 ln 20 ≈ 2 996 €.
3. **2.2 (type examen)** Pareto α = 2, θ = 500 : 99e centile = 4 500 €.
4. **3.1 (QCM)** X uniforme sur [0 ; 10], Y = 2X + 3 : P(Y ≤ 13) = P(X ≤ 5) = 0,5 (réponse C).
5. **3.2 (type examen)** X exponentielle de moyenne 2, Y = X² : P(Y > 9) = e^(−1,5) ≈ 0,2231 ; médiane (2 ln 2)² ≈ 1,922 ; f_Y(y) = e^(−√y/2)/(4√y).
6. **Synthèse** Y = 1,1 X : exponentielle de moyenne 1 100 € ; médiane 1 100 ln 2 ≈ 762 € ; 95e centile 1 100 ln 20 ≈ 3 295 €.

Question au public : avec 20 % d'inflation, médiane = 1 200 ln 2 ≈ 832 €.

*Actu-Basics · Éveiller par les chiffres.*
