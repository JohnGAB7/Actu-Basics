# Fiche-résumé · Parcours probabilités, vidéo 12

**Loi des grands nombres et théorème central limite**

Prérequis : vidéo 11 (variance d'une somme de variables indépendantes), vidéo 10 (loi normale, table de Φ, quantile 1,645), vidéo 7 (variance, loi binomiale). Actu-Basics Assurance est une entreprise fictive.

## 1. Loi des grands nombres

- **Moyenne empirique.** X1, …, Xn indépendantes, de même loi, d'espérance μ et de variance σ² : **X̄n = (X1 + … + Xn)/n**.
- **Démonstration.** **E(X̄n) = μ** (linéarité) ; **V(X̄n) = nσ²/n² = σ²/n** ; écart-type **σ/√n**.
- **Inégalité de Bienaymé-Tchebychev (démontrée).** **P(|X − μ| ≥ a) ≤ σ²/a²** pour tout a > 0.
- **Loi des grands nombres.** **P(|X̄n − μ| ≥ a) ≤ σ²/(n a²) → 0** : la moyenne observée se rapproche de l'espérance.
- **Exemple 1.1.** 2 000 lancers de pièce : P(|fréquence − 0,5| ≥ 0,05) ≤ 0,25/(2 000 × 0,0025) = 0,05.

## 2. Théorème central limite

- **Énoncé (admis).** Pour n grand (en pratique n ≥ 30), quelle que soit la loi de départ : **Sn ≈ N(nμ ; nσ²)** et **X̄n ≈ N(μ ; σ²/n)**.
- **Expérience.** Somme de 1, 2, 5 puis 30 dés : plat, triangle, puis cloche N(105 ; 87,5).
- **Exemple 2.1.** 30 dés : P(S ≥ 120) ≈ 1 − Φ(15/√87,5) = 1 − Φ(1,60) = 0,0548 ; avec **correction de continuité** (S entière) : P(S ≥ 119,5) ≈ 1 − Φ(1,55) = 0,0606 ; valeur exacte 0,0607.
- **Loi binomiale.** Si np ≥ 5 et n(1 − p) ≥ 5 : **B(n ; p) ≈ N(np ; np(1 − p))**, avec **P(X ≥ k) ≈ P(Y ≥ k − 0,5)**.

## Erreurs fréquentes

- Croire que le hasard compense (erreur du joueur) : les lancers restent indépendants ; la loi des grands nombres dilue les écarts.
- Additionner les écarts-types : ce sont les variances qui s'additionnent ; somme : σ√n ; moyenne : σ/√n.
- Oublier la correction de continuité pour une somme à valeurs entières, ou l'appliquer à des montants continus.

## Exercices (réponses)

1. **1.1** 100 dés : E(M) = 3,5 ; V(M) = (35/12)/100 ≈ 0,0292 ; P(|M − 3,5| ≥ 0,5) ≤ 0,0292/0,25 ≈ 0,117.
2. **2.1** 400 lancers : np = 200, σ = 10 ; P(X ≥ 220) ≈ 1 − Φ(1,95) = 0,0256 (exact 0,0255).
3. **2.2 (QCM)** σ = 20, n = 100 : écart-type de la moyenne 20/√100 = 2 (réponse C).
4. **2.3 (type examen)** 64 assurés, moyenne 200 €, écart-type 80 € : σ(X̄) = 10 ; P(X̄ > 220) ≈ 1 − Φ(2) = 0,0228.
5. **Synthèse** 100 contrats, 500 € et 300 € : E(S) = 50 000 ; σ(S) = 3 000 ; P(S > 55 000) ≈ 1 − Φ(1,67) = 0,0475 ; prime totale 50 000 + 1,645 × 3 000 = 54 935 €.
6. **Question au public** 400 contrats : (200 000 + 1,645 × 300 × 20)/400 ≈ 524,7 € par contrat (contre 549 € avec 100 contrats).

**À retenir.** Beaucoup de petits hasards indépendants font une cloche : Sn ≈ N(nμ ; nσ²), X̄n ≈ N(μ ; σ²/n).
