# Fiche-résumé · Parcours actuariel, vidéo 10

**Montant d'un sinistre : densité, survie, quantile, lois exponentielle et de Pareto** (séance A2 s03 d'Actuarial Lab)

Prérequis : loi, espérance et variance (vidéo 9), probabilité conditionnelle (vidéo 8), exponentielle et logarithme népérien (niveau bac). Produits fictifs d'Actu-Basics Assurance, entreprise fictive.

## 1. Densité, répartition et survie

- **Définitions.** Variable continue X de densité f ≥ 0, d'aire totale 1. P(a < X ≤ b) = ∫ₐᵇ f(t) dt = F(b) − F(a). Répartition F(x) = P(X ≤ x) ; survie S(x) = P(X > x) = 1 − F(x). P(X = x) = 0.
- **Loi exponentielle de paramètre θ.** f(x) = (1/θ) e^(−x/θ) ; F(x) = 1 − e^(−x/θ) ; S(x) = e^(−x/θ), pour x ≥ 0.
- **Démonstration (répartition).** F(x) = ∫₀ˣ (1/θ) e^(−t/θ) dt = [−e^(−t/θ)]₀ˣ = 1 − e^(−x/θ), car −e^(−t/θ) a pour dérivée (1/θ) e^(−t/θ) ; F(x) → 1 : l'aire totale vaut 1.
- **Exemple 1.1.** θ = 2 000 € : F(3 000) = 1 − e^(−1,5) = 0,7769 ; F(1 000) = 1 − e^(−0,5) = 0,3935 ; P(1 000 < X ≤ 3 000) = **0,3834**.

## 2. Quantile et valeur à risque

- **Définition.** Quantile q_p : F(q_p) = p ; il est dépassé avec la probabilité 1 − p. Valeur à risque (VaR) au niveau p = q_p. Médiane = q_0,5.
- **Démonstration (exponentielle).** 1 − e^(−q/θ) = p ⇔ e^(−q/θ) = 1 − p ⇔ −q/θ = ln(1 − p) ⇔ **q = −θ × ln(1 − p)**.
- **Exemple 2.1.** θ = 2 000 € : q_0,99 = −2 000 × ln(0,01) = −2 000 × (−4,6052) = **9 210,34 €** ; P(X > 5 000) = e^(−2,5) = **0,0821**.

## 3. La loi exponentielle

- **Propriétés.** E[X] = θ ; Var(X) = θ² ; σ = θ.
- **Démonstration (par parties ; x × e^(−x/θ) et x² × e^(−x/θ) → 0 en +∞).** E[X] = ∫₀^∞ x × (1/θ) e^(−x/θ) dx = [−x × e^(−x/θ)]₀^∞ + ∫₀^∞ e^(−x/θ) dx = 0 + θ = θ. E[X²] = [−x² × e^(−x/θ)]₀^∞ + ∫₀^∞ 2x × e^(−x/θ) dx = 2θ × E[X] = 2θ². Var(X) = E[X²] − (E[X])² = 2θ² − θ² = θ² (formule de la vidéo 9).
- **Démonstration (absence de mémoire).** P(X > s + t | X > s) = S(s + t) / S(s) = e^(−(s+t)/θ) / e^(−s/θ) = e^(−t/θ) = P(X > t) (probabilité conditionnelle, vidéo 8). Absence de mémoire : P(X > s + t | X > s) = P(X > t).
- **Exemple 3.1.** θ = 2 000 € : P(X > 7 000 | X > 5 000) = e^(−3,5) / e^(−2,5) = e^(−1) = **0,3679** = P(X > 2 000).

## 4. Loi de Pareto (Lomax) et queue lourde

- **Définition.** S(x) = (θ / (θ + x))^α, x ≥ 0. E[X] = θ / (α − 1) si α > 1 ; Var(X) = α × θ² / ((α − 1)² × (α − 2)) si α > 2 ; q_p = θ × ((1 − p)^(−1/α) − 1).
- **Démonstration (moyenne).** f = −S′, donc par parties E[X] = [−x × S(x)]₀^∞ + ∫₀^∞ S(x) dx = ∫₀^∞ θ^α × (θ + x)^(−α) dx = θ^α × θ^(1−α) / (α − 1) = θ / (α − 1). La moyenne d'un montant positif est l'aire sous sa survie. Variance : même méthode avec ∫ 2x × S(x) dx, calcul plus long (admis).
- **Exemple 4.1.** θ = 4 000 €, α = 3 : S(5 000) = (4/9)³ = 64/729 = **0,0878** ; E = **2 000 €** ; Var = 12 000 000 €² ; σ = **3 464,10 €**.
- **Exemple 4.2.** Même moyenne que l'exponentielle de 2 000 € ; au-delà de 20 000 € : 0,0045 % (exponentielle) contre 0,46 % (Pareto), environ **102 fois** plus fréquent.

## Erreurs fréquentes

- Lire la densité comme une probabilité : une densité peut valoir 2 ; une probabilité continue est une aire.
- Croire que la VaR 99 % est dépassée 99 fois sur 100 : elle est dépassée avec la probabilité 1 %.
- Comparer deux lois par leur seule moyenne : q_0,99 = 9 210 € (exponentielle) contre 14 566 € (Pareto).

## Exercices (réponses)

1. θ = 3 000 € : P(X > 6 000) = e^(−2) = **0,1353** ; P(3 000 < X ≤ 6 000) = e^(−1) − e^(−2) = **0,2325**.
2. θ = 3 000 € : médiane = 3 000 × ln 2 = **2 079,44 €**, inférieure à la moyenne de 3 000 €.
3. θ = 4 000 € : P(X > 12 000 | X > 10 000) = e^(−0,5) = **0,6065**.
4. *Type examen.* Pareto θ = 1 000 €, α = 2,5 : E = 1 000 / 1,5 = **666,67 €** ; q_0,99 = 1 000 × (0,01^(−0,4) − 1) = 1 000 × 5,3096 = **5 309,57 €**.

**À retenir.** Un montant se décrit par sa densité ; le risque se lit dans la queue : survie et quantiles élevés.
